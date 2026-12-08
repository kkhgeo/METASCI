#!/usr/bin/env python3
"""Regression tests for synthesize.py. Run: py -3.10 test_synthesize.py

Builds a three-paper toy corpus in a temp folder. Needs the extraction-style
scripts next to this skill (the normal repository layout).
"""

from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "synthesize.py"

LOGIC = """# Lens A
## E. Sentence frame catalog

### E.1 Introduction (P2) — 2 frames

| # | Code | Abstracted template | Original sentence | Src | R/S |
|---|------|---------------------|-------------------|-----|-----|
| 1 | A1 | `[TOPIC] is important.` | "x" | P2-S1 | S |
| 2 | **Z** · *Gap-Rider* | `However, [GAP].` | "y" | P2-S2 | S |

### E.2 Results (P3) — 2 frames

#### A sub-block (P3)

| # | Frame | Abstracted Template | Original Sentence | Source |
|---|-------|--------------------|-------------------|--------|
| 3 | **F5 Figure-Entry** | "[FIG] shows [X]." | "z" | P3-S1 |
| 4 | I1/C1 | "Although [X], [Y]." | "w" | P3-S2 |

### E.3 Figure captions — described

| # | Code | Abstracted template | Original sentence | Src | R/S |
|---|------|---------------------|-------------------|-----|-----|
| 5 | F1 | `Caption.` | "c" | P9-S1 | S |

## E.4 Anchor validation

| # | Code | Abstracted template | note |
|---|------|---------------------|------|
| 1 | A1 | not a frame | x |

## F. Analysis summary
"""


def make_paper(root: Path, slug: str, journal: str, sections: dict[str, str],
               frames_total: int = 5) -> None:
    p = root / "papers" / slug
    (p / "sections").mkdir(parents=True)
    for sid, text in sections.items():
        (p / "sections" / f"{sid}.txt").write_text(text, encoding="utf-8")
    scheme = "".join(s for s in "IMRDC" if s in sections)
    (p / "manifest.json").write_text(json.dumps({
        "extraction_style": "3.1.0", "slug": slug,
        "paper": {"journal": journal, "year": 2020},
        "prep": {"section_scheme": scheme},
        "measured": {"sections": {s: {"tokens": 10, "sentences": 1, "avg_sent_len": 10,
                                      "hedges_per_1k": 0, "passive_per_1k": 0}
                                  for s in sections}},
        "frames": {"total": frames_total},
        "red_flags": ["no roadmap sentence"], "distinctive_moves": [],
    }), encoding="utf-8")
    (p / "logic.md").write_text(LOGIC, encoding="utf-8")
    (p / "wordlist.tsv").write_text(
        "type\tA\tI\tR\ttotal\trange\tfamily\tpos\tclass\n"
        "approach\t1\t1\t1\t3\t3\tapproach\tNOUN\tacademic\n"
        "abstractonly\t2\t0\t0\t2\t1\tabstractonly\tNOUN\tother\n", encoding="utf-8")
    (p / "phrases.tsv").write_text(
        "phrase\tn\tA\tI\tR\ttotal\tper_million\trange\tbundle\ttopic\tnested_in\t"
        "function\tsubfunction\n"
        "as a result\t3\t0\t0\t1\t1\t0\t1\tno\tno\t\ttext\tresultative\n", encoding="utf-8")


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          capture_output=True, text=True, encoding="utf-8")


