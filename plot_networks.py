"""The paper's figure of the experiment on the real-world networks: the speed-up of BS-DFS over FLASHLIGHT against k, one panel per group of
networks, one line per network: the geometric mean of the per-pair speed-up (the time of FLASHLIGHT over that of BS-DFS), with a band from the
10% to the 90% quantile of the pairs.

    python plot_networks.py DIR      writes DIR/fig_networks.pdf and .png; DIR: a results folder of networks.py

An open marker: the time budget stopped the network at this k (fewer pairs than the others). A dashed segment leads into a k where more than half
of the pairs stopped at the cap: there the time to the first 100,000 paths (the same paths in both algorithms) is measured, not a full enumeration.
Sizes: 6.6 in wide, for the paper's text width, included at natural size: no text below 9 pt.
Colors: three slots (blue, orange, aqua) with a marker each, since orange and aqua are below 3:1 contrast against white.
"""

import csv
import math
import statistics
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import FixedLocator, NullLocator

FAST, OTHER = "BS-DFS", "FLASHLIGHT"  # the algorithms' names in the figures
GROUPS = [
    ("Roads", ["R0", "R1", "RD"]),
    ("Citation", ["CS", "PC"]),
    ("SNAP communities", ["CA", "CD", "CY"]),
    ("Web", ["G0", "BS", "WT"]),
    ("Wikis", ["HUi", "Wes", "Ten"]),
    ("Social", ["LJ", "PL", "FL"]),
    ("Other, symmetric", ["ID", "SK", "Scd"]),
]
SLOTS = ["#257de0", "#f47230", "#00b894"]
MARKERS = ["o", "s", "^"]
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
YTICKS = [0.1, 0.3, 1, 3, 10, 30, 100, 300, 1000]
DASHED = (0, (2, 1.4))  # in units of the line width

plt.rcParams.update({  # sizes for a 6.6 in wide figure at 100% in a 10 pt paper: no text below 9 pt
    "font.family": "sans-serif", "font.size": 9, "axes.titlesize": 9.5, "axes.labelsize": 9, "xtick.labelsize": 9, "ytick.labelsize": 9, "legend.fontsize": 9,
    "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": AXIS, "axes.linewidth": 0.7,
    "xtick.major.width": 0.7, "ytick.major.width": 0.7, "xtick.major.size": 3, "ytick.major.size": 3, "savefig.dpi": 200,
})


def load(folder):
    """per network code: {k: [(speed-up, capped), ...]}, the pairs of each k"""
    data = {}
    for path in sorted(folder.glob("*.csv")):
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                data.setdefault(path.stem, {}).setdefault(int(r["k"]), []).append((int(r["S_ns"]) / int(r["I_ns"]), r["capped"] == "1"))
    return data


def geo(xs):
    return math.exp(statistics.fmean(map(math.log, xs)))


