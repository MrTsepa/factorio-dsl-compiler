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
3. Compile, choosing by what the graph needs:
   - **Solid items only:** `fgr corridor line.fgr --bp-out blueprint.txt`. Searches for a
     compact block: two rows of machines around shared belts, direct insertion, supplies
     entering at the edge. Takes 20-120 s, so allow a long command timeout. Handles several
     outputs in one spec. `--seconds 40` or another `--seed` may find a smaller block.
   - **Fluids, or corridor fails:** `fgr solve line.fgr --bp-out blueprint.txt`. Fast, but
     several times larger.
   Both exit non-zero and write nothing if the layout fails their checks.
4. Test the result in the game if a simulator is available: fgr's own checks are static.
5. If size matters, treat the result as a baseline to beat, not as the final answer: save it,
   then look for empty columns or a better arrangement if the gain looks worth the time.

## When it does not work first time

- **Delivers a bit less than the target:** raise the `@` rate by 5-30% and recompile.
- **`corridor failed`:** give it more `--seconds`, or make one intermediate in a block of
  its own.
- **`fgr solve` "FAILS VERIFICATION" or "solve failed":** the shape is too much for one block.
  Ask for a half or a third of the rate and put that many copies side by side (below).
- **Several products with `fgr solve`:** one spec per product is more reliable than one
  shared graph. Compile each one separately, then combine them.
- **Combining blueprints:** a string is `"0" + base64(zlib(json))`. Decode each one, shift
  every entity's `position` so the bounding boxes do not touch (keep offsets EVEN), then
  renumber `entity_number` and the matching ids in `wires` (`[id_a, 5, id_b, 5]`), and
  encode the union. Each fgr block carries its own power source, so blocks stay independent.
- **Tight space limits:** `fgr solve` lays out long, wide rows and does not optimise area. Check the
  size early. If it cannot fit, hand-build a compact block and use the fgr output as a
  reference for correct entity fields, directions and machine counts.
