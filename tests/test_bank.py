"""The bank generator (fgr.layout_bank): template layouts must verify, and the
placed-layout flow oracle must carry the plan target. Skips without FBSR data."""
import pytest

from fgr.dsl import parse
from fgr.verify import verify


def _bank(text):
    from fgr.layout_bank import compile_bank
    from fgr.rates import RatesUnavailable
    try:
        return compile_bank(parse(text))
    except RatesUnavailable:
        pytest.skip("FBSR game data unavailable")


GREENCHIPS = "\n".join([
    "input copper : copper-plate",
    "input iron : iron-plate",
    "assembler cable : copper-cable",
    "assembler circuit : electronic-circuit",
    "output chips @ 15/s",
    "",
    "copper -> cable",
    "cable -> circuit",
    "iron -> circuit",
    "circuit -> chips",
])


def test_full_belt_of_circuits_bank():
    g2, plan, lay = _bank(GREENCHIPS)
    rep = verify(g2, lay)
    assert rep.ok, rep.format()
    # the whole point: a full yellow belt from a compact bank (~600 entities,
    # was 12k+ with point-to-point routing)
    assert len(lay.entities) < 800
    from fgr.flow import estimate
    est = estimate(g2, lay)
    assert sum(est["outputs_per_s"].values()) >= 15.0 - 1e-6


def test_gears_bank_verifies_and_carries_target():
    g2, plan, lay = _bank("\n".join([
        "input iron : iron-plate @ 1 belt",
        "assembler gears : iron-gear-wheel",
        "output out",
        "",
        "iron -> gears",
        "gears -> out",
    ]))
    assert verify(g2, lay).ok
    from fgr.flow import estimate
    est = estimate(g2, lay)
    assert sum(est["outputs_per_s"].values()) >= plan["target_per_s"]["out"] - 1e-6


def test_inapplicable_specs_fall_back():
    # fluids bank now (1- and 2-fluid stages); MULTI-OUTPUT specs are the stable
    # fallback shape (the bank template has exactly one collector boundary)
    from fgr.layout_bank import BankInapplicable, compile_bank
    from fgr.rates import RatesUnavailable
    multi_out = parse("\n".join([
        "input iron : iron-plate",
        "assembler gears : iron-gear-wheel",
        "assembler sticks : iron-stick",
        "output a @ 1/s",
        "output b @ 1/s",
        "",
        "iron -> gears, sticks",
        "gears -> a",
        "sticks -> b",
    ]))
    try:
        with pytest.raises(BankInapplicable):
            compile_bank(multi_out)
    except RatesUnavailable:
        pytest.skip("FBSR game data unavailable")


def test_single_fluid_stage_banks():
    g2, plan, lay = _bank("\n".join([
        "input iron : iron-plate",
        "input copper : copper-plate",
        "fluid acid : sulfuric-acid",
        "chemical battery : battery",
        "output out @ 0.5/s",
        "",
        "iron -> battery",
        "copper -> battery",
        "acid ~> battery",
        "battery -> out",
    ]))
    assert verify(g2, lay).ok


def test_two_fluid_stage_uses_recipe_order():
    """The game assigns fluids to a chemical plant's input boxes in RECIPE order (sulfur:
    water, then petroleum). Swapped pipes verify fine but produce nothing in-game."""
    from fgr.layout import CHEMICAL, FLUID_SOURCE, _fluid_connections
    from fgr.fbsr_validation import _load_dump
    g2, _plan, lay = _bank("\n".join([
        "fluid gas : petroleum-gas", "fluid wet : water",
        "chemical s : sulfur", "output out @ 2/s", "",
        "gas ~> s", "wet ~> s", "s -> out"]))
    assert verify(g2, lay).ok
    order = [i["name"] for i in _load_dump("sulfur", "recipe", "vanilla", None)["ingredients"]
             if i["type"] == "fluid"]
    assert order == ["water", "petroleum-gas"]
    plant = next(e for e in lay.entities if e.proto == CHEMICAL)
    boxes = [t for t, flow in _fluid_connections(plant.proto, plant.x, plant.y, plant.direction)
             if flow == "input"]
    # flood each box's pipe network and see which source it reaches
    pipes = {(e.x, e.y): e for e in lay.entities if e.proto in ("pipe", "pipe-to-ground")}
    src = {(e.x, e.y): e.item for e in lay.entities if e.proto == FLUID_SOURCE}
    from fgr.ir import DIR_DELTA, OPPOSITE

    def reach(start):
        seen, todo, found = {start}, [start], set()
        while todo:
            t = todo.pop()
            if t in src:
                found.add(src[t])
                continue
            e, nxt = pipes[t], []
            if e.proto == "pipe":
                nxt = [((t[0] + dx, t[1] + dy), (dx, dy)) for dx, dy in DIR_DELTA.values()]
            else:
                d = e.direction or 0
                dx, dy = DIR_DELTA[d]
                nxt = [((t[0] + dx, t[1] + dy), (dx, dy))]
                bx, by = DIR_DELTA[OPPOSITE[d]]
                for k in range(1, 12):
                    o = pipes.get((t[0] + bx * k, t[1] + by * k))
                    if o and o.proto == "pipe-to-ground" and (o.direction or 0) == OPPOSITE[d]:
                        nxt.append(((o.x, o.y), None))
                        break
            for n, step in nxt:
                if n in seen or (n not in pipes and n not in src):
                    continue
                o = pipes.get(n)
                if step and o and o.proto == "pipe-to-ground" \
                        and DIR_DELTA[o.direction or 0] != (-step[0], -step[1]):
                    continue
                seen.add(n)
                todo.append(n)
        return found
    assert [reach(b) for b in boxes] == [{f} for f in order]
