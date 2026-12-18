// bcdfs.h -- BC-DFS as published (PVLDB 13(4), 2019, and VLDB Journal 30(5), 2021), a line-by-line port of ../bcdfs.py without its trace:
// all barriers start at 0, a fruitless call sets bar[u] := k - |S| + 1, and a fruitful one calls UpdateBarrier, which writes only under its
// guard bar[u] > l. It outputs simple s-t paths with at most k edges, in the order of the successor lists, but can miss some.
#pragma once
#include <algorithm>
#include <vector>

#include "instances.h"

namespace missing {

struct BcdfsPublished {
    const Digraph& G;
    const int t, k;
    std::vector<int> bar;
    std::vector<int> S;
    std::vector<bool> onS;
    std::vector<Path> paths;

    BcdfsPublished(const Digraph& G, int s, int t, int k) : G(G), t(t), k(k), bar(G.succ.size(), 0), onS(G.succ.size(), false) { search(s); }

    void update_barrier(int u, int l) {
        if (bar[u] > l) {
            bar[u] = l;
            for (int v : G.pred[u])
                if (!onS[v]) update_barrier(v, l + 1);
        }
    }

    int search(int u) {
        int F = k + 1;
        S.push_back(u);
        onS[u] = true;
        const int length = static_cast<int>(S.size()) - 1;  // the edges of the stack path
        if (u == t) {
            paths.push_back(Path(S.begin(), S.end()));
            S.pop_back();
            onS[u] = false;
            return 0;
        } else if (length < k) {
            for (int v : G.succ[u])
                if (!onS[v] && length + 1 + bar[v] <= k) {
                    const int f = search(v);
                    if (f != k + 1) F = std::min(F, f + 1);
                }
        }
        if (F == k + 1)
            bar[u] = k - length + 1;
        else
            update_barrier(u, F);
        S.pop_back();
        onS[u] = false;
        return F;
    }
};

}  // namespace missing
