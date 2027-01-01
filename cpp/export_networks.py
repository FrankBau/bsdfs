"""Write a sample of the instances of the experiment on the real-world networks (../networks.py) for bench.cpp: the first PAIRS pairs per k on NETWORKS.

    python export_networks.py DIR        writes DIR/plan.txt and the networks, about 230 MB, in a few seconds

Needs the networks in $DATAPATH (see ../digraph.py). plan.txt lists the networks (compressed sparse rows, see bench.cpp) and, per network, its
pairs in RUN: name, network, k, s, t, the number of paths, and the Python times of BS-DFS and FLASHLIGHT in seconds.
"""

import csv
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(1, str(HERE.parent))  # digraph.py

import numpy as np

import digraph

RUN = HERE.parent / "results" / "2026-12-30_183127_networks"
NETWORKS = ("CS", "CD", "G0", "CY", "R0")
PAIRS = 5  # per k


def main():
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "plan.txt", "w") as plan:
        for code in NETWORKS:
            cache = digraph.datapath() / "csr" / f"{digraph.network(code).name}.npz"
            if not cache.exists():
                digraph.load(code)  # writes the cache
            file = out / f"{code}.bin"
            with np.load(cache) as z, open(file, "wb") as f:
                np.array([len(z["succ_off"]) - 1, len(z["succ"])], dtype=np.int64).tofile(f)
                for key, dtype in (("succ_off", np.int64), ("succ", np.uint32), ("pred_off", np.int64), ("pred", np.uint32)):
                    z[key].astype(dtype).tofile(f)
            plan.write(f"graph {file}\n")
            taken = Counter()
            with open(RUN / f"{code}.csv", newline="") as f:
                for r in csv.DictReader(f):
                    if taken[r["k"]] < PAIRS:
                        taken[r["k"]] += 1
                        plan.write(f"inst {code}/k={r['k']}/s={r['s']}/t={r['t']} {code} {r['k']} {r['s']} {r['t']} {r['outputs']} {int(r['I_ns']) / 1e9} {int(r['S_ns']) / 1e9}\n")
            print(f"{code}: {taken.total()} pairs at k = {min(map(int, taken))}..{max(map(int, taken))}", flush=True)


if __name__ == "__main__":
    main()
