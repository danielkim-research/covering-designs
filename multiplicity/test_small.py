"""Differential test of the parity checker on small complete and incomplete families."""
import itertools
from math import comb
from pathlib import Path
import random
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent
rng=random.Random(20261220)
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'parity'
    subprocess.run(['g++','-std=c++17','-O3',HERE/'parity.cpp','-o',exe],check=True)
    ncases=0
    for t in range(1,8):
        for v in (t+3,t+4):
            for k in (t,t+1,v-1):
                allrows=list(itertools.combinations(range(1,v+1),k))
                rng.shuffle(allrows)
                for n in (1,max(1,len(allrows)//2),len(allrows)):
                    rows=allrows[:n]
                    raw=''.join(' '.join(map(str,b))+'\n' for b in rows).encode()
                    gaps=peak=0
                    sole=[0]*n
                    for sub in itertools.combinations(range(1,v+1),t):
                        hits=[i for i,b in enumerate(rows) if set(sub).issubset(b)]
                        gaps+=not hits
                        peak=max(peak,len(hits))
                        if len(hits)==1:
                            sole[hits[0]]+=1
                    res=subprocess.run([exe,str(v),str(k),str(t)],input=raw,capture_output=True)
                    summary,individual=res.stdout.splitlines()
                    expected=[n,comb(v,t),gaps,n*comb(k,t),sum(sole),peak,sole.count(0),min(sole),max(sole),sole[0]]
                    if (res.returncode!=int(gaps>0) or list(map(int,summary.split()))!=expected
                            or list(map(int,individual.split()))!=sole):
                        raise ValueError((v,k,t,n,expected,summary))
                    ncases+=1
    for bad in [b'1 2 3\n1 2 3\n', b'2 1 3\n', b'1 2 6\n', b'1 2\n', b'1 2 2\n', b'1 2 3 4\n', b'']:
        res=subprocess.run([exe,'5','3','2'],input=bad,capture_output=True)
        if res.returncode!=2:
            raise ValueError(bad)
    print('PASS',ncases,'small cases and seven malformed inputs')
