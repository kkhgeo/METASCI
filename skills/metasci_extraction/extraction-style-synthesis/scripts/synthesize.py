#!/usr/bin/env python3
"""synthesize.py — the counted layer of a corpus synthesis.

Reads an extraction-style 3.1 corpus (<corpus>/papers/<slug>/...) and writes
<corpus>/synthesis/: one table per layer, each row saying in HOW MANY PAPERS a
thing occurs, in which sections and in which venues.

    py -3.10 synthesize.py <corpus-root>
    py -3.10 synthesize.py <corpus-root> --papers slug1,slug2,...
    py -3.10 synthesize.py <corpus-root> --check        exit 0 fresh, 1 stale, 2 absent
    py -3.10 synthesize.py <corpus-root> --lookup "due to the" [--lookup however ...]
                                                        paper x section counts, recounted,
                                                        with papers per venue per section

WHY THIS IS A SCRIPT
--------------------
A style corpus of many papers is worth more than its papers one by one only
through dispersion: a wording that 14 of 17 papers use is a habit of the
register, a wording one paper uses is that author's. Dispersion is a count over
every paper. Reading cards side by side finds the memorable items and cannot
give the denominator; counting gives it the same way on every run.

WHAT IS COUNTED, AND FROM WHAT
------------------------------
phrases.tsv         every 2-4-word sequence, recounted from each paper's
                    sections/*.txt with extraction-style's own tokenizer
                    (phrases.segments), so a sequence used ONCE in a paper still
                    counts toward its paper range. A per-paper phrases.tsv only
                    holds Freq >= 2 and would hide exactly the dispersed,
                    low-frequency wording a register is made of.
words.tsv           every content word, summed from the papers' wordlist.tsv
                    (which holds hapaxes), with class, POS and family as recorded.
                    `general` says which frozen list vouches that the word is not
                    topic vocabulary: `academic` (wordlist.GENERAL_ACADEMIC) or
                    `phrasal` (phrases.GENERAL_PHRASAL: likely, suggest, show,
                    significant ...). Empty means no list covers it: most such
                    words are topic vocabulary, some are not (notably, robust,
                    reveal), and only a reader can tell.
function-words.tsv  the frozen stop-list words (however, may, we, thus ...),
                    which wordlist.tsv omits by design, recounted from sections.
frames.tsv          one row per catalogued sentence frame, parsed from each
                    logic.md section E: paper, section, code, the shape name the
                    extractor gave it (always for Z, sometimes for A-L), and the
                    abstracted template.
frame-summary.tsv   frame code family x section: papers using it, share spread.
measured.tsv        manifest.measured.sections, one row per paper x section.
papers.tsv          the papers: venue, year, scheme, section sizes, fused R.
reporting-verbs.tsv each manifest's reporting-verb lanes: per paper, the verb, its
                    section counts and what the paper reserves it for.
notes.tsv           each manifest's red_flags, distinctive_moves and the prose
                    entries of its vocabulary block, for the profile writer.
synthesis.json      provenance: what was read, versions, fingerprints, checks.

SECTIONS
--------
A (front matter and abstract) is never counted. In a paper with no D section the
R section is a fused Results-and-discussion; here it is called RD and kept apart
from R, because a pure Results and a fused one are different objects. So the
synthesis sections are I M R RD D C.

NOTHING IS AVERAGED
-------------------
No table holds a mean rate. Rates are reported per paper (measured.tsv) and as
min / median / max. A spread is a description, never a target.

The script imports quant_check.py, wordlist.py and phrases.py from the
extraction-style skill, so its tokens, stop list, academic list and topic test
are the corpus's own. Their versions are recorded in synthesis.json.
"""

from __future__ import annotations

import argparse
import collections
import datetime
import hashlib
import json
import re
import statistics
import sys
from pathlib import Path

__version__ = "1.0.0"
SCHEMA = "metasci-corpus/synthesis"
SCHEMA_VERSION = "1.0.0"

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SYN_SECTIONS = ["I", "M", "R", "RD", "D", "C"]
NS = (2, 3, 4)
FINGERPRINT_FILES = ("manifest.json", "logic.md", "wordlist.tsv", "phrases.tsv")


# ----------------------------------------------------------------- imports
def load_extraction_scripts(explicit: str | None):
    here = Path(__file__).resolve().parent
    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    candidates += [
        here.parent.parent / "extraction-style" / "scripts",
        Path(__file__).parent.parent.parent / "extraction-style" / "scripts",
    ]
    for c in candidates:
        if (c / "phrases.py").exists() and (c / "wordlist.py").exists():
            sys.path.insert(0, str(c))
            import phrases  # type: ignore
            import quant_check  # type: ignore
            import wordlist  # type: ignore
            return c, phrases, quant_check, wordlist
    sys.exit("synthesize.py: cannot find extraction-style/scripts (phrases.py, "
             "wordlist.py, quant_check.py). Pass --extraction-style <dir>.")


