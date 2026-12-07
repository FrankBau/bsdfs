"""Kleinberg's navigable small world on a side x side grid, built as NetworkX's navigable_small_world_graph builds it, but with NumPy (0.4 s against
NetworkX's 40 s at side 100, 30 s at side 316) and with the long-range contact drawn correctly (the default; offbyone=True reproduces NetworkX).

    python navigable_small_world_graph.py      the self-check: offbyone=True against NetworkX, offbyone=False against the model's probabilities

The model (Kleinberg 2000, as in NetworkX's docstring): node u has an arc to every node within lattice distance p (its local contacts) and q arcs
(its long-range contacts) to nodes v != u drawn independently with probability proportional to d(u, v)^-r, where d is the lattice (Manhattan) distance.

NetworkX 3.7's off-by-one: for each node u in row-major order it builds probs = [0] + [d(u, v)^-r for v != u in row-major order], draws
x = seed.uniform(0, sum) and takes nodes[bisect_left(cdf, x)]. The index i that bisect_left returns belongs to the (i-1)-th node of the list
without u, which is nodes[i - 1] if that node comes before u and nodes[i] if it comes after u. So in place of a drawn node before u NetworkX takes
the next node in row-major order, and in place of the node just before u (its left neighbour) u itself, a self-loop. At side 100, 50.2% of the
long-range arcs are shifted, 5.8% are self-loops, and the share of long-range arcs to a grid neighbour falls from 23.4% to 14.5%; the mean
lattice distance of a long-range arc is 14.1 against 13.8 (two graphs).

offbyone=True gives NetworkX's graph exactly: the same nodes and arcs in the same order, and the seed's generator in the same state afterwards (the
self-check compares them). offbyone=False takes the drawn node. Both draw the same numbers in the same order and build the graph in the same way,
so they differ only in the contacts that NetworkX shifts.
"""

import random
import sys
from itertools import product

import networkx as nx
import numpy as np


def _arcs(side, p, q, r, rng, offbyone):
    """(arcs, long_range): all arcs in NetworkX's order of add_edge calls, and the long-range ones as (u, v) in the order drawn; nodes are (row, column)"""
    nodes = list(product(range(side), repeat=2))
    W = np.array([0.0] + [d**-r for d in range(1, 2 * side - 1)])  # d**-r in Python, as NetworkX computes it, so the weights agree bit for bit
    rows = np.arange(side)
    arcs, long_range = [], []
    for a, u in enumerate(nodes):
        dist = (np.abs(rows - u[0])[:, None] + np.abs(rows - u[1])[None, :]).ravel()
        local = dist <= p
        local[a] = False
        arcs += [(u, nodes[v]) for v in np.flatnonzero(local)]  # row-major, as NetworkX adds them
        w = W[dist]
        cdf = np.cumsum(np.concatenate(([0.0], w[:a], w[a + 1 :])))  # NetworkX's probs without u; cumsum adds in order, as itertools.accumulate
        for _ in range(q):
            i = int(np.searchsorted(cdf, rng.uniform(0, float(cdf[-1])), side="left"))  # bisect_left
            if offbyone:
                v = nodes[i]
            else:
                j = max(i, 1) - 1  # the drawn node's index among the nodes other than u (i = 0 only for x = 0)
                v = nodes[j if j < a else j + 1]
            arcs.append((u, v))
            long_range.append((u, v))
    return arcs, long_range


def navigable_small_world_graph(side, p=1, q=1, r=2, seed=None, offbyone=False):
    """the navigable small world on a side x side grid (NetworkX's n is the side; dim = 2 only) as a NetworkX DiGraph with nodes (row, column);
    seed: a random.Random (used as it is, as NetworkX does), an int, or None; offbyone: NetworkX 3.7's graph, see the module's docstring"""
    if side < 2 or p < 1 or q < 0 or r < 0:
        raise ValueError("need side >= 2, p >= 1, q >= 0, r >= 0")
    rng = seed if isinstance(seed, random.Random) else random.Random(seed)
    G = nx.DiGraph()
    G.add_edges_from(_arcs(side, p, q, r, rng, offbyone)[0])
    return G


def _check():
    """offbyone=True against NetworkX (nodes and arcs in order, the generator's state afterwards); offbyone=False: no self-loops, and the long-range
    contacts of many small graphs against the model's probabilities (chi-square over all pairs u != v, df = N(N-1) - N); offbyone=True for comparison"""
    ok = True
    for side, p, q, r, seeds in ((2, 1, 1, 2, 20), (3, 1, 1, 2, 20), (7, 1, 1, 2, 20), (12, 2, 2, 1.5, 10), (10, 1, 3, 0, 10), (32, 1, 1, 2, 20)):
        same = 0
        for seed in range(seeds):
            r1, r2 = random.Random(seed), random.Random(seed)
            A = nx.navigable_small_world_graph(side, p, q, r, 2, seed=r1)
            B = navigable_small_world_graph(side, p, q, r, seed=r2, offbyone=True)
            same += list(A.nodes) == list(B.nodes) and list(A.edges) == list(B.edges) and r1.random() == r2.random()
        ok &= same == seeds
        print(f"offbyone=True against NetworkX, side {side}, p={p}, q={q}, r={r}: {same}/{seeds} identical")
    side, graphs = 5, 4000
    nodes = list(product(range(side), repeat=2))
    N = len(nodes)
    expected = {}
    for u in nodes:
        w = {v: (abs(u[0] - v[0]) + abs(u[1] - v[1])) ** -2 for v in nodes if v != u}
        expected |= {(u, v): graphs * x / sum(w.values()) for v, x in w.items()}
    for offbyone in (False, True):
        count, loops = dict.fromkeys(expected, 0), 0
        for seed in range(graphs):
            for u, v in _arcs(side, 1, 1, 2, random.Random(seed), offbyone)[1]:
                if u == v:
                    loops += 1
                else:
                    count[u, v] += 1
        chi2 = sum((count[e] - x) ** 2 / x for e, x in expected.items())
        df = N * (N - 1) - N
        good = loops == 0 and abs(chi2 - df) < 5 * (2 * df) ** 0.5
        if not offbyone:
            ok &= good
        print(f"offbyone={offbyone}, side {side}, {graphs} graphs: self-loops {loops}, chi-square {chi2:.0f} for df {df} ({'fits' if good else 'does not fit'} the model)")
    print("self-check", "passed" if ok else "FAILED")
    return ok


if __name__ == "__main__":
    sys.exit(0 if _check() else 1)
