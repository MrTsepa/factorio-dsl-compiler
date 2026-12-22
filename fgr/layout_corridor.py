"""The CORRIDOR generator (prototype): two rows of machines facing shared belts.

    [machines]      3 rows    any recipes, side by side
    [arm lane]      1 row     inserters and power poles
    [belts]         1-3 rows  each LANE carries one item; long arms reach the second belt
    [arm lane]      1 row
    [machines]      3 rows

This is the shape coding agents converged on in the bench (bench/README.md): different
recipes share a row, two items share a belt, and an intermediate with one consumer is
handed over machine-to-machine. The layout is found by simulated annealing over the order
of machines in both rows, each belt's cut point, the direction of its two halves, and the
item on every lane. The state is scored on arm and lane capacities, so a zero-violation
state is a sized factory; only its entry belts and poles remain to be placed.

Two game facts keep the search small:
* an inserter drops on the FAR lane, so a machine's row decides which lane its product is
  on: top row -> south lane, bottom row -> north lane;
* an inserter only picks up what its machine needs, so one arm on a belt with two items
  supplies two ingredients.

Limits: solid items only, one corridor per block (a large target is split into identical
blocks), at most two segments per belt, and a product cannot cross a belt's cut. The search
is bounded by wall time, so results can differ between runs and machines.

`check()` re-derives the item on every lane from the finished tiles, independent of the
search state.
"""

from __future__ import annotations

import hashlib
import itertools
import math
import os
import random
import shutil
import subprocess
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from .encode import encode_blueprint_string
from .ir import DIR_DELTA, EAST, NORTH, OPPOSITE, SOUTH, WEST, Graph, NodeKind
from .rates import _MACHINE_PROTO, _ingredients, _machine_cap

FAST_ARM = 60 / 26        # fast inserter, items/s (13-tick half swings)
LONG_ARM = 60 / 50        # long-handed inserter
LANE = 7.5                # one lane of a yellow belt
POLE_COVER, POLE_WIRE = 3, 9      # medium pole: tiles each way, wire reach
UG_REACH = 5
POLE = "medium-electric-pole"
EPS = 1e-6
T_HOT, T_COLD, STEPS = 150, 10, 1000      # annealing schedule (cost units, steps per kind)


class CorridorInapplicable(Exception):
    pass


# --- the production problem ---------------------------------------------------------------

class Problem:
    """Rates and machine counts for one block. `chains` are the machine-to-machine groups."""

    def __init__(self, graph: Graph, share: float, direct: frozenset, splits: int,
                 spare: int = 0):
        self.need, self.made, self.kind, self.speed = {}, {}, {}, {}
        product, self.raws = {}, set()
        for n, nd in graph.nodes.items():
            if nd.kind is NodeKind.FLUID:
                raise CorridorInapplicable("fluids are not supported yet")
            if nd.kind is NodeKind.INPUT:
                product[n] = nd.item
                self.raws.add(nd.item)
            elif nd.kind in _MACHINE_PROTO:
                crafts, item, rate = _machine_cap(nd, None)
                if item in self.speed:
                    raise CorridorInapplicable(f"two nodes make {item}")
                product[n], self.speed[item] = item, crafts
                self.kind[item] = (_MACHINE_PROTO[nd.kind], nd.recipe)
                self.made[item] = rate / crafts
                self.need[item] = dict(_ingredients(nd, None))
        self.final = {}
        for n, nd in graph.nodes.items():
            if nd.kind is NodeKind.OUTPUT:
                src = graph.predecessors(n)
                if len(src) != 1 or nd.rate is None:
                    raise CorridorInapplicable("each output needs one source and an @ rate")
                self.final[product[src[0]]] = nd.rate * share
        self.rate = defaultdict(float)                      # items/s of everything
        todo = list(self.final.items())
        while todo:
            item, r = todo.pop()
            self.rate[item] += r
            for ing, a in self.need.get(item, {}).items():
                todo.append((ing, r / self.made[item] * a))
        self.count = {i: math.ceil(self.rate[i] / self.made[i] / self.speed[i] - EPS)
                      for i in self.need}
        for i in self.final:                                # slower machines need fewer arms
            self.count[i] += spare
        self.direct = direct                                # {(producer item, consumer item)}
        self.tokens = []                    # each: tuple of machine items, plus gap arm counts
        done = set()
        for p, c in direct:
            seq, gaps = self._chain(p, c, splits)
            self.tokens += [(seq, gaps)] * splits
            self.count[p], self.count[c] = seq.count(p) * splits, seq.count(c) * splits
            done |= {p, c}
        for i in self.need:
            if i not in done:
                self.tokens += [((i,), ())] * self.count[i]
        # identical tokens move through the search as RUNS: (kind, how many) per row
        self.kinds = list(dict.fromkeys(self.tokens))
        self.total = [self.tokens.count(k) for k in self.kinds]
        # per machine: crafts/s actually needed
        self.load = {i: self.rate[i] / self.made[i] / self.count[i] for i in self.need}

    def _chain(self, p, c, splits):
        """Shortest row alternating producers and consumers in which arms in the 1-tile gaps
        carry the whole flow of p into c."""
        rc, rp = self.rate[c] / self.made[c] / splits, self.rate[p] / splits
        nc = math.ceil(rc / self.speed[c] - EPS)
        np = math.ceil(rp / self.made[p] / self.speed[p] - EPS)
        best = None
        for a, b in ((np, nc), (np + 1, nc), (np, nc + 1), (np + 1, nc + 1)):
            if a + b > 9 or best:
                continue
            want, give = rp / b, self.speed[p] * self.made[p]
            for at in itertools.combinations(range(a + b), b):
                seq = tuple(c if i in at else p for i in range(a + b))
                flow = _chain_flow(seq, p, give, want)
                if flow is None:
                    continue
                gaps = tuple(math.ceil(f / FAST_ARM - EPS) if x != y else -1
                             for f, x, y in zip(flow, seq, seq[1:]))
                key = (sum(g for g in gaps if g > 0), sum(g >= 0 for g in gaps))
                if best is None or key < best[0]:
                    best = (key, seq, gaps)
        if best is None:
            raise CorridorInapplicable(f"no direct chain for {p} -> {c}")
        return best[1], best[2]


