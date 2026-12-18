// missing.cpp -- the simple s-t paths with at most k edges that BC-DFS and JOIN miss, counted with their public C++ code.
//
// Their code is github.com/zhengminlai/JOIN, the source code of JOIN named in arXiv:2012.11128; it is the submodule JOIN/ and is compiled
// unchanged. It contains BC-DFS (calculate_st_k_paths_baseline) and JOIN (calculate_st_k_paths_join); this file adds a main that calls them
// as their main.cpp does, on random digraphs with N_MIN .. N_MAX nodes (instances.h). On each instance, the reference is BS-DFS (bsdfs.h),
// checked against a depth-limited DFS, and three enumerators are compared with it, as sets of paths: BC-DFS as published (bcdfs.h, our port
// of the pseudocode), their BC-DFS and their JOIN.
//
// Run it in this folder; it writes results/<date>_<time>_missing-<compiler>/ with
//   summary.md     the settings, the counts per n, and the smallest instance for each combination of enumerators that miss paths on it;
//   instances.csv  one row per instance on which an enumerator misses a path or outputs a wrong or a repeated one;
//   sample.csv     the first SAMPLE instances per n with the outputs of bsdfs.h and bcdfs.h as counts and hashes, for check.py;
//   examples/      the smallest instances as edge files, one edge "u v" per line in the order drawn, as their main.cpp reads them.
#define _CRT_SECURE_NO_WARNINGS  // MSVC: std::localtime

#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <map>
#include <sstream>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

#include "StPathEnum.h"  // their code

#include "bcdfs.h"
#include "bsdfs.h"
#include "instances.h"

#ifndef RUNS
#define RUNS 100000  // instances per n; build with -DRUNS=1000 (/DRUNS=1000) for a smoke test
#endif

namespace missing {

const int N_MIN = 5, N_MAX = 10;
const std::uint64_t SAMPLE = 1000;  // instances per n for check.py

const int A = 3;  // the enumerators compared with BS-DFS
const char* const NAME[A] = {"published BC-DFS", "their BC-DFS", "their JOIN"};
const char* const KEY[A] = {"published", "bcdfs", "join"};

GraphMap their_graph(const Instance& I) {
    GraphMap g;
    for (const auto& [u, v] : I.edges) g.insert(u, v);
    return g;
}

std::vector<Path> their_bcdfs(const Instance& I) {
    GraphMap g = their_graph(I);
    StaticGraphStPathCalculation e(I.s, I.t, I.k, g, false);
    Paths paths;
    e.calculate_st_k_paths_baseline(paths);
    return paths.paths;
}

std::vector<Path> their_join(const Instance& I) {
    GraphMap g = their_graph(I);
    StaticGraphStPathCalculation e(I.s, I.t, I.k, g, true);
    Paths paths;
    double run_time = 0, cpu_time = 0;
    std::ostringstream discard;  // JOIN reports its progress on cout
    std::streambuf* out = std::cout.rdbuf(discard.rdbuf());
    e.calculate_st_k_paths_join(paths, run_time, cpu_time);
    std::cout.rdbuf(out);
    return paths.paths;
}

// the paths of a that are not in b; both sorted, without repeats
std::vector<Path> minus(const std::vector<Path>& a, const std::vector<Path>& b) {
    std::vector<Path> d;
    std::set_difference(a.begin(), a.end(), b.begin(), b.end(), std::back_inserter(d));
    return d;
}

struct Comparison {
    std::vector<Path> missed, wrong;
    long long repeated = 0;
};

// found against the reference, which is sorted
Comparison compare(const std::vector<Path>& reference, std::vector<Path> found) {
    std::sort(found.begin(), found.end());
    const auto end = std::unique(found.begin(), found.end());
    Comparison c;
    c.repeated = found.end() - end;
    found.erase(end, found.end());
    c.missed = minus(reference, found);
    c.wrong = minus(found, reference);
    return c;
}

// FNV-1a over the nodes of the lists, each list closed by a separator; check.py computes the same in Python
std::uint64_t fnv(const std::vector<Path>& lists) {
    std::uint64_t h = 14695981039346656037ULL;
    for (const Path& p : lists) {
        for (unsigned x : p) h = (h ^ (x + 1ULL)) * 1099511628211ULL;
        h *= 1099511628211ULL;
    }
    return h;
}

struct Tally {
    long long instances = 0, with_paths = 0, paths = 0;
    long long lossy[A] = {}, missed[A] = {}, wrong[A] = {}, repeated[A] = {};
};

struct Example {
    Instance I;
    std::uint64_t i = 0;
    long long paths = 0;
    std::vector<Path> missed[A];
};

std::string text(const Path& p) {
    std::string s;
    for (unsigned x : p) s += (s.empty() ? "" : " ") + std::to_string(x);
    return s;
}

std::string stamp(const char* format) {
    const std::time_t now = std::time(nullptr);
    char buf[32];
    std::strftime(buf, sizeof buf, format, std::localtime(&now));
    return buf;
}

// a line of output of a shell command, such as git describe, or "unknown"
std::string first_line(const std::string& command, const std::filesystem::path& scratch) {
    std::string line = "unknown";
    if (std::system((command + " > \"" + scratch.string() + "\"").c_str()) == 0) {
        std::ifstream in(scratch);
        std::getline(in, line);
    }
    std::filesystem::remove(scratch);
    return line;
}

// the compiler, as a name for summary.md and a tag for the folder name: their JOIN depends on the standard library (see README.md)
std::pair<std::string, std::string> compiler() {
#if defined(_MSC_VER)
    return {"MSVC " + std::to_string(_MSC_VER), "msvc"};
#elif defined(__clang__)
    return {std::string("Clang ") + __clang_version__, "clang"};
#elif defined(__GNUC__)
    return {std::string("GCC ") + __VERSION__, "gcc"};
#else
    return {"an unknown compiler", "cc"};
#endif
}

// 1234567 as 1,234,567
std::string grouped(long long x) {
    std::string s = std::to_string(x);
    for (int i = static_cast<int>(s.size()) - 3; i > 0; i -= 3) s.insert(static_cast<std::size_t>(i), ",");
    return s;
}

}  // namespace missing

