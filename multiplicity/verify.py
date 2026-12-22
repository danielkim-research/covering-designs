"""Verify all designs under two explicit roots. No network access."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
from hashlib import sha256
from math import comb
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def audit(exe, item):
    v,k,t,path,digest,first = item
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f'{path} has changed')
    res = subprocess.run([exe,str(v),str(k),str(t)],input=data,stdout=subprocess.PIPE,check=True)
    summary,detail = res.stdout.splitlines()
    n,total,gaps,weight,private,peak,disp,mn,mx,f = map(int,summary.split())
    rows = list(map(int,detail.split()))
    expected = [len(data.splitlines()), comb(v,t), 0, n*comb(k,t), sum(rows),
                rows.count(0), min(rows), max(rows), first]
    if [n,total,gaps,weight,private,disp,mn,mx,f] != expected or len(rows)!=n or rows[0]!=f:
        raise ValueError(f'{path}: unexpected result {summary!r}')
    print(f'PASS {path.name}: {total} targets, {disp} removable, minimum {mn} private',flush=True)
    return [v,k,t,n,total,gaps,weight,private,peak,disp,mn,mx,f,digest]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('roots',nargs='+',type=Path,help='Directories with manifest.csv and certificates/')
    parser.add_argument('--jobs',type=int,choices=(1,2,3),default=1)
    parser.add_argument('--out',type=Path,default=Path('results.csv'))
    opts = parser.parse_args()
    tasks = []
    for root in opts.roots:
        with (root/'manifest.csv').open() as fp:
            for row in csv.DictReader(fp):
                v,k,t = [int(row[c]) for c in ('v','k','t')]
                path = root/('derived' if row.get('method')=='sum' else 'certificates')/row['filename']
                first = int(row.get('missing_if_first_removed') or row['gaps_if_first_removed'])
                tasks.append((v,k,t,path,row['sha256'],first))
    if len(tasks)!=29 or len(set(x[:3] for x in tasks))!=29:
        raise ValueError('Expected 29 distinct parameter triples')
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/'parity'
        subprocess.run(['g++','-O3','-march=native','-std=c++17',HERE/'parity.cpp','-o',exe],check=True)
        with ThreadPoolExecutor(max_workers=opts.jobs) as pool:
            rows = list(pool.map(lambda x:audit(exe,x),sorted(tasks,key=lambda x:-comb(x[0],x[2]))))
    with opts.out.open('w',newline='') as fp:
        out = csv.writer(fp,lineterminator='\n')
        out.writerow('v k t blocks targets gaps incidences singly_covered max_multiplicity removable_blocks min_private max_private first_private sha256'.split())
        out.writerows(sorted(rows,key=lambda r:(r[2],r[1],r[0])))
    print(f'{len(rows)} designs. {sum(r[3] for r in rows):,} blocks, {sum(r[4] for r in rows):,} targets, {sum(r[9] for r in rows):,} removable.')


if __name__=='__main__':
    main()