def _chain_flow(seq, p, give, want):
    """Left-to-right greedy flow over the gaps, or None if a consumer cannot be satisfied."""
    left = [give if s == p else -want for s in seq]
    flow = [0.0] * (len(seq) - 1)
    for i in range(len(seq)):
        if seq[i] == p:
            continue
        for j in (i - 1, i + 1):
            if 0 <= j < len(seq) and seq[j] == p:
                f = min(-left[i], left[j], 3 * FAST_ARM)
                left[i] += f
                left[j] -= f
                flow[min(i, j)] += f
        if left[i] < -EPS:
            return None
    return flow


def token_width(tok):
    seq, gaps = tok
    return 3 * len(seq) + sum(g >= 0 for g in gaps)


# --- search state and its score -----------------------------------------------------------

class State:
    __slots__ = ("rows", "dirs", "cuts", "slots")

    def __init__(self, rows, dirs, cuts, slots):
        self.rows, self.dirs, self.cuts, self.slots = rows, dirs, cuts, slots

    def copy(self):
        return State([list(self.rows[0]), list(self.rows[1])], list(self.dirs),
                     list(self.cuts), dict(self.slots))


def _expand(pb, row):
    """A row's (kind, count) runs as single tokens; kind -1 is `count` spare columns."""
    return [pb.kinds[k] if k >= 0 else ((), ()) for k, n in row for _ in range(n)]


def _place(pb, st):
    """[(row, x, item, direct-input item or None, output is direct)], width."""
    out, width = [], 0
    dp = {p for p, _c in pb.direct}
    dc = {c: p for p, c in pb.direct}
    for r in (0, 1):
        x = 0
        for seq, gaps in _expand(pb, st.rows[r]):
            if not seq:                                     # a spare column
                x += 1
                continue
            for i, item in enumerate(seq):
                out.append((r, x, item, dc.get(item), item in dp))
                x += 3 + (i < len(gaps) and gaps[i] >= 0)
        width = max(width, x)
    return out, width


def _segments(st, b, width):
    c = st.cuts[b]
    if c is None or not 2 <= c <= width - 2:
        return [(0, width - 1)]
    return [(0, c - 1), (c + 1, width - 1)]                 # tile c stays empty


def _columns(x, arms, drop, segs):
    """Assign the machine's three columns to its arms: [((belt, segment), is_output, column)]
    or None. An arm needs a belt tile of its own segment in its column."""
    jobs = [(k, False) for k, n in arms.items() for _ in range(n)]
    if drop:
        jobs += [((drop[0][0], drop[0][1]), True)] * drop[1]
    for cols in itertools.permutations(range(x, x + 3), len(jobs)):
        if all(segs[b][s][0] <= c <= segs[b][s][1] for ((b, s), _o), c in zip(jobs, cols)):
            return [(k, o, c) for (k, o), c in zip(jobs, cols)]
    return None


