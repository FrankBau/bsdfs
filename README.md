# BS-DFS: Bounded-Scope Depth-First Search

The code, checks and experimental results of the paper

> Frank Bauernöppel and Jörg-Rüdiger Sack: *Bounded-Scope Depth-First Search (BS-DFS) — Enumerating Length-Bounded Simple s-t Paths in Directed Graphs using Edge-Consistent Barriers.*
> Revised version, submitted to the Journal of Graph Algorithms and Applications (JGAA), 2026.

`bsdfs(G, s, t, k)` enumerates all simple paths from `s` to `t` with at most `k` edges in a directed graph `G`, with delay O(k(n+m)) between
consecutive outputs; `bsdfs(G, s, s, k)` enumerates the simple cycles through `s` with at most `k` edges.

```python
import networkx as nx
from bsdfs import bsdfs

G = nx.DiGraph([(0, 1), (1, 2), (0, 2), (2, 0)])
print(list(bsdfs(G, 0, 2, 2)))  # [[0, 1, 2], [0, 2]]
print(list(bsdfs(G, 0, 0, 3)))  # [[0, 1, 2, 0], [0, 2, 0]]
```

`G` can be a NetworkX `DiGraph` or any object with `G.succ[v]` and `G.pred[v]`, such as the compact `Digraph` of `digraph.py`. The algorithms
need only the Python standard library.

## Requirements

Python 3.12 or later, and for the checks and experiments the packages in `requirements.txt`:

    pip install -r requirements.txt

The paper's runs used Python 3.14.5 on Windows 11 (Intel Core i7-14700K), NetworkX 3.7, NumPy 2.4.6, pandas 3.0.5, matplotlib 3.11.0 and psutil
7.2.2.

## Files

| File | Contents |
| --- | --- |
| `bsdfs.py` | BS-DFS, the tight scheme, with the initial reverse BFS from `t` and the cut of the cascades |
| `bsdfs_loose.py`, `bsdfs_lazy.py` | the loose and the lazy scheme |
| `bsdfs_trivial.py` | the trivial scheme, a depth-limited DFS: the reference of all self-checks, itself checked against NetworkX |
| `flashlight.py` | FLASHLIGHT, our name for Algorithm 1 of Rizzi, Sacomoto and Sagot (IWOCA 2014), for unweighted digraphs: the algorithm of the comparison |
| `bcdfs.py` | BC-DFS of Peng et al. (VLDB Journal 2021), translated from their pseudocode, and its counterexamples |
| `delay_counts.py` | the counts of the delay analysis in every interval; the gate traps |
| `loose_breaker.py` | the graph family on which the loose and the lazy scheme lose the O(k(n+m)) delay |
| `digraph.py` | the compact digraph and the table of the 20 real-world networks; reads them from `$DATAPATH` |
| `download_networks.py` | downloads the 20 networks from KONECT and SNAP into `$DATAPATH/networks` |
| `navigable_small_world_graph.py` | Kleinberg's navigable small world, as NetworkX builds it but with NumPy and without NetworkX 3.7's off-by-one |
| `harness.py` | what the two experiments share: the distance test of the pair rule, pinning to cores, versions |
| `networks.py`, `synth.py` | the experiments on the real-world networks and on the random graphs |
| `plot_networks.py`, `plot_synth.py` | the paper's two figures of the experiments |
| `results/` | the runs of the paper: their records, a `summary.md` and the figure drawn from them each |
| `missing/` | the paths that BC-DFS and JOIN miss, counted with their public C++ code (a submodule) on random digraphs; graph X of the paper and the diamond digraphs given to that code; see `missing/README.md` |
| `docs/` | the project page, https://frankbau.github.io/bsdfs/ |

## Checking the claims

Each file runs as a script; an assertion stops it if a claim fails.

