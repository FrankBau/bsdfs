# Missing paths

`missing.cpp` counts the simple s-t paths with at most k edges that BC-DFS and JOIN miss on random digraphs with 5 to 10 nodes, running
the public C++ code of both algorithms unchanged. `missing_paths.py` counts them on the instances of the experiment on random graphs
(`../synth.py`).

| File | Contents |
| --- | --- |
| `JOIN/` | submodule: github.com/zhengminlai/JOIN at commit 5a6a868, named as the source code of JOIN in arXiv:2012.11128; it contains BC-DFS (`calculate_st_k_paths_baseline`) and JOIN (`calculate_st_k_paths_join`) |
| `missing.cpp` | the driver: draws the instances, calls BC-DFS and JOIN as their `main.cpp` does, and compares their paths with those of BS-DFS |
| `graph_x.cpp` | graph X of the paper, built in, given to their BC-DFS and JOIN in the same way: their BC-DFS misses the path (A E B C D F) |
| `diamonds.cpp` | the diamond digraphs D_d, built in, given to their JOIN in the same way: for its only output, (s, t), JOIN computes 2^d + 1 halves |
| `fish.cpp` | the fish digraphs F_d, built in, given to their JOIN in the same way: for its only output, (s, u, t), JOIN computes 2^d + 1 halves on each side and joins 4^d pairs of them |
| `instances.h` | the instances, from an explicit generator (SplitMix64): n = 5..10, m uniform in 1..n(n-1), the edges in the order drawn, s ≠ t uniform, k uniform in 2..n-1, and, as in the paper's other experiments, the pair drawn again while the distance from s to t exceeds k |
| `bsdfs.h` | the reference: BS-DFS, ported from `../bsdfs.py`, and checked on every instance against a depth-limited DFS |
| `bcdfs.h` | BC-DFS as published, ported from `../bcdfs.py` |
| `check.py` | draws the instances of a run again in Python and checks that `../bsdfs.py` and `../bcdfs.py` output the same paths as the two ports |
| `missing_paths.py` | the missed paths on the complete instances (fewer than 100,000 paths) of the run `../results/2026-12-12_130751_synth` of `../synth.py`, on all six models: BS-DFS (`../bsdfs.py`) as the reference, BC-DFS as published (`../bcdfs.py`), and their BC-DFS and JOIN by `their_paths`; as a check of `their_paths`, also their `main.cpp` itself, built as `their_main` |
| `their_paths.cpp` | for `missing_paths.py`: calls their BC-DFS and JOIN as their `main.cpp` calls JOIN, on every query of a file on one graph, and writes their paths |
| `results/` | the runs |

## Build

    git submodule update --init

With GCC or Clang:

    g++ -std=c++17 -O2 -I JOIN/JOIN/src -o missing missing.cpp JOIN/JOIN/src/Graph.cpp JOIN/JOIN/src/GraphMap.cpp JOIN/JOIN/src/StPathEnum.cpp JOIN/JOIN/src/util.cpp

With MSVC, the compiler of their project files, in a Developer Command Prompt:

    cl /std:c++17 /O2 /EHsc /I JOIN\JOIN\src missing.cpp JOIN\JOIN\src\Graph.cpp JOIN\JOIN\src\GraphMap.cpp JOIN\JOIN\src\StPathEnum.cpp JOIN\JOIN\src\util.cpp

`graph_x.cpp`, `diamonds.cpp`, `fish.cpp` and `their_paths.cpp` build the same way, with `graph_x`, `diamonds`, `fish` or `their_paths` in
place of `missing`; their `main.cpp` builds as `their_main`, with `-o their_main JOIN/JOIN/src/main.cpp` in place of `-o missing missing.cpp`.

## Run

In this folder, without options; the settings are constants in `missing.cpp` and `missing_paths.py`:

    ./missing
    python check.py results/<date>_<time>_missing-<compiler>
    python missing_paths.py

`missing` takes about an hour, and writes `results/<date>_<time>_missing-<compiler>/`:

- `summary.md`: the settings, the counts per n, and the smallest instance for each combination of algorithms that miss paths on it;
- `instances.csv`: one row per instance on which an algorithm misses a path, or outputs a wrong or a repeated one;
- `sample.csv`: the first 1,000 instances per n, for `check.py`;
- `examples/`: the smallest instances as edge files, which their `main.cpp` reads.

`missing_paths.py` needs `their_paths` and `their_main` in this folder. It takes about 15 minutes with 12 worker processes on an i7-14700K, and writes
`results/<date>_<time>_synth-<compiler>/`:

- `summary.md`: the settings, and the instances on which each algorithm misses paths, and the paths it misses: per model, on the instances
  with at least 15,000 paths, per model and n, and per model, n and k;
- `instances.csv`: one row per instance, with the paths each algorithm misses, outputs wrongly, or outputs more than once.

Their `main.cpp` reads its queries from a file in `D:\Work\PathEnumeration\queries\`, a folder named in its code (elsewhere than on
Windows, the start of a file name). `missing_paths.py` creates the folder if it is missing, and removes the files and the folders it created.

`graph_x` prints the paths of graph X that their BC-DFS and JOIN output, and exits with 1 if their BC-DFS does not miss (A E B C D F). In our
GCC 16 and MSVC 19.50 builds, JOIN finds all three paths of X.

`diamonds` gives their JOIN the diamond digraphs D_1 .. D_20 with k = 4d, and prints the halves that JOIN computes, as it reports them,
and the times of JOIN and of BS-DFS (`bsdfs.h`). It exits with 1 unless JOIN outputs (s, t) alone after 2^d + 1 left and 2 right halves,
and BS-DFS outputs (s, t) alone. On D_20, JOIN keeps 1,048,577 halves: about 3 s and 200 MB, against microseconds for BS-DFS. So the
running time of JOIN is not polynomial in the number of its outputs. This agrees with the bounds stated for JOIN, O(k m alpha) time and
O(alpha) space: alpha counts the s-t paths of length at most k that may repeat vertices, and D_d has 2^d + 1 of them.

`fish` gives their JOIN the fish digraphs F_1 .. F_12: a ring of 2d diamonds through a node u, and the arcs (s, u) and (u, t), with
k = 4d + 2. The only simple s-t path is (s, u, t), but walks around the ring make the node v opposite u a middle vertex. `fish` exits with 1
unless the middle vertices of JOIN are u and v, JOIN outputs (s, u, t) alone after 2^d + 1 left and 2^d + 1 right halves, and BS-DFS outputs
(s, u, t) alone. JOIN joins the 4^d pairs of halves at v, each of which passes through u twice: on F_12 about 20 s (GCC) or 25 s (MSVC),
against microseconds for BS-DFS. F_d has 4^d + 1 s-t paths of length at most k that may repeat vertices, so this agrees with the stated
bounds as well.

JOIN's results depend on the C++ standard library: JOIN adds the arcs of its two virtual nodes while iterating over an `unordered_set`, whose
order the standard leaves open, and the order of these arcs decides which paths it misses. So the counts of JOIN differ between MSVC and
GCC builds; the other counts are the same. JOIN also drops repeated paths itself: its join step appends a joined path only if it is not
in a hash set of the paths joined before (`JOIN/JOIN/src/Path.h`), so `missing` and `missing_paths.py` find no repeated paths of JOIN by construction.
