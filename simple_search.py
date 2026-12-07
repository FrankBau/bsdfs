"""Algorithm of Rizzi, Sacomoto and Sagot
"Efficiently Listing Bounded Length st-Paths", IWOCA 2014, Algorithm 1 for unweighted digraphs. 

Implementation from 

    simple_search(G, s, t, k)

enumerates every simple path from s to t in the directed graph G that uses at most k edges, in lexicographic order of the successor lists, with
O(k(n+m)) delay. Each call at a node v runs a reverse breadth-first search from t that avoids the nodes of the current path and stops at the
remaining length; it continues only with the successors of v that this search reached. Called as simple_search(G, s, s, k) it enumerates the
simple cycles through s.

G needs only G.succ[v] and G.pred[v], iterables of node ids: a Digraph (digraph.py) or a NetworkX DiGraph. k >= 1 is assumed.

Run this file directly for a self-check against bsdfs_trivial.py on random digraphs:

    python simple_search.py
"""

import sys
from collections import deque

sys.setrecursionlimit(100_000)


def simple_search(G, s, t, k):
    """Enumerate all simple s-t paths in G of bounded length k, s==t yields cycles."""
    succ, pred = G.succ, G.pred

    def reach(blocked, successors, budget):
        reached = {t}
        queue = deque([(t, 0)])
        while queue:
            (u, d) = queue.popleft()
            if d >= budget:
                break
            for v in pred[u]:
                if v not in blocked and v not in reached:
                    reached.add(v)
                    queue.append((v, d + 1))

        return [w for w in successors if w in reached]     # this keeps the internal order of the successors

    def search(path, blocked, v, budget):
        path.append(v)
        blocked.add(v)
        fruitful = reach(blocked, succ[v], budget - 1)
        for w in fruitful:
            if w == t:
                yield path + [t]   # output
            else:
                yield from search(path, blocked, w, budget - 1)
        path.pop()
        blocked.remove(v)

    path = []
    blocked = set()
    yield from search(path, blocked, s, k)


################## testbed #################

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
            got = list(map(list, simple_search(G, s, t, k)))
            expected = list(map(list, bsdfs_trivial.bsdfs_trivial(G, s, t, k)))
            assert got == expected, f"{s=} {t=} {k=} edges={sorted(G.edges)}\n  got      {got}\n  expected {expected}"
            if s == t:
                cycles += len(got)
            else:
                paths += len(got)

        print(f"n={n}  {RUNS:,} random digraphs ok, checked {paths:10,} paths and {cycles:10,} cycles.")