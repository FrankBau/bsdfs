"""Digraph -- a compact, immutable directed graph: a tuple of successors and a tuple of predecessors per node id, nothing else.

    G = load("CS")            a network of NETWORKS by code or name ("citeseer"), parsed once, then read from a cache
    G.succ[v], G.pred[v]      tuples of node ids, ascending; () for ids without such arcs
    G.nodes                   the ids with at least one arc, ascending; G.n = len(G.nodes)
    G.m                       the number of arcs

The algorithms use only G.succ and G.pred. A NetworkX DiGraph has the same attributes, so the algorithms also run on NetworkX graphs.
Node ids are the file's ids, never remapped. Self-loops are dropped and parallel arcs merged. An undirected network (KONECT "% sym" in the
first line, SNAP *.ungraph.*) gets both directions of every edge.

The networks are read from the folder in the environment variable DATAPATH:

    $DATAPATH/networks/        the downloaded files, unpacked, at the paths in the column "file" of NETWORKS:
        citeseer/out.citeseer       a KONECT network: download.tsv.<name>.tar.bz2 unpacks to <name>/out.<name>
        roadNet-CA.txt              a SNAP network: <name>.txt.gz, unpacked or not (the .gz is read as well)
        ...
    $DATAPATH/csr/             a cache, written by the first load of a network: <name>.npz, the graph as compressed sparse rows

Run this file directly for a self-check of the algorithms on Digraph copies of random graphs, against bsdfs_trivial:

    python digraph.py
"""

import os
from collections import namedtuple
from pathlib import Path

import numpy as np

Network = namedtuple("Network", "code name file n m")

NETWORKS = {net.code: net for net in [  # code (as in the paper), name, file below $DATAPATH/networks, the expected n and m (Table 1)
    Network("CS", "citeseer", "citeseer/out.citeseer", 384054, 1744590),
    Network("PC", "patentcite", "patentcite/out.patentcite", 3774768, 16518947),
    Network("R0", "roadNet-CA", "roadNet-CA.txt", 1965206, 5533214),
    Network("R1", "roadNet-TX", "roadNet-TX.txt", 1379917, 3843320),
    Network("RD", "roadNet-PA", "roadNet-PA.txt", 1088092, 3083796),
    Network("CA", "com-amazon", "com-amazon/out.com-amazon", 334863, 1851744),
    Network("G0", "web-Google", "web-Google/out.web-Google", 875713, 5105039),
    Network("HUi", "zhishi-hudong-internallink", "zhishi-hudong-internallink/out.zhishi-hudong-internallink", 1974655, 14682258),
    Network("WT", "trec-wt10g", "trec-wt10g/out.trec-wt10g", 1601787, 8063026),
    Network("CD", "com-dblp.ungraph", "com-dblp.ungraph.txt", 317080, 2099732),
    Network("PL", "soc-pokec-relationships", "soc-pokec-relationships/out.soc-pokec-relationships", 1632803, 30622564),
    Network("BS", "web-BerkStan", "web-BerkStan/out.web-BerkStan", 685230, 7600595),
    Network("CY", "com-youtube", "com-youtube/out.com-youtube", 1134890, 5975248),
    Network("LJ", "soc-LiveJournal1", "soc-LiveJournal1/out.soc-LiveJournal1", 4846609, 68475391),
    Network("Ten", "wiki_talk_en", "wiki_talk_en/out.wiki_talk_en", 2863439, 8925670),
    Network("Wes", "wikipedia_link_es", "wikipedia_link_es/out.wikipedia_link_es", 3033373, 46652467),
    Network("FL", "flickr-growth", "flickr-growth/out.flickr-growth", 2302925, 33140017),
    Network("ID", "dimacs10-in-2004", "dimacs10-in-2004/out.dimacs10-in-2004", 1382867, 27182946),
    Network("SK", "as-skitter", "as-skitter/out.as-skitter", 1696415, 22190596),
    Network("Scd", "petster-carnivore", "petster-carnivore/out.petster-carnivore", 623748, 31390332),
]}


def network(key):
    """the Network with code or name key"""
    for net in NETWORKS.values():
        if key in (net.code, net.name):
            return net
    raise KeyError(f"{key}: no such network, the codes are {', '.join(NETWORKS)}")


