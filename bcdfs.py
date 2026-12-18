"""BC-DFS -- a Python translation of the pseudocode of

    You Peng, Xuemin Lin, Ying Zhang, Wenjie Zhang, Lu Qin, Jingren Zhou: Efficient Hop-constrained s-t Simple Path Enumeration.
    The VLDB Journal 30(5): 799-823, 2021. https://doi.org/10.1007/s00778-021-00674-5
    (introduced in Proc. VLDB Endow. 13(4): 463-476, 2019. https://doi.org/10.14778/3372716.3372720)

    bcdfs(G, s, t, k)

yields simple s-t paths of length at most k in the NetworkX DiGraph G, with the original control flow. It is sound, but not complete: it can
miss paths (Section 8 of our paper). With kick_start_fix=True, a fruitful return first sets bar[u] := k + 1, so that its UpdateBarrier passes
the guard at u: the fix of Section 8.1, which makes BC-DFS complete.

Run this file directly to reproduce the paper's claims on BC-DFS:

    python bcdfs.py

- graph X (s = A, t = F, k = 5): BC-DFS misses the path A E B C D F; its execution trace is the paper's appendix listing. X is the instance
  draw(6, 50340) of missing/, relabeled; the BC-DFS of the public C++ code misses this path too (missing/graph_x.cpp);
- graph Y (s = E, t = C, k = 6): the trace of the appendix, in which node F is unstacked fruitless twice within one interval (between two
  outputs), the second time on a longer stack: the monotonicity claim of the delay analysis fails;
- graph Z (s = s, t = t, k = 5): BC-DFS misses the path s d z b a t;
- random digraphs (as in the self-checks of bsdfs.py): BC-DFS never outputs a wrong path, but misses paths on some of them;
- with the kick-start fix: every path of X, Z and the random digraphs, in the order of the trivial scheme; on Y, node F is still unstacked
  fruitless twice within one interval, the second time on a longer stack.
"""


def bcdfs(G, s, t, k, trace=None, unstacked=None, kick_start_fix=False):
    """the paths of BC-DFS; trace: a list that receives one line per step (the stack, the barriers, the step); unstacked: a list that receives
    (u, stack when u was unstacked fruitless before in the same interval, stack now) whenever a node is unstacked fruitless twice in one interval;
    kick_start_fix: bar[u] := k + 1 just before the UpdateBarrier(u, F) of a fruitful return, the fix of Section 8.1 of our paper"""
    S = []
    bar = {v: 0 for v in G.nodes}
    before = {}  # u -> the stack when u was last unstacked fruitless in the current interval

    def say(msg):
        if trace is not None:
            trace.append(f"{''.join(map(str, S)):{len(G.nodes)}} : {' '.join(str(bar[v]) for v in sorted(G.nodes))} : {'.' * len(S)}{msg}")

    def length(S):
        return len(S) - 1

    def UpdateBarrier(u, l):
        if bar[u] > l:
            say(f"update({u}) bar[{u}] := {l} (was {bar[u]})")
            bar[u] = l
            for v in G.predecessors(u):
                if v not in S:
                    UpdateBarrier(v, l + 1)

    def search(u):
        say(f"search({u}) enter")
        F = k + 1
        S.append(u)
        if u == t:
            yield S.copy()
            say(f"search({u}) output {S}")
            S.pop()
            before.clear()  # a new interval
            F = 0
            return F
        elif length(S) < k:
            for v in G.successors(u):
                if v not in S:
                    if length(S) + 1 + bar[v] <= k:
                        f = yield from search(v)
                        if f != k + 1:
                            F = min(F, f + 1)
                    else:
                        say(f"search({v}) {v} pruned ({length(S) + bar[v]} >= k)")
                else:
                    say(f"search({v}) {v} pruned (in S)")
        if F == k + 1:
            say(f"search({u}) fruitless bar[{u}] := {k - length(S) + 1} (was {bar[u]})")
            bar[u] = k - length(S) + 1
            if unstacked is not None and u in before:
                unstacked.append((u, before[u], S.copy()))
            before[u] = S.copy()
        else:
            say(f"search({u}) fruitful")
            if kick_start_fix:
                say(f"search({u}) kick-start bar[{u}] := {k + 1} (was {bar[u]})")
                bar[u] = k + 1  # F <= k, so the guard of UpdateBarrier holds at u
            UpdateBarrier(u, F)
        S.pop()
        say(f"search({u}) exit")
        return F

    yield from search(s)


