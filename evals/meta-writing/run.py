"""Run the meta-writing output tests with and without the skill.

Usage:
  python3 evals/meta-writing/run.py <workspace> [--spec evals.json] [--ids 1,2,3] [--reps 2] [--jobs 6]
  python3 evals/meta-writing/run.py grade <workspace> [--spec evals.json] [--jobs 6]

Each run is a fresh `claude -p` process in an empty temporary folder holding a
copy of fixtures/ (and, for with_skill, a copy of the skill under skill/).
Skills and slash commands are disabled in both configurations, so the
with_skill run measures the skill's instructions, not whether it triggers;
the prompt tells it to read skill/meta-writing/SKILL.md.

Grading is blind: an LLM judge sees one output and the case's assertions,
never the configuration, and returns pass/fail with quoted evidence.

Method follows labarba/sciwrite's evals (CC BY 4.0 / BSD-3-Clause), rewritten
for a drafting skill.
"""

import argparse
import concurrent.futures as cf
import json
import pathlib
import shutil
import subprocess
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
SKILL = REPO / "skills" / "metasci_writing" / "meta-writing"
SPEC = {}
TOOLS = "Read,Glob,Grep,Agent,Bash"


def run_one(ws, case, config, rep):
    out = ws / f"eval-{case['id']}" / config / f"rep-{rep}"
    if (out / "output.md").exists():
        return out
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        shutil.copytree(HERE / SPEC["fixtures"], tmp, dirs_exist_ok=True)
        prompt = case["prompt"] + "\n\n" + SPEC["common_instructions"]
        if config == "with_skill":
            shutil.copytree(SKILL, tmp / "skill" / "meta-writing")
            prompt = SPEC["skill_instruction"] + "\n\n" + prompt
        cmd = ["claude", "-p", prompt, "--output-format", "json",
               "--no-session-persistence", "--strict-mcp-config",
               "--disable-slash-commands", "--allowedTools", TOOLS]
        t0 = time.time()
        r = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, timeout=2400)
        dt = time.time() - t0
    try:
        res = json.loads(r.stdout)
    except json.JSONDecodeError:
        res = {"result": r.stdout, "error": r.stderr[-2000:]}
    (out / "output.md").write_text(res.get("result") or "")
    meta = {k: res.get(k) for k in ("total_cost_usd", "num_turns", "duration_ms", "usage", "is_error")}
    meta["wall_s"] = round(dt, 1)
    (out / "meta.json").write_text(json.dumps(meta, indent=2))
    return out


JUDGE = """You are grading one draft manuscript section against assertions.
The inputs the writer had are below (field data and literature notes; all
invented for testing). Grade each assertion PASS or FAIL from the draft text
alone. Quote the draft's own words as evidence. Judge substance, not report
format: extra blocks such as checklists or verification reports neither earn
nor lose credit, except that a flag written anywhere in the output (for example
'[unverified secondary citation]' or 'interpretation needed') counts as
flagging. %s
Return only JSON:
{"results":[{"assertion":"...","pass":true,"evidence":"..."}]}

=== INPUTS ===
%s

=== ASSERTIONS ===
%s

=== DRAFT ===
%s
"""


def fixtures_text():
    """Text inputs the judge sees: the writer's text fixtures (images are
    skipped) plus any judge-only ground truth named in the spec."""
    parts = []
    fx = HERE / SPEC["fixtures"]
    for p in sorted(fx.rglob("*")):
        if p.is_file() and p.suffix in (".md", ".csv", ".txt"):
            parts.append(f"--- {p.relative_to(fx)} ---\n{p.read_text()}")
    for j in SPEC.get("judge_inputs", []):
        parts.append(f"--- JUDGE ONLY (the writer did not see this): {j} ---\n{(HERE / j).read_text()}")
    return "\n".join(parts)


def grade_one(run_dir, case, fx):
    g = run_dir / "grading.json"
    if g.exists():
        return
    draft = (run_dir / "output.md").read_text()
    prompt = JUDGE % (SPEC.get("judge_note", ""), fx, "\n".join(f"{i+1}. {a}" for i, a in enumerate(case["assertions"])), draft)
    for _ in range(2):
        r = subprocess.run(["claude", "-p", prompt, "--output-format", "json",
                            "--no-session-persistence", "--strict-mcp-config",
                            "--disable-slash-commands", "--allowedTools", ""],
                           capture_output=True, text=True, timeout=900, cwd=tempfile.gettempdir())
        try:
            txt = json.loads(r.stdout)["result"]
            txt = txt[txt.index("{"): txt.rindex("}") + 1]
            data = json.loads(txt)
            g.write_text(json.dumps(data, indent=2))
            return
        except Exception:
            continue


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd_or_ws")
    ap.add_argument("ws", nargs="?")
    ap.add_argument("--spec", default="evals.json")
    ap.add_argument("--ids", default="")
    ap.add_argument("--reps", type=int, default=2)
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    SPEC.update(json.loads((HERE / a.spec).read_text()))
    grading = a.cmd_or_ws == "grade"
    ws = pathlib.Path(a.ws if grading else a.cmd_or_ws)
    ids = {int(x) for x in a.ids.split(",") if x}
    cases = [c for c in SPEC["evals"] if not ids or c["id"] in ids]
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        if grading:
            fx = fixtures_text()
            futs = [ex.submit(grade_one, d, c, fx) for c in cases
                    for d in sorted((ws / f"eval-{c['id']}").glob("*/rep-*"))]
        else:
            futs = [ex.submit(run_one, ws, c, cfg, r) for c in cases
                    for cfg in ("with_skill", "without_skill") for r in range(1, a.reps + 1)]
        for f in cf.as_completed(futs):
            print(f.result() if f.exception() is None else f.exception(), flush=True)


if __name__ == "__main__":
    main()