def evaluate(pb, st, nb, detail=False):
    """(cost, violation, plan). The violation is 0 only for a layout whose arms and lanes
    carry the full rates."""
    machines, width = _place(pb, st)
    segs = [_segments(st, b, width) for b in range(nb)]
    where = defaultdict(list)                               # item -> [(b, segment, lane)]
    for (b, s, ln), item in st.slots.items():
        if item is not None and s < len(segs[b]):
            where[item].append((b, s, ln))
    viol = 0.0
    supply, demand = defaultdict(list), defaultdict(list)   # slot -> [(x, rate)]
    plan = []
    for r, x, item, din, dout in machines:
        crafts = pb.load[item]

        def reach(slot):
            b, s, _ln = slot
            d = b + 1 if r == 0 else nb - b
            lo, hi = segs[b][s]
            return d if d <= 2 and min(hi, x + 2) >= max(lo, x) else 0

        def miss(slots):
            """Penalty for an unreachable item, graded by how far away it is."""
            if not slots:
                return 3
            far = min((max(segs[b][s][0] - x - 2, x - segs[b][s][1], 0) / width
                       + ((b + 1 if r == 0 else nb - b) > 2)) for b, s, _ln in slots)
            return 1 + min(1.5, 1.5 * far)
        ings = [(i, a * crafts) for i, a in pb.need[item].items() if i != din]
        options = []
        for i, _q in ings:
            o = [s for s in where[i] if reach(s)]
            if not o:
                viol += miss(where[i])
            options.append(o or [None])
        best = None
        for combo in itertools.product(*options):
            per = defaultdict(float)
            for (_i, q), s in zip(ings, combo):
                if s:
                    per[s[0], s[1]] += q
            arms = {k: math.ceil(q / (FAST_ARM if reach((*k, 0)) == 1 else LONG_ARM) - EPS)
                    for k, q in per.items()}
            busy = sum(sum(v for _x, v in demand[s]) for s in combo if s)
            key = (sum(arms.values()), busy)
            if best is None or key < best[0]:
                best = (key, combo, arms)
        _k, combo, arms = best
        for (i, q), s in zip(ings, combo):
            if s:
                demand[s].append((x, q))
        n = sum(arms.values())
        drop = None
        if not dout:
            q = pb.made[item] * crafts
            o = [s for s in where[item] if s[2] == 1 - r and reach(s)]   # far lane only
            if o:
                drop = min(o, key=lambda s: (sum(v for _x, v in supply[s]), reach(s)))
                supply[drop].append((x, q))
                k = math.ceil(q / (FAST_ARM if reach(drop) == 1 else LONG_ARM) - EPS)
                n += k
                drop = (drop, k)
            else:
                good = [s for s in where[item] if s[2] == 1 - r]
                viol += miss(good) if good else 2.5 if where[item] else 3
        if n > 3:
            viol += n - 3
        elif any(len(sg) > 1 for sg in segs) and _columns(x, arms, drop, segs) is None:
            viol += 0.5
        plan.append((r, x, item, combo, arms, drop))
    exits = defaultdict(list)
    for (b, s, ln), item in st.slots.items():
        if item is None or s >= len(segs[b]):
            continue
        slot, east = (b, s, ln), st.dirs[2 * b + s] == EAST
        enters = s == 0 if east else s == len(segs[b]) - 1  # starts at the block's edge
        leaves = s == len(segs[b]) - 1 if east else s == 0
        need = sorted(demand[slot], reverse=not east)
        if item in pb.raws:
            if not enters and need:
                viol += 3
            viol += max(0.0, sum(q for _x, q in need) - LANE) / 2
            continue
        have = supply[slot]
        tot_s, tot_d = sum(q for _x, q in have), sum(q for _x, q in need)
        if item in pb.final:
            if leaves and have:
                exits[item].append((slot, tot_s))
                mate = st.slots.get((b, s, 1 - ln))
                if mate and mate not in pb.final and (demand[b, s, 1 - ln] or supply[b, s, 1 - ln]):
                    viol += max(0.0, tot_s - 0.95 * FAST_ARM)
            elif have:
                viol += 3
            viol += max(0.0, tot_s - LANE)
            continue
        got = 0.0
        for x, q in need:                                   # supply must be upstream
            got += q
            up = sum(v for px, v in have if (px <= x if east else px >= x))
            if up < got - EPS:
                viol += min(2.0, 2 * (got - up) / got)
        if tot_s > tot_d + EPS and tot_d:                   # split supply is stranded here
            viol += min(1.0, (tot_s - tot_d) / tot_s)
        viol += max(0.0, tot_s - LANE)
    for item in pb.final:
        if not exits[item]:
            viol += 3
    head = {EAST: 0.0, WEST: 0.0}                           # entry side -> merged feeds
    for b in range(nb):
        for s in range(len(segs[b])):
            lanes = {st.slots.get((b, s, ln)) for ln in (0, 1)
                     if demand[b, s, ln] or supply[b, s, ln]}
            if len(lanes) > 1 and lanes & pb.raws:
                head[st.dirs[2 * b + s]] += 1
    extra = sum({0: 0, 1: 1.5}.get(h, 2.5 * h - 1) for h in head.values())
    cost = (width + extra) * (8 + nb) + 60 * viol
    return cost, viol, ((plan, segs, width, demand, supply) if detail else None)


def _tidy(row):
    """Keep each kind in one run per row and drop empty runs and trailing spare columns."""
    out, at = [], {}
    for k, n in row:
        if n and k >= 0 and k in at:
            out[at[k]] = (k, out[at[k]][1] + n)
        elif n:
            at[k] = len(out)
            out.append((k, n))
    while out and out[-1][0] < 0:
        out.pop()
    return out


def anneal(pb, nb, seconds, seed):
    """Zero-violation states, best first."""
    rng = random.Random(seed)
    items = [i for i in pb.rate if not any(p == i for p, _c in pb.direct)]
    keys = [(b, s, ln) for b in range(nb) for s in (0, 1) for ln in (0, 1)]
    found, closest = {}, math.inf
    end = time.time() + seconds
    while time.time() < end:
        rows, w = [[], []], [0, 0]
        for k in rng.sample(range(len(pb.kinds)), len(pb.kinds)):
            r = int(w[1] < w[0])
            n = pb.total[k]
            give = rng.randint(0, n) if n > 1 else 0        # part of the run opposite
            for row, m in ((r, n - give), (1 - r, give)):
                if m:
                    rows[row].append((k, m))
                    w[row] += m * token_width(pb.kinds[k])
        st = State(rows, [rng.choice((EAST, EAST, WEST)) for _ in range(2 * nb)],
                   [rng.choice((None, rng.randrange(2, max(w)))) for _ in range(nb)],
                   {k: rng.choice(items) for k in keys})
        cost, viol, _ = evaluate(pb, st, nb)
        steps = STEPS * len(pb.kinds)
        for it in range(steps):
            if it % 256 == 0 and time.time() > end:
                break
            temp = T_HOT * ((T_COLD / T_HOT) ** (it / steps))
            new = st.copy()
            m = rng.random()
            if m < 0.35:
                k = rng.choice(keys)
                new.slots[k] = rng.choice(items + [None])
            elif m < 0.42:
                a, b = rng.sample(keys, 2)
                new.slots[a], new.slots[b] = new.slots[b], new.slots[a]
            elif m < 0.56:                                  # swap two runs
                a, b = rng.choice(new.rows), rng.choice(new.rows)
                if a and b:
                    i, j = rng.randrange(len(a)), rng.randrange(len(b))
                    a[i], b[j] = b[j], a[i]
            elif m < 0.68:                                  # move a run
                a, b = rng.choice(new.rows), rng.choice(new.rows)
                if a:
                    t = a.pop(rng.randrange(len(a)))
                    b.insert(rng.randint(0, len(b)), t)
            elif m < 0.80:                                  # shift machines across the belts
                r = rng.randrange(2)
                a, b = new.rows[r], new.rows[1 - r]
                own = [i for i, (k, _n) in enumerate(a) if k >= 0 and pb.total[k] > 1]
                if own:
                    i = rng.choice(own)
                    k, n = a[i]
                    q = rng.randint(1, n)
                    a[i] = (k, n - q)
                    there = [j for j, (k2, _n) in enumerate(b) if k2 == k]
                    if there:
                        b[there[0]] = (k, b[there[0]][1] + q)
                    else:
                        b.insert(rng.randint(0, len(b)), (k, q))
            elif m < 0.86:                                  # add or drop a spare column
                a = rng.choice(new.rows)
                gaps = [i for i, (k, _n) in enumerate(a) if k < 0]
                if gaps and rng.random() < 0.6:
                    a.pop(rng.choice(gaps))
                else:
                    a.insert(rng.randint(0, len(a)), (-1, 1))
            elif m < 0.95:
                b = rng.randrange(nb)
                c = new.cuts[b]
                new.cuts[b] = (rng.choice((None, rng.randrange(2, 3 * len(pb.tokens) + 4)))
                               if c is None or rng.random() < 0.3 else c + rng.choice((-2, -1, 1, 2)))
            else:
                b = rng.randrange(2 * nb)
                new.dirs[b] = OPPOSITE[new.dirs[b]]
            for r in (0, 1):
                new.rows[r] = _tidy(new.rows[r])
            c2, v2, _ = evaluate(pb, new, nb)
            if c2 <= cost or rng.random() < math.exp((cost - c2) / temp):
                st, cost, viol = new, c2, v2
                closest = min(closest, cost)
                if viol < EPS:
                    k = (tuple(map(tuple, st.rows)), tuple(st.dirs), tuple(st.cuts),
                         tuple(sorted((a, b or "") for a, b in st.slots.items())))
                    if k not in found and (len(found) < 400 or cost < max(found.values())[0]):
                        found[k] = (cost, len(found), st)
    return sorted(found.values(), key=lambda t: t[:2])[:60], closest


