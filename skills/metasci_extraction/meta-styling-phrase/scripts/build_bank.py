#!/usr/bin/env python3
"""Rebuild the phrase bank from data/source/ and fail if a source line went missing.

    python -I scripts/build_bank.py [--source <folder>]

The source is a folder of markdown files, one per part (`# Part title`, then one
`## function` per group of phrases). Its substitution tables arrive flattened: the
first cell of each column is a bare line and the other cells are bullets. This script
puts every table back on one line as `fixed text {a | b | c} fixed text`, gives every
function an ID (CAU-03) and every phrase an ID (CAU-03.06), and writes

    references/bank/<CODE>.md     what a reader or a sweep worker opens
    references/function_index.md  the 151 functions on one page
    data/bank.json                what lookup.py and verify.py load

Standard library only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT / "references" / "bank"
INDEX = ROOT / "references" / "function_index.md"
JSON = ROOT / "data" / "bank.json"

# part title -> (code, Korean label, sweep group)
PARTS = {
    "Introducing work": ("INT", "서론", "G1"),
    "Referring to sources": ("SRC", "선행연구 인용", "G1"),
    "Describing methods": ("MTH", "방법", "G2"),
    "Reporting results": ("RES", "결과", "G2"),
    "Discussing findings": ("DIS", "논의", "G2"),
    "Writing conclusions": ("CCL", "결론", "G2"),
    "Being cautious": ("CAU", "신중한 표현", "G3"),
    "Being critical": ("CRI", "비판", "G3"),
    "Explaining causality": ("CAS", "인과", "G3"),
    "Compare and contrast": ("CMP", "비교·대조", "G3"),
    "Classifying and listing": ("CLS", "분류·나열", "G4"),
    "Defining terms": ("DEF", "용어 정의", "G4"),
    "Describing trends": ("TRD", "추세", "G4"),
    "Describing quantities": ("QTY", "수량", "G4"),
    "Giving examples": ("EXA", "예시", "G4"),
    "Signalling transition": ("TRN", "전환", "G4"),
    "Writing about the past": ("PST", "과거·시제", "G4"),
}
TERMINAL = ("…", ".", "?", "…’", ".’")
NBSP = " "


def is_blank(line):
    return not line.replace(NBSP, " ").strip()


def clean(line):
    return re.sub(r"\s+", " ", line.replace(NBSP, " ")).strip()


def stem_start(bullets):
    """Index where the first table column begins inside a leading bullet run.

    The export kept full sentences and a table's first column in one run, so the
    column is the trailing stretch of items that do not end a sentence.
    """
    start = len(bullets) - 1
    while start > 0:
        prev, cur = bullets[start - 1], bullets[start]
        too_long = len(prev.split()) > max(6, 2 * len(cur.split()))
        if prev.endswith(TERMINAL) or too_long:
            break
        start -= 1
    return start


def parse_block(lines):
    """Turn one blank-delimited block into sentences and at most one table."""
    cols, current = [], []
    for line in lines:
        if line.startswith("- "):
            current.append(line[2:].strip())
        else:
            if current:
                cols.append(current)
            current = [line]
    cols.append(current)
    if len(cols) == 1:
        return cols[0], None
    sentences = []
    if lines[0].startswith("- "):
        start = stem_start(cols[0])
        sentences, cols[0] = cols[0][:start], cols[0][start:]
    return sentences, cols


def parse_function(lines):
    items, block = [], []

    def flush():
        if block:
            sentences, table = parse_block(block)
            items.extend(("S", s) for s in sentences)
            if table:
                items.append(("F", table))
            block.clear()

    # "- break" is a line break inside a table cell, not a separator.
    kept = [r for r in lines if clean(r) not in ("- break", "-")]
    for i, raw in enumerate(kept):
        if not is_blank(raw):
            block.append(clean(raw))
            continue
        # An empty line before a lowercase or numeric cell sits inside a table;
        # tables themselves are separated by a whitespace-only line or by a
        # capitalised start.
        following = next((r for r in kept[i + 1:] if not is_blank(r)), "")
        inside_table = raw == "" and re.match(r"[a-z0-9]", clean(following))
        if not inside_table:
            flush()
    flush()
    return items


def render(kind, value):
    if kind == "S":
        return value
    columns = [list(dict.fromkeys(c)) for c in value]
    return " ".join(c[0] if len(c) == 1 else "{" + " | ".join(c) + "}" for c in columns)


def parse_file(path):
    part = {"title": None, "notes": [], "functions": []}
    function = None
    for raw in path.read_text(encoding="utf-8").split("\n"):
        line = clean(raw)
        if line.startswith("# "):
            part["title"] = line[2:]
        elif line.startswith("## "):
            function = {"title": line[3:], "lines": []}
            part["functions"].append(function)
        elif line.startswith("> **Part:**") or line.startswith("* "):
            continue  # the part banner, and footnotes to a starred heading
        elif function is not None:
            function["lines"].append(raw)
        elif line:
            part["notes"].append(line)
    return part


def build(source):
    files = sorted(p for p in source.glob("*/*.md"))
    parts = [parse_file(p) for p in files]
    unknown = [p["title"] for p in parts if p["title"] not in PARTS]
    if unknown:
        sys.exit(f"Unknown part titles (add them to PARTS): {unknown}")
    BANK.mkdir(parents=True, exist_ok=True)
    for old in BANK.glob("*.md"):
        old.unlink()
    bank = {"functions": {}, "phrases": {}, "groups": {}}
    index = ["# Function index", "",
             "151 functions. Phrases of one function: `python -I scripts/lookup.py CAU-03`.",
             "The number in brackets is how many phrases the function holds.", ""]
    for part in parts:
        code, korean, group = PARTS[part["title"]]
        bank["groups"].setdefault(group, []).append(code)
        out = [f"# {part['title']} ({code}) · {korean} · sweep group {group}", ""]
        out += [f"> {note}" for note in part["notes"]]
        index += [f"## {code} {part['title']} / {korean} ({group})", ""]
        for n, function in enumerate(part["functions"], 1):
            fid = f"{code}-{n:02d}"
            seen, body = set(), []
            for kind, value in parse_function(function["lines"]):
                text = render(kind, value)
                if text in seen:
                    continue
                seen.add(text)
                pid = f"{fid}.{len(body) + 1:02d}"
                body.append(f"- `{pid}` {text}")
                bank["phrases"][pid] = {"function": fid, "kind": kind, "text": text}
            bank["functions"][fid] = {"title": function["title"], "part": code,
                                      "group": group, "count": len(body)}
            out += ["", f"## {fid} {function['title']}", ""] + body
            index.append(f"- {fid} {function['title']} ({len(body)})")
        index.append("")
        (BANK / f"{code}.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    INDEX.write_text("\n".join(index), encoding="utf-8")
    JSON.write_text(json.dumps(bank, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return files, bank


def missing_lines(files):
    """Every phrase line of the source must survive verbatim somewhere in the bank."""
    built = clean(" ".join(p.read_text(encoding="utf-8") for p in sorted(BANK.glob("*.md"))))
    missing = []
    for path in files:
        for number, raw in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            line = clean(raw)
            if not line or line in ("- break", "-") or line.startswith(("# ", "## ", "> **Part:**", "* ")):
                continue
            body = line[2:].strip() if line.startswith("- ") else line
            if body not in built:
                missing.append((path.name, number, body))
    return missing


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(ROOT / "data" / "source"))
    args = ap.parse_args()
    files, bank = build(Path(args.source))
    missing = missing_lines(files)
    tables = sum(1 for p in bank["phrases"].values() if p["kind"] == "F")
    print(f"parts={len(files)} functions={len(bank['functions'])} "
          f"phrases={len(bank['phrases'])} (tables={tables}) missing={len(missing)}")
    for name, number, body in missing[:20]:
        print(f"  MISSING {name}:{number}: {body}")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
