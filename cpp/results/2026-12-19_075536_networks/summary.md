# 2026-12-19_075536_networks

    python export_networks.py DIR
    bench DIR/plan.txt cpp.csv
    python compare.py results/2026-12-19_075536_networks

GCC 16.2.0 (MSYS2 UCRT64) `-O2 -static`, Intel(R) Core(TM) i7-14700K, Windows 11, `bench` pinned to one performance core; 202 s.

Instances: the first 5 pairs per k of the run 2026-12-30_183127_networks of `networks.py` on CS, CD, G0, CY and R0. The Python times are that run's: one
measurement, 8 networks in parallel. The C++ times are the minimum of up to 3 passes; they were measured before that run, on the same pairs.

On all 320 pairs both ports output the same paths in the same order, and as many as the Python run.

C++ is 41 times (BS-DFS) and 35 times (FLASHLIGHT) as fast as Python. The speed-up of BS-DFS over FLASHLIGHT is greater in C++ on each of the five
networks, 2.6 instead of 2.2 over all pairs; on CY, BS-DFS is slower in both languages. On R0 the median run of BS-DFS takes about a microsecond in
C++, too short for exact times.

| instances of | number | C++ over Python: BS-DFS | C++ over Python: FLASHLIGHT | speed-up in Python | speed-up in C++ |
| --- | ---: | ---: | ---: | ---: | ---: |
| CS | 65 | 30.6 | 29.0 | 4.91 | 5.18 |
| CD | 65 | 32.2 | 29.6 | 4.12 | 4.48 |
| G0 | 60 | 34.6 | 32.0 | 2.33 | 2.52 |
| CY | 65 | 43.2 | 32.6 | 0.66 | 0.87 |
| R0 | 65 | 78.1 | 60.3 | 1.70 | 2.21 |
| all | 320 | 41.0 | 35.3 | 2.21 | 2.57 |
