// BS-DFS and FLASHLIGHT in C++, ported from ../bsdfs.py and ../flashlight.py, each stopped after CAP paths, timed on the instances of a plan.txt
// written by export_synth.py or export_networks.py. Every output builds the path (stack + t) in a buffer and folds it into an order-sensitive
// hash, as the Python runs build a list per output. Both must give the same count and hash, and the count of the Python run.
//
//   g++ -std=c++17 -O2 -o bench bench.cpp
//   bench PLAN OUT.csv
//
// A graph file holds n and m, the offsets and heads of the successor lists, and the offsets and tails of the predecessor lists (64-bit numbers and
// offsets, 32-bit nodes). OUT.csv has one line per instance: the columns of the plan, the number of paths, the times of both algorithms in seconds
// (the minimum of the passes), and the number of passes: up to 3, fewer once 2 s are spent.
//
// Work arrays are allocated once per graph, so a run costs O(its own work), as in Python (defaultdict barriers, set-based reach):
// BS-DFS keeps unset barriers at BIG and reads min(barrier, k), which is the Python default k (the only write above k is the last one of
// the run, at s); the touched barriers are reset at the end of the run, inside the clock. FLASHLIGHT marks reached nodes with a generation
// stamp per reach.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

static const long long CAP = 100000;

struct Graph {
    int n = 0;
    std::vector<uint32_t> so, sa, po, pa;  // succ offsets and heads, pred offsets and tails
};

static Graph load(const std::string& file) {
    std::ifstream f(file, std::ios::binary);
    int64_t hdr[2];
    f.read(reinterpret_cast<char*>(hdr), sizeof hdr);
    Graph G;
    G.n = static_cast<int>(hdr[0]);
    const int64_t m = hdr[1];
    std::vector<int64_t> off(G.n + 1);
    auto offsets = [&](std::vector<uint32_t>& o) {
        f.read(reinterpret_cast<char*>(off.data()), (G.n + 1) * sizeof(int64_t));
        o.assign(off.begin(), off.end());
    };
    offsets(G.so);
    G.sa.resize(m);
    f.read(reinterpret_cast<char*>(G.sa.data()), m * sizeof(uint32_t));
    offsets(G.po);
    G.pa.resize(m);
    f.read(reinterpret_cast<char*>(G.pa.data()), m * sizeof(uint32_t));
    if (!f) {
        std::cerr << "cannot read " << file << "\n";
        std::exit(2);
    }
    return G;
}

struct Sink {  // the outputs of one run
    long long outputs = 0;
    uint64_t hash = 1469598103934665603ULL;
    std::vector<int> path;
    template <class It>
    bool put(It a, It b, int t) {  // true when the cap is reached
        path.assign(a, b);
        path.push_back(t);
        for (int x : path) hash = (hash ^ static_cast<uint64_t>(x)) * 1099511628211ULL;
        hash = (hash ^ 0xFFFFFFFFULL) * 1099511628211ULL;  // path separator
        return ++outputs == CAP;
    }
};

struct Bsdfs {
    static constexpr int BIG = 1 << 29;
    const Graph& G;
    std::vector<int> bar, S, touched, queue;
    std::vector<char> onS;
    int t = 0, k = 0;
    bool stop = false;
    Sink* out = nullptr;

    explicit Bsdfs(const Graph& G) : G(G), bar(G.n, BIG), onS(G.n, 0) {}

    int B(int x) const { return std::min(bar[x], k); }
    void set(int x, int v) {
        if (bar[x] == BIG) touched.push_back(x);
        bar[x] = v;
    }

    void cascade(int v) {
        queue.clear();
        queue.push_back(v);
        for (std::size_t head = 0; head < queue.size(); head++) {
            const int q = queue[head];
            const int d = B(q) + 1;
            if (d >= k) break;  // the cut
            for (uint32_t i = G.po[q]; i < G.po[q + 1]; i++) {
                const int p = G.pa[i];
                if (B(p) > d && !onS[p]) {
                    set(p, d);
                    queue.push_back(p);
                }
            }
        }
    }

    int search(int v) {
        S.push_back(v);
        onS[v] = 1;
        const int h = static_cast<int>(S.size()) - 1;
        int sd = k + 1;
        for (uint32_t i = G.so[v]; i < G.so[v + 1] && !stop; i++) {
            const int w = G.sa[i];
            if (B(w) + h < k) {
                if (w == t) {
                    stop = out->put(S.begin(), S.end(), t);
                    sd = 1;
                } else if (!onS[w]) {
                    const int d = search(w);
                    sd = std::min(sd, d + 1);
                }
            }
        }
        if (!stop) {
            if (sd < k + 1) {
                set(v, sd);
                cascade(v);
            } else {
                set(v, k + 1 - h);
            }
        }
        S.pop_back();
        onS[v] = 0;
        return sd;
    }

