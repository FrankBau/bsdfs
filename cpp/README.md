# Both algorithms in C++

The paper's experiments run BS-DFS and FLASHLIGHT in Python. Here both are ported to C++ and timed on a sample of the same instances, to see
whether their comparison depends on the language. This check is not part of the paper. C++ is 33 to 41 times as fast, and the speed-up of BS-DFS
over FLASHLIGHT stays in the same range (geometric means):

| | instances | speed-up in Python | speed-up in C++ |
| --- | ---: | ---: | ---: |
| random graphs: one graph per model and n, k = 3..15 | 234 | 5.1 | 4.2 |
| five of the networks: 5 pairs per network and k | 320 | 2.2 | 2.6 |

| File | Contents |
| --- | --- |
| `bench.cpp` | the ports of `../bsdfs.py` and `../flashlight.py`, and the timing |
| `export_synth.py`, `export_networks.py` | write the sampled instances of `../synth.py` and `../networks.py` for `bench.cpp`, with the Python times of the runs in `../results/` |
| `compare.py` | the comparison by model or network, from the times of a run |
| `results/` | the two runs: their times (`cpp.csv`) and a `summary.md` each |

## Run

    g++ -std=c++17 -O2 -o bench bench.cpp
    python export_synth.py DIR          # or export_networks.py, which reads the networks from $DATAPATH
    ./bench DIR/plan.txt DIR/cpp.csv    # about 3 minutes
    python compare.py DIR

`bench` checks on every instance that both ports output the same paths in the same order (by a hash), and as many as the Python run.
