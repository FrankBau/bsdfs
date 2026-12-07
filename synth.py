"""The experiment on random graphs of the paper (Section 9): BS-DFS against LIST_PATHS on four models of random digraphs.

    python synth.py        writes results/<date>_<time>_synth/; about 27 h with 8 worker processes on an i7-14700K

The models (MODELS below), each at n = 10^3, 10^4, 10^5 with GRAPHS graphs per n:
    gnp_d4, gnp_d10, gnp_d30   directed G(n, p) with p = d/n (NetworkX fast_gnp_random_graph)
    watts_strogatz_n           Watts-Strogatz, 6 nearest neighbors, rewiring probability 0.2, each edge as two opposite arcs
    barabasi_albert_n          Barabasi-Albert, 2 edges per new node, each edge as two opposite arcs
    kleinberg_n                Kleinberg's navigable small world on grids of side 32, 100 and 316 (navigable_small_world_graph.py)
Each graph is drawn from random.Random(seed). For each graph and each k in K, one pair (s, t) is drawn: s and t uniform over the nodes, drawn again
if s = t or if the distance from s to t exceeds k, from a random.Random seeded with the instance's name without its k (as "gnp/d=4/n=1000/seed=0"),
restarted for every k.

Per instance: first an untimed pass that runs both algorithms in lockstep and checks that they output the same paths in the same order; then
REPEATS timing passes per algorithm, one per round over the model's instances (the algorithms in reverse order in every second round), each
with the garbage collector off and stopped after CAP paths. The reported time is the minimum over the rounds.
The graphs of a model are distributed over worker processes, one per performance core, each pinned to its core (see harness.p_cores), while
this process builds the graphs on the remaining cores.

Output: per model <model>.csv, one line per instance and algorithm (simple_search = LIST_PATHS, bsdfs = BS-DFS with its initial reverse BFS):
instance, n, m, k, algo, time (s, the minimum), outputs, status (cutoff if the run stopped at CAP), the model's parameters, s, t, dist, draws
(the pairs drawn until this one), time_1, time_2, time_3 (the rounds); and summary.md: the versions, the settings, per model its instances and time.
"""

import csv
import gc
import multiprocessing
import os
import random
import sys
import time
from collections import defaultdict, deque
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, as_completed, wait
from contextlib import nullcontext
from itertools import islice, zip_longest
from pathlib import Path

import networkx as nx
import numpy as np

from bsdfs import bsdfs
from digraph import Digraph, csr
from harness import distance, p_cores, pin, versions
from navigable_small_world_graph import navigable_small_world_graph
from simple_search import simple_search

K = range(3, 16)
SIZES = (100_000, 10_000, 1_000)  # n, the largest first, so that the long tasks start early
SIDES = (316, 100, 32)  # Kleinberg's grids: n = 99,856, 10,000 and 1,024
GRAPHS = 50  # per n
CAP = 100_000  # paths per run
REPEATS = 3  # timing passes per instance and algorithm
DRAWS = 1_000_000  # at most this many pairs per graph and k, then an error

ALGOS = {
    "simple_search": lambda G, s, t, k: simple_search(G, s, t, k),
    "bsdfs": lambda G, s, t, k: bsdfs(G, s, t, k, init=True),
}


def gnp(d):
    for n in SIZES:
        for seed in range(GRAPHS):
            yield f"gnp/d={d}/n={n}", seed, {"n": n, "d": d}, nx.fast_gnp_random_graph(n, d / n, seed=random.Random(seed), directed=True)


def watts_strogatz():
    for n in SIZES:
        for seed in range(1, GRAPHS + 1):
            yield f"watts_strogatz/n={n}", seed, {"n": n}, nx.DiGraph(nx.watts_strogatz_graph(n, 6, 0.2, seed=random.Random(seed)))


def barabasi_albert():
    for n in SIZES:
        for seed in range(1, GRAPHS + 1):
            yield f"barabasi_albert/n={n}", seed, {"n": n}, nx.DiGraph(nx.barabasi_albert_graph(n, 2, seed=random.Random(seed)))


