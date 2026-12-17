"""The experiment on the real-world networks of the paper (Section 9): BS-DFS against FLASHLIGHT on the 20 networks of digraph.py.

    python networks.py        writes results/<date>_<time>_networks/; about 46 h with 8 networks in parallel on an i7-14700K

The networks are read from $DATAPATH (see digraph.py). For each network and each k in K, PAIRS pairs (s, t) are drawn: s and t uniform over the
nodes with at least one arc, from the random sequence splitmix64(SEED), drawn again if s = t or if the distance from s to t exceeds k. The sequence
restarts for every k. For each pair, BS-DFS (with its initial reverse BFS) and then FLASHLIGHT run, each stopped after CAP paths; they must output
the same paths in the same order (compared by an order-sensitive hash). The clock runs only while an algorithm computes its next path.
A capped run measures the time to the first CAP paths, and the speed-up there depends on the cap, in either direction; so the time to the
first 10^j paths is recorded as well, for each 10^j from 100 below CAP: one run gives what a run with any of these caps would measure.
The pairs of one network and one k have a time budget of BUDGET seconds: once it is used up, no further pair is started, and the network's
larger k are skipped.

The networks run in parallel, each in a process of its own, pinned to a performance core (see harness.p_cores), with the sibling thread idle.

Output, per network:
    <code>.csv     one line per k and pair: k, s, t, dist, outputs, capped (1 if the run stopped at CAP), mismatch (1 if the outputs differ),
                   I_ns and I_gap for BS-DFS, S_ns and S_gap for FLASHLIGHT: the time in ns and the largest time between two consecutive
                   outputs (start and end included); then I_1e2, I_1e3, ... for BS-DFS and S_1e2, S_1e3, ... for FLASHLIGHT: the time in ns
                   to the first 10^j paths, for each 10^j from 100 below CAP (empty if the run had fewer paths)
    <code>.txt     one line per k: the pairs drawn and run, the paths, and the geometric mean of the speed-up S/I over the pairs, also as a
                   run with the cap 10^j would measure it (the time to the first 10^j paths, or to all of them if there are fewer)
and summary.md: the versions, the settings, the lines of all networks, start and end.
"""

import csv
import gc
import math
import multiprocessing
import queue
import statistics
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from time import perf_counter_ns

import digraph
from bsdfs import bsdfs
from flashlight import flashlight
from harness import distance, p_cores, pin, versions

K = range(3, 16)
PAIRS = 250
SEED = 42
CAP = 100_000  # paths per run
BUDGET = 4 * 3600  # seconds per network and k
DRAWS = 10**8  # at most this many pairs drawn per network and k
MARKS = [j for j in range(2, 19) if 10**j < CAP]  # the time to the first 10^j paths is recorded too

M64 = (1 << 64) - 1


def splitmix64(seed):
    """a stream of 64-bit random numbers"""
    state = seed
    while True:
        state = (state + 0x9E3779B97F4A7C15) & M64
        z = state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
        yield z ^ (z >> 31)


def pairs(G, number, k, seed):
    """the first number pairs (s, t, dist(s, t)) with s != t and dist(s, t) <= k, drawn uniformly over G.nodes from splitmix64(seed), or fewer if
    DRAWS draws do not yield them; (pairs, draws)"""
    rnd, nodes, out, drawn = splitmix64(seed), G.nodes, [], 0
    while len(out) < number and drawn < DRAWS:
        s = nodes[next(rnd) % len(nodes)]
        t = nodes[next(rnd) % len(nodes)]
        drawn += 1
        if s != t and (d := distance(G, s, t, k)) is not None:
            out.append((s, t, d))
    return out, drawn


def measure(paths, cap, marks=()):
    """(outputs, order-sensitive hash, time in ns, largest gap in ns, [time in ns to the m-th output for each m in marks that the run reaches]) of
    one run, stopped at its cap-th output; marks ascending; the clock stops while the paths are hashed and counted"""
    it = iter(paths)
    outputs = h = busy = gap = 0
    times, todo = [], iter(marks)
    mark = next(todo, None)
    while True:
        a = perf_counter_ns()
        try:
            path = next(it)
        except StopIteration:
            b = perf_counter_ns()
            return outputs, h, busy + b - a, max(gap, b - a), times
        b = perf_counter_ns()
        busy += b - a
        gap = max(gap, b - a)
        outputs += 1
        h = hash((h, *path))
        if outputs == mark:
            times.append(busy)
            mark = next(todo, None)
        if outputs == cap:
            it.close()  # off the clock
            return outputs, h, busy, gap, times


def geo(xs):
    return math.exp(statistics.fmean(map(math.log, xs)))


