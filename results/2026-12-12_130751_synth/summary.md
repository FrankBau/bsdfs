# 2026-12-12_130751_synth

`python synth.py`

Started 2026-12-12 13:07:51; Python 3.14.5, NumPy 2.4.6, NetworkX 3.7, git defd880, Intel(R) Core(TM) i7-14700K, Windows-11-10.0.26300-SP0; 8 worker processes, pinned to logical CPUs 0 2 4 6 8 10 12 14; the graphs built on 16 17 18 19 20 21 22 23 24 25 26 27.

n = 100000, 10000, 1000 (Kleinberg: sides 316, 100, 32), 50 graphs per n, k = 3..15, one pair per graph and k, at most 100,000 paths per run, the minimum of 3 timing passes.

- gnp_d10: 1,950 instances, 104,439,239 paths, 976 stopped at 100,000; 45363 s
- gnp_d4: 1,950 instances, 22,283,518 paths, 141 stopped at 100,000; 8026 s
- gnp_d30: 1,950 instances, 145,584,365 paths, 1,406 stopped at 100,000; 19961 s
- watts_strogatz_n: 1,950 instances, 47,454,198 paths, 383 stopped at 100,000; 5138 s
- barabasi_albert_n: 1,950 instances, 86,029,013 paths, 785 stopped at 100,000; 15129 s
- kleinberg_n: 1,950 instances, 15,696,933 paths, 84 stopped at 100,000; 3761 s

Finished 2026-12-13 16:10:49.
