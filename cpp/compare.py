"""Python against C++ on the instances of a run of bench.cpp: how many times C++ is as fast, per algorithm, and the speed-up of BS-DFS over FLASHLIGHT
(the time of FLASHLIGHT over that of BS-DFS) in both languages; all geometric means over the instances.

    python compare.py DIR        DIR: a folder in results/
"""

import csv
import math
import statistics
import sys
from pathlib import Path


def size(r):
    """the size of a random graph, from the instance's name; empty for a network"""
    return next((part for part in r["instance"].split("/") if part.startswith(("n=", "side="))), "")


def main():
    with open(Path(sys.argv[1]) / "cpp.csv", newline="") as f:
        rows = list(csv.DictReader(f))

    def mean(group, a, b):
        """the geometric mean of column a over column b"""
        return math.exp(statistics.fmean(math.log(float(r[a]) / float(r[b])) for r in group))

    groups = {}
    for r in rows:
        groups.setdefault(r["model"], []).append(r)
    for r in rows:
        if size(r):
            groups.setdefault(f"{r['model']}, {size(r)}", []).append(r)
    groups["all"] = rows
    print("| instances of | number | C++ over Python: BS-DFS | C++ over Python: FLASHLIGHT | speed-up in Python | speed-up in C++ |")
    print("| --- | ---: | ---: | ---: | ---: | ---: |")
    for name, group in groups.items():
        print(f"| {name} | {len(group)} | {mean(group, 'py_bsdfs', 'cpp_bsdfs'):.1f} | {mean(group, 'py_flashlight', 'cpp_flashlight'):.1f} | {mean(group, 'py_flashlight', 'py_bsdfs'):.2f} | {mean(group, 'cpp_flashlight', 'cpp_bsdfs'):.2f} |")


if __name__ == "__main__":
    main()
