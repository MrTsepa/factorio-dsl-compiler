"""The bench scorer's static half: contract checks and footprint (no game needed)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bench"))
import score as sc                                            # noqa: E402

from fgr.encode import encode_blueprint_string                # noqa: E402

TASK = {"id": "t", "outputs": {"iron-gear-wheel": 1}, "inputs": ["iron-plate"],
        "fluids": ["water"], "max_box": [4, 3]}


def ent(name, x, y, **k):
    return {"name": name, "position": {"x": x, "y": y}, **k}


def chest(item):
    return ent("infinity-chest", 9.5, 0.5,
               infinity_settings={"filters": [{"index": 1, "name": item, "count": 1}]})


def test_legal_blueprint_and_footprint_excludes_scaffolding():
    ents = [ent("assembling-machine-2", 1.5, 1.5), ent("inserter", 3.5, 1.5),
            chest("iron-plate")]
    assert sc.contract(TASK, {"entities": [*ents, ent("steel-chest", 3.5, 0.5)]})  # inside
    assert sc.footprint(ents) == (4, 3)
    assert sc.contract(TASK, {"entities": ents}) == []


@pytest.mark.parametrize("bad", [
    [chest("iron-gear-wheel")],                                         # free product
    [ent("infinity-chest", 0.5, 0.5)],                                  # unfiltered
    [ent("infinity-pipe", 0.5, 0.5, infinity_settings={"name": "sulfuric-acid"})],
    [ent("beacon", 1.5, 1.5)],
    [ent("assembling-machine-2", 1.5, 1.5, items=[{"id": {"name": "speed-module"}}])],
    [ent("transport-belt", 0.5, 0.5), ent("transport-belt", 7.5, 0.5)],  # over max_box
    [],
])
def test_contract_violations(bad):
    assert sc.contract(TASK, {"entities": bad})


def test_decode_roundtrip_and_garbage():
    bp = {"blueprint": {"item": "blueprint", "entities": []}}
    assert sc.decode(encode_blueprint_string(bp)) == bp["blueprint"]
    with pytest.raises(sc.Rejected):
        sc.decode("not a blueprint")