def traced(G, s, t, k):
    """the paths and the trace of bcdfs(G, s, t, k), with the header lines of the paper's listings; the repeated unstackings"""
    trace, unstacked = [], []
    paths = list(bcdfs(G, s, t, k, trace, unstacked))
    nodes = sorted(G.nodes)
    width = len(nodes)
    head = [f"{'S path':{width}} : {'barriers':{2 * width - 1}} : trace", f"{'':{width}} : {' '.join(map(str, nodes))} :"]
    return paths, head + trace, unstacked


def main():
    import networkx as nx

    from bsdfs_trivial import bsdfs_trivial, random_instances

    print("graph X, s = A, t = F, k = 5: the counterexample to completeness")
    X = nx.parse_adjlist(["A D E F", "B C", "C D", "D A C F", "E A B", "F D"], create_using=nx.DiGraph)
    paths, trace, _ = traced(X, "A", "F", 5)
    print("\n".join(trace))
    expected = list(bsdfs_trivial(X, "A", "F", 5))
    assert paths == [["A", "D", "F"], ["A", "F"]]
    missed = [p for p in expected if p not in paths]
    assert missed == [["A", "E", "B", "C", "D", "F"]]
    print(f"BC-DFS misses {len(missed)} of {len(expected)} paths: {missed}\n")

    print("graph Y, s = E, t = C, k = 6: the counterexample to the monotonicity claim")
    Y = nx.parse_adjlist(["A D", "B D E F", "C", "D A B C", "E A B D", "F B"], create_using=nx.DiGraph)
    paths, trace, unstacked = traced(Y, "E", "C", 6)
    print("\n".join(trace))
    assert paths == [["E", "A", "D", "C"], ["E", "B", "D", "C"], ["E", "D", "C"]] == list(bsdfs_trivial(Y, "E", "C", 6))
    for u, S1, S2 in unstacked:
        print(f"node {u} unstacked fruitless twice in one interval: first with the stack {''.join(S1)} (length {len(S1) - 1}), then with {''.join(S2)} (length {len(S2) - 1})")
    assert any(len(S2) > len(S1) for _, S1, S2 in unstacked), "the monotonicity claim holds here"
    print("the second stack is longer: the monotonicity claim fails\n")

    print("graph Z, s = s, t = t, k = 5: a second counterexample to completeness")
    Z = nx.parse_adjlist(["s a d", "a c t", "b a", "c b z", "d t z", "z b c", "t"], create_using=nx.DiGraph)
    paths = list(bcdfs(Z, "s", "t", 5))
    expected = list(bsdfs_trivial(Z, "s", "t", 5))
    missed = [p for p in expected if p not in paths]
    assert missed == [["s", "d", "z", "b", "a", "t"]]
    print(f"BC-DFS misses {len(missed)} of {len(expected)} paths: {missed}\n")

    print("random digraphs: BC-DFS is sound, but misses paths")
    for n in range(2, 8):
        found = missed = bad = 0
        for G, s, t, k in random_instances(n, 10_000):
            if s == t:
                continue
            got = list(bcdfs(G, s, t, k))
            expected = list(bsdfs_trivial(G, s, t, k))
            assert all(p in expected for p in got), f"a wrong path: {s=} {t=} {k=} edges={sorted(G.edges)}"
            absent = [p for p in expected if p not in got]
            found += len(got)
            missed += len(absent)
            bad += bool(absent)
        print(f"n={n}: {found:,} paths found, {missed:,} missed on {bad:,} digraphs")

    print("\nwith the kick-start fix: BC-DFS finds every path, but the monotonicity claim still fails")
    assert list(bcdfs(X, "A", "F", 5, kick_start_fix=True)) == list(bsdfs_trivial(X, "A", "F", 5))
    assert list(bcdfs(Z, "s", "t", 5, kick_start_fix=True)) == list(bsdfs_trivial(Z, "s", "t", 5))
    unstacked = []
    assert list(bcdfs(Y, "E", "C", 6, unstacked=unstacked, kick_start_fix=True)) == list(bsdfs_trivial(Y, "E", "C", 6))
    assert any(len(S2) > len(S1) for _, S1, S2 in unstacked), "the monotonicity claim holds here"
    print("X, Z: every path; Y: " + "; ".join(f"node {u} unstacked fruitless with the stack {''.join(S1)}, then {''.join(S2)}" for u, S1, S2 in unstacked))
    for n in range(2, 8):
        found = 0
        for G, s, t, k in random_instances(n, 10_000):
            if s == t:
                continue
            got = list(bcdfs(G, s, t, k, kick_start_fix=True))
            assert got == list(bsdfs_trivial(G, s, t, k)), f"a missed or misplaced path: {s=} {t=} {k=} edges={sorted(G.edges)}"
            found += len(got)
        print(f"n={n}: all {found:,} paths found")


if __name__ == "__main__":
    main()
