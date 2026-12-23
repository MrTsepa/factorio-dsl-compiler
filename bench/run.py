#!/usr/bin/env python
"""Run the agent-vs-skill pilot: the same agent, prompt and budget in three conditions.

    solo   the agent alone: contract, recipe data, Python
    sim    solo + `fsim`, the official scorer (real headless Factorio) as a feedback tool
    skill  sim + the factorio-blueprint skill and the `fgr` compiler

    python bench/run.py --tasks gears,plastic --arms solo,sim,skill --jobs 3

Every run gets a private mount namespace (Linux, root) in which this repository, other
runs' workspaces and saved agent transcripts are hidden, so `solo` and `sim` cannot find
the compiler. The final blueprint is graded by bench/score.py outside the sandbox.
Results are appended to out/bench/results.jsonl; transcripts are kept next to it.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

import score as sc

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out" / os.environ.get("BENCH_OUT", "bench")
WS = Path("/tmp/fgr-bench-ws")
ARMS = ("solo", "sim", "skill")
TOOLS = "Bash,Read,Write,Edit,Skill"
SUSPECT = re.compile(r"\b(curl|wget|pip3? install|git clone|npm i|urllib\.request|"
                     r"draftsman|factorio-dsl-compiler)\b")


def prompt(task: dict, arm: str, minutes: int) -> str:
    goal = "Produce " + " and ".join(f"{r} {i} per second" for i, r in task["outputs"].items())
    goal += f" from {', '.join(task['inputs'] + task.get('fluids', []))}."
    if "max_box" in task:
        a, b = task["max_box"]
        goal += (f" HARD LIMIT: everything except the test scaffolding must fit in a {a}x{b} "
                 f"tile rectangle, or the design fails.")
    sim = ("- `fsim /work/blueprint.txt` runs the official judge in the real game (10-40 s) and "
           "reports delivered rates, machine states, violations and footprint.\n"
           if arm != "solo" else "")
    t = (ROOT / "bench/contract.md").read_text()
    for k, v in {"GOAL": goal, "WARMUP": sc.WARMUP_S, "WINDOW": sc.WINDOW_S,
                 "PASS": round(sc.PASS_FRACTION * 100), "SIM": sim, "LIMIT": minutes,
                 "RAWS": ", ".join(task["inputs"] + task.get("fluids", []))}.items():
        t = t.replace(f"@{k}@", str(v))
    return t


def prepare(ws: Path, task: dict, arm: str) -> None:
    shutil.rmtree(ws, ignore_errors=True)
    work, bench = ws / "work", ws / "opt"
    work.mkdir(parents=True)
    (bench / "bin").mkdir(parents=True)
    shutil.copy(ROOT / "fgr/gamedata.json", work / "gamedata.json")

    def tool(name, body):
        p = bench / "bin" / name
        p.write_text("#!/bin/sh\n" + body + "\n")
        p.chmod(0o755)
    if arm != "solo":
        for f in ("score.py", "tasks.json"):
            shutil.copy(ROOT / "bench" / f, bench / f)
        (bench / "game").mkdir()
        tool("fsim", 'FACTORIO_DIR=/opt/bench/game exec python3 /opt/bench/score.py '
                     f'{task["id"]} "${{1:-/work/blueprint.txt}}"')
    if arm == "skill":
        shutil.copytree(ROOT / "fgr", bench / "fgr", ignore=shutil.ignore_patterns("__pycache__"))
        tool("fgr", 'PYTHONPATH=/opt/bench exec python3 -m fgr "$@"')
        shutil.copytree(ROOT / "skills/factorio-blueprint",
                        work / ".claude/skills/factorio-blueprint")


def sandbox(ws: Path, arm: str, cmd: list[str]) -> list[str]:
    hide = [ROOT, WS, Path.home() / ".claude/projects", Path.home() / ".cache/fgr", *map(Path, HIDE)]
    s = ["set -e", "mount --make-rprivate /", "mkdir -p /work /opt/bench",
         f"mount --bind {ws}/work /work", f"mount --bind {ws}/opt /opt/bench"]
    if arm != "solo":
        s.append(f"mount --bind -o ro {sc.GAME} /opt/bench/game")
    s += [f"[ -d '{h}' ] && mount -t tmpfs tmpfs '{h}'" for h in hide if h.is_dir()]
    s += ["cd /work", 'exec "$@"']
    return ["unshare", "-m", "sh", "-c", "\n".join(s), "sandbox", *cmd]


def parse(stream: str) -> dict:
    r = {"tools": {}, "suspect": [], "skill_used": False, "fsim_runs": 0, "fgr_runs": 0}
    for line in stream.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "assistant":
            for b in ev["message"].get("content", []):
                if b.get("type") != "tool_use":
                    continue
                r["tools"][b["name"]] = r["tools"].get(b["name"], 0) + 1
                r["skill_used"] |= b["name"] == "Skill"
                c = b["input"].get("command", "") if b["name"] == "Bash" else ""
                r["fsim_runs"] += len(re.findall(r"\bfsim\b", c))
                r["fgr_runs"] += len(re.findall(r"\bfgr (?:solve|compile|corridor)\b", c))
                if SUSPECT.search(c):
                    r["suspect"].append(c[:300])
        elif ev.get("type") == "result":
            u = ev.get("usage", {})
            r.update(cost_usd=round(ev.get("total_cost_usd") or 0, 3), turns=(r.get("turns") or 0) + (ev.get("num_turns") or 0),
                     output_tokens=(r.get("output_tokens") or 0) + (u.get("output_tokens") or 0), end=ev.get("subtype"),
                     final=(ev.get("result") or "")[-1500:])
    return r


def run(task: dict, arm: str, rep: int, a) -> dict:
    rid = f"{task['id']}-{arm}-{rep}"
    ws, keep = WS / rid, OUT / "runs" / rid
    prepare(ws, task, arm)
    shutil.rmtree(keep, ignore_errors=True)
    keep.mkdir(parents=True)
    cmd = ["claude", "-p", prompt(task, arm, a.timeout // 60), "--output-format", "stream-json", "--verbose",
           "--tools", TOOLS, "--allowedTools", TOOLS, "--setting-sources", "project",
           "--strict-mcp-config", "--no-session-persistence", "--effort", a.effort,
           "--max-budget-usd", str(a.budget)]
    if a.model:
        cmd += ["--model", a.model]
    env = {k: v for k, v in os.environ.items() if "MESSAGING" not in k}
    env["PATH"] = "/opt/bench/bin:" + env["PATH"]
    t0, timed_out = time.time(), False
    with open(keep / "stream.jsonl", "w") as so, open(keep / "stderr.txt", "w") as se:
        p = subprocess.Popen(sandbox(ws, arm, cmd), stdin=subprocess.DEVNULL, stdout=so,
                             stderr=se, env=env, start_new_session=True)
        try:
            p.wait(timeout=a.timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(p.pid, 15)                    # our own child's process group
            p.wait(timeout=30)
    row = {"task": task["id"], "arm": arm, "rep": rep, "secs": round(time.time() - t0),
           "timed_out": timed_out, **parse((keep / "stream.jsonl").read_text())}
    bp = ws / "work/blueprint.txt"
    if bp.exists():
        shutil.copy(bp, keep / "blueprint.txt")
        row["score"] = sc.score(task, bp.read_text())
    else:
        row["score"] = {"passed": False, "rate_fraction": 0.0, "violations": ["no blueprint"]}
    shutil.rmtree(ws, ignore_errors=True)
    (keep / "row.json").write_text(json.dumps(row, indent=1))
    with open(OUT / "results.jsonl", "a") as f:
        f.write(json.dumps(row) + "\n")
    s = row["score"]
    print(f"{rid:32s} {'PASS' if s['passed'] else 'fail'} rate={s['rate_fraction']:.2f} "
          f"area={s.get('area', '-')} ${row.get('cost_usd', 0):.2f} {row['secs']}s "
          f"fsim={row['fsim_runs']} fgr={row['fgr_runs']} {s['violations'][:1] or ''}"
          f"{' SUSPECT' if row['suspect'] else ''}{' TIMEOUT' if timed_out else ''}", flush=True)
    return row


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tasks", default="all")
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--reps", type=int, default=1)
    ap.add_argument("--rep-start", type=int, default=1)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--budget", type=float, default=5.0, help="USD cap per run")
    ap.add_argument("--timeout", type=int, default=2400, help="seconds per run")
    ap.add_argument("--effort", default="medium")
    ap.add_argument("--model", default=None, help="default: the CLI's configured model")
    ap.add_argument("--hide", default="", help="extra directories to hide, comma-separated")
    a = ap.parse_args()
    global HIDE
    HIDE = [h for h in a.hide.split(",") if h]
    ids = None if a.tasks == "all" else a.tasks.split(",")
    tasks = [t for t in sc.TASKS["tasks"] if ids is None or t["id"] in ids]
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(t, arm, rep) for rep in range(a.rep_start, a.rep_start + a.reps)
            for t in tasks for arm in a.arms.split(",")]
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        for f in [ex.submit(run, t, arm, rep, a) for t, arm, rep in jobs]:
            f.result()


HIDE: list[str] = []
if __name__ == "__main__":
    main()
