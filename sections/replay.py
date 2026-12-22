"""Rebuild twenty direct bounds and one sum. Python 3.10+. No third-party imports."""
import csv
import hashlib
import itertools
import math
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def labels(m):
    while m:
        bit = m & -m
        yield bit.bit_length()
        m -= bit


def encode(rows):
    return ''.join(' '.join(map(str, labels(m)))+'\n' for m in sorted(rows)).encode('ascii')


def pad(m, v, k):
    require(not m >> v and m.bit_count() <= k <= v, "Invalid union")
    while m.bit_count() < k:
        m |= (m+1) & ~m
    return m


def multiply(x,y):
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x & 4096:
            x ^= 4179
    return z


def trace(x):
    z = 0
    for _ in range(6):
        z ^= x
        y = multiply(x,x)
        x = multiply(y,y)
    return z


def base():
    powers = [1]
    for _ in range(4095):
        powers.append(multiply(2,powers[-1]))
    require(len(set(powers[:-1])) == 4095 and powers[-1] == 1, "Field cycle")
    field = [0,1,powers[1365],powers[2730]]
    f = [field.index(trace(x)) for x in powers[:1365]]
    p = [i for i in range(1365) if i%35 in (0,7)]
    sections = [sum(1<<j for j,e in enumerate(p) if f[(i+e)%1365]==0) for i in range(1365)]
    require(sum(s.bit_count()==14 for s in sections)==429 and
            sum(s.bit_count()==22 for s in sections)==936, "Base family")
    return sections,f


def split(v,k,t,small,large,proof):
    removed = list(map(int,proof[0].split()))
    n = 73+t
    require(len(set(removed))==max(0,n-v) and all(1<=x<=n for x in removed),"Deletion")
    live = ((1<<n)-1) ^ sum(1<<(x-1) for x in set(removed))
    used,rows = [],[]
    for line in proof[1:]:
        left,right = line.split('|')
        ids = list(map(int,left.split()))
        used.extend(ids)
        blocks = [int(x,16) for x in right.split()]
        rows.extend(blocks)
        if len(blocks)==1:
            require(all(not (small[i]&live&~blocks[0]) for i in ids),"Merged section")
        else:
            require(len(blocks)==t+1 and len(ids)==t+2, "Split arity")
            missed = 0
            for j,m in zip(ids[1:],blocks):
                require(not (small[j]&live&~m),"Host section")
                hole = small[ids[0]]&live&~m
                require(not (hole&missed),"Overlapping omissions")
                missed |= hole
    require(sorted(used)==list(range(len(small))), "Partition")
    rows.extend(m&live for m in large)
    relabel = {j:1<<i for i,j in enumerate(labels(live))}
    extra = ((1<<v)-1) & ~((1<<n)-1)
    return [pad(extra | sum(relabel[j] for j in labels(m)),v,k) for m in rows]


def replace(v,k,t,small,large,proof):
    n = 73+t
    anchors = (1<<(v-n))-1
    required = anchors | (anchors<<n)
    skipped = set(map(int,proof[0].split()))
    out = list(large)
    for old,line in zip(small,proof[1:],strict=True):
        lo,hi = map(int,line.split())
        m = lo | (hi<<64)
        require(not (old|required)&~m, "Small block")
        out.append(pad(m,v,k))
    eligible = [m for m in large if m&anchors]
    require(skipped<=set(range(len(eligible))), "Invalid omission")
    for j,m in enumerate(eligible):
        if j not in skipped:
            out.append((m&~anchors)|((m&anchors)<<n))
    return out


