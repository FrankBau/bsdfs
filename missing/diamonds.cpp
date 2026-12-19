// diamonds.cpp -- the diamond digraphs D_d, given to the JOIN of their public C++ code (the submodule JOIN/, unchanged).
//
// D_d consists of the arc (s, t), a chain of d diamonds from s to a node u (each diamond two parallel paths of length 2), and a path of
// length 2d - 1 from u back to s; k = 4d. Walks of length 2d lead from s to u and from u to t, so their Algorithm 3 (calculate_middle_vertices)
// makes u a middle vertex, and JOIN computes the 2^d halves from s to u, besides the half (s, t). But the only half from u to t passes
// through s, and (s, t) is the only simple path, so the running time of JOIN is not polynomial in the number of its outputs. This agrees
// with the bounds stated for JOIN, O(k m alpha) time and O(alpha) space: alpha counts the s-t walks of length at most k, 2^d + 1 on D_d.
// JOIN reports the numbers of its halves on cout ("PL computed", "PR computed"); this program reads
// them and checks, for d = 1 .. D_MAX, that JOIN outputs (s, t) alone after 2^d + 1 left halves and 2 right halves, and that BS-DFS
// (bsdfs.h) outputs (s, t) alone too. It prints the times of both, and returns 1 if a check fails.

#include <chrono>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#include "StPathEnum.h"  // their code

#include "bsdfs.h"
#include "instances.h"

namespace {

const int D_MAX = 20;

// D_d with s = 0 and t = 1; the arcs in the order of the adjacency lists
missing::Instance diamonds(int d) {
    missing::Instance I{5 * d, 6 * d, 0, 1, 4 * d, {}};
    int next = 2, c = I.s;
    for (int i = 1; i <= d; i++) {  // the diamond from c to c_i over p and q
        const int p = next++, q = next++, ci = next++;
        I.edges.insert(I.edges.end(), {{c, p}, {c, q}, {p, ci}, {q, ci}});
        c = ci;
    }
    for (int j = 1; j <= 2 * d - 2; j++) {  // the path from u = c_d back to s
        I.edges.push_back({c, next});
        c = next++;
    }
    I.edges.push_back({c, I.s});
    I.edges.push_back({I.s, I.t});
    return I;
}

// the number in JOIN's report line starting with prefix, or -1
long long reported(const std::string& log, const std::string& prefix) {
    std::istringstream in(log);
    std::string line;
    while (std::getline(in, line))
        if (line.rfind(prefix, 0) == 0) return std::stoll(line.substr(prefix.size()));
    return -1;
}

double since(std::chrono::steady_clock::time_point t0) { return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count(); }

}  // namespace

int main() {
    const std::vector<missing::Path> only = {{0, 1}};  // (s, t)
    bool ok = true;
    std::cout << std::fixed << std::setprecision(6);
    for (int d = 1; d <= D_MAX; d++) {
        const missing::Instance I = diamonds(d);

        GraphMap g;
        for (const auto& [u, v] : I.edges) g.insert(u, v);
        StaticGraphStPathCalculation e(I.s, I.t, I.k, g, true);  // as their main.cpp does; JOIN keeps the paths
        Paths paths;
        double run_time = 0, cpu_time = 0;
        std::ostringstream log;  // JOIN reports its progress on cout
        std::streambuf* out = std::cout.rdbuf(log.rdbuf());
        auto t0 = std::chrono::steady_clock::now();
        e.calculate_st_k_paths_join(paths, run_time, cpu_time);
        const double join_seconds = since(t0);
        std::cout.rdbuf(out);
        const long long left = reported(log.str(), "PL computed: "), right = reported(log.str(), "PR computed: ");

        const missing::Digraph G(I);
        t0 = std::chrono::steady_clock::now();
        const missing::Bsdfs bsdfs(G, I.s, I.t, I.k);
        const double bsdfs_seconds = since(t0);

        const bool fine = paths.paths == only && left == (std::int64_t{1} << d) + 1 && right == 2 && bsdfs.paths == only;
        ok = ok && fine;
        std::cout << "D_" << d << ", n = " << I.n << ", m = " << I.m << ", k = " << I.k << ": JOIN outputs " << paths.paths.size() << " path after "
                  << left << " left and " << right << " right halves, in " << join_seconds << " s; BS-DFS outputs " << bsdfs.paths.size() << " path, in "
                  << bsdfs_seconds << " s" << (fine ? "" : "  <- check failed") << std::endl;
    }
    std::cout << (ok ? "as claimed, JOIN computes 2^d + 1 left halves for its only output (s, t)" : "a check failed") << std::endl;
    return ok ? 0 : 1;
}