def _native() -> str | None:
    """Path of the compiled search loop, building it on first use; None without a C compiler
    (the Python `anneal` is then used: same search, roughly 100x fewer steps)."""
    src = Path(__file__).with_name("corridor_search.c")
    cc = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if not cc or os.environ.get("FGR_NO_NATIVE"):
        return None
    tag = hashlib.sha256(src.read_bytes()).hexdigest()[:16]
    cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "fgr"
    exe = cache / f"corridor_search-{tag}"
    if not exe.exists():
        try:
            cache.mkdir(parents=True, exist_ok=True)
            tmp = exe.with_suffix(f".{os.getpid()}")
            subprocess.run([cc, "-O2", "-o", str(tmp), str(src), "-lm"], check=True,
                           capture_output=True, timeout=60)
            tmp.replace(exe)
        except (OSError, subprocess.SubprocessError):
            return None
    return str(exe)


def search(pb, nb, seconds, seed):
    """`anneal` through the C loop when possible. Every state it returns is re-scored here, so
    a disagreement between the two implementations is an error, not a bad layout."""
    exe = _native()
    if exe is None:
        return anneal(pb, nb, seconds, seed)
    items = sorted(pb.rate)
    num = {i: n for n, i in enumerate(items)}
    handed = {p for p, _c in pb.direct}
    din = {c: p for p, c in pb.direct}
    out = [f"{nb} {len(pb.kinds)} {len(items)} {seconds} {seed} {T_HOT} {T_COLD} {STEPS}"]
    for (seq, gaps), n in zip(pb.kinds, pb.total):
        out.append(" ".join(map(str, (n, len(seq), *(num[i] for i in seq), *gaps))))
    for i in items:
        crafts = pb.load.get(i, 0)
        need = [(num[g], repr(a * crafts)) for g, a in pb.need.get(i, {}).items() if g != din.get(i)]
        made = 0 if i in pb.raws or i in handed else pb.made[i] * crafts
        out.append(" ".join(map(str, (int(i in pb.raws), int(i in pb.final), int(i not in handed),
                                      repr(float(made)), len(need), *(v for t in need for v in t)))))
    p = subprocess.run([exe], input="\n".join(out) + "\n", capture_output=True, text=True,
                       timeout=seconds + 60, check=True)
    *lines, last = p.stdout.splitlines()
    states = []
    for n, line in enumerate(lines):
        cost, *v = line.split()
        v = list(map(int, v))
        rows = []
        for _ in (0, 1):
            k = v.pop(0)
            rows.append([(v[2 * j], v[2 * j + 1]) for j in range(k)])
            v = v[2 * k:]
        cuts, dirs = [], []
        for _ in range(nb):
            c, a, b = v[:3]
            v = v[3:]
            cuts.append(None if c < 0 else c)
            dirs += [EAST if a else WEST, EAST if b else WEST]
        keys = [(b, s, ln) for b in range(nb) for s in (0, 1) for ln in (0, 1)]
        st = State(rows, dirs, cuts, {k: None if i < 0 else items[i] for k, i in zip(keys, v)})
        mine, viol, _ = evaluate(pb, st, nb)
        if viol > 1e-4 or abs(mine - float(cost)) > 1e-3:
            raise AssertionError(f"search loops disagree: C {cost}, Python {mine} (viol {viol})")
        states.append((mine, n, st))
    return states, float(last.split()[1])


# --- from state to tiles ------------------------------------------------------------------

class Unroutable(Exception):
    pass


class Tiles:
    def __init__(self):
        self.occ, self.ents = {}, []

    def add(self, name, x, y, w=1, h=1, **k):
        cells = [(x + i, y + j) for i in range(w) for j in range(h)]
        if any(c in self.occ for c in cells):
            raise Unroutable(f"{name} at {x},{y} overlaps")
        e = {"name": name, "x": x, "y": y, "w": w, "h": h, **k}
        for c in cells:
            self.occ[c] = e
        self.ents.append(e)
        return e

    def belt(self, x, y, d):
        self.add("transport-belt", x, y, direction=d)


