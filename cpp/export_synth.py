"""Write a sample of the instances of the experiment on random graphs (../synth.py) for bench.cpp: one graph per model and n, all its k.

    python export_synth.py DIR        writes DIR/plan.txt and the graphs, about 60 MB, in about a minute

Each graph is drawn again from its seed as synth.py draws it, the nodes numbered 0, 1, ... in the graph's node order. plan.txt lists the graphs
(compressed sparse rows, see bench.cpp) and, per graph, its instances in RUN: name, model, k, s, t, the number of paths, and the Python times
of BS-DFS and FLASHLIGHT in seconds.
"""

import csv
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(1, str(HERE.parent))  # digraph.py and navigable_small_world_graph.py

import networkx as nx
import numpy as np

from digraph import csr
from navigable_small_world_graph import navigable_small_world_graph

RUN = HERE.parent / "results" / "2026-12-12_130751_synth"
MODELS = {  # synth.py's models: the seed of the sampled graphs, the sizes, the prefix of the instances' names, the graph of a size
    "gnp_d4": (0, (1_000, 10_000, 100_000), "gnp/d=4/n=", lambda n, rng: nx.fast_gnp_random_graph(n, 4 / n, seed=rng, directed=True)),
    "gnp_d10": (0, (1_000, 10_000, 100_000), "gnp/d=10/n=", lambda n, rng: nx.fast_gnp_random_graph(n, 10 / n, seed=rng, directed=True)),
    "gnp_d30": (0, (1_000, 10_000, 100_000), "gnp/d=30/n=", lambda n, rng: nx.fast_gnp_random_graph(n, 30 / n, seed=rng, directed=True)),
    "watts_strogatz_n": (1, (1_000, 10_000, 100_000), "watts_strogatz/n=", lambda n, rng: nx.DiGraph(nx.watts_strogatz_graph(n, 6, 0.2, seed=rng))),
    "barabasi_albert_n": (1, (1_000, 10_000, 100_000), "barabasi_albert/n=", lambda n, rng: nx.DiGraph(nx.barabasi_albert_graph(n, 2, seed=rng))),
    "kleinberg_n": (1, (32, 100, 316), "kleinberg/side=", lambda side, rng: navigable_small_world_graph(side, 1, 1, 2, seed=rng)),
}


def main():
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "plan.txt", "w") as plan:
        for model, (seed, sizes, prefix, draw) in MODELS.items():
            runs = {}  # instance name: {algorithm: its row}
            with open(RUN / f"{model}.csv", newline="") as f:
                for r in csv.DictReader(f):
                    runs.setdefault(r["instance"], {})[r["algo"]] = r
            for size in sizes:
                G = draw(size, random.Random(seed))
                index = {v: i for i, v in enumerate(G)}
                uv = np.array([(index[u], index[v]) for u, v in G.edges()], dtype=np.int64).reshape(-1, 2)
                succ_off, succ, pred_off, pred = csr(uv[:, 0], uv[:, 1], dim=len(index))
                file = out / f"{model}_{size}.bin"
                with open(file, "wb") as f:
                    for a, dtype in (([len(index), len(succ)], np.int64), (succ_off, np.int64), (succ, np.uint32), (pred_off, np.int64), (pred, np.uint32)):
                        np.asarray(a, dtype=dtype).tofile(f)
                plan.write(f"graph {file}\n")
                count = 0
                for name, by in runs.items():
                    if name.startswith(f"{prefix}{size}/k=") and name.endswith(f"/seed={seed}"):
                        b, f = by["bsdfs"], by.get("flashlight") or by["simple_search"]
                        assert int(b["m"]) == len(succ), f"{name}: {len(succ)} edges, {b['m']} in the run"
                        plan.write(f"inst {name} {model} {b['k']} {b['s']} {b['t']} {b['outputs']} {b['time']} {f['time']}\n")
                        count += 1
                print(f"{file.name}: n={len(index):,} m={len(succ):,}, {count} instances", flush=True)


if __name__ == "__main__":
    main()
