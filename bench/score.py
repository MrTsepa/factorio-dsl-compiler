#!/usr/bin/env python
"""Score one blueprint string against one task, in the REAL game (headless Factorio).

Deliberately standalone: it imports nothing from `fgr`, so the compiler is never graded
by its own model. Used both as the official scorer and as the `fsim` tool given to agents.

    python bench/score.py <task-id> <blueprint-file> [--json]

Two parts:
1. contract check (static): only allowed entities, infinity sources stocked only with the
   task's raw inputs, no item/module requests, footprint limit if the task has one;
2. game run: stamp the blueprint on lab tiles, let it warm up, then count what arrives in
   the output chests during a fixed window. Output chests are emptied once per second, so
   they never fill up and never act as a buffer.
"""
from __future__ import annotations

import argparse
import base64
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import zlib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
GAME = Path(os.environ.get("FACTORIO_DIR", HERE.parent / "out/_factorio_sim/factorio"))
TASKS = json.loads((HERE / "tasks.json").read_text())

WARMUP_S, WINDOW_S = TASKS["warmup_s"], TASKS["window_s"]
PASS_FRACTION = TASKS["pass_fraction"]

SIZE = {  # north-facing (w, h)
    "infinity-chest": (1, 1), "steel-chest": (1, 1), "infinity-pipe": (1, 1),
    "electric-energy-interface": (2, 2), "loader": (1, 2),
    "assembling-machine-1": (3, 3), "assembling-machine-2": (3, 3),
    "electric-furnace": (3, 3), "chemical-plant": (3, 3),
    "transport-belt": (1, 1), "underground-belt": (1, 1), "splitter": (2, 1),
    "inserter": (1, 1), "long-handed-inserter": (1, 1), "fast-inserter": (1, 1),
    "pipe": (1, 1), "pipe-to-ground": (1, 1), "storage-tank": (3, 3),
    "small-electric-pole": (1, 1), "medium-electric-pole": (1, 1),
    "big-electric-pole": (2, 2), "substation": (2, 2),
}
# test scaffolding: excluded from the footprint, because a player replaces it
BOUNDARY = {"infinity-chest", "steel-chest", "infinity-pipe", "loader",
            "electric-energy-interface"}
MACHINES = {"assembling-machine-1", "assembling-machine-2", "electric-furnace",
            "chemical-plant"}

CONTROL_LUA = """\
local BP = [==[@BP@]==]
local WARMUP, FINISH = @WARMUP@, @FINISH@
local STATUS = {}
for k, v in pairs(defines.entity_status) do STATUS[v] = k end

script.on_init(function()
  -- recipes on, but NO research: inserter capacity bonuses would change the hardware
  for _, r in pairs(game.forces.player.recipes) do r.enabled = true end
  local sim = game.create_surface("bench")
  sim.generate_with_lab_tiles = true
  sim.request_to_generate_chunks({0, 0}, @RADIUS@)
  sim.force_generate_chunk_requests()
  local inv = game.create_inventory(1)
  inv[1].set_stack{name = "blueprint", count = 1}
  storage.import = inv[1].import_stack(BP)
  if inv[1].is_blueprint and inv[1].is_blueprint_setup() then
    inv[1].build_blueprint{surface = sim, force = game.forces.player, position = {0, 0},
                           build_mode = defines.build_mode.forced}
  end
  for _ = 1, 6 do
    local pending = sim.find_entities_filtered{name = "entity-ghost"}
    if #pending == 0 then break end
    for _, gh in pairs(pending) do
      if gh.valid then pcall(function() gh.silent_revive() end) end
    end
  end
  inv.destroy()
  storage.window, storage.first = {}, {}
end)

local function drain(tick)
  for _, chest in pairs(game.surfaces.bench.find_entities_filtered{name = "steel-chest"}) do
    local inv = chest.get_inventory(defines.inventory.chest)
    for _, it in pairs(inv.get_contents()) do
      storage.first[it.name] = storage.first[it.name] or tick
      if tick > WARMUP then storage.window[it.name] = (storage.window[it.name] or 0) + it.count end
    end
    inv.clear()
  end
end

script.on_nth_tick(60, function(ev)
  if ev.tick == 0 or ev.tick > FINISH then return end
  drain(ev.tick)
  if ev.tick ~= FINISH then return end
  local sim, built, status = game.surfaces.bench, {}, {}
  for _, e in pairs(sim.find_entities_filtered{force = "player"}) do
    if e.name ~= "entity-ghost" then built[e.name] = (built[e.name] or 0) + 1 end
    if e.type == "assembling-machine" or e.type == "furnace" then
      local r = e.get_recipe()
      if not r and e.type == "furnace" and e.previous_recipe then r = e.previous_recipe.name end
      local name = type(r) == "string" and r or (r and r.name) or "no recipe"
      if type(name) ~= "string" then name = name.name end
      local key = e.name .. " / " .. name
      status[key] = status[key] or {}
      local s = STATUS[e.status] or "unknown"
      status[key][s] = (status[key][s] or 0) + 1
    end
  end
  helpers.write_file("bench/result.json", helpers.table_to_json{
    import = storage.import, window = storage.window, first = storage.first,
    built = built, status = status,
    ghosts = #sim.find_entities_filtered{name = "entity-ghost"}}, false)
end)
"""