def build(pb, st, nb, stacked=False):
    _c, _v, (plan, segs, width, demand, supply) = evaluate(pb, st, nb, detail=True)
    t = Tiles()
    t.stacked = stacked                 # blocks above and below: only the sides are open
    height = 8 + nb
    arm_y, belt_y, mach_y = (3, 4 + nb), [4 + b for b in range(nb)], (0, 5 + nb)
    # machines and their chains' gap arms
    chain_gap = []
    for r in (0, 1):
        x = 0
        for seq, gaps in _expand(pb, st.rows[r]):
            if not seq:
                x += 1
                continue
            for i, item in enumerate(seq):
                proto, recipe = pb.kind[item]
                t.add(proto, x, mach_y[r], 3, 3, item=item,
                      **({} if proto == "electric-furnace" else {"recipe": recipe}))
                x += 3
                if i < len(gaps) and gaps[i] >= 0:
                    chain_gap.append((r, x, gaps[i], item == next(iter(
                        p for p, c in pb.direct if {p, c} == {item, seq[i + 1]}))))
                    x += 1
    for r, x, n, producer_left in chain_gap:
        ys = [mach_y[r] + k for k in ((0, 1, 2) if r == 0 else (2, 1, 0))][:n]
        for y in ys:                       # keep the tile next to the arm lane free for a pole
            t.add("fast-inserter", x, y, direction=WEST if producer_left else EAST)
    # corridor arms: choose columns by backtracking per machine
    used = defaultdict(list)                                # (b, s) -> columns touched
    for r, x, _item, _combo, arms, drop in plan:
        cols = _columns(x, arms, drop, segs)
        if cols is None:
            raise Unroutable("no arm columns")
        for (b, s), out, c in cols:
            dist = b + 1 if r == 0 else nb - b
            toward = SOUTH if r == 0 else NORTH
            t.add("fast-inserter" if dist == 1 else "long-handed-inserter", c, arm_y[r],
                  direction=OPPOSITE[toward] if out else toward)
            used[b, s].append(c)
    # belts: trimmed to the part in use, extended to the edge where they enter or leave
    ends = {WEST: {}, EAST: {}}                             # side -> {belt: requirement}
    for b in range(nb):
        for s, (lo, hi) in enumerate(segs[b]):
            if not used[b, s]:
                continue
            lanes = [st.slots.get((b, s, ln)) for ln in (0, 1)]
            lanes = [i if i and (demand[b, s, ln] or supply[b, s, ln]) else None
                     for ln, i in enumerate(lanes)]
            flow = st.dirs[2 * b + s]
            east = flow == EAST
            a, z = min(used[b, s]), max(used[b, s])
            raw = any(i in pb.raws for i in lanes if i)
            fin = [i for i in lanes if i in pb.final]
            if raw:
                a, z = (lo, z) if east else (a, hi)
                ends[WEST if east else EAST][b] = ("feed", lanes)
            if fin:
                a, z = (a, hi) if east else (lo, z)
                pure = all(i in pb.final for i in lanes if i)
                ends[EAST if east else WEST][b] = ("exit" if pure else "filter", fin)
            for x in range(a, z + 1):
                t.belt(x, belt_y[b], flow)
    lo = _header(t, ends[WEST], belt_y, height, -1, WEST, pb)
    hi = _header(t, ends[EAST], belt_y, height, width, EAST, pb)
    _power(t, lo, hi, height)
    return t


def _header(t, ends, belt_y, height, x0, side, pb):
    """Entries and exits on one side. Merges two raws onto one belt by side-loading, one
    from each side; feeds come from the block's west/east, north or south edge. Returns the
    outermost column used. `side` is the direction pointing out of the block."""
    if not ends:
        return x0 - DIR_DELTA[side][0]
    out = DIR_DELTA[side][0]
    inward = OPPOSITE[side]
    merges, plain = {}, {}
    for b, (kind, lanes) in ends.items():
        raws = {i for i in lanes if i in pb.raws}
        if kind == "feed" and len({i for i in lanes if i}) > 1:
            merges[b] = [(ln, i) for ln, i in enumerate(lanes) if i in raws]
        else:
            plain[b] = (kind, lanes)
    filtered = any(k == "filter" for k, _l in plain.values())
    for h in range(1 if merges or filtered else 0, 9):
        cols = [x0 + out * k for k in range(h)]
        for at in itertools.product(range(h), repeat=len(merges)):
            m = dict(zip(merges, at))
            trial = _try_header(t, m, merges, plain, belt_y, height, cols, out, side, inward)
            if trial is None:
                continue
            for name, x, y, k in trial:
                w, hh = k.pop("size", (1, 1))
                t.add(name, x, y, w, hh, **k)
            _terminals(t, plain, belt_y, x0 + out * h, out, side, inward)
            return x0 + out * (h - 1)
    raise Unroutable("header")


