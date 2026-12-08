#!/usr/bin/env python3
"""check_profile.py — check a section profile against the tables it cites.

    py -3.10 check_profile.py <corpus-root>            every synthesis/profile/<S>.md
    py -3.10 check_profile.py <corpus-root> D RD       the named sections

A profile is prose written by a reader. This script re-opens the rows behind the
claims it can recognise and prints each one as OK or DIFF:

  template   `...` (<paper> P#-S#[, CODE])     the template of that frame row
  address    <paper> P#-S#                      the frame row exists
  code       J1 <name>: 8 of 9[, 11 frames]     papers and frames with that code
  family     **J, ... — 9 of 9**, 39 frames     papers and frames in that family
  word       `however` ... 6 of 9               papers with the word or phrase in the
                                                section (function-words, words, phrases)

DIFF does not always mean the profile is wrong: a count may be scoped to a venue
or to a subset the sentence names. Every DIFF is read by a person. A claim the
script does not recognise is not checked at all; the totals say how many were.

Writes synthesis/profile/check.json with the totals per section.
Exit 0 when there is no DIFF, 1 otherwise.
"""

from __future__ import annotations

import collections
import csv
import datetime
import json
import re
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ADDR = r"P\d+-S\d+"
PAPER = r"[a-z][a-z-]*-\d{4}"


def table(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def norm(s: str) -> str:
    return " ".join(s.replace("\\|", "|").split()).strip("`\"“” ")


def check(corpus: Path, sec: str, syn: Path) -> tuple[int, int, int]:
    path = syn / "profile" / f"{sec}.md"
    text = path.read_text(encoding="utf-8")
    frames = [r for r in table(syn / "frames.tsv") if r["section"] == sec]
    by_addr: dict[tuple[str, str], list[dict]] = collections.defaultdict(list)
    all_addr = set()
    for r in table(syn / "frames.tsv"):
        all_addr.add((r["paper"], r["src"]))
    for r in frames:
        by_addr[(r["paper"], r["src"])].append(r)
    n_sec = len({r["paper"] for r in frames})
    code_papers = collections.defaultdict(set)
    code_frames = collections.Counter()
    fam_papers = collections.defaultdict(set)
    fam_frames = collections.Counter()
    for r in frames:
        code_papers[r["code"]].add(r["paper"])
        code_frames[r["code"]] += 1
        fam_papers[r["family"]].add(r["paper"])
        fam_frames[r["family"]] += 1

    words: dict[str, int] = {}
    col = f"{sec}_papers"
    for name, key in (("function-words.tsv", "word"), ("words.tsv", "type"),
                      ("phrases.tsv", "phrase")):
        for r in table(syn / name):
            words.setdefault(r[key], int(r[col] or 0))

    ok = diff = 0
    out: list[str] = []

    def report(kind, good, line_no, msg):
        nonlocal ok, diff
        if good:
            ok += 1
        else:
            diff += 1
            out.append(f"  DIFF {kind:8} L{line_no}: {msg}")

    for i, line in enumerate(text.splitlines(), 1):
        # templates with an address
        for m in re.finditer(rf"`([^`]+)`\s*\(({PAPER})\s+({ADDR})(?:,\s*([A-LZ]\d{{0,2}})(?![\w-]))?", line):
            tpl, paper, addr, code = m.groups()
            rows = by_addr.get((paper, addr), [])
            if "[" not in tpl:          # a quoted word or phrase, not a template
                continue
            if not rows:
                report("template", False, i, f"{paper} {addr}: no frame row in section {sec}")
            elif not any(norm(r["template"]) == norm(tpl) for r in rows):
                report("template", False, i, f"{paper} {addr}: text differs from frames.tsv")
            elif code and not any(r["code"] == code for r in rows):
                report("template", False, i,
                       f"{paper} {addr}: code {code} but table has {rows[0]['code']}")
            else:
                report("template", True, i, "")
        # bare addresses
        for m in re.finditer(rf"\b({PAPER})\s+({ADDR})\b", line):
            report("address", (m.group(1), m.group(2)) in all_addr, i,
                   f"{m.group(1)} {m.group(2)}: not in frames.tsv")
        # code claims
        for m in re.finditer(r"(?<![\w-])([A-L]\d{1,2})\b(?:\s+[A-Z][\w-]*(?:\s+[\w-]+){0,3})?"
                             r":\s*(\d+) of (\d+)(?:,\s*(\d+) frames?)?", line):
            code, k, n, fr = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            if n != n_sec:
                continue                 # scoped to a subset; not checkable here
            good = len(code_papers[code]) == k and (fr is None or code_frames[code] == int(fr))
            report("code", good, i, f"{code}: profile {k} of {n}"
                   + (f", {fr} frames" if fr else "")
                   + f"; table {len(code_papers[code])} of {n_sec}, {code_frames[code]} frames")
        # family claims
        for m in re.finditer(r"\*\*([A-LZ]),[^*]*?(\d+) of (\d+)\*\*(?:,\s*(\d+) frames)?", line):
            fam, k, n, fr = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            if n != n_sec:
                continue
            good = len(fam_papers[fam]) == k and (fr is None or fam_frames[fam] == int(fr))
            report("family", good, i, f"{fam}: profile {k} of {n}"
                   + (f", {fr} frames" if fr else "")
                   + f"; table {len(fam_papers[fam])} of {n_sec}, {fam_frames[fam]} frames")
        # word / phrase claims:  `word`: 6 of 9   |  `word` 6 of 9  |  `word` — 6 of 9
        for m in re.finditer(r"(?<!with )`([a-z][a-z' -]*)`\s*[:—–-]?\s*(\d+) of (\d+)\b", line):
            w, k, n = m.group(1).strip(), int(m.group(2)), int(m.group(3))
            if n != n_sec or w not in words:
                continue
            report("word", words[w] == k, i,
                   f"`{w}`: profile {k} of {n}; table {col} = {words[w]}")

    print(f"{sec}.md  section papers {n_sec}  checked {ok + diff}  OK {ok}  DIFF {diff}")
    for ln in out:
        print(ln)
    return ok, diff, n_sec


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    corpus = Path(sys.argv[1])
    syn = corpus / "synthesis"
    if not (syn / "frames.tsv").exists():
        sys.exit(f"check_profile.py: {syn} has no tables — run synthesize.py first")
    secs = sys.argv[2:] or sorted(p.stem for p in (syn / "profile").glob("*.md"))
    total_diff = 0
    record = {"checked_on": datetime.date.today().isoformat(), "sections": {}}
    for s in secs:
        ok, d, n = check(corpus, s, syn)
        total_diff += d
        record["sections"][s] = {"section_papers": n, "claims_checked": ok + d,
                                 "ok": ok, "diff": d}
    meta = syn / "synthesis.json"
    if meta.exists():
        m = json.loads(meta.read_text(encoding="utf-8"))
        record["tables_built"] = m.get("built")
        record["synthesize_version"] = m.get("synthesize_version")
    record["note"] = ("Only claims the script recognises are checked: quoted templates, "
                      "addresses, frame-code and family counts, word counts. "
                      "Architecture statements are not.")
    (syn / "profile" / "check.json").write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8")
    sys.exit(1 if total_diff else 0)


if __name__ == "__main__":
    main()
