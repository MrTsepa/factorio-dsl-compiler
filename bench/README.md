# Agent-vs-skill bench

Does the `factorio-blueprint` skill (the fgr compiler) make a coding agent better at
designing Factorio production blocks? Every design is judged in headless Factorio 2.0.76,
never by fgr's own verifier.

```bash
scripts/get_factorio.sh 2.0.76                 # once
python bench/run.py --tasks gears,plastic      # agent runs (Linux, root, `claude` CLI)
python bench/report.py bench/results/pilot.jsonl
python bench/score.py circuits_6 my_blueprint.txt
```

Conditions: `solo` (agent, recipe data, Python), `sim` (+ the judge as a tool), `skill`
(+ the skill and `fgr`). Same prompt, tools, model and budget; `solo` and `sim` run in a
mount namespace that hides this repository. `reference/` holds the specs for running the
compiler without an agent.

## Pilot, 2026-12-22 (6 tasks, one run per cell)

Footprint in tiles; every agent run passed.

| Task | fgr, no agent | solo | sim | skill |
|---|---|---|---|---|
| green_science | 3375 | 189 | 189 | 189 |
| circuits_6 | 770 | 132 | 128 | 140 |
| advanced_circuit | refused | 506 | 506 | 552 |
| processing_unit | fail (77% rate) | 837 | 666 | 819 |
| chemical_science | 7128 | 702 | 540 | 648 |
| two_sciences | fail (65% rate) | 242 | 220 | 220 |
| **passed** | **3/6** | **6/6** | **6/6** | **6/6** |
| **mean cost** | - | $1.15 | $1.61 | $1.10 |

The skill did not improve the outcome. All six skill runs compiled with fgr first, then
submitted a hand-built design instead; the fgr layout served as a fallback.

`chemical_science` passes without an agent only since the two-fluid fix made while
building this bench. The fgr column was run once per task at the plain target rate.

## Limits

- One run per cell and a 100% pass rate: the tasks are too easy to separate the conditions,
  and the cost and area differences are within what a rerun could change.
- **Footprint loophole:** supply chests, output chests and loaders are not counted, and may
  sit inside the block. 11 of 18 designs do that, some with no belts at all, which a
  player could not use as is. Designs without it are still far
  smaller: chemical_science solo is 702 tiles against fgr's 7128.
  Fix before the next round: supplies must enter by belt or pipe at the block edge.
- The prompt rewards small footprints, which fgr does not optimise.
- Agents shared 4 CPU cores and some wrote their own search programs, so times are rough.

`results/transcripts/` holds each pilot run's commands, code and (shortened) output. The
agents' private reasoning is not in the logs. Useful code to mine: the tick simulators in
`chemical_science-solo-1`, `advanced_circuit-solo-1` and `processing_unit-solo-1`, and the
placement annealers in `circuits_6-sim-1` and `processing_unit-sim-1`.
