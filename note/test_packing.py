"""Recompute sections and certify exact minima, using only integer arithmetic."""
import csv
from pathlib import Path
import tempfile
import subprocess

root=Path(__file__).resolve().parent
def run():
    expected={(75,6):3985,(76,6):4170,(77,6):4215,(78,6):4370,(79,6):4370,
              (78,7):16485,(79,7):17090,(80,7):17090}
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'pack'
        subprocess.run(['g++','-std=c++17','-O3','-march=native',str(root/'packing.cpp'),'-o',str(exe)],check=True)
        with (root/'manifest.csv').open() as f:
            for row in csv.DictReader(f):
                v,t=int(row['v']),int(row['t'])
                witness=root/'packing'/f'{v}-{t}.txt'
                with (root/'certificates'/row['filename']).open('rb') as data:
                    result=subprocess.check_output([str(exe),str(v),str(t),str(witness)],stdin=data,text=True)
                print(result.strip(),flush=True)
                if int(result.split()[3])!=expected.pop((v,t)):
                    raise RuntimeError('Unexpected minimum')
    if expected: raise RuntimeError('Missing cases')
if __name__=='__main__': run()
