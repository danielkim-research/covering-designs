// A standalone integer check of the restricted partition minima.
// Run as ./packing-check v t witness.txt < certificate.txt
#include <algorithm>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <stdexcept>
#include <vector>
using namespace std;
using Mask=__uint128_t;
static void require(bool ok, const char* msg) {
    if (!ok) throw runtime_error(msg);
}
static int sizeOf(Mask m) {
    return __builtin_popcountll(m)+__builtin_popcountll(m>>64);
}
static int mul(int a, int b) {
    int z=0;
    for (;b;b>>=1) {
        if (b&1) z^=a;
        a<<=1;
        if (a&16) a^=19;
    }
    return z;
}
static int sq(int x) { return mul(x,x); }
static bool sub(int x) { return sq(sq(x))==x; }
static vector<Mask> sections(int v,int t) {
    set<int> reps;
    for(int i=1;i<16;i++) {
        int r=i;
        for(int f=1;f<16;f++) if(sub(f)) r=min(r,mul(i,f));
        reps.insert(r);
    }
    require(reps.size()==5,"cosets");
    vector<Mask> pieces[33], result;
    for(int a=0;a<16;a++) for(int b=0;b<16;b++)
    for(int c=0;c<16;c++) for(int d=0;d<16;d++) {
        if(!(b|c|d)||!reps.count(a?a:b?b:c?c:d)) continue;
        Mask m=0;
        int j=0;
        for(int x=0;x<16;x++) {
            int y=a^mul(b,x)^mul(c,sq(x))^mul(d,sq(sq(x)));
            for(int s:reps) {
                if(sub(mul(s,y))) m|=Mask(1)<<j;
                j++;
            }
        }
        int n=sizeOf(m);
        require(n==16||n==20||n==24||n==32,"section size");
        pieces[n].push_back(m);
    }
    require(pieces[16].size()==8100 && pieces[20].size()==7040 &&
            pieces[24].size()==6000 && pieces[32].size()==700,"multiplicities");
    for(int n:{16,20,24}) for(Mask m:pieces[n]) {
        if(t==6 && !(m&1)) continue;
        int shift=(t==7 && v==79)?0:80-v;
        result.push_back((m>>shift)&((Mask(1)<<v)-1));
    }
    require(result.size()==(t==6?5180:21140),"section count");
    return result;
}
int main(int argc,char**argv) try {
    require(argc==4,"arguments");
    int v=stoi(argv[1]),t=stoi(argv[2]),k=t+17;
    require((t==6&&v>=75&&v<=79)||(t==7&&v>=78&&v<=80),"parameters");
    vector<Mask> blocks;
    string line;
    while(getline(cin,line)) {
        istringstream is(line);
        Mask m=0;
        int x;
        while(is>>x) {
            require(x>=1&&x<=v,"point");
            m|=Mask(1)<<(x-1);
        }
        require(is.eof()&&sizeOf(m)==k,"block");
        blocks.push_back(m);
    }
    auto S=sections(v,t);
    int n=S.size(),sum=0;
    vector<int> w(n);
    set<int> used;
    ifstream file(argv[3]);
    for(int i=0;i<n;i++) {
        int j;
        require(bool(file>>w[i]>>j),"witness length");
        require(j>=0&&j<int(blocks.size())&&!(S[i]&~blocks[j]),"containment");
        used.insert(j);
        require(w[i]>=0&&w[i]<=2,"singleton");
        sum+=w[i];
    }
    require(!(file>>line),"extra witness data");
    long long pairs=0, triples=0;
    vector<vector<int>> lower(n);
    // A feasible group stays feasible upon deleting any member.
    // Every decreasing sequence for a feasible triple or quadruple
    // therefore occurs in these loops. A larger group contains four.
    for(int i=0;i<n;i++) for(int j=0;j<i;j++) {
        Mask a=S[i]|S[j];
        if(sizeOf(a)>k) continue;
        pairs++;
        require(w[i]+w[j]<=2,"pair inequality");
        lower[i].push_back(j);
        for(int h:lower[j]) {
            Mask b=a|S[h];
            if(sizeOf(b)>k) continue;
            triples++;
            require(w[i]+w[j]+w[h]<=2,"triple inequality");
            for(int l:lower[h]) require(sizeOf(b|S[l])>k,"feasible quadruple");
        }
    }
    require(sum==2*int(used.size()),"bound not attained");
    cout<<v<<" "<<t<<"  minimum "<<used.size()<<"  pairs "<<pairs<<"  triples "<<triples<<endl;
    return 0;
} catch (const exception& e) {
    cerr<<e.what()<<endl;
    return 1;
}
