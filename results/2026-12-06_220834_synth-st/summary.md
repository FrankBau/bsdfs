# 2026-12-06_220834_synth-st

```
"C:\Program Files\Python314\python.exe" synth.py kleinberg_n
```

Started 2026-12-06 22:08:34, Python 3.14.5, NetworkX 3.7, NumPy 2.4.6, git b09dffd, Intel(R) Core(TM) i7-14700K; 8 jobs, pinned to logical CPUs 0 2 4 6 8 10 12 14; the launcher on 16 17 18 19 20 21 22 23 24 25 26 27; at most 100,000 outputs per instance, the minimum of 3 timing passes with the garbage collector off, one per round over the family (time_1, time_2, ... in the CSV; the algorithms in reverse order in every second round); the algorithms on digraph.Digraph, their steps (digraph.Counting) counted in the correctness pass; s-t paths, one pair per graph and k by Peng's pair rule, the draws restarted for every k (columns s, t, dist, draws). The algorithms:

```
"simple_search":  lambda G, s, t, k: simple_search(G, s, t, k),
"bsdfs": lambda G, s, t, k: bsdfs(G, s, t, k, init=True),
```

The families:

```
"kleinberg_n": lambda: kleinberg_family(side_values=(316, 100, 32), k_values=range(3, 16), seeds=range(1, 51)),  # n = 99,856, 10,000 and 1,024
```

- kleinberg_n: 1,950 instances, 15,696,933 outputs, 84 cut off at the limit of 100,000; 4461 s

Finished 2026-12-06 23:22:55.
