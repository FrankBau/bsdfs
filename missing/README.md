# Missing paths

`missing.cpp` counts the simple s-t paths with at most k edges that BC-DFS and JOIN miss on random digraphs with 5 to 10 nodes, running
the public C++ code of both algorithms unchanged.

| File | Contents |
| --- | --- |
| `JOIN/` | submodule: github.com/zhengminlai/JOIN at commit 5a6a868, named as the source code of JOIN in arXiv:2012.11128; it contains BC-DFS (`calculate_st_k_paths_baseline`) and JOIN (`calculate_st_k_paths_join`) |
| `missing.cpp` | the driver: draws the instances, calls BC-DFS and JOIN as their `main.cpp` does, and compares their paths with those of BS-DFS |
| `graph_x.cpp` | graph X of the paper, built in, given to their BC-DFS and JOIN in the same way: their BC-DFS misses the path (A E B C D F) |
| `instances.h` | the instances, from an explicit generator (SplitMix64): n = 5..10, m uniform in 1..n(n-1), the edges in the order drawn, s ≠ t uniform, k uniform in 2..n-1, and, as in the paper's other experiments, the pair drawn again while the distance from s to t exceeds k |
| `bsdfs.h` | the reference: BS-DFS, ported from `../bsdfs.py`, and checked on every instance against a depth-limited DFS |
| `bcdfs.h` | BC-DFS as published, ported from `../bcdfs.py` |
| `check.py` | draws the instances of a run again in Python and checks that `../bsdfs.py` and `../bcdfs.py` output the same paths as the two ports |
| `results/` | the runs |

## Build

    git submodule update --init

With GCC or Clang:

    g++ -std=c++17 -O2 -I JOIN/JOIN/src -o missing missing.cpp JOIN/JOIN/src/Graph.cpp JOIN/JOIN/src/GraphMap.cpp JOIN/JOIN/src/StPathEnum.cpp JOIN/JOIN/src/util.cpp

With MSVC, the compiler of their project files, in a Developer Command Prompt:

    cl /std:c++17 /O2 /EHsc /I JOIN\JOIN\src missing.cpp JOIN\JOIN\src\Graph.cpp JOIN\JOIN\src\GraphMap.cpp JOIN\JOIN\src\StPathEnum.cpp JOIN\JOIN\src\util.cpp

`graph_x.cpp` builds the same way, with `graph_x` in place of `missing`.

## Run

In this folder, without options; the settings are constants in `missing.cpp`:

    ./missing
    python check.py results/<date>_<time>_missing-<compiler>

`missing` takes about an hour, and writes `results/<date>_<time>_missing-<compiler>/`:

- `summary.md`: the settings, the counts per n, and the smallest instance for each combination of algorithms that miss paths on it;
- `instances.csv`: one row per instance on which an algorithm misses a path, or outputs a wrong or a repeated one;
- `sample.csv`: the first 1,000 instances per n, for `check.py`;
- `examples/`: the smallest instances as edge files, which their `main.cpp` reads.

`graph_x` prints the paths of graph X that their BC-DFS and JOIN output, and exits with 1 if their BC-DFS does not miss (A E B C D F). In our
GCC 16 and MSVC 19.50 builds, JOIN finds all three paths of X.

JOIN's results depend on the C++ standard library: JOIN adds the arcs of its two virtual nodes while iterating over an `unordered_set`, whose
order the standard leaves open, and the order of these arcs decides which paths it misses. So the counts of JOIN differ between MSVC and
GCC builds; the other counts are the same.
