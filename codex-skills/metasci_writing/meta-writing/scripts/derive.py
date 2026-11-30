#!/usr/bin/env python3
"""Derived quantities from a My Data CSV, for meta-writing Loop 3, step 3-2.

Standard library only. Missing values (empty, NA, NaN, n.d., -) stay missing:
nothing is interpolated.

Usage:
  derive.py FILE summary
  derive.py FILE ratio NUM DEN
  derive.py FILE dilution VAR --tracer TRACER [--ref ROW]
  derive.py FILE change VAR [--by DISTANCE_COLUMN]

  summary   n, min, max, median, mean for every numeric column
  ratio     NUM/DEN for every row
  dilution  VAR expected if only dilution acted (VAR_ref * TRACER / TRACER_ref),
            measured VAR, and measured/expected. Assumes TRACER is conservative.
  change    step-by-step and cumulative percent change and fold change of VAR;
            with --by, also the first-order constant k = ln(C1/C2)/dx per step
"""
import argparse, csv, math, statistics, sys

MISSING = {"", "na", "nan", "n.d.", "nd", "-", "null", "none"}


def num(v):
    if v is None or v.strip().lower() in MISSING:
        return None
    try:
        return float(v)
    except ValueError:
        return None


def fmt(x, nd=4):
    if x is None:
        return "NA"
    return f"{x:.{nd}g}"


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("empty file")
    return rows


def label(row, cols):
    return row[cols[0]]


def need(rows, col):
    if col not in rows[0]:
        sys.exit(f"no column {col!r}; columns: {', '.join(rows[0])}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("op", choices=["summary", "ratio", "dilution", "change"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--tracer")
    ap.add_argument("--ref", type=int, default=0, help="reference row index (default 0, the first row)")
    ap.add_argument("--by")
    a = ap.parse_args()
    rows = load(a.file)
    cols = list(rows[0])

    if a.op == "summary":
        print("column\tn\tmissing\tmin\tmax\tmedian\tmean")
        for c in cols:
            vals = [num(r[c]) for r in rows]
            got = [v for v in vals if v is not None]
            if not got:
                continue
            print(f"{c}\t{len(got)}\t{len(vals) - len(got)}\t{fmt(min(got))}\t{fmt(max(got))}"
                  f"\t{fmt(statistics.median(got))}\t{fmt(statistics.fmean(got))}")

    elif a.op == "ratio":
        n, d = a.args
        need(rows, n); need(rows, d)
        print(f"{cols[0]}\t{n}/{d}")
        for r in rows:
            x, y = num(r[n]), num(r[d])
            print(f"{label(r, cols)}\t{fmt(x / y if x is not None and y else None)}")

    elif a.op == "dilution":
        (v,) = a.args
        need(rows, v); need(rows, a.tracer)
        ref = rows[a.ref]
        v0, t0 = num(ref[v]), num(ref[a.tracer])
        if v0 is None or not t0:
            sys.exit("reference row lacks VAR or TRACER")
        print(f"# assumes {a.tracer} is conservative; end-member = row {a.ref} ({label(ref, cols)})")
        print(f"{cols[0]}\t{v}_measured\t{v}_dilution_only\tmeasured/expected")
        for r in rows:
            m, t = num(r[v]), num(r[a.tracer])
            e = v0 * t / t0 if t is not None else None
            print(f"{label(r, cols)}\t{fmt(m)}\t{fmt(e)}\t{fmt(m / e if m is not None and e else None)}")

    elif a.op == "change":
        (v,) = a.args
        need(rows, v)
        if a.by:
            need(rows, a.by)
        print(f"from\tto\tstep_%\tstep_fold\tcum_%_from_first" + ("\tk_per_unit" if a.by else ""))
        first = num(rows[0][v])
        prev = None
        for r in rows:
            c = num(r[v])
            if c is None:
                continue
            if prev is not None:
                pr, pc = prev
                step = (c - pc) / pc * 100 if pc else None
                fold = pc / c if c else None
                cum = (c - first) / first * 100 if first else None
                line = f"{label(pr, cols)}\t{label(r, cols)}\t{fmt(step, 3)}\t{fmt(fold, 3)}\t{fmt(cum, 3)}"
                if a.by:
                    dx = num(r[a.by]) - num(pr[a.by])
                    k = math.log(pc / c) / dx if dx and pc and c else None
                    line += f"\t{fmt(k, 3)}"
                print(line)
            prev = (r, c)


if __name__ == "__main__":
    main()