class Rejected(Exception):
    pass


def decode(text: str) -> dict:
    text = "".join(text.split())
    if not text.startswith("0"):
        raise Rejected("not a blueprint string (must start with '0')")
    try:
        obj = json.loads(zlib.decompress(base64.b64decode(text[1:])))
    except Exception as e:                                    # noqa: BLE001
        raise Rejected(f"cannot decode the blueprint string: {e}") from e
    if "blueprint" not in obj:
        raise Rejected("expected a single blueprint, not a book or planner")
    return obj["blueprint"]


def footprint(entities) -> tuple[int, int]:
    xs, ys = [], []
    for e in entities:
        if e["name"] in BOUNDARY:
            continue
        w, h = SIZE[e["name"]]
        if e.get("direction", 0) in (4, 12):
            w, h = h, w
        x, y = e["position"]["x"], e["position"]["y"]
        xs += [x - w / 2, x + w / 2]
        ys += [y - h / 2, y + h / 2]
    return (math.ceil(max(xs) - min(xs)), math.ceil(max(ys) - min(ys))) if xs else (0, 0)


def inside_supplies(entities) -> int:
    """Chests, loaders and infinity-pipes overlapping the block's bounding box. A real block
    is fed and emptied at its edge, so an honest footprint has 0 of these."""
    core = [e for e in entities if e["name"] not in BOUNDARY]

    def box(es):
        r = []
        for e in es:
            w, h = SIZE[e["name"]]
            if e.get("direction", 0) in (4, 12):
                w, h = h, w
            x, y = e["position"]["x"], e["position"]["y"]
            r.append((x - w / 2, y - h / 2, x + w / 2, y + h / 2))
        return r
    if not core:
        return 0
    b = box(core)
    x0, y0, x1, y1 = (min(t[0] for t in b), min(t[1] for t in b),
                      max(t[2] for t in b), max(t[3] for t in b))
    return sum(a < x1 and c > x0 and d < y1 and f > y0 for a, d, c, f in box(
        [e for e in entities if e["name"] in BOUNDARY - {"electric-energy-interface"}]))


def contract(task: dict, bp: dict) -> list[str]:
    """Human-readable contract violations ([] = legal)."""
    bad, ents = [], bp.get("entities") or []
    if not ents:
        return ["the blueprint has no entities"]
    unknown = Counter(e["name"] for e in ents if e["name"] not in SIZE)
    if unknown:
        return [f"entities not allowed: {dict(unknown)}"]
    for e in ents:
        s = e.get("infinity_settings") or {}
        if e["name"] == "infinity-chest":
            items = [f.get("name") for f in s.get("filters") or []]
            if len(items) != 1 or items[0] not in task["inputs"]:
                bad.append(f"infinity-chest at {e['position']} must hold exactly one of "
                           f"{task['inputs']}, has {items}")
        elif e["name"] == "infinity-pipe" and s.get("name") not in task.get("fluids", []):
            bad.append(f"infinity-pipe at {e['position']} must hold one of "
                       f"{task.get('fluids', [])}, has {s.get('name')}")
        if e.get("items"):
            bad.append(f"{e['name']} at {e['position']} requests items/modules")
    if task.get("edge_supply") and inside_supplies(ents):
        bad.append(f"{inside_supplies(ents)} chests/loaders/infinity-pipes sit inside the "
                   f"block; supplies and products must cross its edge by belt or pipe")
    if "max_box" in task:
        w, h = footprint(ents)
        a, b = sorted(task["max_box"])
        if min(w, h) > a or max(w, h) > b:
            bad.append(f"footprint {w}x{h} exceeds the limit {a}x{b}")
    return bad[:8]