int main() {
    using namespace missing;
    const auto [compiler_name, compiler_tag] = compiler();
    const std::string started = stamp("%Y-%m-%d %H:%M:%S");
    const std::filesystem::path dir = std::filesystem::path("results") / (stamp("%Y-%m-%d_%H%M%S") + "_missing-" + compiler_tag);
    std::filesystem::create_directories(dir / "examples");
    const std::string code_version = first_line("git describe --always --dirty", dir / "git.txt");
    const std::string join_version = first_line("git -C JOIN describe --always --dirty", dir / "git.txt");

    std::ofstream csv(dir / "instances.csv"), sample(dir / "sample.csv");
    csv << "n,i,m,s,t,k,paths";
    for (const char* field : {"missed", "wrong", "repeated"})
        for (int a = 0; a < A; a++) csv << ',' << field << '_' << KEY[a];
    csv << '\n';
    sample << "n,i,m,s,t,k,edges_hash,bsdfs_paths,bsdfs_hash,published_paths,published_hash\n";

    std::map<int, Tally> tally;
    std::map<int, Example> smallest;  // by the set of enumerators that miss paths, as a bit mask
    const auto t0 = std::chrono::steady_clock::now();
    for (int n = N_MIN; n <= N_MAX; n++) {
        Tally& T = tally[n];
        for (std::uint64_t i = 0; i < RUNS; i++) {
            const Instance I = draw(n, i);
            const Digraph G(I);
            const Bsdfs bsdfs(G, I.s, I.t, I.k);
            if (bsdfs.paths != DepthLimitedDfs(G, I.s, I.t, I.k).paths) {
                std::cerr << "BS-DFS differs from the depth-limited DFS on draw(" << n << ", " << i << ")\n";
                return 1;
            }
            const BcdfsPublished published(G, I.s, I.t, I.k);
            std::vector<Path> reference = bsdfs.paths;
            std::sort(reference.begin(), reference.end());
            const Comparison c[A] = {compare(reference, published.paths), compare(reference, their_bcdfs(I)), compare(reference, their_join(I))};

            T.instances++;
            T.with_paths += !reference.empty();
            T.paths += static_cast<long long>(reference.size());
            int mask = 0;
            bool odd = false;
            for (int a = 0; a < A; a++) {
                T.lossy[a] += !c[a].missed.empty();
                T.missed[a] += static_cast<long long>(c[a].missed.size());
                T.wrong[a] += static_cast<long long>(c[a].wrong.size());
                T.repeated[a] += c[a].repeated;
                if (!c[a].missed.empty()) mask |= 1 << a;
                odd = odd || !c[a].missed.empty() || !c[a].wrong.empty() || c[a].repeated > 0;
            }
            if (odd) {
                csv << n << ',' << i << ',' << I.m << ',' << I.s << ',' << I.t << ',' << I.k << ',' << reference.size();
                for (int a = 0; a < A; a++) csv << ',' << c[a].missed.size();
                for (int a = 0; a < A; a++) csv << ',' << c[a].wrong.size();
                for (int a = 0; a < A; a++) csv << ',' << c[a].repeated;
                csv << '\n';
            }
            if (mask) {
                auto it = smallest.find(mask);
                if (it == smallest.end() || std::tie(I.n, I.m, I.k) < std::tie(it->second.I.n, it->second.I.m, it->second.I.k)) {
                    Example& e = smallest[mask];
                    e.I = I;
                    e.i = i;
                    e.paths = static_cast<long long>(reference.size());
                    for (int a = 0; a < A; a++) e.missed[a] = c[a].missed;
                }
            }
            if (i < SAMPLE) {
                std::vector<Path> edges;
                for (const auto& [u, v] : I.edges) edges.push_back({static_cast<unsigned>(u), static_cast<unsigned>(v)});
                sample << n << ',' << i << ',' << I.m << ',' << I.s << ',' << I.t << ',' << I.k << ',' << fnv(edges) << ',' << bsdfs.paths.size() << ','
                       << fnv(bsdfs.paths) << ',' << published.paths.size() << ',' << fnv(published.paths) << '\n';
            }
        }
        const double seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        std::cout << "n = " << n << ": " << T.instances << " instances, " << T.paths << " paths; missed (instances / paths):";
        for (int a = 0; a < A; a++) std::cout << ' ' << NAME[a] << ' ' << T.lossy[a] << " / " << T.missed[a] << ';';
        std::cout << " after " << seconds << " s" << std::endl;
    }
    const double seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();

    std::ofstream md(dir / "summary.md");
    md << "# Paths missed by BC-DFS and JOIN\n\n";
    md << "- Run: `missing` (missing.cpp), built with " << compiler_name << ", started " << started << ", " << grouped(static_cast<long long>(seconds))
       << " s.\n";
    md << "- Versions: code " << code_version << ", JOIN submodule " << join_version << ".\n";
    md << "- Instances: n = " << N_MIN << ".." << N_MAX << ", " << grouped(RUNS) << " per n, seed " << SEED
       << "; m uniform in 1..n(n-1), the edges in the order drawn; s != t uniform, k uniform in 2..n-1, and the pair drawn again while the "
          "distance from s to t exceeds k (instances.h).\n";
    md << "- Reference: BS-DFS (bsdfs.h), equal to the depth-limited DFS on every instance.\n";
    md << "- Columns: instances with a missed path / missed paths.\n\n";
    md << "| n | instances | with paths | paths |";
    for (int a = 0; a < A; a++) md << ' ' << NAME[a] << " |";
    md << "\n|---|---|---|---|";
    for (int a = 0; a < A; a++) md << "---|";
    md << '\n';
    Tally all;
    for (const auto& [n, T] : tally) {
        md << "| " << n << " | " << grouped(T.instances) << " | " << grouped(T.with_paths) << " | " << grouped(T.paths) << " |";
        for (int a = 0; a < A; a++) md << ' ' << grouped(T.lossy[a]) << " / " << grouped(T.missed[a]) << " |";
        md << '\n';
        all.instances += T.instances;
        all.with_paths += T.with_paths;
        all.paths += T.paths;
        for (int a = 0; a < A; a++) {
            all.lossy[a] += T.lossy[a];
            all.missed[a] += T.missed[a];
            all.wrong[a] += T.wrong[a];
            all.repeated[a] += T.repeated[a];
        }
    }
    md << "| all | " << grouped(all.instances) << " | " << grouped(all.with_paths) << " | " << grouped(all.paths) << " |";
    for (int a = 0; a < A; a++) md << ' ' << grouped(all.lossy[a]) << " / " << grouped(all.missed[a]) << " |";
    md << "\n\nWrong paths (not simple s-t paths with at most k edges) and repeated ones:";
    for (int a = 0; a < A; a++) md << ' ' << NAME[a] << ' ' << grouped(all.wrong[a]) << " and " << grouped(all.repeated[a]) << (a + 1 < A ? ";" : ".\n");

    md << "\n## The smallest instances, by the enumerators that miss paths on them\n\n"
          "Smallest by n, then m, then k. Each is draw(n, i) of instances.h, and examples/<name>.txt holds its edges as their main.cpp reads them.\n";
    for (const auto& [mask, e] : smallest) {
        std::string name;
        for (int a = 0; a < A; a++)
            if (mask & (1 << a)) name += (name.empty() ? "" : "+") + std::string(KEY[a]);
        std::ofstream edges(dir / "examples" / (name + ".txt"));
        std::string list;
        for (const auto& [u, v] : e.I.edges) {
            edges << u << ' ' << v << '\n';
            list += (list.empty() ? "" : ", ") + std::to_string(u) + ' ' + std::to_string(v);
        }
        md << "\n### " << name << "\n\n";
        md << "draw(" << e.I.n << ", " << e.i << "): n = " << e.I.n << ", m = " << e.I.m << ", s = " << e.I.s << ", t = " << e.I.t << ", k = " << e.I.k
           << ", " << e.paths << " paths.\n\nEdges in order: " << list << ".\n\n";
        for (int a = 0; a < A; a++)
            if (!e.missed[a].empty()) {
                md << "- " << NAME[a] << " misses " << e.missed[a].size() << ':';
                for (const Path& p : e.missed[a]) md << " (" << text(p) << ')';
                md << '\n';
            }
    }
    std::cout << "written to " << dir.string() << std::endl;
    return 0;
}