| Command | Checks | Time |
| --- | --- | --- |
| `python bsdfs_trivial.py` | the trivial scheme against NetworkX on 60,000 random digraphs (n = 2..7) | 5 s |
| `python bsdfs.py` | BS-DFS against the trivial scheme on the same digraphs: the same outputs in the same order | 3 s |
| `python flashlight.py` | FLASHLIGHT against the trivial scheme | 4 s |
| `python bsdfs_loose.py`, `python bsdfs_lazy.py` | the loose and the lazy scheme against the trivial scheme | 3 s each |
| `python digraph.py` | BS-DFS and FLASHLIGHT on `Digraph` copies of the random digraphs | 5 s |
| `python bcdfs.py` | BC-DFS: the execution traces of the graphs X and Y in the paper's appendix, the missed path on X (and on a graph Z), the monotonicity violation on Y, and on random digraphs no wrong path but missed ones; with the kick-start fix (`kick_start_fix=True`: bar[u] := k + 1 before the update of a fruitful return), every path, but still the monotonicity violation on Y | 6 s |
| `python delay_counts.py` | in every interval: at most two entries and two visits of a node per depth, at most 2k scans of an edge (20,000 random digraphs, the initial BFS counted in the first interval); the gate traps, on which the entries of a node and the scans of an edge in one interval approach 2k | 1.5 min |
| `python loose_breaker.py` | on the family G_k, the loose and the lazy scheme reach the lower bound of the appendix, Ω(k²(n+m)) successor scans between the two outputs, while the tight scheme stays within its bound | 1 s |
| `python navigable_small_world_graph.py` | the Kleinberg generator: identical to NetworkX's with `offbyone=True`, and fitting the model's probabilities without it | 11 s |

## Reproducing the experiments

1. **Data.** Set the environment variable `DATAPATH` to a folder for the networks (about 8 GB) and download them:

       python download_networks.py

   This puts the KONECT networks at `$DATAPATH/networks/<name>/out.<name>` and the SNAP networks at `$DATAPATH/networks/<name>.txt.gz`. The
   first load of a network writes a cache to `$DATAPATH/csr/<name>.npz`. `digraph.py` lists the files and checks n and m against Table 1.

2. **Runs.** Both experiments run without options; their settings are constants at the top of each script:

       python networks.py      # 20 networks, k = 3..15, 250 pairs per network and k: about 46 h
       python synth.py         # 4 models, n = 10^3..10^5, 50 graphs per n, k = 3..15: about 27 h

   The times are for 8 processes in parallel on an i7-14700K, each pinned to a performance core with its sibling thread idle. On Windows the
   scripts find the performance cores themselves (`harness.p_cores`); elsewhere they use every logical CPU, which can make the times noisier.
   Each run writes a new folder `results/<date>_<time>_networks` or `results/<date>_<time>_synth` with one CSV per network or model (the columns
   are described in the scripts) and a `summary.md`.

3. **Figures.**

       python plot_networks.py DIR      # DIR/fig_networks.pdf and .png, DIR a run of networks.py
       python plot_synth.py DIR         # DIR/fig_synth.pdf and .png, DIR a run of synth.py

   Each draws the figure of one run into that run's folder; a model missing from a run of `synth.py` leaves its panel empty.

The run of `synth.py` in `results/` was made with the present code. The run of `networks.py` was made with an earlier version, which had
options for other experiments (its `summary.md` names the command), and whose BS-DFS returned from the initial call right after its loop,
without the barrier write and the cascade at s: work after the last path, which a capped run never reaches. The present `networks.py` runs
the same experiment without options, and was checked to draw the same pairs and to find the same numbers of paths.

`flashlight.py` was called `simple_search.py` when these runs were made: in the run of `synth.py`, FLASHLIGHT's records carry that name in
the column `algo`, which `plot_synth.py` reads as well.

## Earlier versions

The tag `v2` holds the code of the first JGAA submission (arXiv:2607.14745) and of the preprint arXiv:2512.08392, among it CYCLE_SEARCH of
Gupta and Suzumura and the experiments of that version.

## License

BSD 3-Clause, see `LICENSE`. The BC-DFS algorithm is due to Peng et al.; `bcdfs.py` is our translation of their pseudocode. The submodule
`missing/JOIN` is not part of this repository and not covered by this license.
