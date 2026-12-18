// graph_x.cpp -- graph X of the paper, given to the BC-DFS and the JOIN of their public C++ code (the submodule JOIN/, unchanged).
//
// X is the instance draw(6, 50340) of missing.cpp, the smallest on which BC-DFS as published and their BC-DFS both miss a path, with the
// nodes 0..5 renamed A E B C D F and the adjacency lists sorted, as in the paper. With s = A, t = F and k = 5, X has three paths:
// (A D F), (A E B C D F) and (A F). This program prints the paths that their BC-DFS and their JOIN output, and checks the paper's claim
// that their BC-DFS misses (A E B C D F), as BC-DFS as published does (../bcdfs.py) and as their BC-DFS does on the instance as drawn.

#include <algorithm>
#include <iostream>
#include <iterator>
#include <sstream>
#include <string>
#include <vector>

#include "StPathEnum.h"  // their code

namespace {

// X: its arcs in the order of its adjacency lists, which their GraphMap keeps
const char* const ARCS[] = {"AD", "AE", "AF", "BC", "CD", "DA", "DC", "DF", "EA", "EB", "FD"};
const char SOURCE = 'A', TARGET = 'F';
const int BOUND = 5;
const std::vector<std::string> PATHS = {"ADF", "AEBCDF", "AF"};  // the simple A-F paths of X with at most 5 arcs, sorted

unsigned node(char c) { return static_cast<unsigned>(c - 'A'); }

GraphMap graph_x() {
    GraphMap g;
    for (const char* arc : ARCS) g.insert(node(arc[0]), node(arc[1]));
    return g;
}

std::vector<std::string> letters(const Paths& paths) {
    std::vector<std::string> found;
    for (const auto& p : paths.paths) {
        std::string s;
        for (unsigned x : p) s += static_cast<char>('A' + x);
        found.push_back(s);
    }
    return found;
}

std::vector<std::string> their_bcdfs() {
    GraphMap g = graph_x();
    StaticGraphStPathCalculation e(node(SOURCE), node(TARGET), BOUND, g, false);  // count_only = false: keep the paths
    Paths paths;
    e.calculate_st_k_paths_baseline(paths);
    return letters(paths);
}

std::vector<std::string> their_join() {
    GraphMap g = graph_x();
    StaticGraphStPathCalculation e(node(SOURCE), node(TARGET), BOUND, g, true);  // as their main.cpp does; JOIN keeps the paths
    Paths paths;
    double run_time = 0, cpu_time = 0;
    std::ostringstream discard;  // JOIN reports its progress on cout
    std::streambuf* out = std::cout.rdbuf(discard.rdbuf());
    e.calculate_st_k_paths_join(paths, run_time, cpu_time);
    std::cout.rdbuf(out);
    return letters(paths);
}

// "ADF" as "(A D F)"
std::string text(const std::string& path) {
    std::string s = "(";
    for (char c : path) s += std::string(s.size() > 1 ? " " : "") + c;
    return s + ")";
}

// the paths found, in the order output, and the paths of X not found
void report(const char* name, std::vector<std::string> found) {
    std::cout << name << " outputs";
    for (const auto& p : found) std::cout << ' ' << text(p);
    std::sort(found.begin(), found.end());
    std::vector<std::string> missed;
    std::set_difference(PATHS.begin(), PATHS.end(), found.begin(), found.end(), std::back_inserter(missed));
    std::cout << "; it misses";
    if (missed.empty()) std::cout << " none";
    for (const auto& p : missed) std::cout << ' ' << text(p);
    std::cout << '\n';
}

}  // namespace

int main() {
    std::cout << "graph X, s = A, t = F, k = 5, with the paths";
    for (const auto& p : PATHS) std::cout << ' ' << text(p);
    std::cout << '\n';
    const std::vector<std::string> bcdfs = their_bcdfs(), join = their_join();
    report("their BC-DFS", bcdfs);
    report("their JOIN", join);
    std::vector<std::string> sorted = bcdfs;
    std::sort(sorted.begin(), sorted.end());
    if (sorted != std::vector<std::string>{"ADF", "AF"}) {
        std::cout << "the claim fails: their BC-DFS should output (A D F) and (A F), and miss (A E B C D F)\n";
        return 1;
    }
    std::cout << "as claimed, their BC-DFS misses (A E B C D F)\n";
    return 0;
}
