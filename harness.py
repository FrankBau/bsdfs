"""What networks.py and synth.py share: the distance test of the pair rule, pinning to performance cores, and the versions for summary.md."""

import os
import platform
import subprocess
import sys
from pathlib import Path


def distance(G, s, t, k):
    """dist(s, t) if it is at most k, else None: a bidirectional BFS that expands the smaller frontier, never beyond radii summing to k"""
    if s == t:
        return 0
    side = [({s: 0}, [s], G.succ), ({t: 0}, [t], G.pred)]
    radius = [0, 0]
    while side[0][1] and side[1][1] and radius[0] + radius[1] < k:
        i = 0 if len(side[0][1]) <= len(side[1][1]) else 1
        seen, frontier, adj = side[i]
        other = side[1 - i][0]
        radius[i] += 1
        nxt = []
        for v in frontier:
            for w in adj[v]:
                if w not in seen:
                    if w in other:  # the two balls were disjoint, so this is the first meeting and dist = radius[i] + other[w]
                        return radius[i] + other[w]
                    seen[w] = radius[i]
                    nxt.append(w)
        side[i] = (seen, nxt, adj)
    return None


def p_cores():
    """one logical CPU per physical core of the fastest efficiency class (Windows: GetLogicalProcessorInformationEx; on a hybrid CPU such as the
    i7-14700K the performance cores, without their sibling threads); elsewhere every logical CPU"""
    try:
        import ctypes
        from ctypes import wintypes

        k32 = ctypes.WinDLL("kernel32")
    except (ImportError, OSError, AttributeError):
        return list(range(os.cpu_count()))
    size = wintypes.DWORD(0)
    k32.GetLogicalProcessorInformationEx(0, None, ctypes.byref(size))  # 0 = RelationProcessorCore
    buf = ctypes.create_string_buffer(size.value)
    if not k32.GetLogicalProcessorInformationEx(0, buf, ctypes.byref(size)):
        return list(range(os.cpu_count()))
    raw, off, cores = buf.raw, 0, []
    while off < size.value:  # SYSTEM_LOGICAL_PROCESSOR_INFORMATION_EX: Relationship, Size, then PROCESSOR_RELATIONSHIP: Flags, EfficiencyClass, ..., GroupMask[0].Mask at 32
        mask = int.from_bytes(raw[off + 32 : off + 40], "little")
        cores.append((raw[off + 9], (mask & -mask).bit_length() - 1))  # the efficiency class and the core's first logical CPU
        off += int.from_bytes(raw[off + 4 : off + 8], "little")
    best = max(e for e, _ in cores)
    return [cpu for e, cpu in cores if e == best]


def pin(cpus):
    """pin this process to the logical CPUs cpus (where the OS supports it; not on macOS); empty: leave it unpinned"""
    if cpus:
        import psutil

        if hasattr(psutil.Process, "cpu_affinity"):
            psutil.Process().cpu_affinity(list(cpus))


def cpu_name():
    """the processor's brand string (Windows: from the registry), else platform.processor()"""
    try:
        import winreg

        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as key:
            return " ".join(winreg.QueryValueEx(key, "ProcessorNameString")[0].split())
    except (ImportError, OSError):
        return platform.processor() or "unknown CPU"


def git_version():
    """git describe of this repository, or a note why there is none"""
    try:
        r = subprocess.run(["git", "-C", str(Path(__file__).parent), "describe", "--always", "--dirty"], capture_output=True, text=True, check=False)
    except OSError:
        return "git not found"
    return f"git {r.stdout.strip()}" if r.returncode == 0 else "no git commit"


def versions():
    """Python, NumPy, NetworkX, git, CPU and OS, for summary.md"""
    import networkx
    import numpy

    return f"Python {sys.version.split()[0]}, NumPy {numpy.__version__}, NetworkX {networkx.__version__}, {git_version()}, {cpu_name()}, {platform.platform()}"
