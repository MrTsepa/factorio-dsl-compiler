#!/usr/bin/env python
"""Summarise out/bench/results.jsonl as markdown (latest row per task/arm/rep wins).

    python bench/report.py [results.jsonl]
"""
import json
import sys
from pathlib import Path

ARMS = ("solo", "sim", "skill")


def load(path):
    rows = {}
    for line in Path(path).read_text().splitlines():
        r = json.loads(line)
        rows[(r["task"], r["arm"], r["rep"])] = r
    return list(rows.values())


def cell(rs):
    if not rs:
        return "-"
    out = []
    for r in rs:
        s = r["score"]
        out.append((f"pass, {s['area']}" if s["passed"] else f"FAIL {s['rate_fraction']:.0%}")
                   + (" (timeout)" if r["timed_out"] else ""))
    return "<br>".join(out)


def main():
    default = Path(__file__).resolve().parents[1] / "out/bench/results.jsonl"
    rows = load(sys.argv[1] if len(sys.argv) > 1 else default)
    tasks = list(dict.fromkeys(r["task"] for r in rows))
    print("Cells: result and footprint in tiles; for failures, the share of the target rate "
          "reached.\n")
    print("| Task | " + " | ".join(ARMS) + " |\n|---|" + "---|" * len(ARMS))
    for t in tasks:
        print(f"| {t} | " + " | ".join(
            cell([r for r in rows if r["task"] == t and r["arm"] == a]) for a in ARMS) + " |")
    print("\n| | " + " | ".join(ARMS) + " |\n|---|" + "---|" * len(ARMS))
    by = {a: [r for r in rows if r["arm"] == a] for a in ARMS}

    def line(name, f):
        print(f"| {name} | " + " | ".join(str(f(by[a])) if by[a] else "-" for a in ARMS) + " |")

    def mean(rs, k):
        return sum(r.get(k) or 0 for r in rs) / len(rs)
    line("passed", lambda rs: f"{sum(r['score']['passed'] for r in rs)}/{len(rs)}")
    line("mean cost (list price)", lambda rs: f"${mean(rs, 'cost_usd'):.2f}")
    line("mean minutes", lambda rs: f"{mean(rs, 'secs') / 60:.1f}")
    line("mean output tokens", lambda rs: f"{mean(rs, 'output_tokens'):,.0f}")
    line("runs that loaded the skill", lambda rs: sum(r["skill_used"] for r in rs))
    line("runs that compiled with fgr", lambda rs: sum(r["fgr_runs"] > 0 for r in rs))
    bad = [f"{r['task']}-{r['arm']}-{r['rep']}" for r in rows if r["suspect"]]
    print(f"\nRuns with download/search-like commands to review: {', '.join(bad) or 'none'}")


if __name__ == "__main__":
    main()
