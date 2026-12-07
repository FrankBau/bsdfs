"""BS-DFS trivial scheme

A plain depth-limited depth-first search.

No polynomial delay guarantees.

For the clique-trap graph family,
the delay is exponential.
"""

import random


def bsdfs_trivial(G, s, t, k):
    """hard coded: all barriers are implicit and remain at 0.
    This means: no prevention of repeated fruitless searches;
    expect unbounded output delays, use for small n,m,k only.
    """
    S = {}  # stack: the path as ordered keys, O(1) membership

    def search(v):
        S[v] = None  # push v
        h = len(S) - 1
        for w in G.succ[v]:
            if h < k:
                if w == t:
                    yield [*S, t]  # all nodes on path
                elif w not in S:
                    yield from search(w)
        S.popitem()  # pop v

    yield from search(s)


def random_instances(n, runs):
    """the random instances (G, s, t, k) of all self-checks, digraphs with n nodes"""
    import networkx as nx  # only for drawing the graphs, the algorithms need only the standard library

    for run in range(runs):
        rng = random.Random(42 + run)
        m = rng.randint(0, n * (n - 1))
        k = max(rng.getrandbits(n).bit_count(), 1)  # binomial distribution
        # gnm_random_graph inserts edges in random order
        G = nx.gnm_random_graph(n, m, seed=rng, directed=True)
        # s==t deliberately allowed to support s-cycle search
        s = rng.choice(list(G.nodes))
        t = rng.choice(list(G.nodes))
        yield G, s, t, k


if __name__ == "__main__":
    # The trivial scheme code is obvious and accessible to human code review.
    # In addition, it is cross-checked against NetworkX code, mainly to ensure
    # compatibility and assure the same search order (not guaranteed, but holds).

    import networkx as nx

    # internal routine for finding all simple s-cycles (fixed s)
    from networkx.algorithms.cycles import _bounded_cycle_search

    RUNS = 10_000

    for n in range(2, 8):
        paths = 0
        cycles = 0
        for G, s, t, k in random_instances(n, RUNS):
            # no sorting needed, both produce the same output order
            # order is not guaranteed by NetworkX API, but observed.
            got = list(bsdfs_trivial(G, s, t, k))

            if s == t:
                # NetworkX drops the closing edge, bsdfs does not.
                expected = [c + [c[0]] for c in _bounded_cycle_search(G, [s], k)]
                cycles += len(expected)
            else:
                expected = list(nx.all_simple_paths(G, s, t, k))
                paths += len(expected)
            assert got == expected, (
                f"{s=} {t=} {k=} edges={sorted(G.edges)}"
                f"\n  got      {got}\n  expected {expected}"
            )

        print(f"n={n}  {RUNS:,} random digraphs ok, checked {paths:10,} paths and {cycles:10,} cycles.")