class Digraph:
    def __init__(self, succ, pred, nodes, m):
        self.succ, self.pred, self.nodes, self.m = succ, pred, nodes, m

    @property
    def n(self):
        return len(self.nodes)

    @classmethod
    def from_csr(cls, succ_off, succ, pred_off, pred):
        dim = len(succ_off) - 1
        ids = np.arange(dim, dtype=np.int64).astype(object)  # one int object per id, shared by all tuples

        def tuples(off, flat):
            flat = ids[flat].tolist()
            off = off.tolist()
            return [tuple(flat[a:b]) for a, b in zip(off, off[1:])]  # tuple([]) is the shared ()

        used = np.flatnonzero((np.diff(succ_off) > 0) | (np.diff(pred_off) > 0))
        return cls(tuples(succ_off, succ), tuples(pred_off, pred), ids[used].tolist(), int(succ_off[-1]))

    @classmethod
    def from_edges(cls, edges, dim=0):
        """from (tail, head) pairs of int ids; dim > max id keeps isolated ids addressable"""
        uv = np.array(list(edges), dtype=np.int64).reshape(-1, 2)
        return cls.from_csr(*csr(uv[:, 0], uv[:, 1], dim=dim))


def csr(u, v, symmetric=False, dim=0):
    """tails u, heads v -> (succ_off, succ, pred_off, pred), loops dropped, parallel arcs merged, every list ascending"""
    if symmetric:
        u, v = np.concatenate([u, v]), np.concatenate([v, u])
    keep = u != v
    u, v = u[keep], v[keep]
    dim = max(dim, int(max(u.max(), v.max())) + 1 if len(u) else 0)
    key = np.unique(u * dim + v)  # sorted by (tail, head), duplicates merged
    u, v = key // dim, key % dim
    succ_off = np.zeros(dim + 1, np.int64)
    np.cumsum(np.bincount(u, minlength=dim), out=succ_off[1:])
    pred_off = np.zeros(dim + 1, np.int64)
    np.cumsum(np.bincount(v, minlength=dim), out=pred_off[1:])
    pred = u[np.argsort(v, kind="stable")]  # by head, and by tail within a head since u is sorted
    return succ_off, v.astype(np.uint32), pred_off, pred.astype(np.uint32)


def read_edges(path):
    """(tails, heads, symmetric) of a KONECT (out.*) or SNAP (*.txt) edge-list file, plain or gzipped"""
    import gzip

    import pandas as pd

    with (gzip.open if path.suffix == ".gz" else open)(path, "rt") as f:
        first = f.readline()
    symmetric = first.startswith("% sym") or ".ungraph." in path.name
    comment = "%" if first.startswith("%") else "#"
    df = pd.read_csv(path, sep=r"\s+", comment=comment, header=None, usecols=[0, 1], dtype=np.int64, engine="c")
    return df[0].to_numpy(), df[1].to_numpy(), symmetric


def datapath():
    """the folder in the environment variable DATAPATH (see the module's docstring)"""
    if "DATAPATH" not in os.environ:
        raise SystemExit("set the environment variable DATAPATH to the folder that holds networks/ (see digraph.py or README.md)")
    return Path(os.environ["DATAPATH"])


def load(key):
    """the network with code or name key as a Digraph; the first call parses the file and writes the cache $DATAPATH/csr/<name>.npz"""
    net = network(key)
    cache = datapath() / "csr" / f"{net.name}.npz"
    if not cache.exists():
        path = datapath() / "networks" / net.file
        if not path.exists() and path.with_name(path.name + ".gz").exists():
            path = path.with_name(path.name + ".gz")
        u, v, symmetric = read_edges(path)
        succ_off, succ, pred_off, pred = csr(u, v, symmetric)
        cache.parent.mkdir(exist_ok=True)
        np.savez(cache, succ_off=succ_off, succ=succ, pred_off=pred_off, pred=pred)
    with np.load(cache) as z:
        G = Digraph.from_csr(z["succ_off"], z["succ"], z["pred_off"], z["pred"])
    if (G.n, G.m) != (net.n, net.m):
        print(f"warning: {net.name} has n={G.n:,} m={G.m:,}, expected n={net.n:,} m={net.m:,}")
    return G


if __name__ == "__main__":
    import bsdfs_trivial
    from bsdfs import bsdfs
    from simple_search import simple_search

    RUNS = 10_000

    for n in range(2, 8):
        outputs = 0
        for G, s, t, k in bsdfs_trivial.random_instances(n, RUNS):
            D = Digraph.from_edges(G.edges, dim=n)
            expected = list(map(list, bsdfs_trivial.bsdfs_trivial(D, s, t, k)))
            for name, got in [("bsdfs", bsdfs(D, s, t, k)), ("bsdfs init", bsdfs(D, s, t, k, init=True)), ("simple_search", simple_search(D, s, t, k))]:
                got = list(map(list, got))
                assert got == expected, f"{name} {s=} {t=} {k=} edges={sorted(G.edges)}\n  got      {got}\n  expected {expected}"
            outputs += len(expected)
        print(f"n={n}  {RUNS:,} random digraphs as Digraph ok: bsdfs, bsdfs with init and simple_search agree with bsdfs_trivial on {outputs:,} outputs.")
