// instances.h -- the random instances of missing.cpp, from an explicit generator, so that every draw can be repeated in another language
// (check.py repeats them in Python).
//
// Instance i with n nodes: SplitMix64 seeded with SEED + 1000000 n + i draws, in this order,
//   m      uniform in 1 .. n(n-1): drawn from 0 .. n(n-1) again while it is 0, as no pair qualifies without an arc,
//   edges  the first m pairs of a Fisher-Yates shuffle of the n(n-1) ordered pairs (u, v), u != v, listed by u, then v;
//          kept in the order drawn, which is the order of the successor and predecessor lists,
//   s      uniform in 0 .. n-1,
//   t      uniform in 0 .. n-1 without s,
//   k      uniform in 2 .. n-1,
// and then, as in the other experiments of the paper, the pair s, t again (k stays) while the distance from s to t exceeds k, so that
// every instance has a path. An arc (u, v) qualifies as a pair, as k >= 2, so this ends.
#pragma once
#include <cstddef>
#include <cstdint>
#include <utility>
#include <vector>

namespace missing {

const std::uint64_t SEED = 20261218;

// SplitMix64 (Steele, Lea, Flood: Fast splittable pseudorandom number generators, OOPSLA 2014)
struct SplitMix64 {
    std::uint64_t state;

    explicit SplitMix64(std::uint64_t seed) : state(seed) {}

    std::uint64_t next() {
        std::uint64_t z = (state += 0x9E3779B97F4A7C15ULL);
        z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
        z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
        return z ^ (z >> 31);
    }

    // uniform in 0 .. r-1 (r >= 1): the 2^64 mod r smallest values are rejected, so that every remainder is equally likely
    std::uint64_t below(std::uint64_t r) {
        const std::uint64_t threshold = (0 - r) % r;  // (2^64 - r) mod r = 2^64 mod r
        std::uint64_t x;
        do {
            x = next();
        } while (x < threshold);
        return x % r;
    }
};

struct Instance {
    int n, m, s, t, k;
    std::vector<std::pair<int, int>> edges;  // in the order drawn
};

// the distance from s to t along the edges, or n if t cannot be reached
inline int distance(int n, const std::vector<std::pair<int, int>>& edges, int s, int t) {
    std::vector<std::vector<int>> succ(n);
    for (const auto& [u, v] : edges) succ[u].push_back(v);
    std::vector<int> dist(n, -1);
    std::vector<int> queue{s};
    dist[s] = 0;
    for (std::size_t head = 0; head < queue.size(); head++)
        for (int v : succ[queue[head]])
            if (dist[v] < 0) {
                dist[v] = dist[queue[head]] + 1;
                queue.push_back(v);
            }
    return dist[t] < 0 ? n : dist[t];
}

inline void draw_pair(SplitMix64& rng, Instance& I) {
    I.s = static_cast<int>(rng.below(I.n));
    I.t = static_cast<int>(rng.below(I.n - 1));
    if (I.t >= I.s) I.t++;
}

inline Instance draw(int n, std::uint64_t i) {
    SplitMix64 rng(SEED + 1000000ULL * static_cast<std::uint64_t>(n) + i);
    std::vector<std::pair<int, int>> pairs;
    for (int u = 0; u < n; u++)
        for (int v = 0; v < n; v++)
            if (u != v) pairs.emplace_back(u, v);
    const std::uint64_t P = pairs.size();
    Instance I;
    I.n = n;
    do {
        I.m = static_cast<int>(rng.below(P + 1));
    } while (I.m == 0);
    for (std::uint64_t j = 0; j < static_cast<std::uint64_t>(I.m); j++)
        std::swap(pairs[static_cast<std::size_t>(j)], pairs[static_cast<std::size_t>(j + rng.below(P - j))]);
    I.edges.assign(pairs.begin(), pairs.begin() + I.m);
    draw_pair(rng, I);
    I.k = 2 + static_cast<int>(rng.below(n - 2));
    while (distance(n, I.edges, I.s, I.t) > I.k) draw_pair(rng, I);
    return I;
}

// the adjacency lists of our enumerators, in the order of the edges
struct Digraph {
    std::vector<std::vector<int>> succ, pred;

    explicit Digraph(const Instance& I) : succ(I.n), pred(I.n) {
        for (const auto& [u, v] : I.edges) {
            succ[u].push_back(v);
            pred[v].push_back(u);
        }
    }
};

using Path = std::vector<unsigned>;  // the nodes of a path, as in their class Paths

}  // namespace missing