def _try_header(t, m, merges, plain, belt_y, height, cols, out, side, inward):
    h = len(cols)
    place, blocked = [], set()
    feeders = []                                            # (tile, direction, item, belt)
    for b, k in m.items():
        for ln, item in merges[b]:
            feeders.append(((cols[k], belt_y[b] + (-1 if ln == 0 else 1)),
                            SOUTH if ln == 0 else NORTH, item))
    ftiles = {f[0] for f in feeders}
    if len(ftiles) < len(feeders):
        return None
    for b in list(m) + list(plain):
        y = belt_y[b]
        far = m[b] + (len(merges[b]) == 1) if b in m else h - 1     # single feed: dummy tile
        if far >= h:
            return None
        flow = inward if b in m or plain[b][0] == "feed" else side
        k = far
        if b in plain and plain[b][0] == "filter":          # the arm takes the edge tile
            place.append(("fast-inserter", cols[k], y,
                          {"direction": inward, "only": plain[b][1][0]}))
            blocked.add((cols[k], y))
            k -= 1
        run = []
        while k >= 0:                                       # from the outside in
            nxt = (cols[k - 1], y) if k else None
            if nxt in ftiles:                               # hop under another belt's feeder
                if k < 2 or (b in m and k >= m[b]):
                    return None
                a, z = ("input", "output") if flow == inward else ("output", "input")
                run += [("underground-belt", cols[k], y, {"direction": flow, "type": a}),
                        ("underground-belt", cols[k - 2], y, {"direction": flow, "type": z})]
                k -= 3
                continue
            run.append(("transport-belt", cols[k], y, {"direction": flow}))
            k -= 1
        for e in run:
            if (e[1], e[2]) in blocked or (e[1], e[2]) in ftiles:
                return None
            blocked.add((e[1], e[2]))
        place += run
    if not feeders:
        return place
    edge = cols[-1]
    for order in itertools.permutations(feeders):
        occ, extra, ok = set(blocked), [], True
        for tile, d, item in order:
            path = _feed_path(tile, d, occ | (ftiles - {tile}), cols, height, edge, inward,
                              t.stacked)
            if path is None:
                ok = False
                break
            tiles, (sx, sy, sd) = path
            occ |= {(e[1], e[2]) for e in tiles}
            extra += tiles
            dx, dy = DIR_DELTA[sd]
            lx, ly = sx - dx, sy - dy                       # loader: two tiles upstream
            ox, oy = min(lx, lx - dx), min(ly, ly - dy)
            extra.append(("loader", ox, oy, {"direction": sd, "type": "output",
                                             "size": (2, 1) if dx else (1, 2)}))
            extra.append(("infinity-chest", sx - 3 * dx, sy - 3 * dy, {"supply": item}))
        if ok:
            return place + extra
    return None


def _feed_path(tile, d, occ, cols, height, edge, inward, stacked):
    """Shortest belt path (searched backwards) that ends on `tile` flowing `d` and starts on
    the block's edge flowing inward."""
    inside = set(cols)
    start = (tile, d)
    if tile in occ or not 0 <= tile[1] < height:
        return None
    prev, queue = {start: None}, [start]
    for (x, y), dd in queue:
        entry = (x == edge and dd == inward) or not stacked and (
            (y == 0 and dd == SOUTH) or (y == height - 1 and dd == NORTH))
        if entry:
            out, s = [], ((x, y), dd)
            hop_out = {}
            while s is not None:
                nxt = prev[s]
                if nxt is None:
                    out.append((s, "belt"))
                    break
                n, how = nxt
                out.append((s, how))
                if how == "hop":
                    hop_out[n] = True
                s = n
            ents = []
            for (p, pd), how in out:
                if how == "hop":
                    ents.append(("underground-belt", *p, {"direction": pd, "type": "input"}))
                elif (p, pd) in hop_out:
                    ents.append(("underground-belt", *p, {"direction": pd, "type": "output"}))
                else:
                    ents.append(("transport-belt", *p, {"direction": pd}))
            return ents, (x, y, dd)
        hopped = prev[(x, y), dd] is not None and prev[(x, y), dd][1] == "hop"
        for pd, (dx, dy) in DIR_DELTA.items():
            if pd == OPPOSITE[dd]:
                continue
            p = (x - dx, y - dy)
            if p[0] in inside and 0 <= p[1] < height and p not in occ \
                    and (p, pd) not in prev and (not hopped or pd == dd):
                prev[p, pd] = (((x, y), dd), "belt")
                queue.append((p, pd))
        if hopped or prev[(x, y), dd] is None:
            continue
        dx, dy = DIR_DELTA[dd]
        for k in range(2, UG_REACH + 1):                    # (x, y) becomes the exit
            p = (x - dx * k, y - dy * k)
            if p[0] in inside and 0 <= p[1] < height and p not in occ and (p, dd) not in prev:
                prev[p, dd] = (((x, y), dd), "hop")
                queue.append((p, dd))
    return None


def _terminals(t, plain, belt_y, x, out, side, inward):
    """Loaders and chests just outside the block (`x` is the first outside column)."""
    for b, (kind, lanes) in plain.items():
        y = belt_y[b]
        lx = min(x, x + out)
        if kind == "feed":
            t.add("loader", lx, y, 2, 1, direction=inward, type="output")
            t.add("infinity-chest", x + 2 * out, y, supply=next(i for i in lanes if i))
        elif kind == "exit":
            t.add("loader", lx, y, 2, 1, direction=side, type="input")
            t.add("steel-chest", x + 2 * out, y)
        else:
            t.add("steel-chest", x, y)


