"""Independent checker for field reduction with labels 1..80 = 5x+s+1.
Run python3 checkall.py path/to/blocks.txt
"""
from collections import Counter
from itertools import product
from pathlib import Path
from sys import argv

def require(predicate,msg):
 if not predicate: raise ValueError(msg)

def audit(filename):
 # x^4 = x + 1, element 2 corresponds to x, powers read as 4-bit vectors
 pw=[1,2,4,8,3,6,12,11,5,10,7,14,15,13,9]
 log={a:i for i,a in enumerate(pw)}
 def mul(a,b): return pw[(log[a]+log[b])%15] if a and b else 0
 # all scalar classes of GF(16)^* / GF(4)^*
 reps=sorted(min(pw[j::5]) for j in range(5))
 pts=[]
 for x in range(16):
  for s in reps:
   pts.append((s,mul(x,s),mul(mul(x,x),s),mul(mul(mul(x,x),mul(x,x)),s)))
 # The unique subfield of GF(16) of order 4 comprises 0 and exponents divisible by 5.
 F4={0,1,pw[5],pw[10]}
 tables=[[[mul(v,p[i]) for p in pts] for v in range(16)] for i in range(4)]
 Bidx=[0]*80;rows=set()
 for i,l in enumerate(Path(filename).read_text().splitlines()):
  b=frozenset(int(w)-1 for w in l.split())
  require(len(b)==len(l.split())==24 and 0<=min(b) and max(b)<80,'bad row')
  require(b not in rows,'duplicate row')
  rows.add(b)
  for j in b:Bidx[j]|=1<<i
 def contains(s):
  t=Bidx[s[0]]
  for j in s[1:]:t&=Bidx[j]
  return bool(t)
 counts=Counter()
 ranks=Counter()
 def rank(H):
  basis={}
  for j in H:
   for alpha in (1,6):
    x=sum(mul(z,alpha)<<(4*m) for m,z in enumerate(pts[j]))
    while x:
     n=x.bit_length()
     if n not in basis:
      basis[n]=x
      break
     x^=basis[n]
  return len(basis)//2

 for i in range(4):
  for params in product(reps,*([range(16)]*(3-i))):
   a,b,c,d=(tables[j][v] for j,v in enumerate((0,)*i+params))
   H=[j for j in range(80) if a[j]^b[j]^c[j]^d[j] in F4]
   counts[len(H)]+=1
   ranks[len(H),rank(H)]+=1
   if not any((b,c,d)[j] != tables[j+1][0] for j in range(3)):
    require(rank(H)<=5,'constant section of too high rank')
    continue
   if len(H)<=24:require(contains(H),'uncovered small section')
   else:
    require(len(H)==32,'unexpected section size')
    for p,q in [(H[:16],H[16:]),(H[16:],H[:16])]:
     # all two-dimensional cosets in GF(2)^3 as parallelograms
     from itertools import combinations
     cnt=0
     for u,v,w,r in combinations(range(8),4):
      if u^v^w^r: continue
      cnt+=1
      block=frozenset(p+[q[j] for j in (u,v,w,r,u+8,v+8,w+8,r+8)])
      require(block in rows,'large split section absent')
     require(cnt==14,'wrong plane count')
 require(sum(counts.values())==21845,'bad section count')
 print('PASS',len(rows),counts,ranks)
if __name__=='__main__':audit(argv[1])
