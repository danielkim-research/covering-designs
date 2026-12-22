// Exhaustive standalone verifier. g++ -O3 -std=c++17 verify.cpp -o verify && ./verify 80 < blocks.txt
#include <array>
#include <algorithm>
#include <iostream>
#include <vector>
#include <set>
#include <cstdlib>
#define require(x) do{if(!(x)){cerr<<"Invalid certificate at line "<<__LINE__<<"\n";return 1;}}while(false)
using namespace std;
using Block = array<int,24>;
using Mask = __uint128_t;
long long C[81][8];
int main(int argc, char**argv){
 if(argc!=2) return 2;
 const int V=atoi(argv[1]);
 if(V!=79 && V!=80)return 2;
 for (int n=0;n<=80;n++){
   C[n][0]=1;
   for(int t=1;t<=min(7,n);t++)C[n][t]=C[n-1][t-1]+C[n-1][t];
 }
 vector<Block> by[80];
 set<Block> B; Block b;
 while(cin>>b[0]){
   for(int i=1;i<24;i++){if(!(cin>>b[i]))return 1;}
   sort(b.begin(),b.end());
   require(b.front()>=1&&b.back()<=V&&adjacent_find(b.begin(),b.end())==b.end());
   for(auto &x:b)--x;
   require(B.insert(b).second);
   for(int i=6;i<24;i++)by[b[i]].push_back(b);
 }
 require(cin.eof());
 long long checked=0;
 // Fix maximum m, index next five highest elements in colexicographic order.
 // Each mask records all possible smallest elements.
 for(int m=6;m<V;m++){
   vector<Mask> seen(C[m][5]);
   for(auto &v:by[m]){
     Mask prefix[24]={};
     for(int i=1;i<24;i++)prefix[i]=prefix[i-1]|(Mask(1)<<v[i-1]);
     for(int a=5;v[a]<m;a++){
       auto A=C[v[a]][5];
       for(int b=4;b<a;b++){
         auto D=A+C[v[b]][4];
         for(int c=3;c<b;c++){
           auto E=D+C[v[c]][3];
           for(int d=2;d<c;d++){
             auto G=E+C[v[d]][2];
             for(int e=1;e<d;e++)seen[G+v[e]]|=prefix[e];
           }
         }
       }
     }
   }
   long long index=0;
   for(int a=4;a<m;a++)for(int b=3;b<a;b++)for(int c=2;c<b;c++)
   for(int d=1;d<c;d++)for(int e=0;e<d;e++){
      if(seen[index++]!=(Mask(1)<<e)-1){cerr<<"Failed subset under "<<m+1<<"\n";return 1;}
      checked+=e;
   }
   require(index==C[m][5]);
 }
 require(checked==C[V][7] && B.size()==(V==80?36690:35570));
 cout<<"PASS "<<B.size()<<" blocks cover all "<<checked<<" seven-element sets.\n";
}
