"""Run from any directory with Python 3.10+ and a C++17 compiler."""
import csv
import hashlib
import math
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    exe = Path(tmp)/'check'
    subprocess.run(['g++','-O3','-march=native','-std=c++17',str(root/'check.cpp'),'-o',str(exe)],check=True)
    def audit(data, v, k, t, size, missing):
        result = subprocess.run([str(exe),str(v),str(k),str(t)],input=data,capture_output=True)
        expected = f'{size} {math.comb(v,t)} {missing}'.encode()
        if result.returncode != int(missing>0) or result.stdout.strip()!=expected:
            raise RuntimeError((expected, result.stdout, result.returncode))
    # Removing one complement leaves just one target uncovered.
    for t in (6,7):
        k = t+17
        data = ''.join(' '.join(str(i) for i in range(1,k+2) if i!=j)+'\n' for j in range(1,t+2)).encode()
        audit(data,k+1,k,t,t+1,0)
        audit(data.split(b'\n',1)[1],k+1,k,t,t,1)
    count = 0
    with (root/'manifest.csv').open() as f:
        for row in csv.DictReader(f):
            p = root/'certificates'/row['filename']
            data = p.read_bytes()
            if hashlib.sha256(data).hexdigest()!=row['sha256']:
                raise ValueError(f'File mismatch {p.name}')
            v,k,t,n = [int(row[x]) for x in ('v','k','t','blocks')]
            audit(data,v,k,t,n,0)
            count += math.comb(v,t)
            print(f'{p.name}   PASS   {math.comb(v,t):,} checked', flush=True)
    if count!=9909258785:
        raise ValueError('Incomplete manifest')
