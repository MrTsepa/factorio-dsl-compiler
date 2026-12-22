Design a Factorio 2.0 (base game, no Space Age) production block and write its importable
blueprint string to `/work/blueprint.txt`.

## Goal
@GOAL@

It is judged in the real game: the blueprint is placed on empty ground, runs for
@WARMUP@ s to warm up, and then the items arriving in the output chests are counted for
@WINDOW@ s. It passes if every product reaches at least @PASS@% of its target rate.
Among passing designs, a smaller footprint is better, but passing comes first.
Save a design as soon as you have one you believe passes, then improve it if worthwhile:
only the file counts, and the run is stopped after @LIMIT@ minutes.

## Allowed entities (nothing else; no modules, beacons or research bonuses)
- Machines: assembling-machine-1, assembling-machine-2, electric-furnace, chemical-plant
- Logistics: transport-belt, underground-belt, splitter, inserter, long-handed-inserter,
  fast-inserter, pipe, pipe-to-ground, storage-tank
- Power: small-electric-pole, medium-electric-pole, big-electric-pole, substation
- Test scaffolding (not counted in the footprint). Every chest, infinity-pipe and loader must
  lie OUTSIDE the bounding rectangle of all the other entities: supplies and products cross
  the block's edge by belt, pipe or inserter. A chest inside that rectangle fails the design.
  - `infinity-chest`: endless supply of ONE raw input. `"infinity_settings":
    {"remove_unfiltered_items": true, "filters": [{"index": 1, "name": "iron-plate",
    "count": 1000, "mode": "exactly"}]}`
  - `infinity-pipe`: endless supply of one fluid. `"infinity_settings": {"name": "water",
    "percentage": 1.0, "mode": "at-least"}`
  - `steel-chest`: OUTPUT chest. It is emptied every second, and only finished products
    should go in.
  - `loader`: 1x2, moves a full yellow belt between a chest and a belt. `"type": "output"`
    is chest to belt, `"type": "input"` is belt to chest; `direction` is the flow direction.
  - `electric-energy-interface`: 2x2, unlimited power. A pole must cover it.
Raw supplies must come from infinity-chests / infinity-pipes holding only: @RAWS@.
Everything else must be made inside the block.

## Format facts
- String = "0" + base64(zlib(JSON)); JSON = {"blueprint": {"item": "blueprint", "version":
  562949954207746, "entities": [...], "wires": [...]}}.
- `position` is the entity's CENTRE (1x1 at x.5, 2x2 at integers, 3x3 at x.5); y grows down.
- `direction`: 0 north, 4 east, 8 south, 12 west. An inserter's direction points at the tile
  it picks up FROM; it drops on the opposite side.
- Poles connect only through `wires`: [entity_a, 5, entity_b, 5] by entity_number.
- Assemblers and chemical plants need `recipe`; furnaces choose by what they are fed.
  underground-belt needs `"type": "input"` or `"output"`.

## Your environment
- Work in `/work`. Python 3 (standard library) is available.
- `/work/gamedata.json` holds the exact recipes and machine data for this game version.
@SIM@- Work offline: do not download anything or look for other software on this machine.
- Nobody can answer questions. Finish when `/work/blueprint.txt` holds your best design.