# ----------------------------------------------------------------- helpers
def sha(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(p.name.encode())
        h.update(p.read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()[:16]


def paper_fingerprint(paper: Path) -> str:
    files = [paper / f for f in FINGERPRINT_FILES if (paper / f).exists()]
    files += sorted((paper / "sections").glob("*.txt"))
    return sha(files)


def short_id(slug: str) -> str:
    m = re.match(r"^(.*?-\d{4})(?:-|$)", slug)
    return m.group(1) if m else slug


def venue_of(journal: str) -> str:
    """'Nature Communications 16:720' -> 'Nature Communications'."""
    m = re.match(r"^([^\d(]+)", journal or "")
    return (m.group(1) if m else journal or "unknown").strip(" ,.;:") or "unknown"


def write_tsv(path: Path, header: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("\t".join(header) + "\n")
        for r in rows:
            fh.write("\t".join(str(r.get(h, "")) for h in header) + "\n")


def read_tsv(path: Path) -> list[dict[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        return []
    header = lines[0].split("\t")
    return [dict(zip(header, ln.split("\t"))) for ln in lines[1:] if ln]


def clean_cell(s: str) -> str:
    return " ".join(s.replace("\t", " ").split())


# ----------------------------------------------------------------- papers
class Paper:
    def __init__(self, folder: Path):
        self.folder = folder
        self.slug = folder.name
        self.short = short_id(self.slug)
        self.manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        info = self.manifest.get("paper", {})
        self.venue = venue_of(info.get("journal", ""))
        self.year = info.get("year", "")
        self.scheme = self.manifest.get("prep", {}).get("section_scheme", "")
        self.raw_sections = sorted(p.stem for p in (folder / "sections").glob("*.txt"))
        self.fused = "R" in self.raw_sections and "D" not in self.raw_sections
        self.texts: dict[str, str] = {}
        for sid in self.raw_sections:
            if sid == "A":
                continue
            self.texts[self.syn(sid)] = (folder / "sections" / f"{sid}.txt").read_text(
                encoding="utf-8", errors="replace")

    def syn(self, sid: str) -> str:
        return "RD" if (sid == "R" and self.fused) else sid


def find_papers(corpus: Path, only: list[str] | None) -> list[Paper]:
    root = corpus / "papers"
    if not root.is_dir():
        sys.exit(f"synthesize.py: {root} not found — this is not a style corpus root")
    folders = sorted(p for p in root.iterdir()
                     if p.is_dir() and (p / "manifest.json").exists()
                     and (p / "sections").is_dir())
    if only:
        known = {p.name for p in folders}
        missing = [s for s in only if s not in known]
        if missing:
            sys.exit(f"synthesize.py: no such paper(s): {', '.join(missing)}")
        folders = [p for p in folders if p.name in only]
    if len(folders) < 3:
        sys.exit(f"synthesize.py: {len(folders)} paper(s) found. A synthesis needs at "
                 "least 3; with fewer, every row is 1/1 or 2/2 and reads as a norm "
                 "it is not. Use the papers side by side.")
    return [Paper(p) for p in folders]


# ----------------------------------------------------------------- phrases
def build_phrases(papers, phrases_mod, tokens_by_paper, min_papers):
    N = len(papers)
    venues = sorted({p.venue for p in papers})
    # gram -> paper index -> section -> count
    counts: dict[tuple, dict[int, collections.Counter]] = collections.defaultdict(dict)
    for i, p in enumerate(papers):
        for sid, text in p.texts.items():
            for run in phrases_mod.segments(text):
                for n in NS:
                    for j in range(len(run) - n + 1):
                        g = tuple(run[j:j + n])
                        counts[g].setdefault(i, collections.Counter())[sid] += 1

    # function labels recorded per paper
    labels: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for p in papers:
        f = p.folder / "phrases.tsv"
        if not f.exists():
            continue
        for r in read_tsv(f):
            if r.get("function"):
                lab = r["function"] + (":" + r["subfunction"] if r.get("subfunction") else "")
                labels[r["phrase"]][lab] += 1

    corpus_tokens = sum(sum(t.values()) for t in tokens_by_paper)
    kept = {g: c for g, c in counts.items() if len(c) >= min_papers}
    total = {g: sum(sum(s.values()) for s in c.values()) for g, c in kept.items()}

    nested_in: dict[tuple, tuple] = {}
    for g in sorted(kept, key=len, reverse=True):
        for sub in (g[:-1], g[1:]):
            if len(sub) >= 2 and sub in kept and total[sub] == total[g] \
                    and sub not in nested_in:
                nested_in[sub] = nested_in.get(g, g)

    rows = []
    for g, c in kept.items():
        k = len(c)
        pm = total[g] / corpus_tokens * 1e6 if corpus_tokens else 0.0
        n = len(g)
        hyland = n == 4 and pm >= 20 and k / N >= 0.10
        biber = n in (3, 4) and pm >= 10 and k >= 5
        phrase = " ".join(g)
        lab = labels.get(phrase)
        row = {
            "phrase": phrase, "n": n, "papers": k, "of": N,
            "total": total[g], "per_million": f"{pm:.0f}",
            "corpus_bundle": ("hyland+biber" if hyland and biber else
                              "hyland" if hyland else "biber" if biber else ""),
            "topic": "yes" if phrases_mod.is_topic(g) else "no",
            "nested_in": " ".join(nested_in[g]) if g in nested_in else "",
            "function": lab.most_common(1)[0][0] if lab else "",
            "function_papers": sum(lab.values()) if lab else "",
            "in_papers": " ".join(papers[i].short for i in sorted(c)),
        }
        for sid in SYN_SECTIONS:
            row[f"{sid}_papers"] = sum(1 for s in c.values() if s[sid])
            row[f"{sid}_count"] = sum(s[sid] for s in c.values())
        for v in venues:
            row[f"v:{v}"] = sum(1 for i in c if papers[i].venue == v)
        rows.append(row)
    rows.sort(key=lambda r: (r["topic"] == "yes", -r["papers"], -r["n"],
                             -r["total"], r["phrase"]))
    header = (["phrase", "n", "papers", "of", "total", "per_million", "corpus_bundle",
               "topic", "nested_in", "function", "function_papers"]
              + [f"{s}_papers" for s in SYN_SECTIONS]
              + [f"{s}_count" for s in SYN_SECTIONS]
              + [f"v:{v}" for v in venues] + ["in_papers"])
    return header, rows, counts


# ----------------------------------------------------------------- words
def build_words(papers, tokens_by_paper, academic, phrasal):
    N = len(papers)
    venues = sorted({p.venue for p in papers})
    agg: dict[str, dict] = {}
    missing = []
    for i, p in enumerate(papers):
        f = p.folder / "wordlist.tsv"
        if not f.exists():
            missing.append(p.slug)
            continue
        for r in read_tsv(f):
            w = r["type"]
            a = agg.setdefault(w, {"papers": {}, "pos": collections.Counter(),
                                   "class": collections.Counter(),
                                   "family": collections.Counter()})
            sec = collections.Counter()
            for sid in ("I", "M", "R", "D", "C"):
                v = int(r.get(sid, "0") or 0)
                if v:
                    sec[p.syn(sid)] += v
            if not sec:          # abstract-only word
                continue
            a["papers"][i] = sec
            if r.get("pos"):
                a["pos"][r["pos"]] += 1
            a["class"][r.get("class", "")] += 1
            if r.get("family"):
                a["family"][r["family"]] += 1
    corpus_tokens = sum(sum(t.values()) for t in tokens_by_paper)
    rows = []
    for w, a in agg.items():
        c = a["papers"]
        if not c:
            continue
        tot = sum(sum(s.values()) for s in c.values())
        row = {
            "type": w,
            "family": a["family"].most_common(1)[0][0] if a["family"] else w,
            "pos": a["pos"].most_common(1)[0][0] if a["pos"] else "",
            "class": a["class"].most_common(1)[0][0] if a["class"] else "",
            "general": ("academic" if w in academic else
                        "phrasal" if w in phrasal else ""),
            "papers": len(c), "of": N, "total": tot,
            "per_million": f"{tot / corpus_tokens * 1e6:.0f}" if corpus_tokens else "",
        }
        for sid in SYN_SECTIONS:
            row[f"{sid}_papers"] = sum(1 for s in c.values() if s[sid])
            row[f"{sid}_count"] = sum(s[sid] for s in c.values())
        for v in venues:
            row[f"v:{v}"] = sum(1 for i in c if papers[i].venue == v)
        rows.append(row)
    rows.sort(key=lambda r: (r["general"] == "", -r["papers"], -r["total"], r["type"]))
    header = (["type", "family", "pos", "class", "general", "papers", "of", "total", "per_million"]
              + [f"{s}_papers" for s in SYN_SECTIONS]
              + [f"{s}_count" for s in SYN_SECTIONS]
              + [f"v:{v}" for v in venues])
    return header, rows, missing


def build_function_words(papers, qc, stoplist, tokens_by_paper):
    N = len(papers)
    venues = sorted({p.venue for p in papers})
    counts: dict[str, dict[int, collections.Counter]] = collections.defaultdict(dict)
    for i, p in enumerate(papers):
        for sid, text in p.texts.items():
            for tok in qc.tokenize(text):
                if tok in stoplist:
                    counts[tok].setdefault(i, collections.Counter())[sid] += 1
    corpus_tokens = sum(sum(t.values()) for t in tokens_by_paper)
    rows = []
    for w in sorted(stoplist):
        c = counts.get(w, {})
        tot = sum(sum(s.values()) for s in c.values())
        row = {"word": w, "papers": len(c), "of": N, "zero_papers": N - len(c),
               "total": tot,
               "per_million": f"{tot / corpus_tokens * 1e6:.0f}" if corpus_tokens else ""}
        for sid in SYN_SECTIONS:
            row[f"{sid}_papers"] = sum(1 for s in c.values() if s[sid])
            row[f"{sid}_count"] = sum(s[sid] for s in c.values())
        for v in venues:
            row[f"v:{v}"] = sum(1 for i in c if papers[i].venue == v)
        row["absent_in"] = " ".join(papers[i].short for i in range(N) if i not in c) \
            if 0 < N - len(c) <= 6 else ""
        rows.append(row)
    rows.sort(key=lambda r: (-r["papers"], -r["total"], r["word"]))
    header = (["word", "papers", "of", "zero_papers", "total", "per_million"]
              + [f"{s}_papers" for s in SYN_SECTIONS]
              + [f"{s}_count" for s in SYN_SECTIONS]
              + [f"v:{v}" for v in venues] + ["absent_in"])
    return header, rows


# ----------------------------------------------------------------- frames
CODE_RE = re.compile(
    r"^\**\s*(?:([A-L])(\d{0,2})|(Z))(?:/[A-L]\d{0,2})?\s*\**(?:\s+|\s*[·:—–-]\s*|$)(.*)$")
SRC_RE = re.compile(r"\[?P(\d+)-S(\d+)\]?")
HEAD_RE = re.compile(r"^(#{2,4})\s+(.*)$")


def section_of_heading(title: str) -> str | None:
    """Map a logic.md §E sub-heading to a raw section id; None = not a catalog
    block, "X" = figure captions (left out of the tables)."""
    t = title.lower()
    explicit = re.search(r"(?:section\s+|[-—–]\s*|^e\.\d+\s+)([aimrdc])\s*(?:[-—–:(]|$)", t)
    if re.search(r"caption|display item", t):
        return "X"              # catalogued by some extractions; counted, not kept
    if re.search(r"anchor|exclude|gate|distribution|z shapes|"
                 r"recurrent|zero|check|verdict|residual|result$", t):
        return None
    if re.search(r"abstract|front matter", t):
        return "A"
    if "introduction" in t:
        return "I"
    if "method" in t:
        return "M"
    if "result" in t:           # includes "results and discussion", "fused"
        return "R"
    if "discussion" in t:
        return "D"
    if re.search(r"conclusion|summary", t):
        return "C"
    if explicit:
        return explicit.group(1).upper()
    return "?"


def split_row(line: str) -> list[str]:
    cells = re.split(r"(?<!\\)\|", line.strip())
    if cells and cells[0] == "":
        cells = cells[1:]
    if cells and cells[-1].strip() == "":
        cells = cells[:-1]
    return [c.strip() for c in cells]


def parse_frames(paper: Paper):
    """Return (rows, problems). Rows come from the tables of logic.md section E."""
    f = paper.folder / "logic.md"
    if not f.exists():
        return [], ["logic.md missing"]
    rows, problems = [], []
    skipped = 0           # coded rows under a caption / display-item heading
    in_e, section, level3 = False, None, None
    template_col = code_col = shape_col = None
    for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
        hm = HEAD_RE.match(line)
        if hm:
            level, title = len(hm.group(1)), hm.group(2)
            if level == 2:
                if re.match(r"E\.?\s", title) and "catalog" in title.lower():
                    in_e, section, level3 = True, None, None
                elif re.match(r"E\.\d", title):       # "## E.5 Anchor validation"
                    sec = section_of_heading(title)
                    section = sec
                    level3 = sec
                elif in_e:
                    in_e = False
                continue
            if not in_e:
                continue
            if level == 3:
                section = level3 = section_of_heading(title)
            elif level == 4:
                section = level3          # sub-blocks inherit their E.n section
            template_col = code_col = shape_col = None
            continue
        if not in_e or not line.lstrip().startswith("|"):
            continue
        cells = split_row(line)
        low = [c.lower() for c in cells]
        if any(c in ("code", "frame") for c in low) and any("template" in c for c in low):
            code_col = next(i for i, c in enumerate(low) if c in ("code", "frame"))
            template_col = next(i for i, c in enumerate(low) if "template" in c)
            shape_col = next((i for i, c in enumerate(low) if "shape" in c), None)
            continue
        if code_col is None or len(cells) <= max(code_col, template_col):
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        m = CODE_RE.match(cells[code_col])
        if not m:
            continue
        if section is None:
            continue
        if section == "X":
            skipped += 1
            continue
        src = next((SRC_RE.search(c) for c in cells if SRC_RE.fullmatch(c.strip("[] *`"))),
                   None)
        shape = m.group(4).strip(" *`·—–-:()")
        if m.group(3):
            family, code = "Z", "Z"
            if not shape and shape_col is not None and shape_col < len(cells):
                shape = cells[shape_col].strip(" *`·—–-:()")
        else:
            family, code = m.group(1), m.group(1) + m.group(2)
        rows.append({
            "paper": paper.short, "slug": paper.slug, "venue": paper.venue,
            "section": "?" if section == "?" else paper.syn(section),
            "family": family, "code": code, "shape": clean_cell(shape),
            "src": f"P{src.group(1)}-S{src.group(2)}" if src else "",
            "template": clean_cell(cells[template_col]).strip("`\"“” "),
        })
    declared = paper.manifest.get("frames", {}).get("total")
    body = [r for r in rows if r["section"] != "A"]
    if not rows:
        problems.append("no frame rows parsed from logic.md section E")
    elif declared is not None and declared not in (len(body), len(rows),
                                                   len(rows) + skipped):
        problems.append(f"parsed {len(body)} body frames ({len(rows)} with abstract, "
                        f"{skipped} caption rows left out); "
                        f"manifest.frames.total = {declared}")
    unknown = sum(1 for r in rows if r["section"] == "?")
    if unknown:
        problems.append(f"{unknown} frame rows under a heading with no recognizable section")
    return rows, problems


def frame_summary(frame_rows, papers):
    by: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
    sec_total: dict[tuple, int] = collections.Counter()
    for r in frame_rows:
        if r["section"] in ("A", "?"):
            continue
        by[(r["section"], r["family"])][r["paper"]] += 1
        sec_total[(r["section"], r["paper"])] += 1
    have = collections.Counter(s for (s, _p) in sec_total)
    rows = []
    for (sec, fam), c in by.items():
        shares = []
        for p in papers:
            tot = sec_total.get((sec, p.short), 0)
            if tot:
                shares.append(c.get(p.short, 0) / tot * 100)
        rows.append({
            "section": sec, "family": fam, "papers": len(c), "of": have[sec],
            "frames": sum(c.values()),
            "share_min": f"{min(shares):.1f}", "share_median": f"{statistics.median(shares):.1f}",
            "share_max": f"{max(shares):.1f}",
        })
    order = {s: i for i, s in enumerate(SYN_SECTIONS)}
    rows.sort(key=lambda r: (order.get(r["section"], 9), -r["papers"], -r["frames"]))
    return ["section", "family", "papers", "of", "frames", "share_min", "share_median",
            "share_max"], rows


# ----------------------------------------------------------------- main
def build(corpus: Path, out: Path, only, ext_dir, min_papers: int) -> int:
    src, phrases_mod, qc, wl = load_extraction_scripts(ext_dir)
    papers = find_papers(corpus, only)
    N = len(papers)
    tokens_by_paper = [collections.Counter({sid: len(qc.tokenize(t))
                                            for sid, t in p.texts.items()}) for p in papers]
    out.mkdir(parents=True, exist_ok=True)
    warnings: list[str] = []

    h, rows, _ = build_phrases(papers, phrases_mod, tokens_by_paper, min_papers)
    write_tsv(out / "phrases.tsv", h, rows)
    n_phr = len(rows)
    n_style = sum(1 for r in rows if r["topic"] == "no" and r["n"] >= 3 and not r["nested_in"])
    n_bundle = sum(1 for r in rows if r["corpus_bundle"] and r["topic"] == "no")

    # self-check: the recount must reproduce each paper's own phrases.tsv
    checked = mismatched = 0
    recount: dict[tuple[int, str], collections.Counter] = {}
    for i, p in enumerate(papers):
        f = p.folder / "phrases.tsv"
        if not f.exists():
            warnings.append(f"{p.slug}: phrases.tsv missing (function labels unavailable)")
            continue
        own = collections.Counter()
        for sid, text in p.texts.items():
            for run in phrases_mod.segments(text):
                for n in NS:
                    for j in range(len(run) - n + 1):
                        own[(" ".join(run[j:j + n]), sid)] += 1
        for r in read_tsv(f):
            for sid in ("I", "M", "R", "D", "C"):
                if sid in r:
                    checked += 1
                    if own[(r["phrase"], p.syn(sid))] != int(r[sid] or 0):
                        mismatched += 1
    if mismatched:
        warnings.append(f"recount disagrees with per-paper phrases.tsv in {mismatched} of "
                        f"{checked} section cells (extraction and synthesis used different "
                        "section text or script versions)")

    h, rows, missing = build_words(papers, tokens_by_paper, wl.GENERAL_ACADEMIC,
                                   phrases_mod.GENERAL_PHRASAL)
    write_tsv(out / "words.tsv", h, rows)
    n_words = len(rows)
    n_acad = sum(1 for r in rows if r["general"] == "academic")
    n_phrasal = sum(1 for r in rows if r["general"] == "phrasal")
    for s in missing:
        warnings.append(f"{s}: wordlist.tsv missing")

    h, rows = build_function_words(papers, qc, wl.STOPLIST, tokens_by_paper)
    write_tsv(out / "function-words.tsv", h, rows)

    frame_rows, frame_problems = [], {}
    for p in papers:
        r, prob = parse_frames(p)
        frame_rows += r
        if prob:
            frame_problems[p.slug] = prob
            warnings += [f"{p.slug}: {x}" for x in prob]
    write_tsv(out / "frames.tsv", ["paper", "venue", "section", "family", "code", "shape",
                                   "src", "template", "slug"], frame_rows)
    h, rows = frame_summary(frame_rows, papers)
    write_tsv(out / "frame-summary.tsv", h, rows)

    mrows = []
    for p in papers:
        for sid, m in p.manifest.get("measured", {}).get("sections", {}).items():
            if sid == "A":
                continue
            mrows.append({"paper": p.short, "venue": p.venue, "section": p.syn(sid),
                          "tokens": m.get("tokens", ""), "sentences": m.get("sentences", ""),
                          "avg_sent_len": m.get("avg_sent_len", ""),
                          "hedges_per_1k": m.get("hedges_per_1k", ""),
                          "passive_per_1k": m.get("passive_per_1k", "")})
    order = {s: i for i, s in enumerate(SYN_SECTIONS)}
    mrows.sort(key=lambda r: (order.get(r["section"], 9), r["paper"]))
    write_tsv(out / "measured.tsv", ["section", "paper", "venue", "tokens", "sentences",
                                     "avg_sent_len", "hedges_per_1k", "passive_per_1k"], mrows)

    prow = []
    fcount = collections.Counter((r["paper"], r["section"]) for r in frame_rows)
    for p, t in zip(papers, tokens_by_paper):
        row = {"paper": p.short, "slug": p.slug, "venue": p.venue, "year": p.year,
               "scheme": p.scheme, "fused_R": "yes" if p.fused else "no",
               "extraction_style": p.manifest.get("extraction_style", ""),
               "glossary_terms": p.manifest.get("glossary", {}).get("terms", "")
               if isinstance(p.manifest.get("glossary"), dict) else ""}
        for sid in SYN_SECTIONS:
            row[f"{sid}_tokens"] = t.get(sid, "")
            row[f"{sid}_frames"] = fcount.get((p.short, sid), "") if sid in t else ""
        prow.append(row)
    write_tsv(out / "papers.tsv",
              ["paper", "venue", "year", "scheme", "fused_R", "extraction_style",
               "glossary_terms"] + [f"{s}_tokens" for s in SYN_SECTIONS]
              + [f"{s}_frames" for s in SYN_SECTIONS] + ["slug"], prow)

    nrows = []
    for p in papers:
        for kind in ("red_flags", "distinctive_moves"):
            for item in p.manifest.get(kind) or []:
                nrows.append({"paper": p.short, "venue": p.venue, "kind": kind,
                              "text": clean_cell(str(item))})
    vrows = []
    for p in papers:
        vocab = p.manifest.get("vocabulary") or {}
        for item, d in (vocab.get("reporting_verbs") or {}).items():
            if not isinstance(d, dict):
                continue
            row = {"paper": p.short, "venue": p.venue, "item": clean_cell(item),
                   "total": d.get("total", ""),
                   "reserved_for": clean_cell(str(d.get("reserved_for", "")))}
            for sid, v in (d.get("by_section") or {}).items():
                if sid != "A":
                    row[p.syn(sid)] = v
            vrows.append(row)
        for key, val in vocab.items():
            if key == "reporting_verbs":
                continue
            if isinstance(val, str):
                nrows.append({"paper": p.short, "venue": p.venue,
                              "kind": f"vocabulary:{key}", "text": clean_cell(val)})
            elif isinstance(val, list):
                for item in val:
                    nrows.append({"paper": p.short, "venue": p.venue,
                                  "kind": f"vocabulary:{key}", "text": clean_cell(str(item))})
            elif isinstance(val, dict):
                for k2, v2 in val.items():
                    if isinstance(v2, str):
                        nrows.append({"paper": p.short, "venue": p.venue,
                                      "kind": f"vocabulary:{key}",
                                      "text": clean_cell(f"{k2}: {v2}")})
    write_tsv(out / "reporting-verbs.tsv",
              ["paper", "venue", "item", "total"] + SYN_SECTIONS + ["reserved_for"], vrows)
    write_tsv(out / "notes.tsv", ["paper", "venue", "kind", "text"], nrows)

    versions = sorted({p.manifest.get("extraction_style", "?") for p in papers})
    if len(versions) > 1:
        warnings.append(f"papers were extracted under different extraction-style versions "
                        f"({', '.join(versions)}); their counts are not comparable")
    sec_papers = {s: sum(1 for t in tokens_by_paper if t.get(s)) for s in SYN_SECTIONS}
    meta = {
        "schema": SCHEMA, "schema_version": SCHEMA_VERSION,
        "synthesize_version": __version__,
        "built": datetime.date.today().isoformat(),
        "corpus": corpus.name, "n_papers": N, "subset": bool(only),
        "extraction_scripts": {"phrases": phrases_mod.__version__,
                               "wordlist": wl.__version__,
                               "stoplist": wl.STOPLIST_VERSION,
                               "academic_list": wl.ACADEMIC_VERSION},
        "extraction_style_versions": versions,
        "sections": {"ids": SYN_SECTIONS,
                     "note": "A is never counted. RD = the R section of a paper with no "
                             "D section (fused Results and discussion).",
                     "papers_with": sec_papers,
                     "tokens": {s: sum(t.get(s, 0) for t in tokens_by_paper)
                                for s in SYN_SECTIONS}},
        "venues": dict(collections.Counter(p.venue for p in papers)),
        "criteria": {"phrase_n": list(NS), "min_papers": min_papers,
                     "corpus_bundle": {"hyland": "n=4, >=20 per million, >=10% of papers "
                                                 "(Hyland 2008)",
                                       "biber": "n=3-4, >=10 per million, >=5 papers "
                                                "(Biber et al. 1999)"}},
        "rows": {"phrases": n_phr, "style_phrase_candidates": n_style,
                 "corpus_bundles_non_topic": n_bundle, "words": n_words,
                 "academic_words": n_acad, "phrasal_words": n_phrasal,
                 "frames": len(frame_rows)},
        "checks": {"phrase_cells_compared": checked, "phrase_cells_mismatched": mismatched,
                   "frame_problems": frame_problems},
        "warnings": warnings,
        "papers": [{"slug": p.slug, "short": p.short, "venue": p.venue, "year": p.year,
                    "scheme": p.scheme, "fused_R": p.fused,
                    "fingerprint": paper_fingerprint(p.folder)} for p in papers],
    }
    (out / "synthesis.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n",
                                        encoding="utf-8")

    print(f"# synthesize.py v{__version__}")
    print(f"corpus   {corpus}  (N = {N})")
    print(f"venues   " + ", ".join(f"{v} {n}" for v, n in sorted(meta['venues'].items(),
                                                                  key=lambda x: -x[1])))
    print("sections " + "  ".join(f"{s} {sec_papers[s]}p/{meta['sections']['tokens'][s]:,}t"
                                  for s in SYN_SECTIONS))
    print(f"wrote    {out}")
    print(f"  phrases.tsv         {n_phr:,} sequences in >= {min_papers} papers; "
          f"{n_style:,} non-topic 3-4-grams; {n_bundle:,} corpus bundles (non-topic)")
    print(f"  words.tsv           {n_words:,} content types; {n_acad:,} academic, "
          f"{n_phrasal:,} phrasal, the rest unclassified")
    print(f"  function-words.tsv  {len(wl.STOPLIST)} stop-list words")
    print(f"  frames.tsv          {len(frame_rows):,} frames from {N - len([s for s in frame_problems if 'no frame rows' in ' '.join(frame_problems[s])])} papers")
    print(f"  reporting-verbs.tsv {len(vrows):,} rows;  notes.tsv {len(nrows):,} rows")
    print(f"  self-check          {checked:,} phrase cells compared, {mismatched} mismatched")
    if warnings:
        print(f"  {len(warnings)} warning(s):")
        for w in warnings:
            print("    - " + w)
    return 0


def check(corpus: Path, out: Path) -> int:
    f = out / "synthesis.json"
    if not f.exists():
        print(f"ABSENT  no synthesis at {out}")
        return 2
    meta = json.loads(f.read_text(encoding="utf-8"))
    recorded = {p["slug"]: p["fingerprint"] for p in meta.get("papers", [])}
    root = corpus / "papers"
    current = {p.name: paper_fingerprint(p) for p in sorted(root.iterdir())
               if p.is_dir() and (p / "manifest.json").exists() and (p / "sections").is_dir()}
    added = sorted(set(current) - set(recorded))
    removed = sorted(set(recorded) - set(current))
    changed = sorted(s for s in recorded if s in current and recorded[s] != current[s])
    if meta.get("subset"):
        added = []           # a deliberate subset is not stale because others exist
    if added or removed or changed:
        print(f"STALE   synthesis built {meta.get('built')} from N = {meta.get('n_papers')}")
        for label, items in (("added", added), ("removed", removed), ("changed", changed)):
            if items:
                print(f"  {label}: {', '.join(items)}")
        return 1
    print(f"FRESH   synthesis built {meta.get('built')}, N = {meta.get('n_papers')}, "
          f"synthesize.py {meta.get('synthesize_version')}"
          + ("  (subset)" if meta.get("subset") else ""))
    return 0


def lookup(corpus: Path, items: list[str], only, ext_dir) -> int:
    """Print paper x section counts for words or 2-4-word sequences, recounted from
    sections/*.txt. The tables give paper COUNTS per section; this names the papers
    and gives the count of papers per venue in each section."""
    _src, phrases_mod, _qc, _wl = load_extraction_scripts(ext_dir)
    papers = find_papers(corpus, only)
    tab = "\t"
    venues = [v for v, _n in collections.Counter(p.venue for p in papers).most_common()]
    for item in items:
        words = tuple(item.lower().split())
        if not 1 <= len(words) <= 4:
            print(f"# {item}: give one to four words", file=sys.stderr)
            continue
        print(f"# {' '.join(words)}")
        print(tab.join(["paper", "venue"] + SYN_SECTIONS + ["total"]))
        col_total = collections.Counter()
        using: dict[str, list] = {s: [] for s in SYN_SECTIONS}
        for p in papers:
            c = collections.Counter()
            for sid, text in p.texts.items():
                for run in phrases_mod.segments(text):
                    for k in range(len(run) - len(words) + 1):
                        if tuple(run[k:k + len(words)]) == words:
                            c[sid] += 1
            cells = [str(c[s]) if s in p.texts else "-" for s in SYN_SECTIONS]
            print(tab.join([p.short, p.venue] + cells + [str(sum(c.values()))]))
            for s in SYN_SECTIONS:
                if c[s]:
                    using[s].append(p)
                col_total[s] += c[s]
        print(tab.join(["papers", "all"]
                       + [f"{len(using[s])}/{sum(1 for p in papers if s in p.texts)}"
                          for s in SYN_SECTIONS] + [""]))
        for v in venues:
            cells = []
            for s in SYN_SECTIONS:
                have = sum(1 for p in papers if s in p.texts and p.venue == v)
                cells.append(f"{sum(1 for p in using[s] if p.venue == v)}/{have}"
                             if have else "-")
            print(tab.join(["papers", v] + cells + [""]))
        print(tab.join(["count", "all"] + [str(col_total[s]) for s in SYN_SECTIONS]
                       + [str(sum(col_total.values()))]))
        print()
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(description="Count a style corpus across its papers.")
    ap.add_argument("corpus", help="corpus root (the folder that holds papers/)")
    ap.add_argument("--papers", help="comma-separated slugs; default is every paper")
    ap.add_argument("--out", help="output folder (default <corpus>/synthesis)")
    ap.add_argument("--min-papers", type=int, default=2,
                    help="keep a phrase found in at least this many papers (default 2)")
    ap.add_argument("--extraction-style", dest="ext",
                    help="path to extraction-style/scripts")
    ap.add_argument("--check", action="store_true",
                    help="compare the recorded fingerprints with the corpus as it is now")
    ap.add_argument("--lookup", action="append", metavar="WORDS",
                    help="print paper x section counts for a word or a 2-4-word "
                         "sequence (repeatable); '-' marks a section the paper lacks")
    a = ap.parse_args()
    corpus = Path(a.corpus)
    out = Path(a.out) if a.out else corpus / "synthesis"
    if a.check:
        sys.exit(check(corpus, out))
    only = [s.strip() for s in a.papers.split(",") if s.strip()] if a.papers else None
    if a.lookup:
        sys.exit(lookup(corpus, a.lookup, only, a.ext))
    sys.exit(build(corpus, out, only, a.ext, a.min_papers))


if __name__ == "__main__":
    main()
