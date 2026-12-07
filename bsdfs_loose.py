"""BS-DFS, the loose scheme of the paper: a fruitful call resets the barriers of its backward reach (off the stack) to 0, in place of the cascade of
distances of the tight scheme (bsdfs.py). It is complete, but it has no O(k(n+m)) delay: on the family of loose_breaker.py it takes
Omega(k^2(n+m)) steps between two outputs.

    bsdfs_loose(G, s, t, k)

G needs only G.succ[v] and G.pred[v], as in bsdfs.py. Run this file directly for a self-check against bsdfs_trivial.py on random digraphs:

    python bsdfs_loose.py
"""

from collections import defaultdict, deque


def bsdfs_loose(G, s, t, k):
    """loose scheme: barriers are reset to 0"""
    succ, pred = G.succ, G.pred
    barrier = defaultdict(int)
    S = {}  # stack: the path as ordered keys, O(1) membership

    def reset(v):
        queue = deque([v])
        while queue:
            q = queue.popleft()
            for p in pred[q]:
                if barrier[p] > 0 and p not in S:
                    barrier[p] = 0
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
            barrier[v] = 0
            reset(v)
        else:
            barrier[v] = k + 1 - h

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
            got = list(map(list, bsdfs_loose(G, s, t, k)))
            expected = list(map(list, bsdfs_trivial.bsdfs_trivial(G, s, t, k)))
            assert got == expected, f"{s=} {t=} {k=} edges={sorted(G.edges)}\n  got      {got}\n  expected {expected}"
            if s == t:
                cycles += len(got)
            else:
                paths += len(got)

        print(f"n={n}  {RUNS:,} random digraphs ok, checked {paths:10,} paths and {cycles:10,} cycles.")
