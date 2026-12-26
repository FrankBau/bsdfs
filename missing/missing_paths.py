r"""Paths that BC-DFS and JOIN miss on the instances of the experiment on random graphs (../synth.py).

    python missing_paths.py        writes results/<date>_<time>_synth-<compiler>/

The instances: those of the run RUN of ../synth.py on which the enumeration was complete (status ok: fewer than 100,000 paths), on all its
models: directed G(n, p) with d = 4, 10 and 30, Watts-Strogatz, Barabasi-Albert and Kleinberg. Each graph is drawn again from its seed as
synth.py draws it (MODELS below), the nodes numbered 0, 1, ... in the graph's node order and the successors of each node ascending, as in
synth.py's compressed sparse rows; the pair s, t of each instance is read from the run's CSV.

On each instance run:
- BS-DFS (../bsdfs.py), the reference: it must output as many paths as the run reports;
- BC-DFS as published (../bcdfs.py);
- their BC-DFS and their JOIN, the public C++ code in JOIN/, unchanged, by their_paths (their_paths.cpp), which reads the graph as an edge
  file, the edges in the order of the successor lists;
- for n up to CROSSCHECK, their main.cpp itself, built as their_main: it runs their JOIN alone and prints the number of its paths, which must be the
  number of paths of their JOIN in their_paths. Their main.cpp reads the query from a file in D:\Work\PathEnumeration\queries\, a folder
  named in its code; the script creates the folder if it is missing, and removes the files and the folders it created.

The paths of each algorithm are compared with those of BS-DFS as sets: missed (output by BS-DFS, not by the algorithm), wrong (the other way
round) and repeated (output more than once). Their JOIN drops repeated paths itself: its join step appends a joined path only
if it is not in a hash set of the paths joined before (JOIN/JOIN/src/Path.h), so it has no repeated paths by construction.

The graphs are distributed over WORKERS processes, by n, model and seed. Output: instances.csv, written graph by graph in this order, one line per
instance: model, n, seed, k, s, t, paths (of BS-DFS), for each algorithm (published = BC-DFS as published, bcdfs = their BC-DFS, join =
their JOIN) the paths missed, wrong and repeated, or timeout or error for all three if their_paths exceeded TIMEOUT or failed on the
instance, and join_main (the number of paths printed by their main.cpp, empty for n above CROSSCHECK); at the end summary.md (the
versions, the settings, the counts per model, on the instances with at least LARGE paths, per model and n, and per model, n and k).
"""

import csv
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import closing
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(1, str(HERE.parent))  # bsdfs.py, bcdfs.py, harness.py and navigable_small_world_graph.py

import networkx as nx

from bcdfs import bcdfs
from bsdfs import bsdfs
from harness import versions
from navigable_small_world_graph import navigable_small_world_graph

RUN = HERE.parent / "results" / "2026-12-12_130751_synth"
MODELS = {  # synth.py's models: the graph with n nodes drawn with the random.Random rng; an undirected edge stands for two opposite edges
    "gnp_d4": lambda n, rng: nx.fast_gnp_random_graph(n, 4 / n, seed=rng, directed=True),
    "gnp_d10": lambda n, rng: nx.fast_gnp_random_graph(n, 10 / n, seed=rng, directed=True),
    "gnp_d30": lambda n, rng: nx.fast_gnp_random_graph(n, 30 / n, seed=rng, directed=True),
    "watts_strogatz_n": lambda n, rng: nx.watts_strogatz_graph(n, 6, 0.2, seed=rng),
    "barabasi_albert_n": lambda n, rng: nx.barabasi_albert_graph(n, 2, seed=rng),
    "kleinberg_n": lambda n, rng: navigable_small_world_graph(math.isqrt(n), 1, 1, 2, seed=rng),
}
GROUPS = {"G(n, p)": ("gnp_d4", "gnp_d10", "gnp_d30"), "the other three": ("watts_strogatz_n", "barabasi_albert_n", "kleinberg_n")}
LARGE = 15_000  # paths: summary.md counts the instances with at least this many separately
CROSSCHECK = 1_024  # n up to this: their main.cpp as well
WORKERS = 12  # processes, one graph each; up to about 2 GB per process on gnp_d30 with n = 100,000
TIMEOUT = 600  # seconds for their_paths on the instances of one graph, then on each instance alone
ALGOS = ("published", "bcdfs", "join")
COUNTS = ("missed", "wrong", "repeated")
QUERIES = "D:\\Work\\PathEnumeration\\queries\\"  # their main.cpp: dir


