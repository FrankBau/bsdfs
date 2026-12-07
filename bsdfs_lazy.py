"""BS-DFS, the lazy scheme of the paper: a fruitless call registers itself with its successors (in the sets B), and a fruitful call resets to 0
the barriers of the calls registered with it, recursively, instead of scanning all predecessors. Without the reset to 0 (with distances, as in the
tight scheme) paths could be missed. It is complete, but it has no O(k(n+m)) delay: on the family of loose_breaker.py it takes
Omega(k^2(n+m)) steps between two outputs.

    bsdfs_lazy(G, s, t, k)

G needs only G.succ[v], as in bsdfs.py. Run this file directly for a self-check against bsdfs_trivial.py on random digraphs:

    python bsdfs_lazy.py
"""

from collections import defaultdict


def bsdfs_lazy(G, s, t, k):
    """lazy scheme, with the sets B"""
    succ = G.succ
    barrier = defaultdict(int)
    B = defaultdict(set)
    S = {}  # stack: the path as ordered keys, O(1) membership

    def update(v):
        for u in B[v]:
            if barrier[u] > 0 and u not in S:
                barrier[u] = 0
                update(u)
        B[v].clear()

    def search(v):
        S[v] = None  # push v
        h = len(S) - 1
        sd = k + 1
        out = succ[v]
        for w in out:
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
            barrier[v] = 0
            update(v)
        else:
            barrier[v] = k + 1 - h
            for w in out:
                B[w].add(v)

        S.popitem()  # pop v
        return sd

    yield from search(s)


if __name__ == "__main__":
    import bsdfs_trivial

    RUNS = 10_000

    for n in range(2, 8):
        paths = 0
        cycles = 0
        for G, s, t, k in bsdfs_trivial.random_instances(n, RUNS):
            got = list(map(list, bsdfs_lazy(G, s, t, k)))
            expected = list(map(list, bsdfs_trivial.bsdfs_trivial(G, s, t, k)))
            assert got == expected, f"{s=} {t=} {k=} edges={sorted(G.edges)}\n  got      {got}\n  expected {expected}"
            if s == t:
                cycles += len(got)
            else:
                paths += len(got)

        print(f"n={n}  {RUNS:,} random digraphs ok, checked {paths:10,} paths and {cycles:10,} cycles.")
