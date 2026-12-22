---
name: factorio-blueprint
description: Generate working Factorio 2.0 blueprint strings for production lines with the fgr compiler. Use whenever asked to design, build or size a Factorio factory, production block or blueprint for a target item and rate (gears, circuits, science packs, plastic, batteries, ...) instead of placing entities by hand.
---

# Factorio blueprints with fgr

`fgr` compiles a short production graph into a placed, powered blueprint. You decide
WHAT is built (stages, connections, target rate); it computes machine counts, inserters,
belts, pipes and poles. Never hand-place what fgr can compile.

## Workflow

1. Look up every recipe down to the allowed raw inputs. Do not rely on memory if recipe
   data is available.
2. Write a spec, `line.fgr`:

   ```text
   input     iron   : iron-plate          # item brought by belt
   input     copper : copper-plate
   assembler cable  : copper-cable        # node name : recipe
   assembler chip   : electronic-circuit
   output    out @ 6/s                    # target rate, items per second

   copper -> cable
   cable  -> chip
   iron   -> chip
   chip   -> out
   ```

   - Node kinds: `input`, `output`, `assembler`, `furnace` (steel-plate, stone-brick, ...),
     `chemical` (chemical plant: plastic-bar, sulfur, battery, ...), `fluid` (a source).
   - `->` is a belt lane, `~>` a fluid lane: `fluid gas : petroleum-gas`, `gas ~> plastic`.
   - One node per recipe; fgr makes the copies. Every ingredient of every recipe needs a
     lane into that node. `a -> b, c` feeds several consumers.
   - Names use letters, digits and underscores.
3. Compile: `fgr solve line.fgr --bp-out blueprint.txt`. It exits non-zero and writes
   nothing if the layout fails its checks.
4. Test the result in the game if a simulator is available. fgr's own checks are static
   and its rate is an upper bound: deep chains can deliver 10-25% less than planned.

## When it does not work first time

- **Delivers a bit less than the target:** raise the `@` rate by 10-30% and recompile.
- **"FAILS VERIFICATION" or "solve failed":** the shape is too much for one block. Ask for
  a half or a third of the rate and put that many copies side by side (below), or move a
  stage into its own block.
- **Several products:** one spec per product is more reliable than one shared graph.
  Compile each one separately, then combine them.
- **Combining blueprints:** a string is `"0" + base64(zlib(json))`. Decode each one, shift
  every entity's `position` so the bounding boxes do not touch (keep offsets EVEN), then
  renumber `entity_number` and the matching ids in `wires` (`[id_a, 5, id_b, 5]`), and
  encode the union. Each fgr block carries its own power source, so blocks stay independent.
- **Tight space limits:** fgr lays out long, wide rows and does not optimise area. Check the
  size early. If it cannot fit, hand-build a compact block and use the fgr output as a
  reference for correct entity fields, directions and machine counts.
