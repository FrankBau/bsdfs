"""The paper's figure of the experiment on random graphs, in the style of plot_networks.py: the speed-up of BS-DFS over FLASHLIGHT against k, one
panel per model, one hose per graph size n = 10^3, 10^4, 10^5: the geometric mean of the per-instance speed-up over the graphs of a cell (one pair
each), with a band from the 10% to the 90% quantile. Kleinberg's model has n = 1,024 and 99,856 (sides 32 and 316) in place of 10^3 and 10^5.

    python plot_synth.py DIR      writes DIR/fig_synth.pdf and .png; DIR: a results folder of synth.py

A model without a CSV in DIR leaves its panel empty. A dashed segment leads into a cell where more than half of the instances stopped at the cap.
"""

import csv

from plot_networks import (  # first: it selects the backend and the sizes
    DASHED,
    FAST,
    INK,
    INK2,
    MARKERS,
    OTHER,
    SLOTS,
    axis_k,
    folder_arg,
    hose,
    sample,
    save,
    style,
)

# isort: split
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

MODELS = [  # CSV name, panel title
    ("gnp_d4", "Directed G(n, p), d = 4"),
    ("gnp_d10", "Directed G(n, p), d = 10"),
    ("gnp_d30", "Directed G(n, p), d = 30"),
    ("watts_strogatz_n", "Watts–Strogatz"),
    ("barabasi_albert_n", "Barabási–Albert"),
    ("kleinberg_n", "Kleinberg"),
]
SIZES = {1000: 0, 1024: 0, 10000: 1, 100000: 2, 99856: 2}  # n -> color slot
LABELS = ["n = 10³", "n = 10⁴", "n = 10⁵"]


def load(path):
    """{n: {k: [(speed-up, capped), ...]}} from a synth.py CSV, one line per instance and algorithm; FLASHLIGHT's lines have the algo
    flashlight, or simple_search, its former name, in the runs in results/"""
    inst = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            inst.setdefault(r["instance"], {})[r["algo"]] = r
    cells = {}
    for d in inst.values():
        F, B = d.get("flashlight") or d["simple_search"], d["bsdfs"]
        cells.setdefault(int(F["n"]), {}).setdefault(int(F["k"]), []).append((float(F["time"]) / float(B["time"]), F["status"] == "cutoff"))
    return cells


def main():
    folder = folder_arg("plot_synth.py")
    fig, axes = plt.subplots(3, 2, figsize=(6.6, 5.9), sharex=True, sharey=True)
    graphs = set()  # instances per cell, for the key
    for ax, (name, title) in zip(axes.flat, MODELS):
        style(ax)
        ax.set_title(title, loc="left", color=INK, pad=3)
        axis_k(ax)
        if not (folder / f"{name}.csv").exists():
            continue
        cells = load(folder / f"{name}.csv")
        for n in sorted(n for n in cells if n in SIZES):
            graphs |= {len(v) for v in cells[n].values()}
            hose(ax, sorted(cells[n]), cells[n], SLOTS[SIZES[n]], MARKERS[SIZES[n]])
    for ax in axes[-1]:
        ax.set_xlabel("k")
    fig.supylabel(f"speed-up of {FAST} over {OTHER} per instance (time)", x=0.01, fontsize=9, color=INK2)
    line = lambda i: plt.Line2D([], [], color=SLOTS[i], marker=MARKERS[i], markersize=4.5, linewidth=1.5, markeredgecolor="white", markeredgewidth=0.6)
    sizes = [(Patch(color=SLOTS[i], alpha=0.12, linewidth=0), line(i)) for i in range(3)]
    keys = [(Patch(color=INK2, alpha=0.15, linewidth=0), sample()), plt.Line2D([], [], color=INK2, linewidth=1.5, linestyle=DASHED), plt.Line2D([], [], color=INK2, linewidth=0.7)]
    over = f"the {graphs.pop()} graphs" if len(graphs) == 1 else "the graphs"
    texts = [f"geometric mean of {over},\nband: 10% to 90% quantile", "most instances capped:\ntime to the first 100,000 paths", "equal time"]
    fig.tight_layout(pad=0.4, w_pad=1.0, h_pad=1.2, rect=(0, 0.13, 1, 1))
    fig.legend(sizes, LABELS, loc="lower center", ncol=3, frameon=False, handlelength=1.8, columnspacing=2.5, borderaxespad=0, bbox_to_anchor=(0.5, 0.075))
    fig.legend(keys, texts, loc="lower center", ncol=3, frameon=False, handlelength=1.8, columnspacing=1.6, borderaxespad=0, bbox_to_anchor=(0.5, 0.0))
    save(fig, folder, "fig_synth")


if __name__ == "__main__":
    main()
