"""The graph family G_k of the paper's appendix on which the loose and the lazy scheme take Omega(k^2(n+m)) steps between two consecutive outputs,
while the tight scheme (bsdfs.py) keeps its bound.

    python loose_breaker.py

G_k (k = 0 mod 4, k >= 8; p = k/2 - 1, D = 2p, F = k): a spine s, v1..vp, t with the edge (s, t) scanned last, a chain d1..dD, a hub x with a fan
of F sinks, the conduit (x, d1), and the branches (d_{p+i}, v_i) for i = 2..p; n = 5k/2, m = 9k/2 - 6. It has exactly two s-t paths of length
at most k, s v1 .. vp t and then s t.

For each scheme the run is measured between the two outputs on a view of the graph that counts the lookups of successor lists: the entries of
the hub x (one lookup of its list per call), and the successor scans (the length of the list per lookup). For the loose and the lazy scheme, the
scans are at least the appendix's lower bound (k/4 - 1)(k/2)(k + 1), and their ratio to k^2(n+m) levels off; for the tight scheme the ratio
falls like 1/k, and its scans stay below 2k m (every edge is scanned at most 2k times in an interval, see delay_counts.py).
"""

import networkx as nx

from bsdfs import bsdfs
from bsdfs_lazy import bsdfs_lazy
from bsdfs_loose import bsdfs_loose


def loose_breaker(k):
    """G_k as a NetworkX DiGraph whose successor lists are in the scan order of the appendix"""
    assert k % 4 == 0 and k >= 8
    p, F = k // 2 - 1, k
    D = 2 * p
    v = [f"v{i}" for i in range(1, p + 1)]
    d = [f"d{j}" for j in range(1, D + 1)]
    branch = {p + i: v[i - 1] for i in range(2, p + 1)}  # chain position j(i) = p + i -> v_i
    G = nx.DiGraph()
    G.add_edges_from([("s", v[0]), ("s", "t")])
    for i in range(p):
        G.add_edges_from([(v[i], v[i + 1] if i < p - 1 else "t"), (v[i], d[0])])
    for j in range(1, D + 1):
        G.add_edges_from([*([(d[j - 1], d[j])] if j < D else []), (d[j - 1], "x"), *([(d[j - 1], branch[j])] if j in branch else [])])
    G.add_edges_from([("x", f"f{q}") for q in range(1, F + 1)] + [("x", d[0])])
    assert (G.number_of_nodes(), G.number_of_edges()) == (5 * k // 2, 9 * k // 2 - 6)
    return G


class Counted:
    """a view of G for the algorithms: G.pred as it is, G.succ counted per lookup (entries of the hub x, and the scans: the length of each list)"""

    def __init__(self, G):
        self.pred, self._succ, self.succ = G.pred, G.succ, self
        self.hub = self.scans = 0

    def __getitem__(self, v):
        a = self._succ[v]
        self.hub += v == "x"
        self.scans += len(a)
        return a


def interval(algo, G, k):
    """(hub entries, successor scans) of algo between the first and the second output on G"""
    C = Counted(G)
    paths = algo(C, "s", "t", k)
    first = next(paths)
    hub, scans = C.hub, C.scans
    second = next(paths)
    assert [first, second, *paths] == [["s", *(f"v{i}" for i in range(1, k // 2)), "t"], ["s", "t"]]
    return C.hub - hub, C.scans - scans


def main():
    schemes = [("tight", bsdfs), ("loose", bsdfs_loose), ("lazy", bsdfs_lazy)]
    print(f"{'k':>4} {'n+m':>5} {'lower bound':>11} | " + " | ".join(f"{name}: {'hub':>4} {'scans':>8} {'/k^2(n+m)':>9}" for name, _ in schemes))
    for k in (8, 12, 16, 24, 32, 48, 64, 96, 128):
        G = loose_breaker(k)
        nm = G.number_of_nodes() + G.number_of_edges()
        bound = (k // 4 - 1) * (k // 2) * (k + 1)
        cells = []
        for name, algo in schemes:
            hub, scans = interval(algo, G, k)
            if name == "tight":
                assert scans <= 2 * k * G.number_of_edges()
            else:
                assert scans >= bound
            cells.append(f"{name}: {hub:4} {scans:8,} {scans / (k * k * nm):9.4f}")
        print(f"{k:4} {nm:5} {bound:11,} | " + " | ".join(cells))


if __name__ == "__main__":
    main()
