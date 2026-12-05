#!/usr/bin/env python3
"""Prove a phrase revision against the bank and measure how much of it was adopted.

    python -I scripts/verify.py plan.json --draft draft.txt [--out revised.txt] [--json report.json]

plan.json
    {"locked": ["nitrate", "d15N"],                 technical terms that must survive
     "units": [{"n": 1, "paragraph": 1,
                "original": "...", "revised": "...",
                "spans": [{"text": "got higher",            draft wording (string or list)
                           "phrase": "CAU-03.06",           bank phrase it was replaced with
                           "chunks": ["The observed increase in", "could be attributed to"]},
                          {"text": "Our results show that",
                           "phrase": null, "reason": "no phrase of the same strength"}]}]}

A unit is one draft sentence, or several when a phrase joins them. A chunk is a run of
words copied from the bank phrase; it may not cross a blank (…, X, Y).

FAIL (exit 1)
    draft        the units' originals do not add up to the draft file
    span         a span's text is not in its unit
    phrase       unknown phrase ID
    chunk        a chunk is not in the bank phrase, or not in the revised unit
    unsourced    the revised unit has a content word that is neither in the original
                 unit nor in a chunk
    dropped      a content word left the unit outside every replaced span
    locked       a locked term, number, citation or name changed
    strength     hedging appeared or vanished, a booster appeared, or the count of
                 negation and scarcity words changed
    repeat       the same phrase with the same chunks, or the same chunk of three or
                 more words from any phrase, twice in one paragraph
WARN
    hedge level moved between tentative and probable; a booster was lost;
    a replaced span whose chunks were all in the draft already (counted as "already")

Standard library only.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT / "data" / "bank.json"
GAP = "<gap>"

GLUE = set("""a an the this that these those there it its they them their we our us i my he she
his her one of in on at by for to from with within without into onto over under between among
across through during before after since until against about as than per via and or but nor so
yet if whether while when where which who whom whose what how why because although though
both either neither each all any some no not such same other another more most less least
very also only just then thus here be have do will would shall should may might can could must
up out off down again further once own too s t""".split())
BE = {"is", "are", "was", "were", "be", "been", "being", "am"}
HAVE = {"has", "have", "had", "having"}
DO = {"does", "do", "did", "done", "doing"}

TENTATIVE = {"may", "might", "could", "can", "possibly", "possible", "perhaps", "potentially"}
PROBABLE = {"likely", "probably", "probable", "appear", "seem", "suggest", "indicate", "tend",
            "presumably", "apparently", "unlikely"}
BOOSTER = {"prove", "demonstrate", "confirm", "clearly", "certainly", "undoubtedly",
           "definitely", "always", "never", "obviously"}
# Negation and scarcity are counted together: "not many", "few", "scant" and "little"
# make the same claim, so only a change in the count fails.
NEGATION = {"not", "no", "never", "neither", "nor", "without", "cannot", "little", "few",
            "scant", "scarce", "sparse", "rarely", "seldom", "hardly", "lack", "lacking",
            "paucity", "limited", "small"}

WORD = re.compile(r"…|\.\.\.|[^\W\d_]+(?:[’'][^\W\d_]+)?|\d+(?:[.,]\d+)*")
NUMBER = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)*\s?%?")
CITATION = re.compile(r"\([^()]*\b(?:1[89]|20)\d{2}[a-z]?[^()]*\)|\[\d+(?:\s*[-–,]\s*\d+)*\]")
PLACEHOLDER = re.compile(r"^(?:[XYZ]s?|…|\.\.\.)$")


def norm(word):
    """Fold case, inflection and British/American spelling so that 'were analysed'
    matches 'was analyzed'. Deliberately loose: it only has to tell a copied run of
    words from one that was not copied."""
    w = word.lower().replace("’", "'")
    if w in BE:
        return "be"
    if w in HAVE:
        return "have"
    if w in DO:
        return "do"
    if w.endswith("n't"):
        return "not"
    w = w.split("'")[0]
    w = re.sub(r"is(e|es|ed|ing|ation|ations)$", r"iz\1", w)
    w = re.sub(r"ys(e|es|ed|ing)$", r"yz\1", w)
    if len(w) > 5:
        w = re.sub(r"our(s|ed|ing|able)?$", r"or\1", w)
    for suffix in ("ing", "ed", "es", "s"):
        if w.endswith(suffix) and len(w) - len(suffix) >= 3:
            w = w[: -len(suffix)]
            break
    if w.endswith("e") and len(w) > 4:
        w = w[:-1]
    return w


def words(text):
    return [t for t in WORD.findall(text) if t not in ("…", "...")]


def tokens(text):
    return [norm(t) for t in words(text)]


def bank_tokens(text):
    out = []
    for raw in WORD.findall(text):
        out.append(GAP if PLACEHOLDER.match(raw) else norm(raw))
    return out


def columns_of(phrase_text):
    """A bank phrase as a list of columns; each column is a list of alternatives,
    each alternative a list of tokens."""
    cols = []
    for piece in re.split(r"(\{[^{}]*\})", phrase_text):
        if not piece.strip():
            continue
        if piece.startswith("{"):
            cols.append([bank_tokens(a) for a in piece[1:-1].split("|")])
        else:
            cols.append([bank_tokens(piece)])
    return cols


def chunk_in_phrase(chunk, cols):
    """True when the chunk is a contiguous run through the columns: the tail of one
    alternative, whole alternatives of the columns between, the head of one more."""
    if not chunk or GAP in chunk:
        return False

    def run(ci, rest):
        if not rest:
            return True
        if ci >= len(cols):
            return False
        for alt in cols[ci]:
            n = min(len(alt), len(rest))
            if alt[:n] == rest[:n] and (n == len(rest) or (n == len(alt) and run(ci + 1, rest[n:]))):
                return True
        return False

    for ci, col in enumerate(cols):
        for alt in col:
            for start in range(len(alt)):
                n = min(len(alt) - start, len(chunk))
                if alt[start:start + n] != chunk[:n]:
                    continue
                if n == len(chunk) or run(ci + 1, chunk[n:]):
                    return True
    return False


def find_run(needle, haystack, taken=None):
    """Index of the first free contiguous occurrence of needle in haystack, or -1."""
    for i in range(len(haystack) - len(needle) + 1):
        if haystack[i:i + len(needle)] == needle:
            if taken is None or not any(taken[i:i + len(needle)]):
                return i
    return -1


def names(text):
    """Capitalised words, acronyms and symbols with digits, sentence openers excluded."""
    body = re.sub(r"(^|[.!?]\s+)[A-Z][a-z]+\b", r"\1", text)
    return {m.lower() for m in re.findall(r"\b(?:[A-Z][\w-]*|[a-z]+[A-Z0-9][\w-]*)", body)}


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def strength(toks):
    t, p, b = (sum(x in group for x in toks) for group in
               ({norm(w) for w in TENTATIVE}, {norm(w) for w in PROBABLE},
                {norm(w) for w in BOOSTER}))
    return t, p, b


def negations(text):
    raw = [w.lower() for w in words(text)]
    return sum(w in NEGATION or w.endswith("n't") or w.endswith("n’t") for w in raw)


def as_list(value):
    if value is None:
        return []
    return [value] if isinstance(value, str) else list(value)


def verify(plan, draft_text, bank):
    fails, warns, trace = [], [], []
    phrases = bank["phrases"]
    units = plan.get("units", [])
    locked = plan.get("locked", [])

    if draft_text is not None:
        joined = squash(" ".join(u["original"] for u in units))
        if joined != squash(draft_text):
            fails.append(("draft", 0, "unit originals do not add up to the draft file"))

    glue = {norm(w) for w in GLUE} | {"be", "have", "do"}
    stat = Counter()
    bank_before = bank_after = total_before = total_after = 0
    used = Counter()
    kept_spans, dropped_report = [], []

    for u in units:
        n = u.get("n", "?")
        para = u.get("paragraph", 1)
        orig, rev = u["original"], u["revised"]
        o_tok, r_tok = tokens(orig), tokens(rev)
        total_before += len(o_tok)
        total_after += len(r_tok)
        taken_r, taken_o = [False] * len(r_tok), [False] * len(o_tok)
        chunk_types, replaced_span_types = set(), set()
        if squash(orig) != squash(rev):
            stat["units_changed"] += 1

        for s in u.get("spans", []):
            texts = as_list(s.get("text"))
            for t in texts:
                if find_run(tokens(t), o_tok) < 0:
                    fails.append(("span", n, f"span text not in the unit: “{t}”"))
            pid = s.get("phrase")
            if not pid:
                stat["spans_kept"] += 1
                kept_spans.append((n, " / ".join(texts), s.get("reason", "")))
                continue
            if pid not in phrases:
                fails.append(("phrase", n, f"unknown phrase ID {pid}"))
                continue
            cols = columns_of(phrases[pid]["text"])
            chunks = as_list(s.get("chunks"))
            if not chunks:
                fails.append(("chunk", n, f"{pid}: no chunks given"))
                continue
            ok, already = True, True
            for c in chunks:
                c_tok = tokens(c)
                if len(c_tok) == 1 and c_tok[0] in glue:
                    fails.append(("chunk", n, f"{pid}: a one-word chunk must not be a function word: “{c}”"))
                    ok = False
                    continue
                if not chunk_in_phrase(c_tok, cols):
                    fails.append(("chunk", n, f"{pid}: chunk is not in the bank phrase: “{c}”"))
                    ok = False
                    continue
                at = find_run(c_tok, r_tok, taken_r)
                if at < 0:
                    fails.append(("chunk", n, f"{pid}: chunk is not in the revised unit: “{c}”"))
                    ok = False
                    continue
                for i in range(at, at + len(c_tok)):
                    taken_r[i] = True
                chunk_types.update(c_tok)
                at_o = find_run(c_tok, o_tok, taken_o)
                if at_o < 0:
                    already = False
                else:
                    for i in range(at_o, at_o + len(c_tok)):
                        taken_o[i] = True
            if not ok:
                continue
            if already:
                stat["spans_already"] += 1
                warns.append((n, f"{pid}: the draft already had this wording; counted as 'already'"))
            else:
                stat["spans_replaced"] += 1
                key = (para, pid, tuple(tuple(tokens(c)) for c in chunks))
                used[key] += 1
                if used[key] == 2:
                    fails.append(("repeat", n, f"{pid} used twice with the same chunks in paragraph {para}"))
                for c in chunks:
                    c_key = (para, tuple(tokens(c)))
                    if len(c_key[1]) >= 3:
                        used[c_key] += 1
                        if used[c_key] == 2 and used[key] < 2:
                            fails.append(("repeat", n, f"“{c}” appears twice in paragraph {para}"))
                for t in texts:
                    replaced_span_types.update(tokens(t))
            trace.append({"unit": n, "phrase": pid, "function": phrases[pid]["function"],
                          "from": " / ".join(texts), "chunks": chunks,
                          "status": "already" if already else "replaced"})

        bank_after += sum(taken_r)
        bank_before += sum(taken_o)

        o_set, r_set = set(o_tok), set(r_tok)
        unsourced = sorted(w for w in r_set - o_set - chunk_types if w not in glue)
        if unsourced:
            raw = sorted({w for w in words(rev) if norm(w) in unsourced})
            fails.append(("unsourced", n, "words from neither the draft nor a chunk: " + ", ".join(raw)))
        gone = [w for w in o_set - r_set if w not in glue]
        outside = sorted(w for w in gone if w not in replaced_span_types)
        if outside:
            raw = sorted({w for w in words(orig) if norm(w) in outside})
            fails.append(("dropped", n, "content words dropped outside a replaced span: " + ", ".join(raw)))
        if gone:
            raw = sorted({w for w in words(orig) if norm(w) in gone})
            dropped_report.append((n, raw))

        for term in locked:
            t_tok = tokens(term)
            if t_tok and find_run(t_tok, o_tok) >= 0 and find_run(t_tok, r_tok) < 0:
                fails.append(("locked", n, f"locked term missing: “{term}”"))
        for label, pattern in (("number", NUMBER), ("citation", CITATION)):
            a = Counter(squash(x).lower() for x in pattern.findall(orig))
            b = Counter(squash(x).lower() for x in pattern.findall(rev))
            if a != b:
                fails.append(("locked", n, f"{label}s changed: removed={list((a - b).elements())} "
                                           f"added={list((b - a).elements())}"))
        all_o = {w.lower() for w in re.findall(r"[\w-]+", orig)}
        all_r = {w.lower() for w in re.findall(r"[\w-]+", rev)}
        lost, new = sorted(names(orig) - all_r), sorted(names(rev) - all_o)
        if lost or new:
            fails.append(("locked", n, f"names changed: removed={lost} added={new}"))

        (t0, p0, b0), (t1, p1, b1) = strength(o_tok), strength(r_tok)
        if bool(t0 + p0) != bool(t1 + p1):
            fails.append(("strength", n, "hedging " + ("was removed" if t0 + p0 else "was added")))
        elif (t0 + p0) and (bool(p0), bool(t0)) != (bool(p1), bool(t1)):
            warns.append((n, "hedge level moved between tentative (may, could) and probable (likely, suggest)"))
        if b1 > b0:
            fails.append(("strength", n, "a booster was added (clearly, demonstrate, confirm …)"))
        elif b1 < b0:
            warns.append((n, "a booster was lost"))
        if negations(orig) != negations(rev):
            fails.append(("strength", n, f"negation count changed: {negations(orig)} → {negations(rev)}"))

    spans_total = stat["spans_replaced"] + stat["spans_already"] + stat["spans_kept"]
    report = {
        "pass": not fails,
        "units": len(units),
        "units_changed": stat["units_changed"],
        "spans": {"total": spans_total, "replaced": stat["spans_replaced"],
                  "already": stat["spans_already"], "kept": stat["spans_kept"]},
        "bank_share": {"before": round(bank_before / total_before, 3) if total_before else 0,
                       "after": round(bank_after / total_after, 3) if total_after else 0,
                       "bank_words_after": bank_after, "words_after": total_after},
        "fails": [{"check": c, "unit": n, "detail": d} for c, n, d in fails],
        "warns": [{"unit": n, "detail": d} for n, d in warns],
        "trace": trace,
        "kept_spans": [{"unit": n, "text": t, "reason": r} for n, t, r in kept_spans],
        "dropped_words": [{"unit": n, "words": w} for n, w in dropped_report],
    }
    return report


def show(report):
    s, b = report["spans"], report["bank_share"]
    print("RESULT  " + ("PASS" if report["pass"] else "FAIL"))
    print(f"units   {report['units_changed']} of {report['units']} changed")
    print(f"spans   {s['replaced']} replaced, {s['already']} already in the bank's wording, "
          f"{s['kept']} kept — {s['total']} in all")
    print(f"bank    {b['before']:.0%} of the words came from the bank before, {b['after']:.0%} after "
          f"({b['bank_words_after']} of {b['words_after']} words)")
    for f in report["fails"]:
        print(f"FAIL    unit {f['unit']} [{f['check']}] {f['detail']}")
    for w in report["warns"]:
        print(f"WARN    unit {w['unit']} {w['detail']}")
    if report["trace"]:
        print("\ntrace")
        for t in report["trace"]:
            print(f"  unit {t['unit']} {t['phrase']} [{t['status']}] “{t['from']}” → " +
                  " … ".join(f"“{c}”" for c in t["chunks"]))
    if report["kept_spans"]:
        print("\nkept")
        for k in report["kept_spans"]:
            print(f"  unit {k['unit']} “{k['text']}” — {k['reason'] or 'no reason given'}")
    if report["dropped_words"]:
        print("\nwords that left the draft (check that none carried content)")
        for d in report["dropped_words"]:
            print(f"  unit {d['unit']}: " + ", ".join(d["words"]))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--draft", help="the draft as given; the units' originals must add up to it")
    ap.add_argument("--out", help="write the revised text here when the plan passes")
    ap.add_argument("--json", help="write the full report here")
    ap.add_argument("--bank", default=str(BANK))
    args = ap.parse_args()
    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    bank = json.loads(Path(args.bank).read_text(encoding="utf-8"))
    draft = Path(args.draft).read_text(encoding="utf-8") if args.draft else None
    report = verify(plan, draft, bank)
    show(report)
    if args.json:
        Path(args.json).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    if args.out and report["pass"]:
        paragraphs = {}
        for u in plan["units"]:
            paragraphs.setdefault(u.get("paragraph", 1), []).append(squash(u["revised"]))
        text = "\n\n".join(" ".join(v) for _, v in sorted(paragraphs.items()))
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    sys.exit(0 if report["pass"] else 1)


if __name__ == "__main__":
    main()
