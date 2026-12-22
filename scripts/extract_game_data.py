#!/usr/bin/env python
"""Distil Factorio's own prototype dump into fgr/gamedata.json (the bundled data that
lets `fgr solve` / `fgr rates` run without a Factorio-FBSR install).

    scripts/get_factorio.sh 2.0.76
    python scripts/extract_game_data.py          # runs `factorio --dump-data` and distils

Only the numeric/structural fields fgr reads are kept: no graphics, sounds or text.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from fgr.layout import SIZE                     # noqa: E402
from simulate import GAME, WRITE, Runner        # noqa: E402

ENTITY_FIELDS = ("name", "type", "crafting_speed", "crafting_categories", "speed",
                 "selection_box", "collision_box", "pickup_position", "insert_position",
                 "rotation_speed", "extension_speed", "max_distance",
                 "fluid_box", "fluid_boxes", "energy_usage")
FLUIDBOX_FIELDS = ("production_type", "pipe_connections", "volume")
RECIPE_FIELDS = ("name", "type", "category", "energy_required", "ingredients", "results")


def _fluidbox(fb):
    return {k: fb[k] for k in FLUIDBOX_FIELDS if k in fb}


def distil(raw: dict, version: str) -> dict:
    entities = {}
    for group in raw.values():
        for name, proto in group.items():
            if name not in SIZE or "collision_box" not in proto:
                continue
            e = {k: proto[k] for k in ENTITY_FIELDS if k in proto}
            if "fluid_box" in e:
                e["fluid_box"] = _fluidbox(e["fluid_box"])
            if isinstance(e.get("fluid_boxes"), list):
                e["fluid_boxes"] = [_fluidbox(fb) for fb in e["fluid_boxes"]]
            entities[name] = e
    recipes = {name: {k: r[k] for k in RECIPE_FIELDS if k in r}
               for name, r in raw["recipe"].items() if not r.get("hidden")}
    return {"factorio_version": version, "entity": entities, "recipe": recipes}


def main() -> int:
    r = Runner()
    subprocess.run([str(GAME / "bin/x64/factorio"), "-c", f"{r.write_dir}/config.ini",
                    "--dump-data"], check=True, capture_output=True, timeout=120)
    raw = json.loads((WRITE / "script-output" / "data-raw-dump.json").read_text())
    version = json.loads((GAME / "data/base/info.json").read_text())["version"]
    data = distil(raw, version)
    missing = sorted(set(SIZE) - set(data["entity"]))
    if missing:
        raise SystemExit(f"prototypes missing from the dump: {missing}")
    out = ROOT / "fgr" / "gamedata.json"
    rows = [f'"factorio_version": {json.dumps(version)}']
    for kind in ("entity", "recipe"):
        body = ",\n".join(f"{json.dumps(n)}: {json.dumps(v, sort_keys=True)}"
                          for n, v in sorted(data[kind].items()))
        rows.append(f'"{kind}": {{\n{body}\n}}')
    out.write_text("{" + ",\n".join(rows) + "}\n")
    print(f"{out}: {len(data['entity'])} entities, {len(data['recipe'])} recipes ({version})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
