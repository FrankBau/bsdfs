# 2026-12-05_073922_synth-st

```
"C:\Program Files\Python314\python.exe" synth.py scaling
```

Started 2026-12-05 07:39:22, Python 3.14.5, NetworkX 3.7, NumPy 2.4.6, git 629d0d5, Intel(R) Core(TM) i7-14700K; 8 jobs, pinned to logical CPUs 0 2 4 6 8 10 12 14; the launcher on 16 17 18 19 20 21 22 23 24 25 26 27; at most 100,000 outputs per instance, the minimum of 3 timing passes with the garbage collector off, one per round over the family (time_1, time_2, ... in the CSV; the algorithms in reverse order in every second round); the algorithms on digraph.Digraph, their steps (digraph.Counting) counted in the correctness pass; s-t paths, one pair per graph and k by Peng's pair rule, the draws restarted for every k (columns s, t, dist, draws). The algorithms:

```
"simple_search":  lambda G, s, t, k: simple_search(G, s, t, k),
"bsdfs": lambda G, s, t, k: bsdfs(G, s, t, k, init=True),
```

The families:

```
"gnp_d10": lambda: gnp_family(n_values=(100_000, 10_000, 1_000), d=10, k_values=range(3, 16), seeds=range(50)),
"gnp_d4": lambda: gnp_family(n_values=(100_000, 10_000, 1_000), d=4, k_values=range(3, 16), seeds=range(50)),
"gnp_d30": lambda: gnp_family(n_values=(100_000, 10_000, 1_000), d=30, k_values=range(3, 16), seeds=range(50)),
"watts_strogatz_n": lambda: watts_strogatz_family(n_values=(100_000, 10_000, 1_000), k_values=range(3, 16), seeds=range(1, 51)),
"barabasi_albert_n": lambda: barabasi_albert_family(n_values=(100_000, 10_000, 1_000), k_values=range(3, 16), seeds=range(1, 51)),
"kleinberg_n": lambda: kleinberg_family(side_values=(100, 32), k_values=range(3, 16), seeds=range(1, 51)),  # n = 10,000 and 1,024
```

- gnp_d10: 1,950 instances, 104,439,239 outputs, 976 cut off at the limit of 100,000; 45375 s
- gnp_d4: 1,950 instances, 22,283,518 outputs, 141 cut off at the limit of 100,000; 8040 s
- gnp_d30: 1,950 instances, 145,584,365 outputs, 1,406 cut off at the limit of 100,000; 19723 s
- watts_strogatz_n: 1,950 instances, 47,454,198 outputs, 383 cut off at the limit of 100,000; 5213 s
- barabasi_albert_n: 1,950 instances, 86,029,013 outputs, 785 cut off at the limit of 100,000; 15200 s
- kleinberg_n: 1,300 instances, 15,461,067 outputs, 90 cut off at the limit of 100,000; 3346 s

Finished 2026-12-06 10:34:19.

Note added 2026-12-07: kleinberg_n.csv of this run was removed. Its graphs came from NetworkX 3.7's navigable_small_world_graph, which draws about half of the long-range contacts off by one; the Kleinberg results of the paper are those of 2026-12-06_220834_synth-st (navigable_small_world_graph.py).