def kleinberg():
    for side in SIDES:
        for seed in range(1, GRAPHS + 1):
            yield f"kleinberg/side={side}", seed, {"n": side * side, "side": side}, navigable_small_world_graph(side, 1, 1, 2, seed=random.Random(seed))


MODELS = {  # name: its graphs as (name prefix, seed, parameters, NetworkX DiGraph)
    "gnp_d10": lambda: gnp(10),
    "gnp_d4": lambda: gnp(4),
    "gnp_d30": lambda: gnp(30),
    "watts_strogatz_n": watts_strogatz,
    "barabasi_albert_n": barabasi_albert,
    "kleinberg_n": kleinberg,
}


def draw_pair(G, k, rng):
    """s and t uniform over G's nodes, drawn again until s != t and dist(s, t) <= k; (s, t, dist, draws)"""
    nodes = list(G)
    for draws in range(1, DRAWS + 1):
        s, t = rng.choice(nodes), rng.choice(nodes)
        if s != t and (d := distance(G, s, t, k)) is not None:
            return s, t, d, draws
    raise RuntimeError(f"no pair within distance {k} in {DRAWS:,} draws")


def tasks(model):
    """one task per graph: (instances, arrays) with the instances [(name, params, k, s, t), ...] at every k of K and arrays the graph's compressed
    sparse rows, with the nodes numbered 0, 1, ... in the graph's node order; the lists come out ascending"""
    for prefix, seed, params, G in MODELS[model]():
        key = f"{prefix}/seed={seed}"
        index = {v: i for i, v in enumerate(G)}
        uv = np.array([(index[u], index[v]) for u, v in G.edges()], dtype=np.int64).reshape(-1, 2)
        instances = []
        for k in K:
            s, t, d, draws = draw_pair(G, k, random.Random(key))
            instances.append((f"{prefix}/k={k}/seed={seed}", {**params, "s": index[s], "t": index[t], "dist": d, "draws": draws}, k, index[s], index[t]))
        yield instances, csr(uv[:, 0], uv[:, 1], dim=len(index))


def same_outputs(runs):
    """the number of outputs of the runs, advanced in lockstep up to CAP outputs; fails at the first output where they differ"""
    count = 0
    for outputs in zip_longest(*(islice(run, CAP) for run in runs)):
        assert all(x == outputs[0] for x in outputs), f"the outputs differ at output {count}: {outputs}"
        count += 1
    return count


def consume(run):
    """the time to take up to CAP outputs of run, storing nothing, with the cyclic garbage collector off"""
    gc.disable()
    try:
        t0 = time.perf_counter()
        deque(islice(run, CAP), maxlen=0)
        return time.perf_counter() - t0
    finally:
        gc.enable()


def run_graph(task):
    """the records of one graph at each of its k for one round: with check (the first round) the lockstep pass first; flip: the algorithms in reverse order"""
    instances, arrays, check, flip = task
    G = Digraph.from_csr(*arrays)
    records = []
    for name, params, k, s, t in instances:
        outputs = same_outputs([fn(G, s, t, k) for fn in ALGOS.values()]) if check else None
        for algo, fn in reversed(ALGOS.items()) if flip else ALGOS.items():
            records.append({"instance": name, "n": len(G.succ), "m": G.m, "k": k, "algo": algo, "time": consume(fn(G, s, t, k)), "outputs": outputs,
                            "status": "cutoff" if outputs == CAP else "ok", **params})
    return records


def rounds(model):
    """the tasks of REPEATS rounds over the model's graphs, as (instances, arrays, check, flip); round 1 builds the graphs and keeps them"""
    kept = []
    for instances, arrays in tasks(model):
        kept.append((instances, arrays))
        yield instances, arrays, True, False
    for r in range(1, REPEATS):
        for instances, arrays in kept:
            yield instances, arrays, False, r % 2 == 1


