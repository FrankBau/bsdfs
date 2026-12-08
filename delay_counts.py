"""The counts behind the delay bound of BS-DFS, checked in every interval (the stretch of a run between two consecutive events: start, outputs, end):

    entries:  every node is entered at most twice at each depth h, so at most 2k times;
    visits:   every node is visited at most twice at each depth h, where a visit is an entry or a dequeue in a cascade, and a dequeue counts at
              the depth of the search when it happens;
    scans:    every edge (x, y) is scanned at most E(x) + D(y) + [x on the stack at the start of the interval] <= 2k times, forward by the calls
              at x (E of them) and backward by the dequeues of y (D of them);

and the gate traps Gamma_c, on which the most entries of one node and the most scans of one edge in one interval approach 2k (the factor 2 is
tight).

    python delay_counts.py

The counts come from bsdfs_counted, a copy of bsdfs.py instrumented to count; the self-check asserts that it makes the same calls and outputs as
bsdfs.py. The initial reverse BFS belongs to the first interval, its dequeues counted at depth -1.
"""

import random
import time
from collections import Counter, defaultdict, deque
from itertools import islice

import networkx as nx

from bsdfs import bsdfs


class Enough(Exception):
    """stops a run at its cap"""


class Interval:
    """the counts of one interval"""

    def __init__(self, spine):
        self.spine = set(spine)  # the nodes on the stack at its start
        self.entries = Counter()  # (z, h) -> calls at z entered at depth h
        self.visits = Counter()  # (z, h) -> entries and dequeues of z at depth h
        self.E = Counter()  # x -> calls at x entered
        self.D = Counter()  # y -> dequeues of y
        self.scans = Counter()  # (x, y) -> scans of the edge, forward and backward


def bsdfs_counted(G, s, t, k, cap=None):
    """the outputs of bsdfs(G, s, t, k), the calls (the nodes entered, in order) and the intervals (Interval, one per interval);
    cap: stop at this output (the intervals closed by then are complete)"""
    succ, pred = G.succ, G.pred
    barrier = defaultdict(lambda: k + 1)
    S = {}
    outputs, calls, intervals = [], [], [Interval(())]

    def cascade(v):
        iv, h = intervals[-1], len(S) - 1  # the depth of the search: the cascade's origin is on top of the stack (none for the initial BFS)
        queue = deque([v])
        while queue:
            q = queue.popleft()
            iv.D[q] += 1
            iv.visits[q, h] += 1
            d = barrier[q] + 1
            if d >= k:
                break
            for p in pred[q]:
                iv.scans[p, q] += 1
                if barrier[p] > d and p not in S:
                    barrier[p] = d
                    queue.append(p)

    def search(v):
        S[v] = None
        h = len(S) - 1
        calls.append(v)
        iv = intervals[-1]
        iv.entries[v, h] += 1
        iv.visits[v, h] += 1
        iv.E[v] += 1
        sd = k + 1
        for w in succ[v]:
            intervals[-1].scans[v, w] += 1
            if barrier[w] + h < k:
                if w == t:
                    outputs.append([*S, t])
                    if len(outputs) == cap:
                        raise Enough
                    intervals.append(Interval(S))
                    sd = 1
                elif w not in S:
                    d = search(w)
                    sd = min(sd, d + 1)
        if v == s:
            return
        if sd < k + 1:
            barrier[v] = sd
            cascade(v)
        else:
            barrier[v] = k + 1 - h
        S.popitem()
        return sd

    try:
        barrier[t] = 0
        cascade(t)
        search(s)
    except Enough:
        pass
    return outputs, calls, intervals


def check(intervals, k):
    """asserts the counts in every interval; returns the largest (entries of a node, visits of a node, scans of an edge) in one interval"""
    largest = [0, 0, 0]
    for iv in intervals:
        assert max(iv.entries.values(), default=0) <= 2, f"entries: {iv.entries.most_common(1)} at the same depth"
        assert max(iv.visits.values(), default=0) <= 2, f"visits: {iv.visits.most_common(1)} at the same depth"
        for (x, y), n in iv.scans.items():
            budget = iv.E[x] + iv.D[y] + (x in iv.spine)
            assert n <= budget <= 2 * k, f"scans of ({x}, {y}): {n}, E + D + spine = {budget}, 2k = {2 * k}"
        per_node = Counter()
        for (z, _), n in iv.visits.items():
            per_node[z] += n
        largest = [max(largest[0], max(iv.E.values(), default=0)), max(largest[1], max(per_node.values(), default=0)), max(largest[2], max(iv.scans.values(), default=0))]
    return largest


class Logged:
    """a view of a graph's successor lists that logs the nodes looked up: bsdfs.py looks up succ[v] once per call"""

    def __init__(self, G):
        self.log, self.pred, self._succ = [], G.pred, G.succ
        self.succ = self

    def __getitem__(self, v):
        self.log.append(v)
        return self._succ[v]


def gamma(c):
    """the gate trap Gamma_c: s -> q, g; q -> t, g, B0..B(c-1); the clique B0..B(c-1), each Bi also -> g; g -> B0, q, s (successors in this order)"""
    G = nx.DiGraph()
    B = [f"B{j}" for j in range(c)]
    G.add_edges_from([("s", "q"), ("s", "g"), ("q", "t"), ("q", "g")] + [("q", b) for b in B])
    for u in B:
        G.add_edges_from((u, v) for v in B if v != u)
        G.add_edge(u, "g")
    G.add_edges_from([("g", "B0"), ("g", "q"), ("g", "s")])
    return G


def main():
    runs, cap = 20_000, 1_000
    print(f"random digraphs G(n, p), n = 4..15, p in [0, 1], k = 1..n, s and t uniform (s = t: cycles through s), {runs:,} of them, each up to its {cap:,}th output:")
    t0 = time.perf_counter()
    ratio = [0.0, 0.0, 0.0]
    for r in range(runs):
        rng = random.Random(f"delay_counts:{r}")
        n = rng.randint(4, 15)
        G = nx.gnp_random_graph(n, rng.uniform(0, 1), seed=rng, directed=True)
        k = rng.randint(1, n)
        s, t = rng.choice(list(G)), rng.choice(list(G))
        L = Logged(G)
        outputs, calls, intervals = bsdfs_counted(G, s, t, k, cap)
        assert (outputs, calls) == (list(map(list, islice(bsdfs(L, s, t, k), cap))), L.log), f"the counted copy differs from bsdfs.py: {s=} {t=} {k=} edges={list(G.edges)}"
        largest = check(intervals, k)
        ratio = [max(a, b / k) for a, b in zip(ratio, largest)]
    print(f"  the counts hold in every interval; at most {ratio[0]:.2f} k entries and {ratio[1]:.2f} k visits of a node, "
          f"{ratio[2]:.2f} k scans of an edge in one interval; {time.perf_counter() - t0:.0f} s")

    print("gate traps Gamma_c with c = k: the most entries and visits of one node and the most scans of one edge in one interval, over k")
    for k in (8, 16, 32, 64, 128):
        entries, visits, scans = check(bsdfs_counted(gamma(k), "s", "t", k)[2], k)
        print(f"  k={k:3}: entries {entries:3} = {entries / k:.3f} k, visits {visits:3} = {visits / k:.3f} k, scans {scans:3} = {scans / k:.3f} k")


if __name__ == "__main__":
    main()