def _power(t, lo, hi, height):
    """Greedy cover with medium poles on free tiles inside the block, then join them."""
    need = [e for e in t.ents if "inserter" in e["name"] or e["w"] == 3]
    free = [(x, y) for x in range(lo, hi + 1) for y in range(height) if (x, y) not in t.occ]

    def covers(p, e):
        return (e["x"] <= p[0] + POLE_COVER and e["x"] + e["w"] - 1 >= p[0] - POLE_COVER
                and e["y"] <= p[1] + POLE_COVER and e["y"] + e["h"] - 1 >= p[1] - POLE_COVER)
    cov = {p: {i for i, e in enumerate(need) if covers(p, e)} for p in free}
    left, poles = set(range(len(need))), []
    near = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 <= POLE_WIRE ** 2   # noqa: E731
    while left:
        cand = [p for p in free if p not in poles and cov[p] & left
                and (not poles or any(near(p, q) for q in poles))]
        if not cand:                                        # stepping stone towards the rest
            cand = [p for p in free if p not in poles and any(near(p, q) for q in poles)]
            goal = [p for p in free if cov[p] & left]
            if not cand or not goal or len(poles) > 60:
                raise Unroutable("power")
            p = min(cand, key=lambda c: min((c[0] - g[0]) ** 2 + (c[1] - g[1]) ** 2 for g in goal))
        else:
            p = max(cand, key=lambda c: (len(cov[c] & left), -c[0]))
        poles.append(p)
        left -= cov[p]
    ents = [t.add(POLE, *p) for p in poles]
    t.wires = []
    for i in range(1, len(poles)):
        j = min((j for j in range(i) if near(poles[i], poles[j])),
                key=lambda j: (poles[i][0] - poles[j][0]) ** 2 + (poles[i][1] - poles[j][1]) ** 2)
        t.wires.append((ents[i], ents[j]))
    # the test power source goes outside the block, inside some pole's supply area
    spots = [(x, y) for x in range(lo - 3, hi + 3) for y in range(-2, height + 1)
             if x + 1 < lo or x > hi or y + 1 < 0 or y >= height]
    spots += [(x, y) for x in range(lo, hi) for y in range(height - 1)]     # or a free corner
    for x, y in spots:
        cells = [(x + i, y + j) for i in (0, 1) for j in (0, 1)]
        if all(c not in t.occ for c in cells) and any(
                covers(p, {"x": x, "y": y, "w": 2, "h": 2}) for p in poles):
            t.add("electric-energy-interface", x, y, 2, 2)
            return
    raise Unroutable("no room for the power source")


# --- independent check of the finished tiles ----------------------------------------------

def check(t, need) -> list[str]:
    """Re-derive which item every belt lane carries and compare with what each machine
    needs. `need` is {item: {ingredient: amount}}. Returns problems ([] = consistent)."""
    bad = []
    belts = {c: e for c, e in t.occ.items() if e["name"] in ("transport-belt", "underground-belt")}
    lanes = {c: [set(), set()] for c in belts}              # 0 = left, 1 = right of the flow

    def ahead(c):
        e = belts[c]
        dx, dy = DIR_DELTA[e["direction"]]
        if e["name"] == "underground-belt" and e["type"] == "input":
            for k in range(1, UG_REACH + 1):
                n = (c[0] + dx * k, c[1] + dy * k)
                o = belts.get(n)
                if o and o["name"] == "underground-belt" and o["direction"] == e["direction"]:
                    return n if o["type"] == "output" else None
            bad.append(f"unpaired underground at {c}")
            return None
        n = (c[0] + dx, c[1] + dy)
        return n if n in belts and belts[n]["direction"] != OPPOSITE[e["direction"]] else None
    nxt = {c: ahead(c) for c in belts}
    feeders = defaultdict(list)
    for c, n in nxt.items():
        if n:
            feeders[n].append(c)

    def right_of(d):
        dx, dy = DIR_DELTA[d]
        return (-dy, dx)
    arms = []
    for e in t.ents:
        if e["name"] == "loader" and e["type"] == "output":
            dx, dy = DIR_DELTA[e["direction"]]
            head = max(((e["x"] + i, e["y"] + j) for i in range(e["w"]) for j in range(e["h"])),
                       key=lambda c: c[0] * dx + c[1] * dy)
            tail = min(((e["x"] + i, e["y"] + j) for i in range(e["w"]) for j in range(e["h"])),
                       key=lambda c: c[0] * dx + c[1] * dy)
            chest = t.occ.get((tail[0] - dx, tail[1] - dy), {})
            c = (head[0] + dx, head[1] + dy)
            if c not in belts or "supply" not in chest:
                bad.append(f"loader at {head} is not connected")
                continue
            for s in lanes[c]:
                s.add(chest["supply"])
        if "inserter" in e["name"]:
            k = 2 if e["name"].startswith("long") else 1
            dx, dy = DIR_DELTA[e["direction"]]
            src, dst = (e["x"] + dx * k, e["y"] + dy * k), (e["x"] - dx * k, e["y"] - dy * k)
            a, z = t.occ.get(src), t.occ.get(dst)
            if not a or not z:
                bad.append(f"arm at {e['x']},{e['y']} dangles")
                continue
            arms.append((src, a, dst, z))
            if dst in belts:
                rx, ry = right_of(belts[dst]["direction"])
                dot = -dx * rx - dy * ry
                if not dot or "item" not in a:
                    bad.append(f"arm at {e['x']},{e['y']} cannot place on a lane")
                    continue
                lanes[dst][dot > 0].add(a["item"])
    for _ in range(len(belts) + 1):
        changed = False
        for c, n in nxt.items():
            if not n:
                continue
            dc, dn = belts[c]["direction"], belts[n]["direction"]
            back = tuple(p - q for p, q in zip(n, DIR_DELTA[dn]))
            curve = dc != dn and feeders[n] == [c] and belts[n]["name"] == "transport-belt"
            for ln in (0, 1):
                if dc == dn or curve or c == back:
                    to = ln
                else:
                    side = (c[0] - n[0], c[1] - n[1])
                    to = int(side == right_of(dn))
                if not lanes[c][ln] <= lanes[n][to]:
                    lanes[n][to] |= lanes[c][ln]
                    changed = True
        if not changed:
            break
    for c, pair in lanes.items():
        for ln in (0, 1):
            if len(pair[ln]) > 1:
                bad.append(f"lane {ln} at {c} mixes {sorted(pair[ln])}")
    got = defaultdict(set)
    for src, a, _dst, z in arms:
        if "item" in z:
            have = {a["item"]} if "item" in a else lanes[src][0] | lanes[src][1]
            use = have & set(need[z["item"]])
            if not use:
                bad.append(f"arm into {z['item']} has nothing to pick up")
            got[z["x"], z["y"]] |= use
    for e in t.ents:
        if "item" in e and got[e["x"], e["y"]] != set(need[e["item"]]):
            bad.append(f"{e['item']} at {e['x']},{e['y']} lacks "
                       f"{sorted(set(need[e['item']]) - got[e['x'], e['y']])}")
    return bad