def run_network(code, folder, cpu):
    """the experiment on one network, in a process of its own pinned to the logical CPU cpu: writes folder/<code>.csv and folder/<code>.txt"""
    pin([cpu])
    with open(folder / f"{code}.txt", "w", encoding="utf-8") as txt, open(folder / f"{code}.csv", "w", newline="") as f:
        say = lambda line: print(line, file=txt, flush=True)
        net = digraph.network(code)
        t0 = time.perf_counter()
        G = digraph.load(code)
        gc.collect()
        gc.freeze()  # the graph's millions of tuples never again in a collection
        say(f"{net.code} {net.name}: n={G.n:,} m={G.m:,}, loaded in {time.perf_counter() - t0:.1f} s; cpu {cpu}")
        records = csv.writer(f)
        records.writerow(["k", "s", "t", "dist", "outputs", "capped", "mismatch", "I_ns", "I_gap", "S_ns", "S_gap", *(f"{a}_1e{j}" for a in "IS" for j in MARKS)])
        marks = [10**j for j in MARKS]
        pad = lambda times: times + [""] * (len(marks) - len(times))
        for k in K:
            Q, drawn = pairs(G, PAIRS, k, SEED)
            dists = " ".join(f"{d}:{c}" for d, c in sorted(Counter(d for *_, d in Q).items()))
            tick = time.perf_counter()
            done = outputs = capped = mismatch = 0
            speedups = []
            at = [[] for _ in marks]  # the speed-ups at the cap 10^j
            for s, t, d in Q:
                if done and time.perf_counter() - tick > BUDGET:
                    break
                oi, hi, ni, gi, mi = measure(bsdfs(G, s, t, k), CAP, marks)
                os_, hs, ns, gs, ms = measure(flashlight(G, s, t, k), CAP, marks)
                bad = (oi, hi) != (os_, hs)
                records.writerow([k, s, t, d, os_, int(os_ == CAP), int(bad), ni, gi, ns, gs, *pad(mi), *pad(ms)])
                f.flush()
                speedups.append(ns / ni)
                for i, a in enumerate(at):
                    a.append((ms[i] if i < len(ms) else ns) / (mi[i] if i < len(mi) else ni))
                done += 1
                outputs += os_
                capped += os_ == CAP
                mismatch += bad
            early = f" (at the caps {'/'.join(f'1e{j}' for j in MARKS)}: {'/'.join(f'{geo(a):.2f}' for a in at)})" if MARKS and speedups else ""
            say(f"k={k:2}: {done} of {len(Q)} pairs ({drawn:,} drawn; dist {dists}), {outputs:,} paths, {capped} capped, {mismatch} mismatches, "
                f"speed-up S/I geo {geo(speedups) if speedups else math.nan:.2f}{early} in {time.perf_counter() - tick:,.0f} s")
            if len(Q) < PAIRS:
                say(f"k={k}: only {len(Q)} pairs within distance k in {DRAWS:,} draws")
            if done < len(Q):
                say(f"k={k}: time budget used up after {done} of {len(Q)} pairs; the larger k are skipped")
                break


def main():
    folder = Path(__file__).parent / "results" / f"{time.strftime('%Y-%m-%d_%H%M%S')}_networks"
    folder.mkdir(parents=True)
    cpus = p_cores()
    free = queue.Queue()
    for cpu in cpus:
        free.put(cpu)

    def child(code):
        """run_network in a fresh process on a free core; its text output when it ends"""
        cpu = free.get()
        try:
            p = multiprocessing.Process(target=run_network, args=(code, folder, cpu))
            p.start()
            p.join()
        finally:
            free.put(cpu)
        text = (folder / f"{code}.txt").read_text(encoding="utf-8").rstrip("\n")
        return text + ("" if p.exitcode == 0 else f"\nexit code {p.exitcode}")

    head = f"{len(digraph.NETWORKS)} networks, {len(cpus)} at a time, pinned to logical CPUs {' '.join(map(str, cpus))}; output in {folder}"
    print(head, flush=True)
    start = time.time()
    with open(folder / "summary.md", "w", encoding="utf-8") as md:
        md.write(f"# {folder.name}\n\n`python {' '.join(sys.argv)}`\n\nStarted {time.strftime('%Y-%m-%d %H:%M:%S')}; {versions()}.\n\n")
        md.write(f"k = {K[0]}..{K[-1]}, {PAIRS} pairs per network and k (seed {SEED}), at most {CAP:,} paths per run (timed also at the first {', '.join(f'{10**j:,}' for j in MARKS) or '-'}), a time budget of {BUDGET:,} s per network and k.\n\n```\n{head}\n")
        md.flush()
        with ThreadPoolExecutor(len(cpus)) as pool:
            for done in as_completed([pool.submit(child, code) for code in digraph.NETWORKS]):
                text = done.result()
                print(text, flush=True)
                md.write(text + "\n")
                md.flush()
        s = int(time.time() - start)
        md.write(f"```\n\nFinished {time.strftime('%Y-%m-%d %H:%M:%S')}, after {s // 3600}:{s % 3600 // 60:02}:{s % 60:02}.\n")


if __name__ == "__main__":
    main()
