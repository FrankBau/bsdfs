# 2026-12-19_075257_synth

    python export_synth.py DIR
    bench DIR/plan.txt cpp.csv
    python compare.py results/2026-12-19_075257_synth

GCC 16.2.0 (MSYS2 UCRT64) `-O2 -static`, Intel(R) Core(TM) i7-14700K, Windows 11, `bench` pinned to one performance core; 149 s.

Instances: one graph per model and n of the run 2026-12-12_130751_synth of `synth.py` (seed 0 for G(n, p), seed 1 for the others) at all its k, with
that run's s and t. The Python times are that run's: the minimum of 3 passes, 8 processes in parallel. The C++ times are the minimum of up to 3
passes.

On all 234 instances both ports output the same paths in the same order, and as many as the Python run.

C++ is 33 times (BS-DFS) and 40 times (FLASHLIGHT) as fast as Python. The speed-up of BS-DFS over FLASHLIGHT is smaller in C++ on every model,
4.2 instead of 5.1 over all instances, and it is above 1 in every row of the table.

| instances of | number | C++ over Python: BS-DFS | C++ over Python: FLASHLIGHT | speed-up in Python | speed-up in C++ |
| --- | ---: | ---: | ---: | ---: | ---: |
| gnp_d4 | 39 | 33.7 | 41.8 | 5.37 | 4.33 |
| gnp_d10 | 39 | 30.9 | 37.9 | 10.10 | 8.25 |
| gnp_d30 | 39 | 30.9 | 38.9 | 5.60 | 4.45 |
| watts_strogatz_n | 39 | 35.0 | 37.9 | 4.49 | 4.15 |
| barabasi_albert_n | 39 | 36.6 | 42.8 | 3.96 | 3.38 |
| kleinberg_n | 39 | 33.7 | 41.4 | 3.23 | 2.63 |
| gnp_d4, n=1000 | 13 | 41.8 | 54.8 | 4.20 | 3.20 |
| gnp_d4, n=10000 | 13 | 32.9 | 40.9 | 6.20 | 4.99 |
| gnp_d4, n=100000 | 13 | 27.9 | 32.7 | 5.96 | 5.09 |
| gnp_d10, n=1000 | 13 | 36.2 | 54.9 | 3.73 | 2.46 |
| gnp_d10, n=10000 | 13 | 27.8 | 32.3 | 11.53 | 9.91 |
| gnp_d10, n=100000 | 13 | 29.5 | 30.6 | 23.90 | 23.01 |
| gnp_d30, n=1000 | 13 | 34.2 | 43.4 | 1.52 | 1.20 |
| gnp_d30, n=10000 | 13 | 29.2 | 38.7 | 6.74 | 5.09 |
| gnp_d30, n=100000 | 13 | 29.6 | 34.9 | 17.10 | 14.49 |
| watts_strogatz_n, n=1000 | 13 | 46.4 | 54.8 | 3.56 | 3.02 |
| watts_strogatz_n, n=10000 | 13 | 33.7 | 34.5 | 5.51 | 5.40 |
| watts_strogatz_n, n=100000 | 13 | 27.5 | 28.9 | 4.60 | 4.38 |
| barabasi_albert_n, n=1000 | 13 | 42.4 | 53.0 | 2.37 | 1.90 |
| barabasi_albert_n, n=10000 | 13 | 35.7 | 43.3 | 4.69 | 3.87 |
| barabasi_albert_n, n=100000 | 13 | 32.4 | 34.3 | 5.57 | 5.27 |
| kleinberg_n, side=32 | 13 | 43.7 | 57.5 | 3.53 | 2.68 |
| kleinberg_n, side=100 | 13 | 36.0 | 46.3 | 4.60 | 3.57 |
| kleinberg_n, side=316 | 13 | 24.5 | 26.7 | 2.07 | 1.90 |
| all | 234 | 33.4 | 40.1 | 5.09 | 4.25 |
