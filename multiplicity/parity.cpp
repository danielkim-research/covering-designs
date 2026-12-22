// C++17 + GCC/Clang. Usage: ./parity v k t < design.txt
// Split points into odd and even labels. For each distribution of target
// sizes, form an incidence matrix indexed by subsets of the two halves.
// Each block contributes a rectangle of 1s. Count cells of multiplicity 0
// and 1 and find the sole owner of every singleton cell.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
using Cell = uint32_t;
using Block = array<U,2>;

static void require(bool ok,const char* why) {
    if (!ok) throw runtime_error(why);
}
static U choose(int n, int k) {
    U z=1;
    for (int i=1;i<=k;i++) z=z*(n+1-i)/i;
    return z;
}

// Enumerate subsets of up to three points in a half of size at most 40.
// A base-40 string of labels gives a direct table key, with fixed length.
template<class F>
static void columns(U mask, int length, int key, const F& f) {
    if (!length) { f(key); return; }
    while (mask) {
        int j=__builtin_ctzll(mask);
        mask&=mask-1;
        columns(mask,length-1,key*40+j,f);
    }
}

struct Piece { U mask; unsigned id; };
struct Audit {
    vector<Block> blocks;
    vector<U> sole;
    vector<vector<uint16_t>> cols;
    vector<Cell> counts;
    vector<array<vector<Piece>,40>> groups;
    U visited=0, missing=0, incidences=0;
    unsigned max_multiplicity=0;

    // Each addend has low word 1 and high word the block's zero-based
    // index. A cell gets at most 65,535 contributions. Thus the low
    // word never carries into the high word. High-word overflow is harmless
    // since we use that word only if there was precisely one contribution.
    void accumulate(const vector<Piece>& rows) {
        fill(counts.begin(),counts.end(),0);
        for (const auto& b:rows) {
            const Cell code=(Cell(b.id)<<16)|1u;
            for (uint16_t j:cols[b.id]) counts[j]+=code;
        }
        visited+=counts.size();
        for (Cell v:counts) {
            unsigned m=v&65535u;
            incidences+=m;
            max_multiplicity=max(max_multiplicity,m);
            missing+=m==0;
            if (m==1) ++sole[v>>16];
        }
    }

    // One tree node is a subset of labels of the majority parity.
    // The carried block list is exactly the list containing that subset.
    // Visit every possible child, including those with no qualifying block.
    void traverse(const vector<Piece>& rows, int first, int avail, int need) {
        if (!need) { accumulate(rows); return; }
        auto& bins=groups[need];
        for (auto b:rows) {
            U m=b.mask;
            while (m) {
                int j=__builtin_ctzll(m);
                if (j>avail-need) break;
                m&=m-1;
                bins[j].push_back({m,b.id});
            }
        }
        for (int j=first;j<=avail-need;j++) {
            traverse(bins[j],j+1,avail,need-1);
            bins[j].clear();
        }
    }

    void slice(int v,int t,int odd) {
        const int sizes[2]={v/2,(v+1)/2};
        int rowSide = odd>=t-odd ? 1:0, colSide=1-rowSide;
        int r=max(odd,t-odd), c=t-r;
        if (r>sizes[rowSide] || c>sizes[colSide]) return;
        vector<uint16_t> index(64000);
        unsigned len=0;
        columns((U(1)<<sizes[colSide])-1,c,0,[&](int key){ index[key]=len++; });
        require(len==choose(sizes[colSide],c),"column count");
        counts.resize(len);
        cols.clear();
        cols.resize(blocks.size());
        vector<Piece> start;
        for (unsigned id=0;id<blocks.size();++id) {
            U a=blocks[id][rowSide], b=blocks[id][colSide];
            if (__builtin_popcountll(a)<r || __builtin_popcountll(b)<c) continue;
            cols[id].reserve(choose(__builtin_popcountll(b),c));
            columns(b,c,0,[&](int key){cols[id].push_back(index[key]);});
            start.push_back({a,id});
        }
        U base=visited;
        traverse(start,0,sizes[rowSide],r);
        require(visited-base==choose(sizes[rowSide],r)*len,"slice cardinality");
    }

    void run(int v,int k,int t) {
        require(1<=t && t<=7 && t<=k && k<=24 && k<=v && v<=80,"parameters");
        set<Block> seen;
        string line;
        while (getline(cin,line)) {
            istringstream in(line);
            Block b{};
            int prev=0,x=0;
            for (int j=0;j<k;++j) {
                require(bool(in>>x) && x>prev && x<=v,"invalid block");
                b[x%2]|=U(1)<<((x-1)/2);
                prev=x;
            }
            string extra;
            require(!(in>>extra) && seen.insert(b).second,"duplicate or trailing field");
            blocks.push_back(b);
        }
        require(!cin.bad() && !blocks.empty() && blocks.size()<=65535,"input size");
        sole.resize(blocks.size());
        groups.resize(t+1);
        for (int odd=0;odd<=t;++odd) slice(v,t,odd);
        require(visited==choose(v,t),"target total");
        require(incidences==blocks.size()*choose(k,t),"incidence total");
        cout<<blocks.size()<<' '<<visited<<' '<<missing<<' '<<incidences<<' '
            <<accumulate_total()<<' '<<max_multiplicity<<' '
            <<count(sole.begin(),sole.end(),0)<<' '<<*min_element(sole.begin(),sole.end())<<' '
            <<*max_element(sole.begin(),sole.end())<<' '<<sole.front()<<'\n';
        for (auto x:sole) cout<<x<<' ';
        cout<<'\n';
    }
    U accumulate_total() const { return std::accumulate(sole.begin(),sole.end(),U(0)); }
};

int main(int argc,char** argv) try {
    require(argc==4,"usage: parity v k t");
    Audit a;
    a.run(stoi(argv[1]),stoi(argv[2]),stoi(argv[3]));
    return a.missing?1:0;
} catch(const exception& ex) {
    cerr<<ex.what()<<'\n';
    return 2;
}
