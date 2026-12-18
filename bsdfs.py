"""BS-DFS -- Bounded-Scope Depth-First Search (the tight scheme of the paper), close to the paper's pseudocode.

    bsdfs(G, s, t, k)

enumerates every simple path from s to t in the directed graph G that uses at most k edges, in lexicographic order of the successor lists, with
O(k(n+m)) delay. Called as bsdfs(G, s, s, k) it enumerates the simple cycles through s.

G needs only G.succ[v] and G.pred[v], iterables of node ids: a Digraph (digraph.py) or a NetworkX DiGraph. The stack is an ordered dict, for
O(1) membership tests.

The initial reverse BFS: before the search, the cascade of t (with the stack empty) sets the barriers to the distances to t, up to distance
k - 1; all other barriers stay k, which blocks a node at every depth (no test barrier[w] + h < k with h >= 0 passes). So the barriers start as
min(dist(., t), k): edge-consistent, and a lower bound on the distance to t. They are a defaultdict, so the nodes this BFS does not reach cost no
initialization step. The first descent thus enters only nodes close enough to t.

The cut: a cascade stops at the first q with barrier[q] + 1 >= k. While a cascade runs, every barrier is at most k: it starts at most k, a
fruitful return writes sd <= k, a fruitless one k + 1 - h <= k (h >= 1), and a cascade only lowers; only the fruitless return of s writes k + 1,
as the last write of the run. So from such a q a cascade would lower no node, and neither from any later q: a cascade is a BFS, a node enters the
queue at most once and with the barrier of the node that enqueued it plus 1, so the barriers along the queue ascend (as in the reverse BFS of
flashlight.py, which stops at its budget the same way). The cut changes no barrier, no call and no output; it skips only dequeues and pre(q)
scans that write nothing.

Run this file directly for a self-check against bsdfs_trivial.py (a depth-limited DFS) on random digraphs:

    python bsdfs.py
"""

from collections import defaultdict, deque


def bsdfs(G, s, t, k):
    """tight scheme (original BSDFS) with the initial reverse BFS from t and the cut of the cascades"""
    succ, pred = G.succ, G.pred
    barrier = defaultdict(lambda: k)  # k (blocked at every depth) until the initial BFS or a cascade lowers it
    S = {}  # stack: the path as ordered dict keys, O(1) membership

    def cascade(v):
        queue = deque([v])
        while queue:
            q = queue.popleft()
            d = barrier[q] + 1
            if d >= k:
                break  # the cut: no barrier exceeds k, so neither this q nor any later one (the queue ascends) could lower a node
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

        if sd < k + 1:
            barrier[v] = sd
            cascade(v)
        else:
            barrier[v] = k + 1 - h

        S.popitem()  # pop v
        return sd

    barrier[t] = 0
    cascade(t)  # the optional initial reverse BFS: the stack is empty, a BFS from t to distance k - 1
    yield from search(s)


if __name__ == "__main__":
    # the algorithm above needs only the standard library;
    # the self-check uses bsdfs_trivial.py as known-good implementation
    # and its random instances, drawn with NetworkX

    import bsdfs_trivial

    RUNS = 10_000

    for n in range(2, 8):
        paths = 0
        cycles = 0
        for G, s, t, k in bsdfs_trivial.random_instances(n, RUNS):
            # both enumerators scan successors in adjacency order, so the
            # outputs must agree element by element, not just as sets
            got = list(map(list, bsdfs(G, s, t, k)))
            expected = list(map(list, bsdfs_trivial.bsdfs_trivial(G, s, t, k)))
            assert got == expected, f"{s=} {t=} {k=} edges={sorted(G.edges)}\n  got      {got}\n  expected {expected}"
            if s == t:
                cycles += len(got)
            else:
                paths += len(got)
        print(f"n={n}  {RUNS:,} random digraphs ok, checked {paths:10,} paths and {cycles:10,} cycles.")
