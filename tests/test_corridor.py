"""The corridor generator: sized layouts whose finished tiles pass the independent lane
check, with every supply outside the block."""
import random
import sys
from pathlib import Path

import pytest

import fgr.layout_corridor as lc
from fgr.dsl import parse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bench"))
import score as sc                                            # noqa: E402

CIRCUITS = (ROOT / "bench/reference/circuits_6.fgr").read_text()
CHAIN = (frozenset({("copper-cable", "electronic-circuit")}), 2)


def _best(pb, nb, states):
    for _c, _n, st in states:
        try:
            t = lc.build(pb, st, nb)
        except lc.Unroutable:
            continue
        if not lc.check(t, pb.need):
            return t
    return None


@pytest.mark.parametrize("native", [True, False])
def test_circuits_block(native, monkeypatch):
    if native and lc._native() is None:
        pytest.skip("no C compiler")
    if not native:
        monkeypatch.setenv("FGR_NO_NATIVE", "1")
    pb = lc.Problem(parse(CIRCUITS), 1.0, *CHAIN)
    assert pb.count == {"copper-cable": 6, "electronic-circuit": 4}      # the exact minimum
    states, _ = lc.search(pb, 2, 5, 1)
    t = _best(pb, 2, states)
    assert t is not None
    bp = sc.decode(lc.to_string([t]))
    task = next(x for x in sc.TASKS["tasks"] if x["id"] == "circuits_6")
    assert sc.contract({**task, "edge_supply": True}, bp) == []
    assert sc.footprint(bp["entities"])[0] * sc.footprint(bp["entities"])[1] <= 260


def test_c_and_python_score_alike():
    """`search` re-scores every state from the C loop and raises on any difference."""
    if lc._native() is None:
        pytest.skip("no C compiler")
    g = parse((ROOT / "bench/reference/green_science.fgr").read_text())
    pb = lc.Problem(g, 1.0, CHAIN[0], 1)
    states, _ = lc.search(pb, 2, 4, 3)
    assert states


def test_check_catches_a_swapped_lane():
    pb = lc.Problem(parse(CIRCUITS), 1.0, *CHAIN)
    states, _ = lc.search(pb, 2, 4, 1)
    t = _best(pb, 2, states)
    chests = [e for e in t.ents if "supply" in e]
    random.Random(0).choice(chests)["supply"] = "coal"
    assert lc.check(t, pb.need)


def test_fluids_are_refused():
    g = parse((ROOT / "bench/reference/plastic.fgr").read_text())
    with pytest.raises(lc.CorridorInapplicable):
        lc.compile_corridor(g, seconds=1)
