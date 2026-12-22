// Exhaustive prefix and pair test for the extension family.
// Enumerate prefixes of length t-2, then check all final pairs.
#include <algorithm>
#include <iostream>
#include <sstream>
#include <set>
#include <string>
#include <vector>
#include <cstdint>
using namespace std;
using Mask=__uint128_t;
using Count=uint64_t;
int low(Mask x) {
    return uint64_t(x) ? __builtin_ctzll(x) : 64+__builtin_ctzll(x>>64);
}
int weight(Mask x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
vector<Mask> bins[6][80];
Count total=0,missing=0;
int n,k,t;
void visit(int d,int start,const vector<Mask>& rows){
    if(d==t-2){
        Mask covered[80]={};
        for(Mask x:rows){
            while(x){
                int i=low(x);
                x&=x-1;
                covered[i]|=x;
            }
        }
        for(int i=start;i<n-1;++i){
            Mask target=(Mask(1)<<n)-(Mask(2)<<i);
            total+=n-i-1;
            missing+=weight(target & ~covered[i]);
        }
        return;
    }
    auto& b=bins[d];
    for(Mask x:rows)while(x){
        int i=low(x);
        x&=x-1;
        if(i>n-t+d)break;
        b[i].push_back(x);
    }
    for(int i=start;i<=n-t+d;i++){
        visit(d+1,i+1,b[i]);
        b[i].clear();
    }
}
int main(int argc,char**argv){
    if(argc!=4)return 2;
    n=stoi(argv[1]);
    k=stoi(argv[2]); t=stoi(argv[3]);
    if(n<k||n>80||t<3||t>7||k<t||k>24)return 2;
    vector<Mask> rows;
    set<Mask> seen;
    for(string line;getline(cin,line);){
        istringstream stream(line);
        int z;
        Mask x=0;
        for(int j=0;j<k;j++){
            if(!(stream>>z)||z<1||z>n)return 2;
            x|=Mask(1)<<(z-1);
        }
        string tail;
        if((stream>>tail)||weight(x)!=k||!seen.insert(x).second)return 2;
        rows.push_back(x);
    }
    if(cin.bad()||rows.empty())return 2;
    visit(0,0,rows);
    cout<<rows.size()<<" "<<total<<" "<<missing<<endl;
    return missing?1:0;
}
