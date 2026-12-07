"""Downloads the 20 networks of the paper (digraph.NETWORKS) into $DATAPATH/networks, in the layout that digraph.load expects:

    python download_networks.py [CODE ...]       default all: about 1.3 GB to download, 5 GB unpacked (and 3 GB for the cache of digraph.load)

KONECT networks (konect.unamur.be, formerly konect.cc) come as download.tsv.<name>.tar.bz2 and are unpacked to <name>/out.<name>; SNAP networks
(snap.stanford.edu) are kept as <name>.txt.gz, which digraph.load reads directly. Files already present are skipped.
"""

import shutil
import sys
import tarfile
import urllib.request

import digraph

KONECT = "https://konect.unamur.be/files/download.tsv.{name}.tar.bz2"
SNAP = {"roadNet-CA.txt": "https://snap.stanford.edu/data/roadNet-CA.txt.gz",
        "roadNet-TX.txt": "https://snap.stanford.edu/data/roadNet-TX.txt.gz",
        "roadNet-PA.txt": "https://snap.stanford.edu/data/roadNet-PA.txt.gz",
        "com-dblp.ungraph.txt": "https://snap.stanford.edu/data/bigdata/communities/com-dblp.ungraph.txt.gz"}


def fetch(url, path):
    print(f"{url} -> {path}", flush=True)
    part = path.with_name(path.name + ".part")
    with urllib.request.urlopen(url) as r, open(part, "wb") as f:
        shutil.copyfileobj(r, f)
    part.replace(path)


def main():
    folder = digraph.datapath() / "networks"
    folder.mkdir(parents=True, exist_ok=True)
    for code in sys.argv[1:] or digraph.NETWORKS:
        net = digraph.network(code)
        target = folder / net.file
        if target.exists() or target.with_name(target.name + ".gz").exists():
            continue
        if net.file in SNAP:
            fetch(SNAP[net.file], target.with_name(target.name + ".gz"))
        else:
            archive = folder / f"download.tsv.{net.name}.tar.bz2"
            if not archive.exists():
                fetch(KONECT.format(name=net.name), archive)
            with tarfile.open(archive) as tar:
                tar.extractall(folder, filter="data")
            archive.unlink()
        assert target.exists() or target.with_name(target.name + ".gz").exists(), f"{net.name}: {net.file} not found after the download"


if __name__ == "__main__":
    main()