def instances():
    """the complete instances of RUN, per graph: {(model, n, seed): [(s, t, k, paths), ...]}"""
    graphs = defaultdict(list)
    for model in MODELS:
        with open(RUN / f"{model}.csv", newline="") as f:
            for r in csv.DictReader(f):
                if r["algo"] == "bsdfs" and r["status"] == "ok":
                    seed = int(r["instance"].rsplit("seed=", 1)[1])
                    graphs[model, int(r["n"]), seed].append((int(r["s"]), int(r["t"]), int(r["k"]), int(r["outputs"])))
    return graphs


def graph(model, n, seed):
    """synth.py's graph of this model, n and seed, the nodes numbered in its node order, the successors of each node ascending"""
    G = MODELS[model](n, random.Random(seed))
    index = {v: i for i, v in enumerate(G)}
    H = nx.DiGraph()
    H.add_nodes_from(range(len(G)))
    H.add_edges_from((i, j) for v, i in index.items() for j in sorted(index[w] for w in G.adj[v]))
    return H


def run(program, cwd, args=(), stdin=None):
    """the output of program, built in this folder, run in cwd; TimeoutExpired after TIMEOUT seconds, CalledProcessError if it fails"""
    return subprocess.run([str(HERE / program), *args], input=stdin, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT, check=True).stdout


def blocks(path, queries):
    """for each query, ((count, paths) of their BC-DFS, (count, paths) of their JOIN), read from the output file of their_paths"""
    with open(path) as f:
        for q in queries:
            head = f.readline().split()
            assert head == ["query", *map(str, q)], f"their_paths answers {head} to the query {q}"
            outputs = []
            for algo in ("bcdfs", "join"):
                name, count, size = f.readline().split()
                assert name == algo, f"their_paths: {name} in place of {algo}"
                outputs.append((int(count), [tuple(map(int, f.readline().split())) for _ in range(int(size))]))
            yield outputs
        assert not f.readline(), "their_paths answers more queries than asked"


def their_paths(tmp, queries):
    """for each query (s, t, k), the output of their BC-DFS and JOIN as blocks() gives it, from one run of their_paths on all queries; if that
    run exceeds TIMEOUT or fails, from one run per query, and for a query on which this run exceeds TIMEOUT or fails, timeout or error"""

    def ask(qs):
        (tmp / "queries.txt").write_text("".join(f"{s} {t} {k}\n" for s, t, k in qs))
        run("their_paths", tmp, ["graph.txt", "queries.txt", "paths.txt"])
        return blocks(tmp / "paths.txt", qs)

    try:
        yield from ask(queries)
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
        for q in queries:
            try:
                yield from ask([q])
            except subprocess.TimeoutExpired:
                yield "timeout"
            except subprocess.CalledProcessError:
                yield "error"


def query_file(tmp, name, k):
    """the file from which their main.cpp reads the queries of the graph name and k: in the folder QUERIES on Windows; elsewhere QUERIES is
    the start of the file name, backslashes included, in the working folder"""
    leaf = f"{name}_{k}.txt"
    return Path(QUERIES) / leaf if os.name == "nt" else tmp / (QUERIES + leaf)


def query_folders():
    """creates the folder QUERIES on Windows if it is missing; the folders created, the deepest first"""
    if os.name != "nt":
        return []
    folder = Path(QUERIES)
    created = [p for p in (folder, *folder.parents) if not p.exists()]
    folder.mkdir(parents=True, exist_ok=True)
    return created


def their_main(tmp, name, s, t, k):
    """the number of paths that their main.cpp prints for their JOIN on the query (s, t) with k, given the graph tmp/graph.txt as name"""
    path = query_file(tmp, name, k)
    if path.exists():
        raise FileExistsError(f"{path} is not ours")
    path.write_text(f"{s} {t}\n")
    try:
        out = run("their_main", tmp, stdin=f"graph.txt\nb\n1\n{k}\n{name}\n")
    finally:
        path.unlink()
    query = re.search(r"Query 0: \((\d+), (\d+)\)", out)
    assert query and query.groups() == (str(s), str(t)), f"their main.cpp answers another query than ({s}, {t})"
    (count,) = re.findall(r"CPU JOIN computed total path count: (\d+)", out)
    return int(count)


def submodule():
    """git describe of the submodule JOIN/"""
    r = subprocess.run(["git", "-C", str(HERE / "JOIN"), "describe", "--always", "--dirty"], capture_output=True, text=True, check=False)
    return r.stdout.strip() or "unknown"


