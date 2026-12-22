// Exhaustive test for the accompanying table, independent of geometry.
// Compile with g++ -std=c++17 -O3 -march=native check.cpp -o check
// Run as ./check v k t < blocks.txt. Reports rows, distinct targets and gaps.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Word = uint64_t;
static Word choose[81][8];
static vector<Word> covered;
static int block[24];

// Subsets of the sorted block are enumerated by their largest member.
// All entries and bit positions use zero-based labels.
template<int T>
void mark(int end, Word offset) {
    if constexpr (T == 1) {
        for (int i = 0; i < end; ++i) {
            Word rank = offset + block[i];
            covered[rank >> 6] |= Word(1) << (rank & 63);
        }
    } else {
        for (int i = T - 1; i < end; ++i)
            mark<T - 1>(i, offset + choose[block[i]][T]);
    }
}
int main(int argc, char **argv) {
    if (argc != 4) return 2;
    int v, k, t;
    try { v = stoi(argv[1]); k = stoi(argv[2]); t = stoi(argv[3]); }
    catch (...) { return 2; }
    if (v > 80 || v < k || k > 24 || k < t || t < 3 || t > 7) return 2;
    for (int i = 0; i <= v; ++i) {
        choose[i][0] = 1;
        for (int j = 1; j <= min(i,t); ++j)
            choose[i][j] = choose[i-1][j-1] + choose[i-1][j];
    }
    Word total = choose[v][t];
    covered.assign((total + 63) / 64, 0);
    set<vector<int>> distinct;
    string line;
    while (getline(cin, line)) {
        istringstream stream(line);
        for (int j = 0; j < k; ++j) {
            int x;
            if (!(stream >> x) || x < 1 || x > v || (j && x-1 <= block[j-1]))
                return 2;
            block[j] = x-1;
        }
        string extra;
        if (stream >> extra || !distinct.emplace(block, block+k).second) return 2;
        if (t == 3) mark<3>(k,0);
        if (t == 4) mark<4>(k,0);
        if (t == 5) mark<5>(k,0);
        if (t == 6) mark<6>(k,0);
        if (t == 7) mark<7>(k,0);
    }
    if (cin.bad() || distinct.empty()) return 2;
    Word hits = 0;
    for (Word x : covered) hits += __builtin_popcountll(x);
    cout << distinct.size() << ' ' << total << ' ' << total-hits << endl;
    return total == hits ? 0 : 1;
}