def color(v,k,t,sections,f):
    shift,n = 5-t,73+t
    count = v-n
    active = [i for i,m in enumerate(sections) if (m+1)%(1<<shift)==0]
    a = [i for i in active if sections[i].bit_count()==14]
    b = [i for i in active if sections[i].bit_count()==22]
    plane = [x for x in itertools.product(range(4),repeat=3) if next(filter(bool,x),0)==1]
    parts = [{4,7,11,14,17,19,20},{1,2,3,6,12,16,18},{0,5,8,9,10,13,15}]
    def paint(i):
        exps = (1,2,5) if t==5 else (1,2,3)
        p = [f[(i+j)%1365] for j in exps]
        first = next(filter(bool,p),0)
        if first==0:
            return 1 if t==5 else 0
        idx = plane.index(tuple((x-first)%3+1 if x else 0 for x in p))
        return next(j%count for j,part in enumerate(parts) if idx in part)
    colors = {i:paint(i) for i in b}
    cores = {}
    for i,j in itertools.combinations(b,2):
        m = sections[i]&sections[j]
        if m.bit_count()==8:
            cores.setdefault(m,set()).update((i,j))
    require(all(len(line)==5 for line in cores.values()), "Core size")
    holes = [m for m,line in cores.items() if len({colors[j] for j in line})<count]
    require(len(holes)=={(4,2):39,(4,3):65,(5,2):354}[t,count],"Core count")
    hosts = {m:[i for i in a if (sections[i]|m).bit_count()-shift+count<=k] for m in holes}
    assigned = {}
    def match(m,seen):
        for i in hosts[m]:
            if i in seen:
                continue
            seen.add(i)
            if i not in assigned or match(assigned[i],seen):
                assigned[i] = m
                return True
        return False
    for m in holes:
        require(match(m,set()),"Unassigned core")
    out = [(sections[i]>>shift)|(1<<(n+colors[i])) for i in b]
    for i in a:
        union = (sections[i]|assigned.get(i,0))>>shift
        out.append(pad(union|(((1<<count)-1)<<n),v,k))
    return out


def generate(r,sections,f,ingredient,direct79):
    v,k,t = (int(r[c]) for c in ('v','k','t'))
    method = r['method']
    if method=='sum':
        require(hashlib.sha256(ingredient).hexdigest()=='32e89d495f1597c59a8c6541e74f9d79718a943603154bc5be324a2cb59028eb',"Ingredient")
        return ingredient + b''.join(line+b' 80\n' for line in direct79.splitlines())
    if method=='color':
        return encode(color(v,k,t,sections,f))
    shift = 5-t
    small,large = ([m>>shift for m in sections if m.bit_count()==size and
                    (m+1)%(1<<shift)==0] for size in (14,22))
    proof = (ROOT/'proofs'/f'{v}-{k}-{t}.txt').read_text().splitlines()
    return encode({'split':split,'replace':replace}[method](v,k,t,small,large,proof))


def audit(exes,r,data):
    v,k,t,n = (int(r[c]) for c in ('v','k','t','blocks'))
    require(hashlib.sha256(data).hexdigest()==r['sha256'],r['filename'])
    require(int(r['targets'])==math.comb(v,t) and n<int(r['listed_2026_12_20']),"Manifest")
    gaps = int(r['gaps_if_first_removed'])
    require(gaps>0,"Missing negative control")
    for exe in exes:
        for drop,raw in enumerate((data,data.split(b'\n',1)[1])):
            res = subprocess.run([str(exe),str(v),str(k),str(t)],input=raw,capture_output=True)
            expected = [n-drop,math.comb(v,t),drop*gaps]
            require(res.returncode==drop and list(map(int,res.stdout.split()))==expected, str(exe))


def run(ingredient,dest,compare=False):
    sections,f = base()
    with (ROOT/'manifest.csv').open() as file:
        records = list(csv.DictReader(file))
    require(len({r['filename'] for r in records})==len(records)==21, "Incomplete manifest")
    with tempfile.TemporaryDirectory() as folder:
        exes = []
        for name in ['check','prefix']:
            exe = Path(folder)/name
            subprocess.run(['g++','-std=c++17','-O3','-march=native',str(ROOT/(name+'.cpp')),'-o',str(exe)],check=True)
            exes.append(exe)
        direct79 = None
        for r in records:
            data = generate(r,sections,f,ingredient,direct79)
            if r['filename']=='79,22,5,5=1614.txt':
                direct79 = data
            audit(exes,r,data)
            path = dest/('derived' if r['method']=='sum' else 'certificates')/r['filename']
            if compare:
                require(path.read_bytes()==data,"Different file")
            else:
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes(data)
            print('PASS',r['filename'],r['targets'],r['gaps_if_first_removed'],flush=True)
    print('21/21 passed',sum(int(r['targets']) for r in records),'targets per checker')


if __name__=='__main__':
    run((ROOT/'inputs'/'79,23,6,6=9970.txt').read_bytes(),ROOT,True)
