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
  Fixed after the pilot: chests, loaders and infinity-pipes must now be outside the block.
- The prompt rewards small footprints, which fgr does not optimise.
- Agents shared 4 CPU cores and some wrote their own search programs, so times are rough.

`results/transcripts/` holds each pilot run's commands, code and (shortened) output. The
agents' private reasoning is not in the logs. Useful code to mine: the tick simulators in
`chemical_science-solo-1`, `advanced_circuit-solo-1` and `processing_unit-solo-1`, and the
placement annealers in `circuits_6-sim-1` and `processing_unit-sim-1`.

## Corridor generator (prototype)

`fgr corridor spec.fgr` applies what the agents did -- two machine rows around shared belts,
one item per lane, direct insertion, fast inserters, exact machine counts -- as a search
(`fgr/layout_corridor.py`). Judged in-game with the stricter supply rule (now the default), which
requires every chest, loader and infinity-pipe to be outside the block:

| Task | fgr solve | corridor | best agent | agent has supplies inside? |
|---|---|---|---|---|
| gears | 259 | 90 | - | |
| red_science | 770 | 165 | - | |
| circuits_6 (and circuits_compact) | 770 | 200 | 128 | yes, all runs |
| green_science | 3375 | 240 | 189 | yes, all runs |
| two_sciences | fail | 462 (2 blocks) | 220 | no |
| circuits_14 | 2139 | 814 (3 blocks) | - | |

All corridor rows pass; a dash means no agent was run on that task. The published human design
for 6 circuits/s is 9x24 = 216 tiles. Blueprints are in `results/corridor/`; each took 17-55 s
to find on 4 cores with a C compiler present.

The generator was developed against these same tasks, so they are not a held-out test. Known
gaps: no fluids, and no way for a product to cross a cut in a belt (an agent used a filtered
inserter for that), which is why two_sciences needs two blocks.

## Round 2: corridor generator in the skill (6 solid-item tasks, one run per cell)

Supplies had to be outside the block in every arm. The last three tasks were held out: the
generator was never run on them until the agent runs. "Corridor, no agent" is one default run.

| Task | corridor, no agent | solo | sim | skill |
|---|---|---|---|---|
| circuits_6 | 200 | 135 | 135 | 135 |
| green_science | 240 | 190 | 200 | 198 |
| two_sciences | 462 | 208 | 189 | 210 |
| engine_unit (held out) | 220 | 132 | 135 | 130 |
| fast_inserter (held out) | 312 | 121 | 117 | 112 |
| military_science (held out) | 504 | 143 | 143 | 150 |
| **passed** | **6/6** | **6/6** | **6/6** | **6/6** |
| **total tiles** | 1938 | 929 | 919 | 935 |
| **mean cost** | - | $1.52 | $1.18 | $1.06 |
| **mean output tokens** | - | 46,444 | 35,861 | 32,685 |

- The skill still did not improve the outcome. All six skill agents compiled a corridor
  layout, then discarded it for a smaller one of their own.
- The skill arm was cheapest on average, but not on every task, and with one run per cell the
  gap could be noise.
- The generator does carry over to unseen recipes: 3/3 pass in-game. Its blocks are 1.7-3.5x
  the best agent's there. All three came out as two stacked copies, so stages that need one
  machine get two (military_science: 14 machines against the agents' 10).

Data, blueprints and transcripts are in `results/round2/`.