def finished(work, pool, jobs):
    """(task index, records) per task, as the tasks end; in this process if pool is None, else at most two tasks per worker in flight"""
    if pool is None:
        yield from enumerate(map(run_graph, work))
        return
    pending = {}
    for i, task in enumerate(work):
        pending[pool.submit(run_graph, task)] = i
        if len(pending) >= 2 * jobs:
            done, _ = wait(pending, return_when=FIRST_COMPLETED)
            for f in done:
                yield pending.pop(f), f.result()
    for f in as_completed(pending):
        yield pending[f], f.result()


def run_model(model, pool, jobs):
    """the records of a model: one per instance and algorithm, in the order of the first round, time the minimum over the rounds"""
    t0 = time.perf_counter()
    results = []
    for i, recs in finished(rounds(model), pool, jobs):
        results.append((i, recs))
        print(f"{model}: {len(results):6} tasks done, {time.perf_counter() - t0:8.0f} s", end="\r")
    passes = [r for _, recs in sorted(results, key=lambda x: x[0]) for r in recs]
    records = [r for r in passes if r["outputs"] is not None]  # the first round's, which ran the lockstep pass
    times = defaultdict(list)
    for r in passes:
        times[r["instance"], r["algo"]].append(r["time"])
    for r in records:
        ts = times[r["instance"], r["algo"]]
        r["time"] = min(ts)
        r.update({f"time_{j}": t for j, t in enumerate(ts, 1)})
    print()
    return records


def _pin_worker(cpu_queue):
    pin([cpu_queue.get()])  # each worker takes a core of its own


def main():
    folder = Path(__file__).parent / "results" / f"{time.strftime('%Y-%m-%d_%H%M%S')}_synth"
    folder.mkdir(parents=True)
    cpus = p_cores()
    if len(cpus) > 1:
        spare = [c for c in range(os.cpu_count()) if c not in cpus and c - 1 not in cpus]  # off the workers' cores and their sibling threads
        pin(spare)
        cpu_queue = multiprocessing.Queue()
        for cpu in cpus:
            cpu_queue.put(cpu)
        where = f"{len(cpus)} worker processes, pinned to logical CPUs {' '.join(map(str, cpus))}; the graphs built on {' '.join(map(str, spare)) or 'any CPU'}"
    else:
        pin(cpus)
        where = f"in one process, pinned to logical CPU {cpus[0]}"
    print(where, flush=True)
    with open(folder / "summary.md", "w", encoding="utf-8") as md, (ProcessPoolExecutor(len(cpus), initializer=_pin_worker, initargs=(cpu_queue,)) if len(cpus) > 1 else nullcontext()) as pool:
        md.write(f"# {folder.name}\n\n`python {' '.join(sys.argv)}`\n\nStarted {time.strftime('%Y-%m-%d %H:%M:%S')}; {versions()}; {where}.\n\n")
        md.write(f"n = {', '.join(map(str, SIZES))} (Kleinberg: sides {', '.join(map(str, SIDES))}), {GRAPHS} graphs per n, k = {K[0]}..{K[-1]}, one pair per graph and k, "
                 f"at most {CAP:,} paths per run, the minimum of {REPEATS} timing passes.\n\n")
        md.flush()
        for model in MODELS:
            t0 = time.perf_counter()
            records = run_model(model, pool, len(cpus))
            with open(folder / f"{model}.csv", "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(records[0]))
                w.writeheader()
                w.writerows(records)
            per = lambda c: sum(c(r) for r in records) // len(ALGOS)
            md.write(f"- {model}: {per(lambda r: 1):,} instances, {per(lambda r: r['outputs']):,} paths, {per(lambda r: r['status'] == 'cutoff'):,} stopped at {CAP:,}; {time.perf_counter() - t0:.0f} s\n")
            md.flush()
        md.write(f"\nFinished {time.strftime('%Y-%m-%d %H:%M:%S')}.\n")
    print(f"output in {folder}")


if __name__ == "__main__":
    main()