def style(ax):
    """the speed-up axis, shared with plot_synth.py"""
    ax.set_yscale("log")
    ax.set_ylim(0.1, 1000)
    ax.yaxis.set_major_locator(FixedLocator(YTICKS))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_yticklabels([f"{t:g}" for t in YTICKS])
    ax.grid(True, axis="y", color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.axhline(1, color=INK2, linewidth=0.7, zorder=1)


def hose(ax, ks, cells, color, marker, full=None):
    """the geometric mean of the speed-ups of each cell against k, with a band from the 10% to the 90% quantile, dashed into a cell where most runs
    stopped at the cap; full: per k whether the cell is complete (an open marker if not)"""
    ratios = [[x for x, _ in cells[k]] for k in ks]
    ys = [geo(r) for r in ratios]
    q = [statistics.quantiles(r, n=10, method="inclusive") for r in ratios]
    lo, hi = [x[0] for x in q], [x[-1] for x in q]
    ax.fill_between(ks, lo, hi, color=color, alpha=0.12, linewidth=0, zorder=2)
    for edge in (lo, hi):
        ax.plot(ks, edge, color=color, alpha=0.55, linewidth=0.5, zorder=2)
    for j in range(len(ks) - 1):
        capped = 2 * sum(c for _, c in cells[ks[j + 1]]) > len(cells[ks[j + 1]])
        ax.plot(ks[j : j + 2], ys[j : j + 2], color=color, linewidth=1.5, zorder=3, linestyle=DASHED if capped else "-")
    full = full or [True] * len(ks)
    ax.scatter([k for k, f in zip(ks, full) if f], [y for y, f in zip(ys, full) if f], s=20, marker=marker, color=color, edgecolors="white", linewidths=0.7, zorder=4)
    ax.scatter([k for k, f in zip(ks, full) if not f], [y for y, f in zip(ys, full) if not f], s=20, marker=marker, facecolors="white", edgecolors=color, linewidths=1.2, zorder=4)


def axis_k(ax):
    ax.set_xlim(2.5, 15.5)
    ax.set_xticks(range(3, 16, 2))


def sample(**kw):
    """a gray line with a marker, for the keys; kw overrides the defaults"""
    return plt.Line2D([], [], **{"color": INK2, "marker": "o", "markersize": 4.5, "linewidth": 1.5, "markeredgecolor": "white", "markeredgewidth": 0.6, **kw})


def save(fig, folder, name):
    for ext in ("pdf", "png"):
        fig.savefig(folder / f"{name}.{ext}")
    plt.close(fig)
    print(folder / f"{name}.pdf")


def folder_arg(script):
    """the results folder named on the command line"""
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit(f"usage: python {script} DIR, DIR a results folder")
    return Path(sys.argv[1])


def main():
    folder = folder_arg("plot_networks.py")
    data = load(folder)
    pairs = max(len(cells) for byk in data.values() for cells in byk.values())
    fig, axes = plt.subplots(4, 2, figsize=(6.6, 7.1), sharex=True, sharey=True)
    for ax, (group, codes) in zip(axes.flat, GROUPS):
        shown = [c for c in codes if c in data]
        style(ax)
        for i, code in enumerate(shown):
            ks = sorted(data[code])
            hose(ax, ks, data[code], SLOTS[i], MARKERS[i], full=[len(data[code][k]) == pairs for k in ks])
        handles = [(Patch(color=SLOTS[i], alpha=0.12, linewidth=0), plt.Line2D([], [], color=SLOTS[i], marker=MARKERS[i], markersize=4.5, linewidth=1.5, markeredgecolor="white", markeredgewidth=0.6)) for i in range(len(shown))]
        ax.legend(handles, shown, loc="upper left", ncol=len(shown), frameon=False, handlelength=1.8, columnspacing=1.2, borderaxespad=0.2)
        ax.set_title(group, loc="left", color=INK, pad=3)
        axis_k(ax)
    cell = len(GROUPS)  # the key's cell; the cell above it shows the k labels, since the key has no x axis
    key = axes.flat[cell]
    key.axis("off")
    entries = [((Patch(color=INK2, alpha=0.15, linewidth=0), sample()), "geometric mean of the pairs,\nband: 10% to 90% quantile"),
               (sample(markerfacecolor="white", markeredgecolor=INK2, markeredgewidth=1.2, linewidth=0), f"time budget used up\n(fewer than {pairs} pairs)"),
               (plt.Line2D([], [], color=INK2, linewidth=1.5, linestyle=DASHED), "most pairs capped:\ntime to the first 100,000 paths"),
               (plt.Line2D([], [], color=INK2, linewidth=0.7), "equal time")]
    key.legend([h for h, _ in entries], [t for _, t in entries], loc="center left", bbox_to_anchor=(0.05, 0.5), frameon=False, handlelength=1.8, labelspacing=0.9, borderaxespad=0)
    for ax in [*axes[-1], axes.flat[cell - axes.shape[1]]]:
        ax.set_xlabel("k")
        ax.tick_params(labelbottom=True)
    fig.supylabel(f"speed-up of {FAST} over {OTHER} per pair (time)", x=0.01, fontsize=9, color=INK2)
    fig.tight_layout(pad=0.4, w_pad=1.0, h_pad=0.3)
    save(fig, folder, "fig_networks")


if __name__ == "__main__":
    main()
