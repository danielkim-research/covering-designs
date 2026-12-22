"""Check all 29 certificates from a clean checkout with Python 3.10+ and g++."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent

def run(script,*args):
    subprocess.run([sys.executable,root/script,*args],check=True,cwd=root)

def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))

if __name__=="__main__":
    run('note/test_packing.py')
    run('note/verify.py')
    run('sections/replay.py')
    run('multiplicity/test_small.py')
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp)/'rerun.csv'
        run('multiplicity/verify.py','note','sections','--jobs','2','--out',output)
        results = rows(output)
        if results != rows(root/'multiplicity/results.csv'):
            raise ValueError("Multiplicity results changed")
        if len(results)!=29 or min(int(r['min_private']) for r in results)!=91:
            raise ValueError("Inclusion-minimality check failed")
        print('PASS 29 designs, 10,423,702,757 targets, all blocks necessary in their lists')