# --- driver -------------------------------------------------------------------------------

def _job(args):
    graph, share, direct, splits, spare, nb, seconds, seed = args
    try:
        pb = Problem(graph, share, direct, splits, spare)
    except CorridorInapplicable:
        return None, math.inf
    best = None
    states, closest = search(pb, nb, seconds, seed)
    for cost, _n, st in states:
        if best and cost >= best[0] + 4 * (8 + nb):
            break
        try:
            t = build(pb, st, nb, stacked=share < 1)
        except Unroutable:
            continue
        if check(t, pb.need):
            continue
        area = _area(t)
        if best is None or area < best[0]:
            best = (area, t)
    return best, closest


CORE = {"infinity-chest", "steel-chest", "loader", "electric-energy-interface"}


def _box(t):
    es = [e for e in t.ents if e["name"] not in CORE]
    return (min(e["x"] for e in es), min(e["y"] for e in es),
            max(e["x"] + e["w"] for e in es), max(e["y"] + e["h"] for e in es))


def _area(t):
    x0, y0, x1, y1 = _box(t)
    return (x1 - x0) * (y1 - y0)


def _variants(graph, share, spare):
    """[(direct pairs, chain splits, spare, belts)] worth searching: without direct insertion,
    or with one pair whose producer has a single consumer -- as long as chaining does not
    cost extra machines -- and with enough lanes for what must enter and leave."""
    base = Problem(graph, share, frozenset(), 1, spare)
    out = [(frozenset(), 1)]
    for p in base.need:
        users = [c for c in base.need if p in base.need[c]]
        if len(users) == 1 and p not in base.final and not (spare and users[0] in base.final):
            out += [(frozenset({(p, users[0])}), k) for k in (1, 2, 3, 4)]
    good = []
    for direct, splits in out:
        try:
            pb = Problem(graph, share, direct, splits, spare)
        except CorridorInapplicable:
            continue
        if sum(pb.count.values()) > sum(base.count.values()) or len(pb.tokens) > 40:
            continue
        lanes = sum(math.ceil(pb.rate[i] / LANE - EPS) for i in pb.raws | set(pb.final))
        good += [(direct, splits, spare, nb) for nb in (1, 2, 3) if 2 * nb >= lanes]
    return good


def compile_corridor(graph: Graph, seconds: float = 60, workers: int = 4, seed: int = 1,
                     max_blocks: int = 4):
    """Search for the smallest corridor layout within about `seconds` of wall time. Returns
    (list of Tiles, one per block; stats)."""
    for blocks, spare in itertools.product(range(1, max_blocks + 1), (0, 1)):
        ok = _variants(graph, 1 / blocks, spare)
        if not ok:
            continue
        # a third of the time on every variant, the rest on the most promising ones
        brief = max(1.0, seconds * workers / 3 / len(ok))
        with ProcessPoolExecutor(workers) as ex:
            jobs = [(graph, 1 / blocks, *v, brief, seed) for v in ok]
            first = list(ex.map(_job, jobs))
            rank = sorted(range(len(ok)), key=lambda n: (first[n][0] or (first[n][1],))[0])
            top = rank[:workers // 2 or 1]
            more = [(graph, 1 / blocks, *ok[top[k % len(top)]], seconds * 2 / 3, seed + 1 + k)
                    for k in range(workers)]
            second = list(ex.map(_job, more))
        res = [(r[0][0], n, r[0][1]) for n, r in enumerate(first + second) if r[0]]
        jobs += more
        if res:
            area, n, t = min(res, key=lambda r: r[:2])
            return [t] * blocks, {"blocks": blocks, "block_area": area, "belts": jobs[n][5],
                                  "direct": sorted(jobs[n][2]), "spare": spare, "searches": len(jobs),
                                  "searches_solved": len(res)}
    raise CorridorInapplicable("no layout found; try a longer search")


def to_string(blocks, label="fgr corridor") -> str:
    ents, wires, num, dy = [], [], {}, 0
    for k, t in enumerate(blocks):
        y0 = min(e["y"] for e in t.ents)
        off = dy - y0
        for e in t.ents:
            o = {"entity_number": len(ents) + 1, "name": e["name"],
                 "position": {"x": e["x"] + e["w"] / 2, "y": e["y"] + off + e["h"] / 2}}
            for f in ("direction", "recipe", "type"):
                if e.get(f):
                    o[f] = e[f]
            if "only" in e:
                o["use_filters"] = True
                o["filters"] = [{"index": 1, "name": e["only"], "quality": "normal",
                                 "comparator": "="}]
            if "supply" in e:
                o["infinity_settings"] = {"remove_unfiltered_items": True, "filters": [
                    {"index": 1, "name": e["supply"], "count": 1000, "mode": "exactly"}]}
            ents.append(o)
            num[k, id(e)] = len(ents)
        wires += [[num[k, id(a)], 5, num[k, id(b)], 5] for a, b in t.wires]
        dy = max(e["y"] + e["h"] for e in t.ents) + off
    return encode_blueprint_string({"blueprint": {
        "item": "blueprint", "label": label, "version": 562949954207746,
        "entities": ents, "wires": wires}})
