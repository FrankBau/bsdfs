// their_paths.cpp -- the paths of their BC-DFS and their JOIN, for every query of a file, on one graph.
//
// Their code is the submodule JOIN/ (github.com/zhengminlai/JOIN), compiled unchanged. Like their main.cpp, this file reads the graph with
// their read_graph_map and calls calculate_st_k_paths_baseline (their BC-DFS) and calculate_st_k_paths_join (their JOIN, with the arguments
// of their main.cpp), here for every query "s t k" of QUERYFILE, and writes their paths to OUTFILE:
//
//   query <s> <t> <k>
//   bcdfs <count> <paths>   the count their BC-DFS returns, then its paths, one per line, the nodes separated by blanks
//   join <count> <paths>    likewise for their JOIN
//
// The graph is read once, for all queries: each calculation copies it (StPathEnum.cpp), so a query cannot change it for the next one.
// It extends the one-query test_driver.cpp of our first runs, so that missing_paths.py reads a large graph once and not once per query.
//
//   their_paths EDGEFILE QUERYFILE OUTFILE   EDGEFILE: one arc "u v" per line, blank separated, as their main.cpp reads it
//   their_paths --compiler                   prints the compiler, as a tag and a name: their JOIN depends on the standard library (README.md)
#include <fstream>
#include <iostream>
#include <streambuf>
#include <string>

#include "StPathEnum.h"  // their code
#include "util.h"        // their read_graph_map

namespace {

// their code reports its progress on cout; this buffer drops it
struct Discard : std::streambuf {
    int overflow(int c) override { return traits_type::not_eof(c); }
};

std::string compiler() {
#if defined(_MSC_VER)
    return "msvc MSVC " + std::to_string(_MSC_VER);
#elif defined(__clang__)
    return std::string("clang Clang ") + __clang_version__;
#elif defined(__GNUC__)
    return std::string("gcc GCC ") + __VERSION__;
#else
    return "cc an unknown compiler";
#endif
}

void write(std::ofstream& out, const char* name, unsigned count, const Paths& paths) {
    out << name << ' ' << count << ' ' << paths.paths.size() << '\n';
    for (const auto& path : paths.paths) {
        for (std::size_t i = 0; i < path.size(); ++i) out << (i ? " " : "") << path[i];
        out << '\n';
    }
}

}  // namespace

int main(int argc, char** argv) {
    if (argc == 2 && std::string(argv[1]) == "--compiler") {
        std::cout << compiler() << std::endl;
        return 0;
    }
    if (argc != 4) {
        std::cerr << "usage: their_paths EDGEFILE QUERYFILE OUTFILE | their_paths --compiler" << std::endl;
        return 2;
    }
    Discard discard;
    std::streambuf* console = std::cout.rdbuf(&discard);
    GraphMap g;
    const int read = read_graph_map(argv[1], g, ' ');
    std::ifstream queries(argv[2]);
    std::ofstream out(argv[3]);
    if (!read || !queries || !out) {
        std::cout.rdbuf(console);
        std::cerr << "their_paths: cannot read " << argv[1] << " or " << argv[2] << ", or write " << argv[3] << std::endl;
        return 1;
    }
    unsigned s, t;
    int k;
    while (queries >> s >> t >> k) {
        out << "query " << s << ' ' << t << ' ' << k << '\n';
        {
            StaticGraphStPathCalculation e(s, t, k, g, false);
            Paths paths;
            const unsigned count = e.calculate_st_k_paths_baseline(paths);
            write(out, "bcdfs", count, paths);
        }
        {
            StaticGraphStPathCalculation e(s, t, k, g, true);  // as their main.cpp calls it
            Paths paths;
            double run_time = 0, cpu_time = 0;
            const unsigned count = e.calculate_st_k_paths_join(paths, run_time, cpu_time);
            write(out, "join", count, paths);
        }
    }
    std::cout.rdbuf(console);
    return out ? 0 : 1;
}
