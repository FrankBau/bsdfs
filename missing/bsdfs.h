// bsdfs.h -- the reference of missing.cpp: BS-DFS, a line-by-line port of ../bsdfs.py (the tight scheme with the initial reverse BFS from t
// and the cut of the cascades), and the depth-limited DFS of ../bsdfs_trivial.py, which checks the port on every instance.
// Both output every simple s-t path with at most k edges, in the order of the successor lists.
#pragma once
#include <algorithm>
#include <cstddef>
#include <vector>

#include "instances.h"

namespace missing {

struct Bsdfs {
    const Digraph& G;
    const int t, k;
    std::vector<int> barrier;  // k (blocked at every depth) until the initial BFS or a cascade lowers it
    std::vector<int> S;        // the stack, with
    std::vector<bool> onS;     // O(1) membership
    std::vector<Path> paths;

    Bsdfs(const Digraph& G, int s, int t, int k) : G(G), t(t), k(k), barrier(G.succ.size(), k), onS(G.succ.size(), false) {
        barrier[t] = 0;
        cascade(t);  // the initial reverse BFS: the stack is empty, a BFS from t to distance k - 1
        search(s);
    }

    void cascade(int v) {
        std::vector<int> queue{v};
        for (std::size_t head = 0; head < queue.size(); head++) {
            const int q = queue[head];
            const int d = barrier[q] + 1;
            if (d >= k) break;  // the cut: no barrier exceeds k, and the queue ascends
            for (int p : G.pred[q])
                if (barrier[p] > d && !onS[p]) {
                    barrier[p] = d;
                    queue.push_back(p);
                }
        }
    }

    int search(int v) {
        S.push_back(v);
        onS[v] = true;
        const int h = static_cast<int>(S.size()) - 1;
        int sd = k + 1;
        for (int w : G.succ[v])
            if (barrier[w] + h < k) {
                if (w == t) {
                    Path p(S.begin(), S.end());
                    p.push_back(t);
                    paths.push_back(p);
                    sd = 1;
                } else if (!onS[w]) {
                    const int d = search(w);
                    sd = std::min(sd, d + 1);
                }
            }
        if (sd < k + 1) {
            barrier[v] = sd;
            cascade(v);
        } else {
            barrier[v] = k + 1 - h;
        }
        S.pop_back();
        onS[v] = false;
        return sd;
    }
};

struct DepthLimitedDfs {
    const Digraph& G;
    const int t, k;
    std::vector<int> S;
    std::vector<bool> onS;
    std::vector<Path> paths;

    DepthLimitedDfs(const Digraph& G, int s, int t, int k) : G(G), t(t), k(k), onS(G.succ.size(), false) { search(s); }

    void search(int v) {
        S.push_back(v);
        onS[v] = true;
        const int h = static_cast<int>(S.size()) - 1;
        for (int w : G.succ[v])
            if (h < k) {
                if (w == t) {
                    Path p(S.begin(), S.end());
                    p.push_back(t);
                    paths.push_back(p);
                } else if (!onS[w]) {
                    search(w);
                }
            }
        S.pop_back();
        onS[v] = false;
    }
};

}  // namespace missing
