#!/usr/bin/env python3
"""Checks for verify.py. Run: python -I scripts/test_verify.py"""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import verify as v  # noqa: E402

BANK = json.loads((HERE.parent / "data" / "bank.json").read_text(encoding="utf-8"))

GOOD = {
    "locked": ["nitrate", "fertilizer"],
    "units": [
        {"n": 1, "paragraph": 1,
         "original": "Our results show that nitrate concentrations got higher in summer, "
                     "and this may be because of fertilizer use.",
         "revised": "The observed increase in nitrate concentrations in summer could be "
                    "attributed to fertilizer use.",
         "spans": [{"text": ["Our results show that", "got higher", "and this may be because of"],
                    "phrase": "CAU-03.06",
                    "chunks": ["The observed increase in", "could be attributed to"]}]},
        {"n": 2, "paragraph": 1,
         "original": "This agrees with what Kim et al. (2019) found in the Han River.",
         "revised": "This finding is consistent with that of Kim et al. (2019) in the Han River.",
         "spans": [{"text": ["This agrees with what", "found"], "phrase": "DIS-06.03",
                    "chunks": ["This finding is consistent with that of"]}]},
        {"n": 3, "paragraph": 1,
         "original": "Mean values were 3.2 mg/L in 2021.",
         "revised": "Mean values were 3.2 mg/L in 2021.",
         "spans": [{"text": "Mean values were", "phrase": None, "reason": "already plain"}]},
    ],
}
DRAFT = " ".join(u["original"] for u in GOOD["units"])


def run(change=None):
    plan = copy.deepcopy(GOOD)
    if change:
        change(plan["units"])
    return v.verify(plan, DRAFT, BANK)


def failed(report):
    return {f["check"] for f in report["fails"]}


def expect(name, change, check):
    got = failed(run(change))
    assert check in got, f"{name}: expected {check}, got {got}"
    print(f"ok  {name}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    good = run()
    assert good["pass"], good["fails"]
    assert good["spans"] == {"total": 3, "replaced": 2, "already": 0, "kept": 1}, good["spans"]
    assert good["bank_share"]["after"] > good["bank_share"]["before"] == 0
    print("ok  a clean plan passes;", good["bank_share"])

    def edit(i, key, old, new):
        def change(units):
            assert old in units[i][key]
            units[i][key] = units[i][key].replace(old, new)
        return change

    expect("chunk that is not in the phrase",
           lambda u: u[0]["spans"][0].__setitem__("chunks", ["The observed increase in", "is clearly due to"]),
           "chunk")
    expect("chunk that crosses a blank",
           lambda u: u[0]["spans"][0].__setitem__("chunks", ["The observed increase in nitrate could be attributed to"]),
           "chunk")
    expect("unknown phrase ID", lambda u: u[0]["spans"][0].__setitem__("phrase", "CAU-99.01"), "phrase")
    expect("word from nowhere", edit(0, "revised", "could be", "could largely be"), "unsourced")
    expect("content dropped outside a span", edit(0, "revised", " in summer", ""), "dropped")
    expect("locked term dropped",
           lambda u: (u[0]["spans"][0]["text"].append("fertilizer use"),
                      u[0].__setitem__("revised", u[0]["revised"].replace("fertilizer use", "use"))),
           "locked")
    expect("hedge removed", edit(0, "revised", "could be attributed", "is attributed"), "chunk")
    expect("number changed", edit(2, "revised", "3.2", "3.3"), "locked")
    expect("citation changed", edit(1, "revised", "(2019)", "(2018)"), "locked")
    expect("name dropped", edit(1, "revised", " in the Han River", ""), "locked")

    def unhedge(units):
        units[0]["original"] = units[0]["original"].replace("this may be because", "this is because")
        units[0]["spans"][0]["text"][2] = "and this is because of"
    plan = copy.deepcopy(GOOD)
    unhedge(plan["units"])
    report = v.verify(plan, None, BANK)
    assert "strength" in failed(report), failed(report)
    print("ok  hedging added to an unhedged claim")

    def repeat(units):
        units[2]["original"] = units[0]["original"]
        units[2]["revised"] = units[0]["revised"]
        units[2]["spans"] = copy.deepcopy(units[0]["spans"])
    plan = copy.deepcopy(GOOD)
    repeat(plan["units"])
    assert "repeat" in failed(v.verify(plan, None, BANK))
    print("ok  same phrase twice in a paragraph")

    def same_run(units):
        units[2]["original"] = "This drop may be because of dilution."
        units[2]["revised"] = "This drop could be attributed to dilution."
        units[2]["spans"] = [{"text": "may be because of", "phrase": "DIS-08.08",
                              "chunks": ["could be attributed to"]}]
    plan = copy.deepcopy(GOOD)
    same_run(plan["units"])
    assert "repeat" in failed(v.verify(plan, None, BANK))
    print("ok  same run of bank words twice under two IDs")

    def scarcity(units):
        units[2]["original"] = "Not many studies have looked at this."
        units[2]["revised"] = "Few studies have investigated this."
        units[2]["spans"] = [{"text": "Not many studies have looked at", "phrase": "INT-08.08",
                              "chunks": ["Few studies have investigated"]}]
    plan = copy.deepcopy(GOOD)
    scarcity(plan["units"])
    report = v.verify(plan, None, BANK)
    assert report["pass"], report["fails"]
    print("ok  'not many' may become 'few'")

    assert "draft" in failed(v.verify(copy.deepcopy(GOOD), DRAFT + " Extra sentence.", BANK))
    print("ok  plan that does not match the draft")

    cols = v.columns_of(BANK["phrases"]["CAS-01.01"]["text"])
    assert v.chunk_in_phrase(v.tokens("can give rise to"), cols)
    assert v.chunk_in_phrase(v.tokens("in the diet can result in tiredness"), cols)
    assert not v.chunk_in_phrase(v.tokens("may cause can lead to"), cols)
    assert v.chunk_in_phrase(v.tokens("were analyzed"), v.columns_of("The data was analysed using …"))
    print("ok  choice tables, inflection and spelling")
    print("all checks passed")


if __name__ == "__main__":
    main()