def percent(x):
    """x in percent, with two decimals; below 0.01% but above 0 as <0.01%"""
    return f"{x:.2%}" if x == 0 or x >= 0.0001 else "<0.01%"


def summary(records, header):
    """summary.md: the header, then per model, on the large instances, per model and n, and per model, n and k, the instances on which each
    algorithm misses paths"""
    names = {"published": "BC-DFS published", "bcdfs": "their BC-DFS", "join": "their JOIN"}
    lines = [*header, ""]
    groups, by_k = defaultdict(list), defaultdict(list)
    for r in records:
        groups[r["model"], r["n"]].append(r)
        by_k[r["model"], r["n"], r["k"]].append(r)

    def cells(rs, share):
        paths = sum(r["paths"] for r in rs)
        out = []
        for a in ALGOS:
            done = [r for r in rs if r[f"{a}_missed"] not in ("timeout", "error")]
            missed = sum(r[f"{a}_missed"] for r in done)
            cell = f"{sum(r[f'{a}_missed'] > 0 for r in done):,} ({missed:,}{f', {percent(missed / paths)}' if share and paths else ''})"
            out.append(cell + (f", {len(rs) - len(done)} not run" if len(done) < len(rs) else ""))
        return paths, out

    selections = {**{m: (m,) for m in MODELS}, **GROUPS, "all": tuple(MODELS)}
    for title, least in (("Per model", 0), (f"The instances with at least {LARGE:,} paths, per model", LARGE)):
        lines += [f"{title}: the instances on which an algorithm misses paths, and the paths it misses.", ""]
        lines += [f"| models | instances | paths | {' | '.join(names.values())} |", "| --- | ---: | ---: |" + " ---: |" * len(ALGOS)]
        for name, models in selections.items():
            rs = [r for r in records if r["model"] in models and r["paths"] >= least]
            paths, out = cells(rs, True)
            lines.append(f"| {name} | {len(rs):,} | {paths:,} | {' | '.join(out)} |")
        lines.append("")
    lines += ["The largest number of paths of an instance on which an algorithm misses none.", ""]
    lines += [f"| models | {' | '.join(names.values())} |", "| --- |" + " ---: |" * len(ALGOS)]
    for name, models in selections.items():
        clean = [max((r["paths"] for r in records if r["model"] in models and r[f"{a}_missed"] == 0), default=0) for a in ALGOS]
        lines.append(f"| {name} | {' | '.join(f'{x:,}' for x in clean)} |")
    lines += ["", "Per model and n: the instances on which an algorithm misses paths, and the paths it misses.", ""]
    lines += [f"| model | n | instances | paths | {' | '.join(names.values())} |", "| --- | ---: | ---: | ---: |" + " ---: |" * len(ALGOS)]

    def order(item):  # by model as in MODELS, then n and k
        return list(MODELS).index(item[0][0]), *item[0][1:]

    for (model, n), rs in sorted(groups.items(), key=order):
        paths, out = cells(rs, True)
        lines.append(f"| {model} | {n:,} | {len(rs):,} | {paths:,} | {' | '.join(out)} |")
    lines += ["", "Per model, n and k: the instances on which an algorithm misses paths, and the paths it misses.", ""]
    lines += [f"| model | n | k | instances | paths | {' | '.join(names.values())} |", "| --- | ---: | ---: | ---: | ---: |" + " ---: |" * len(ALGOS)]
    for (model, n, k), rs in sorted(by_k.items(), key=order):
        paths, out = cells(rs, False)
        lines.append(f"| {model} | {n:,} | {k} | {len(rs):,} | {paths:,} | {' | '.join(out)} |")
    lines += ["", "Wrong or repeated paths, and instances not run:", ""]
    odd = []
    for r in records:
        for a in ALGOS:
            if r[f"{a}_missed"] in ("timeout", "error"):
                odd.append(f"- {r['model']} n={r['n']} seed={r['seed']} k={r['k']} ({r['s']}, {r['t']}): {names[a]}: {r[f'{a}_missed']}")
            elif r[f"{a}_wrong"] or r[f"{a}_repeated"]:
                odd.append(f"- {r['model']} n={r['n']} seed={r['seed']} k={r['k']} ({r['s']}, {r['t']}): {names[a]}: {r[f'{a}_wrong']} wrong, {r[f'{a}_repeated']} repeated")
    lines += odd or ["- none"]
    checked = [r for r in records if r["join_main"] != ""]
    # the paths of their JOIN in their_paths, counted: the distinct ones, paths - missed + wrong, and the repeats
    differ = [r for r in checked if r["join_main"] != r["paths"] - r["join_missed"] + r["join_wrong"] + r["join_repeated"]]
    lines += ["", f"Their main.cpp: run on {len(checked):,} instances; it printed another number of paths of their JOIN than their_paths gave on {len(differ):,}."]
    lines += [f"- {r['model']} n={r['n']} seed={r['seed']} k={r['k']}: {r['join_main']}" for r in differ]
    return "\n".join(lines) + "\n"


