# Paths missed by BC-DFS and JOIN

- Run: `missing` (missing.cpp), built with MSVC 1950, started 2026-12-18 12:33:21, 4,103 s.
- Versions: code 416a92c-dirty, JOIN submodule 5a6a868.
- Instances: n = 5..10, 100,000 per n, seed 20261218; m uniform in 1..n(n-1), the edges in the order drawn; s != t uniform, k uniform in 2..n-1, and the pair drawn again while the distance from s to t exceeds k (instances.h).
- Reference: BS-DFS (bsdfs.h), equal to the depth-limited DFS on every instance.
- Columns: instances with a missed path / missed paths.

| n | instances | with paths | paths | published BC-DFS | their BC-DFS | their JOIN |
|---|---|---|---|---|---|---|
| 5 | 100,000 | 100,000 | 338,394 | 575 / 575 | 0 / 0 | 0 / 0 |
| 6 | 100,000 | 100,000 | 809,083 | 2,475 / 3,573 | 169 / 169 | 0 / 0 |
| 7 | 100,000 | 100,000 | 2,577,434 | 6,661 / 17,853 | 1,114 / 1,538 | 0 / 0 |
| 8 | 100,000 | 100,000 | 10,564,564 | 12,262 / 78,411 | 3,414 / 8,239 | 1 / 1 |
| 9 | 100,000 | 100,000 | 54,993,006 | 18,687 / 370,331 | 7,287 / 39,425 | 71 / 120 |
| 10 | 100,000 | 100,000 | 331,069,942 | 24,234 / 1,899,268 | 11,973 / 191,084 | 256 / 883 |
| all | 600,000 | 600,000 | 400,352,423 | 64,894 / 2,370,011 | 23,957 / 240,455 | 328 / 1,004 |

Wrong paths (not simple s-t paths with at most k edges) and repeated ones: published BC-DFS 0 and 0; their BC-DFS 0 and 0; their JOIN 0 and 0.

## The smallest instances, by the enumerators that miss paths on them

Smallest by n, then m, then k. Each is draw(n, i) of instances.h, and examples/<name>.txt holds its edges as their main.cpp reads them.

### published

draw(5, 37082): n = 5, m = 7, s = 2, t = 3, k = 4, 2 paths.

Edges in order: 4 0, 0 1, 3 2, 2 1, 1 0, 2 4, 1 3.

- published BC-DFS misses 1: (2 4 0 1 3)

### bcdfs

draw(7, 67748): n = 7, m = 23, s = 4, t = 2, k = 6, 16 paths.

Edges in order: 4 2, 2 4, 5 1, 5 3, 6 5, 4 3, 1 2, 0 2, 5 4, 0 1, 0 4, 6 3, 3 4, 2 3, 1 3, 4 0, 4 6, 3 6, 5 6, 2 5, 0 6, 6 0, 4 5.

- their BC-DFS misses 1: (4 5 1 3 6 0 2)

### published+bcdfs

draw(6, 50340): n = 6, m = 11, s = 0, t = 5, k = 5, 3 paths.

Edges in order: 5 4, 4 0, 2 3, 4 3, 0 4, 1 2, 1 0, 3 4, 4 5, 0 5, 0 1.

- published BC-DFS misses 1: (0 1 2 3 4 5)
- their BC-DFS misses 1: (0 1 2 3 4 5)

### join

draw(9, 13371): n = 9, m = 19, s = 1, t = 3, k = 8, 12 paths.

Edges in order: 5 8, 3 8, 0 4, 6 7, 3 2, 0 8, 2 5, 8 0, 7 8, 8 4, 4 2, 2 8, 3 5, 1 8, 4 5, 2 3, 1 6, 6 0, 5 2.

- their JOIN misses 1: (1 6 7 8 0 4 5 2 3)

### published+join

draw(9, 99971): n = 9, m = 27, s = 4, t = 1, k = 8, 52 paths.

Edges in order: 0 2, 1 7, 8 5, 4 0, 8 7, 0 1, 7 4, 4 2, 7 8, 7 1, 3 4, 6 5, 7 6, 6 0, 3 7, 0 6, 6 4, 2 3, 6 3, 3 8, 2 6, 5 2, 4 6, 7 0, 0 5, 0 3, 5 8.

- published BC-DFS misses 1: (4 2 3 8 7 6 0 1)
- their JOIN misses 2: (4 0 6 5 2 3 8 7 1) (4 6 0 5 2 3 8 7 1)

### published+bcdfs+join

draw(8, 2908): n = 8, m = 24, s = 5, t = 4, k = 7, 18 paths.

Edges in order: 2 0, 2 1, 7 6, 7 2, 3 0, 4 0, 5 3, 2 7, 1 5, 5 7, 4 6, 1 0, 3 6, 7 5, 1 3, 5 2, 0 2, 0 1, 0 7, 3 4, 0 4, 5 1, 6 7, 4 3.

- published BC-DFS misses 8: (5 1 3 6 7 2 0 4) (5 2 0 1 3 4) (5 3 6 7 2 0 4) (5 3 6 7 2 1 0 4) (5 7 2 0 1 3 4) (5 7 2 1 0 4) (5 7 2 1 3 0 4) (5 7 2 1 3 4)
- their BC-DFS misses 4: (5 1 3 6 7 2 0 4) (5 3 6 7 2 0 4) (5 3 6 7 2 1 0 4) (5 7 2 0 1 3 4)
- their JOIN misses 1: (5 1 3 6 7 2 0 4)
