"""Checks a run of missing.cpp against Python: its instances and its two ports of our Python code.

    python check.py DIR

DIR is a run folder results/<date>_<time>_missing. For every instance in DIR/sample.csv, the script draws the same instance with the Python
twin of instances.h below, and checks that bsdfs.py and bcdfs.py (in the folder above) output the same paths in the same order as their ports
bsdfs.h and bcdfs.h: the same number of paths and the same hash of the path sequence.
"""

import csv
import sys
from pathlib import Path

sys.path.insert(1, str(Path(__file__).resolve().parent.parent))  # bsdfs.py and bcdfs.py

import networkx as nx

from bcdfs import bcdfs
from bsdfs import bsdfs

SEED = 20261218
MASK = (1 << 64) - 1


class SplitMix64:
    """the generator of instances.h"""

    def __init__(self, seed):
        self.state = seed & MASK

    def next(self):
        self.state = (self.state + 0x9E3779B97F4A7C15) & MASK
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        return z ^ (z >> 31)

    def below(self, r):
        threshold = (1 << 64) % r
        while True:
            x = self.next()
            if x >= threshold:
                return x % r


def distance(n, edges, s, t):
    """the distance from s to t along the edges, or n if t cannot be reached"""
    succ = [[] for _ in range(n)]
    for u, v in edges:
        succ[u].append(v)
    dist = [-1] * n
    dist[s] = 0
    queue = [s]
    for u in queue:  # the queue grows while it is read
        for v in succ[u]:
            if dist[v] < 0:
                dist[v] = dist[u] + 1
                queue.append(v)
    return n if dist[t] < 0 else dist[t]


def draw_pair(rng, n):
    s = rng.below(n)
    t = rng.below(n - 1)
    return s, t + (t >= s)


def draw(n, i):
    """instance i with n nodes, drawn as in instances.h: m, the edges in the order drawn, s, t, k"""
    rng = SplitMix64(SEED + 1_000_000 * n + i)
    pairs = [(u, v) for u in range(n) for v in range(n) if u != v]
    m = 0
    while m == 0:
        m = rng.below(len(pairs) + 1)
    for j in range(m):
        r = j + rng.below(len(pairs) - j)
        pairs[j], pairs[r] = pairs[r], pairs[j]
    edges = pairs[:m]
    s, t = draw_pair(rng, n)
    k = 2 + rng.below(n - 2)
    while distance(n, edges, s, t) > k:
        s, t = draw_pair(rng, n)
    return m, edges, s, t, k


def fnv(lists):
    """FNV-1a over the nodes of the lists, each list closed by a separator, as in missing.cpp"""
    h = 14695981039346656037
    for nodes in lists:
        for x in nodes:
            h = ((h ^ (x + 1)) * 1099511628211) & MASK
        h = (h * 1099511628211) & MASK
    return h


def main(run):
    checked = paths = 0
    with open(Path(run) / "sample.csv", newline="") as f:
        for row in csv.DictReader(f):
            n, i = int(row["n"]), int(row["i"])
            m, edges, s, t, k = draw(n, i)
            drawn = (m, s, t, k, fnv(edges))
            assert drawn == tuple(int(row[c]) for c in ("m", "s", "t", "k", "edges_hash")), f"draw({n}, {i}) differs from instances.h"
            G = nx.DiGraph()
            G.add_nodes_from(range(n))
            G.add_edges_from(edges)  # in the order drawn, so that the successor and predecessor lists are in the same order
            for name, found in (("bsdfs", list(bsdfs(G, s, t, k))), ("published", list(bcdfs(G, s, t, k)))):
                assert (len(found), fnv(found)) == (int(row[f"{name}_paths"]), int(row[f"{name}_hash"])), f"{name} differs on draw({n}, {i})"
            checked += 1
            paths += int(row["bsdfs_paths"])
    print(f"{checked:,} instances with {paths:,} paths: drawn as in instances.h; bsdfs.py and bcdfs.py output the same paths in the same order as bsdfs.h and bcdfs.h")


if __name__ == "__main__":
    main(sys.argv[1])