def compare(task):
    """the records of the instances of one graph"""
    (model, n, seed), queries = task
    G = graph(model, n, seed)
    records = []
    with tempfile.TemporaryDirectory(prefix="missing-") as tmp:
        tmp = Path(tmp)
        with open(tmp / "graph.txt", "w") as f:
            f.writelines(f"{u} {v}\n" for u, v in G.edges)
        with closing(their_paths(tmp, [(s, t, k) for s, t, k, _ in queries])) as theirs:  # closing: its output file, before tmp goes
            for (s, t, k, expected), their in zip(queries, theirs, strict=True):
                ref = list(map(tuple, bsdfs(G, s, t, k)))
                assert len(ref) == expected, f"{model} n={n} seed={seed} k={k}: BS-DFS outputs {len(ref)} paths, the run {expected}"
                reference = set(ref)
                outputs = {"published": list(map(tuple, bcdfs(G, s, t, k)))}
                if isinstance(their, list):
                    for algo, (count, paths) in zip(("bcdfs", "join"), their):
                        assert count == len(paths), f"{model} n={n} seed={seed} k={k}: their {algo} counts {count} paths, outputs {len(paths)}"
                        outputs[algo] = paths
                record = {"model": model, "n": n, "seed": seed, "k": k, "s": s, "t": t, "paths": len(ref)}
                for algo in ALGOS:
                    if algo in outputs:
                        got = set(outputs[algo])
                        record.update(zip((f"{algo}_{x}" for x in COUNTS), (len(reference - got), len(got - reference), len(outputs[algo]) - len(got))))
                    else:
                        record.update((f"{algo}_{x}", their) for x in COUNTS)
                record["join_main"] = their_main(tmp, f"{model}_n{n}_seed{seed}", s, t, k) if n <= CROSSCHECK and "join" in outputs else ""
                records.append(record)
    return records


def main():
    graphs = instances()
    tag, compiler = run("their_paths", HERE, ["--compiler"]).split(maxsplit=1)
    out = HERE / "results" / f"{datetime.now():%Y-%m-%d_%H%M%S}_synth-{tag}"
    out.mkdir(parents=True)
    fields = ["model", "n", "seed", "k", "s", "t", "paths", *(f"{a}_{x}" for a in ALGOS for x in COUNTS), "join_main"]
    t0 = time.perf_counter()
    records = []
    tasks = sorted(graphs.items(), key=lambda task: (task[0][1], list(MODELS).index(task[0][0]), task[0][2]))
    created = query_folders()
    try:
        with open(out / "instances.csv", "w", newline="") as table, ProcessPoolExecutor(WORKERS) as pool:
            writer = csv.DictWriter(table, fieldnames=fields)
            writer.writeheader()
            for ((model, n, seed), _), rs in zip(tasks, pool.map(compare, tasks), strict=True):
                records += rs
                writer.writerows(rs)
                table.flush()
                misses = [sum(r[f"{a}_missed"] not in (0, "timeout", "error") for r in rs) for a in ALGOS]
                print(f"{model} n={n:,} seed={seed}: {len(rs)} instances, with misses: {', '.join(f'{a} {c}' for a, c in zip(ALGOS, misses))}; {time.perf_counter() - t0:,.0f} s", flush=True)
    finally:
        for folder in created:
            try:
                folder.rmdir()
            except OSError:
                pass
    settings = f"models {', '.join(MODELS)}; their main.cpp for n up to {CROSSCHECK:,}; timeout {TIMEOUT} s"
    header = [f"# Missed paths on the complete instances of {RUN.name}", "", "Command: `python missing_paths.py`", "", f"Versions: {versions()}; JOIN/ at {submodule()}; their_paths built with {compiler.strip()}"]
    header += ["", f"Settings: {settings}", "", f"Time: {time.perf_counter() - t0:,.0f} s for {len(records):,} instances on {len(graphs):,} graphs, with {WORKERS} worker processes"]
    (out / "summary.md").write_text(summary(records, header), encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
