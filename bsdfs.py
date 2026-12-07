"""BS-DFS -- Bounded-Scope Depth-First Search (the tight scheme of the paper), close to the paper's pseudocode.

    bsdfs(G, s, t, k)

enumerates every simple path from s to t in the directed graph G that uses at most k edges, in lexicographic order of the successor lists, with
O(k(n+m)) delay. Called as bsdfs(G, s, s, k) it enumerates the simple cycles through s.

G needs only G.succ[v] and G.pred[v], iterables of node ids: a Digraph (digraph.py) or a NetworkX DiGraph. The stack is an ordered dict, for
O(1) membership tests. The barriers start at 0 lazily (a defaultdict), so a call costs no n steps of initialization.

    bsdfs(G, s, t, k, init=True)

first runs one reverse breadth-first search from t, which sets the barriers to the distances to t (k + 1 from distance k on), so the first descent
enters only nodes close enough to t. The experiments use this variant.

The cut (cut=True, the default): a cascade stops at the first q with barrier[q] + 1 >= k. From such a q it could write only values >= k, and no
test barrier[w] + h < k (h >= 0) passes for those; a cascade that lowers a node below k does so whether it held k or k + 1. Every later q has such
a barrier too: a cascade is a BFS, a node enters the queue at most once and with the barrier of the node that enqueued it plus 1, so the barriers
along the queue ascend (as in the reverse BFS of simple_search.py, which stops at its budget the same way). So the values below k, the calls and
the outputs are those of the paper's cascade, which scans pre(q) at every dequeue (cut=False); the self-check asserts the same outputs and calls.

Run this file directly for a self-check against bsdfs_trivial.py (a depth-limited DFS) on random digraphs:

    python bsdfs.py
"""

from collections import defaultdict, deque

def bsdfs(G, s, t, k, init=False, cut=True):
    """tight scheme (original BSDFS); init=True: barriers from one reverse BFS from t first; cut=False: the paper's cascade"""
    succ, pred = G.succ, G.pred
    barrier = defaultdict((lambda: k + 1) if init else int)  # all 0, or all k + 1 before the BFS
    S = {}  # stack: the path as ordered dict keys, O(1) membership

    def cascade(v):
        queue = deque([v])
        while queue:
            q = queue.popleft()
            d = barrier[q] + 1
            if cut and d >= k:
                break  # the cut: it could write only values >= k, which no test sees, and so could every later q (the queue ascends)
            for p in pred[q]:
                if barrier[p] > d and p not in S:
                    barrier[p] = d
                    queue.append(p)

    def search(v):
        S[v] = None  # push v
        h = len(S) - 1
        sd = k + 1
        for w in succ[v]:
            if barrier[w] + h < k:
                if w == t:
                    yield [*S, t]  # all nodes on path
                    sd = 1
                elif w not in S:
                    d = yield from search(w)
                    sd = min(sd, d + 1)

        if v == s:
            return
        if sd < k + 1:
            barrier[v] = sd
            cascade(v)
        else:
            barrier[v] = k + 1 - h

        S.popitem()  # pop v
        return sd

    if init:
        barrier[t] = 0
        cascade(t)  # the stack is empty: a BFS from t to distance k - 1 (k with cut=False)
    yield from search(s)


if __name__ == "__main__":
    # the algorithm above needs only the standard library;
    # the self-check uses bsdfs_trivial.py as known-good implementation
    # and its random instances, drawn with NetworkX

    from types import SimpleNamespace

    import bsdfs_trivial

    class Logged:
        """logs the keys looked up: search looks up succ[v] once per call, a cascade pred[q] once per scanning dequeue"""

        def __init__(self, adjacency):
            self.adjacency, self.log = adjacency, []

        def __getitem__(self, v):
            self.log.append(v)
            return self.adjacency[v]

    RUNS = 10_000

    for n in range(2, 8):
        paths = 0
        cycles = 0
        scans = {(init, cut): 0 for init in (False, True) for cut in (False, True)}
        for G, s, t, k in bsdfs_trivial.random_instances(n, RUNS):
            # both enumerators scan successors in adjacency order, so the
            # outputs must agree element by element, not just as sets
            expected = list(map(list, bsdfs_trivial.bsdfs_trivial(G, s, t, k)))
            for init in (False, True):
                calls = {}
                for cut in (False, True):
                    L = SimpleNamespace(succ=Logged(G.succ), pred=Logged(G.pred))
                    got = list(map(list, bsdfs(L, s, t, k, init, cut)))
                    assert got == expected, (
                        f"{init=} {cut=} {s=} {t=} {k=} edges={sorted(G.edges)}"
                        f"\n  got      {got}\n  expected {expected}"
                    )
                    calls[cut] = L.succ.log
                    scans[init, cut] += len(L.pred.log)
                assert calls[True] == calls[False], f"the cut changed the calls: {init=} {s=} {t=} {k=} edges={sorted(G.edges)}"
            if s == t:
                cycles += len(expected)
            else:
                paths += len(expected)

        saved = {init: 1 - scans[init, True] / max(scans[init, False], 1) for init in (False, True)}
        print(f"n={n}  {RUNS:,} random digraphs ok, B and I with and without the cut checked on {paths:10,} paths and {cycles:10,} cycles, same calls; the cut skips {saved[False]:4.0%} (B) and {saved[True]:4.0%} (I) of the pre(q) scans.")
