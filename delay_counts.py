"""The counts behind the delay bound of BS-DFS, checked in every interval (the stretch of a run between two consecutive events: start, outputs, end):

    entries:  every node is entered at most twice at each depth h, so at most 2k times;
    visits:   every node is visited at most twice at each depth h, where a visit is an entry or a dequeue in a cascade, and a dequeue counts at
              the depth of the search when it happens;
    scans:    every edge (x, y) is scanned at most E(x) + D(y) + [x on the stack at the start of the interval] <= 2k times, forward by the calls
              at x (E of them) and backward by the dequeues of y (D of them);

and two families: the gate traps Gamma_c, on which the most entries of one node in one interval approach 2k (the factor 2 is tight), and the clique
traps G_c of the paper's lemma, on which BS-DFS makes no output and N(c, k) = kc - k(k+1)/2 + 1 calls of c - 1 successor scans each, a delay of
c N(c, k), which over k(n+m) tends to 1.

    python delay_counts.py

The counts come from bsdfs_counted, a copy of bsdfs.py instrumented to count; the self-check asserts that it makes the same calls and outputs as
bsdfs.py. Both variants are checked: the one of the proofs (barriers start at 0, the full cascade: init=False, cut=False) and the one of the
experiments (the initial reverse BFS and the cut: init=True, cut=True). In the latter, the initial BFS belongs to the first interval, its
dequeues counted at depth -1.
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


def bsdfs_counted(G, s, t, k, init=False, cut=True, cap=None):
    """the outputs of bsdfs(G, s, t, k, init, cut), the calls (the nodes entered, in order) and the intervals (Interval, one per interval);
    cap: stop at this output (the intervals closed by then are complete)"""
    succ, pred = G.succ, G.pred
    barrier = defaultdict((lambda: k + 1) if init else int)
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
            if cut and d >= k:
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
        if init:
            barrier[t] = 0
            cascade(t)
        search(s)
    except Enough:
        pass
    return outputs, calls, intervals


def check(intervals, k, init):
    """asserts the counts in every interval; returns the largest (entries of a node, visits of a node, scans of an edge) in one interval"""
    largest = [0, 0, 0]
    for iv in intervals:
        assert max(iv.entries.values(), default=0) <= 2, f"entries: {iv.entries.most_common(1)} at the same depth"
        assert max(iv.visits.values(), default=0) <= 2 or init and all(n <= 2 for (z, h), n in iv.visits.items() if h >= 0), f"visits: {iv.visits.most_common(1)} at the same depth"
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


def clique(c):
    """the clique trap G_c: the complete digraph on 0..c-1 and an isolated target t = c"""
    G = nx.complete_graph(c, create_using=nx.DiGraph)
    G.add_node(c)
    return G


def main():
    variants = [(False, False), (True, True)]
    runs, cap = 20_000, 1_000
    print(f"random digraphs G(n, p), n = 4..15, p in [0, 1], k = 1..n, s and t uniform (s = t: cycles through s), {runs:,} per variant, each up to its {cap:,}th output:")
    for init, cut in variants:
        t0 = time.perf_counter()
        ratio = [0.0, 0.0, 0.0]
        for r in range(runs):
            rng = random.Random(f"delay_counts:{r}")
            n = rng.randint(4, 15)
            G = nx.gnp_random_graph(n, rng.uniform(0, 1), seed=rng, directed=True)
            k = rng.randint(1, n)
            s, t = rng.choice(list(G)), rng.choice(list(G))
            L = Logged(G)
            outputs, calls, intervals = bsdfs_counted(G, s, t, k, init, cut, cap)
            assert (outputs, calls) == (list(map(list, islice(bsdfs(L, s, t, k, init, cut), cap))), L.log), f"the counted copy differs from bsdfs.py: {s=} {t=} {k=} edges={list(G.edges)}"
            largest = check(intervals, k, init)
            ratio = [max(a, b / k) for a, b in zip(ratio, largest)]
        print(f"  {init=}, {cut=}: the counts hold in every interval; at most {ratio[0]:.2f} k entries and {ratio[1]:.2f} k visits of a node, "
              f"{ratio[2]:.2f} k scans of an edge in one interval; {time.perf_counter() - t0:.0f} s")

    print("gate traps Gamma_c with c = k: the most entries and visits of one node in one interval, over k")
    for k in (8, 16, 32, 64, 128):
        G = gamma(k)
        for init, cut in variants:
            entries, visits, scans = check(bsdfs_counted(G, "s", "t", k, init, cut)[2], k, init)
            print(f"  k={k:3}  {init=!s:5}, {cut=!s:5}: entries {entries:3} = {entries / k:.3f} k, visits {visits:3} = {visits / k:.3f} k")


    print("clique traps G_c (barriers from 0): no output, N(c, k) calls, delay c N(c, k), over k(n+m)")
    for c in (10, 100, 1000):
        G = clique(c)
        for k in (2, 5):
            L = Logged(G)
            assert list(bsdfs(L, 0, c, k)) == []
            N = k * c - k * (k + 1) // 2 + 1
            assert len(L.log) == N and all(len(G.succ[v]) == c - 1 for v in L.log)
            print(f"  c={c:4} k={k}: {N:,} calls, delay {c * N:,} = {c * N / (k * (c * c + 1)):.3f} k(n+m)")


if __name__ == "__main__":
    main()
