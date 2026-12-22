// fish.cpp -- the fish digraphs F_d, given to the JOIN of their public C++ code (the submodule JOIN/, unchanged).
//
// F_d consists of a ring of 2d diamonds (each diamond two parallel paths of length 2) through the nodes c_0 = u, c_1, ..., c_{2d-1}, and the arcs
// (s, u) and (u, t); k = 4d + 2. The only simple s-t path is (s, u, t). Walks of length 2d + 1 lead from s to v = c_d and from v to t, around
// the ring through u, so their Algorithm 3 (calculate_middle_vertices) makes v a middle vertex, besides u. JOIN then computes the 2^d halves
// from s to v and the 2^d halves from v to t, besides the halves (s, u) and (u, t), and joins all 4^d pairs at v, each of which passes through
// u twice and is dropped. So the running time of JOIN is not polynomial in the number of its outputs. This agrees with the bounds stated for
// JOIN, O(k m alpha) time and O(alpha) space: alpha counts the s-t walks of length at most k, 4^d + 1 on F_d.
// JOIN reports the numbers of its halves on cout ("PL computed", "PR computed"); this program reads them and checks, for d = 1 .. D_MAX, that
// the middle vertices of JOIN are u (of the paths of length 2) and v (of length 4d + 2), that JOIN outputs (s, u, t) alone after 2^d + 1 left
// and 2^d + 1 right halves, and that BS-DFS (bsdfs.h) outputs (s, u, t) alone too. It prints the times of both, and returns 1 if a check fails.

#include <chrono>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>

#include "StPathEnum.h"  // their code

#include "bsdfs.h"
#include "instances.h"

namespace {

const int D_MAX = 12;

// F_d with s = 0, t = 1, c_j = 2 + j (u = c_0 = 2, v = c_d = 2 + d), then the two inner nodes of each diamond; the arcs in the order of the
// adjacency lists
missing::Instance fish(int d) {
    const int ring = 2 * d;
    missing::Instance I{2 + 3 * ring, 2 + 4 * ring, 0, 1, 4 * d + 2, {{0, 2}, {2, 1}}};
    int next = 2 + ring;
    for (int j = 0; j < ring; j++) {  // the diamond from c_j to c_{j+1} over p and q
        const int c = 2 + j, c1 = 2 + (j + 1) % ring, p = next++, q = next++;
        I.edges.insert(I.edges.end(), {{c, p}, {c, q}, {p, c1}, {q, c1}});
    }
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
    const std::vector<missing::Path> only = {{0, 2, 1}};  // (s, u, t)
    bool ok = true;
    std::cout << std::fixed << std::setprecision(6);
    for (int d = 1; d <= D_MAX; d++) {
        const missing::Instance I = fish(d);
        const NODE_TYPE u = 2, v = 2 + d;

        GraphMap g;
        for (const auto& [x, y] : I.edges) g.insert(x, y);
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
        std::map<uint, std::set<NODE_TYPE>> middle;  // the nonempty sets Pm(i), by path length i
        for (const auto& [length, vertices] : e.middle_vertices_map)
            if (!vertices.empty()) middle[length] = vertices;

        const missing::Digraph G(I);
        t0 = std::chrono::steady_clock::now();
        const missing::Bsdfs bsdfs(G, I.s, I.t, I.k);
        const double bsdfs_seconds = since(t0);

        const long long halves = (std::int64_t{1} << d) + 1;
        const bool fine = middle == std::map<uint, std::set<NODE_TYPE>>{{2, {u}}, {uint(I.k), {v}}} && paths.paths == only && left == halves &&
                          right == halves && bsdfs.paths == only;
        ok = ok && fine;
        std::cout << "F_" << d << ", n = " << I.n << ", m = " << I.m << ", k = " << I.k << ": JOIN outputs " << paths.paths.size() << " path after "
                  << left << " left and " << right << " right halves, in " << join_seconds << " s; BS-DFS outputs " << bsdfs.paths.size()
                  << " path, in " << bsdfs_seconds << " s" << (fine ? "" : "  <- check failed") << std::endl;
    }
    std::cout << (ok ? "as claimed, JOIN computes 2^d + 1 halves on each side, and joins 4^d pairs at v, for its only output (s, u, t)" : "a check failed")
              << std::endl;
    return ok ? 0 : 1;
}
