#!/usr/bin/env python3
"""Look up the phrase bank.

    python -I scripts/lookup.py CAU-03 DIS-08      every phrase of those functions
    python -I scripts/lookup.py CAU-03.06          one phrase
    python -I scripts/lookup.py --grep "attributed to|due to"   phrases matching a regex
    python -I scripts/lookup.py --groups           the four sweep groups and their files

Notation: {a | b} is a choice; X, Y and … are blanks the draft's own content fills.
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    bank = json.loads((ROOT / "data" / "bank.json").read_text(encoding="utf-8"))
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "--groups":
        for group, codes in sorted(bank["groups"].items()):
            n = sum(f["count"] for f in bank["functions"].values() if f["group"] == group)
            print(f"{group} ({n} phrases)")
            for code in codes:
                print(f"  {ROOT / 'references' / 'bank' / (code + '.md')}")
        return
    if args[0] == "--grep":
        pattern = re.compile(args[1], re.IGNORECASE)
        for pid, p in bank["phrases"].items():
            if pattern.search(p["text"]):
                print(f"{pid}  {p['text']}")
        return
    status = 0
    for key in args:
        if key in bank["phrases"]:
            print(f"{key}  {bank['phrases'][key]['text']}")
        elif key in bank["functions"]:
            print(f"## {key} {bank['functions'][key]['title']}")
            for pid, p in bank["phrases"].items():
                if p["function"] == key:
                    print(f"{pid}  {p['text']}")
            print()
        else:
            print(f"unknown ID: {key}")
            status = 1
    sys.exit(status)


if __name__ == "__main__":
    main()