def table(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


class SynthesisTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "corpus"
        i = "Groundwater matters. However, little is known."
        make_paper(self.root, "alpha-2020-one", "Science Advances 6, e1",
                   {"A": "As a result we win.", "I": i,
                    "R": "As a result, levels fell. However, we note this.",
                    "D": "This may matter."})
        make_paper(self.root, "beta-2021-two", "Science Advances 7, e2",
                   {"I": i, "R": "Levels rose as a result of pumping."})      # fused
        make_paper(self.root, "gamma-delta-2022-three", "Nature Communications 13, 1",
                   {"I": i, "R": "Levels rose.", "D": "As a result, storage fell."})
        self.out = self.root / "synthesis"

    def tearDown(self):
        self.tmp.cleanup()

    def build(self):
        r = run(str(self.root))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r

    def test_phrase_used_once_per_paper_counts_toward_range(self):
        self.build()
        rows = {r["phrase"]: r for r in table(self.out / "phrases.tsv")}
        r = rows["as a result"]
        self.assertEqual(r["papers"], "3")          # once in each paper
        self.assertEqual(r["of"], "3")
        self.assertEqual(r["R_papers"], "1")        # alpha: pure Results
        self.assertEqual(r["RD_papers"], "1")       # beta: fused
        self.assertEqual(r["D_papers"], "1")        # gamma
        self.assertEqual(r["total"], "3")           # the abstract's use is not counted
        self.assertEqual(r["function"], "text:resultative")
        self.assertEqual(r["v:Science Advances"], "2")
        self.assertEqual(r["in_papers"], "alpha-2020 beta-2021 gamma-delta-2022")

    def test_function_words_and_zero_papers(self):
        self.build()
        rows = {r["word"]: r for r in table(self.out / "function-words.tsv")}
        self.assertEqual(rows["however"]["papers"], "3")
        self.assertEqual(rows["may"]["papers"], "1")
        self.assertEqual(rows["may"]["zero_papers"], "2")
        self.assertEqual(rows["might"]["papers"], "0")

    def test_words_skip_abstract_only(self):
        self.build()
        rows = {r["type"]: r for r in table(self.out / "words.tsv")}
        self.assertIn("approach", rows)
        self.assertEqual(rows["approach"]["general"], "academic")
        self.assertEqual(rows["approach"]["papers"], "3")
        self.assertNotIn("abstractonly", rows)

    def test_frames_parse_code_variants_and_skip_captions(self):
        self.build()
        rows = [r for r in table(self.out / "frames.tsv") if r["paper"] == "beta-2021"]
        self.assertEqual([(r["section"], r["code"], r["shape"]) for r in rows],
                         [("I", "A1", ""), ("I", "Z", "Gap-Rider"),
                          ("RD", "F5", "Figure-Entry"), ("RD", "I1", "")])
        self.assertEqual(rows[2]["src"], "P3-S1")
        self.assertEqual(rows[2]["template"], "[FIG] shows [X].")     # quotes stripped
        self.assertEqual(rows[0]["template"], "[TOPIC] is important.")  # backticks stripped
        meta = json.loads((self.out / "synthesis.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["checks"]["frame_problems"], {})   # 4 + 1 caption = 5

    def test_check_fresh_then_stale(self):
        self.build()
        self.assertEqual(run(str(self.root), "--check").returncode, 0)
        f = self.root / "papers" / "beta-2021-two" / "sections" / "I.txt"
        f.write_text(f.read_text(encoding="utf-8") + " New sentence.", encoding="utf-8")
        r = run(str(self.root), "--check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("beta-2021-two", r.stdout)

    def test_check_absent(self):
        self.assertEqual(run(str(self.root), "--check").returncode, 2)

    def test_fewer_than_three_papers_refused(self):
        r = run(str(self.root), "--papers", "alpha-2020-one,beta-2021-two")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("at least 3", r.stderr)

    def test_lookup_names_the_papers(self):
        r = run(str(self.root), "--lookup", "as a result", "--lookup", "may")
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = r.stdout.splitlines()
        tab = "\t"
        self.assertIn(tab.join(["beta-2021", "Science Advances", "0", "-", "-", "1", "-", "-", "1"]), lines)
        self.assertIn(tab.join(["alpha-2020", "Science Advances", "0", "-", "1", "-", "0", "-", "1"]), lines)
        self.assertIn(tab.join(["papers", "all", "0/3", "0/0", "1/2", "1/1", "1/2", "0/0", ""]), lines)
        # per venue, per section: the denominator is that venue's papers with the section
        self.assertIn(tab.join(["papers", "Science Advances", "0/2", "-", "1/1", "1/1", "0/1", "-", ""]), lines)
        self.assertIn(tab.join(["papers", "Nature Communications", "0/1", "-", "0/1", "-", "1/1", "-", ""]), lines)

    def test_no_mean_rate_columns(self):
        self.build()
        for name in ("phrases.tsv", "words.tsv", "function-words.tsv", "measured.tsv"):
            header = (self.out / name).read_text(encoding="utf-8").splitlines()[0]
            self.assertNotIn("mean", header.lower())
            self.assertNotIn("avg_of", header.lower())


if __name__ == "__main__":
    unittest.main(verbosity=1)