    void run(int s, int t_, int k_, Sink& sink) {
        t = t_, k = k_, stop = false, out = &sink;
        set(t, 0);
        cascade(t);  // the initial reverse BFS
        search(s);
        for (int x : touched) bar[x] = BIG;
        touched.clear();
    }
};

struct Flashlight {
    const Graph& G;
    std::vector<uint32_t> stamp;
    uint32_t gen = 0;
    std::vector<char> blocked;
    std::vector<int> path, fruit;
    std::vector<std::pair<int, int>> queue;
    int t = 0;
    bool stop = false;
    Sink* out = nullptr;

    explicit Flashlight(const Graph& G) : G(G), stamp(G.n, 0), blocked(G.n, 0) {}

    void reach(int v, int budget) {  // appends the successors of v that a reverse BFS from t, avoiding the path, reaches within budget
        if (++gen == 0) {
            std::fill(stamp.begin(), stamp.end(), 0);
            gen = 1;
        }
        stamp[t] = gen;
        queue.clear();
        queue.emplace_back(t, 0);
        for (std::size_t head = 0; head < queue.size(); head++) {
            const auto [u, d] = queue[head];
            if (d >= budget) break;
            for (uint32_t i = G.po[u]; i < G.po[u + 1]; i++) {
                const int p = G.pa[i];
                if (!blocked[p] && stamp[p] != gen) {
                    stamp[p] = gen;
                    queue.emplace_back(p, d + 1);
                }
            }
        }
        for (uint32_t i = G.so[v]; i < G.so[v + 1]; i++)
            if (stamp[G.sa[i]] == gen) fruit.push_back(G.sa[i]);
    }

    void search(int v, int budget) {
        path.push_back(v);
        blocked[v] = 1;
        const std::size_t a = fruit.size();
        reach(v, budget - 1);
        const std::size_t b = fruit.size();
        for (std::size_t i = a; i < b && !stop; i++) {
            const int w = fruit[i];
            if (w == t)
                stop = out->put(path.begin(), path.end(), t);
            else
                search(w, budget - 1);
        }
        fruit.resize(a);
        path.pop_back();
        blocked[v] = 0;
    }

    void run(int s, int t_, int k, Sink& sink) {
        t = t_, stop = false, out = &sink;
        search(s, k);
    }
};

template <class A>
static double timed(A& alg, int s, int t, int k, Sink& sink) {
    const auto a = std::chrono::steady_clock::now();
    alg.run(s, t, k, sink);
    const auto b = std::chrono::steady_clock::now();
    return std::chrono::duration<double>(b - a).count();
}

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "bench PLAN OUT.csv\n";
        return 2;
    }
    std::ifstream plan(argv[1]);
    std::ofstream csv(argv[2]);
    csv << "instance,model,k,s,t,py_outputs,py_bsdfs,py_flashlight,outputs,cpp_bsdfs,cpp_flashlight,passes\n";
    std::string line;
    Graph G;
    Bsdfs* I = nullptr;
    Flashlight* S = nullptr;
    int bad = 0;
    while (std::getline(plan, line)) {
        std::istringstream in(line);
        std::string tag;
        in >> tag;
        if (tag == "graph") {
            std::string file;
            in >> file;
            delete I;
            delete S;
            G = load(file);
            I = new Bsdfs(G);
            S = new Flashlight(G);
            std::cout << file << ": n=" << G.n << " m=" << G.sa.size() << std::endl;
            continue;
        }
        std::string name, model, pyI, pyS;
        int k, s, t;
        long long pyOut;
        in >> name >> model >> k >> s >> t >> pyOut >> pyI >> pyS;
        // the check pass, then timing passes (the order flipped in every second), at most 3, until 2 s are spent
        Sink si, ss;
        double ti = timed(*I, s, t, k, si), ts = timed(*S, s, t, k, ss);
        if (si.outputs != ss.outputs || si.hash != ss.hash || si.outputs != pyOut) {
            std::cout << "MISMATCH " << name << ": bsdfs " << si.outputs << " flashlight " << ss.outputs << " python " << pyOut << "\n";
            bad++;
        }
        double spent = ti + ts;
        int passes = 1;
        for (; passes < 3 && spent < 2.0; passes++) {
            Sink a, b;
            double x, y;
            if (passes % 2) {
                y = timed(*S, s, t, k, b);
                x = timed(*I, s, t, k, a);
            } else {
                x = timed(*I, s, t, k, a);
                y = timed(*S, s, t, k, b);
            }
            ti = std::min(ti, x), ts = std::min(ts, y), spent += x + y;
        }
        csv << name << "," << model << "," << k << "," << s << "," << t << "," << pyOut << "," << pyI << "," << pyS << "," << si.outputs << ","
            << ti << "," << ts << "," << passes << "\n";
        csv.flush();
    }
    delete I;
    delete S;
    if (bad)
        std::cout << bad << " mismatches\n";
    else
        std::cout << "all counts and hashes agree\n";
    return bad != 0;
}