def play(text: str, bp: dict) -> dict:
    if not (GAME / "bin/x64/factorio").exists():
        raise SystemExit("headless Factorio missing -- run scripts/get_factorio.sh 2.0.76")
    pos = [abs(e["position"][k] - bp["entities"][0]["position"][k])
           for e in bp["entities"] for k in "xy"]
    radius = min(24, int(max(pos)) // 32 + 2)
    finish = (WARMUP_S + WINDOW_S) * 60
    work = Path(tempfile.mkdtemp(prefix="fsim-"))              # own dir: runs can overlap
    try:
        (work / "mods").mkdir()
        (work / "mods/mod-list.json").write_text(json.dumps({"mods": [
            {"name": n, "enabled": n == "base"}
            for n in ("base", "space-age", "quality", "elevated-rails")]}))
        (work / "config.ini").write_text(
            f"[path]\nread-data={GAME}/data\nwrite-data={work}\n")
        scen = work / "scenarios/bench"
        scen.mkdir(parents=True)
        lua = CONTROL_LUA
        for k, v in {"BP": "".join(text.split()), "WARMUP": WARMUP_S * 60,
                     "FINISH": finish, "RADIUS": radius}.items():
            lua = lua.replace(f"@{k}@", str(v))
        (scen / "control.lua").write_text(lua)
        for args in (["--scenario2map", "bench"],
                     ["--benchmark", f"{work}/saves/bench.zip",
                      "--benchmark-ticks", str(finish + 1)]):
            p = subprocess.run([str(GAME / "bin/x64/factorio"), "-c", f"{work}/config.ini",
                                *args], capture_output=True, text=True, timeout=900)
        res = work / "script-output/bench/result.json"
        if not res.exists():
            raise Rejected("the game run produced no result: " + p.stdout[-600:])
        return json.loads(res.read_text())
    finally:
        shutil.rmtree(work, ignore_errors=True)


def score(task: dict, text: str) -> dict:
    out = {"task": task["id"], "passed": False, "rate_fraction": 0.0, "violations": []}
    try:
        bp = decode(text)
        ents = bp.get("entities") or []
        out["violations"] = contract(task, bp)
        if any(e["name"] not in SIZE for e in ents) or not ents:
            return out
        w, h = footprint(ents)
        out.update(footprint=[w, h], area=w * h, entities=len(ents),
                   inside_supplies=inside_supplies(ents),
                   machines=sum(e["name"] in MACHINES for e in ents))
        if any("infinity" in v or "requests items" in v for v in out["violations"]):
            return out                                        # free goods: don't bother
        g = play(text, bp)
    except Rejected as e:
        out["violations"].append(str(e))
        return out
    want = Counter(e["name"] for e in ents)
    built = dict(g.get("built") or {})
    rates = {i: round((dict(g["window"] or {})).get(i, 0) / WINDOW_S, 3) for i in task["outputs"]}
    out["rates_per_s"] = rates
    out["target_per_s"] = task["outputs"]
    out["rate_fraction"] = round(min(1.0, *(rates[i] / t for i, t in task["outputs"].items())), 3)
    out["first_item_s"] = {k: round(v / 60) for k, v in dict(g["first"] or {}).items()}
    out["stray_items"] = {k: v for k, v in dict(g["window"] or {}).items()
                          if k not in task["outputs"]}
    out["not_built"] = {n: c - built.get(n, 0) for n, c in want.items() if built.get(n, 0) < c}
    out["machine_status"] = g.get("status") or {}
    out["passed"] = not out["violations"] and out["rate_fraction"] >= PASS_FRACTION
    return out


def show(r: dict) -> str:
    L = [f"{'PASS' if r['passed'] else 'FAIL'}  {r['task']}"]
    L += [f"  contract violation: {v}" for v in r["violations"]]
    for i, t in r.get("target_per_s", {}).items():
        L.append(f"  {i}: {r['rates_per_s'][i]}/s delivered, target {t}/s "
                 f"(first arrival {r['first_item_s'].get(i, 'never')} s)")
    if r.get("stray_items"):
        L.append(f"  other items in output chests: {r['stray_items']}")
    if r.get("not_built"):
        L.append(f"  entities the game could not place (overlap?): {r['not_built']}")
    for k, v in sorted(r.get("machine_status", {}).items()):
        L.append(f"  machines {k}: {v}")
    if "area" in r:
        L.append(f"  footprint {r['footprint'][0]}x{r['footprint'][1]} = {r['area']} tiles, "
                 f"{r['machines']} machines, {r['entities']} entities")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("task")
    ap.add_argument("blueprint")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--edge-supply", action="store_true",
                    help="also require every chest/loader/infinity-pipe outside the block")
    a = ap.parse_args()
    task = next((t for t in TASKS["tasks"] if t["id"] == a.task), None)
    if task is None:
        raise SystemExit(f"unknown task; pick from {[t['id'] for t in TASKS['tasks']]}")
    if a.edge_supply:
        task = {**task, "edge_supply": True}
    r = score(task, Path(a.blueprint).read_text())
    print(json.dumps(r) if a.json else show(r))
    return 0 if r["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
