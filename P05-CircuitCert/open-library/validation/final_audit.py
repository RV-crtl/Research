"""Replay archived data and exact certificate checks. Place beside the original validation archive files."""
import csv,json,collections,subprocess,sys,hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from validate import TOP,GA
from joint_check2 import exact
import stage4 as s
P=Path(__file__).resolve().parent
cases=sum([json.loads((P/f'cases_{k}.json').read_text()) for k in ['original','new']],[])
assert len(cases)==len({(c['topology'],c['family'],c['case']) for c in cases})==384
fits=list(csv.DictReader((P/'all_fit_hypotheses.csv').open()))
assert len(fits)==4160 and sum(int(r['witness']) for r in fits)==112
screen=sum([list(csv.DictReader((P/f'screen_{k}.csv').open())) for k in ['original','new']],[])
assert len(screen)==768
for c in cases:
    x=np.array(c['parameters']); g=np.array([complex(*z) for z in c['gain']]); y=np.array([complex(*z) for z in c['measurements']]); top=TOP[c['topology']]
    assert all((F(float(z.real))-1)**2+F(float(z.imag))**2<=F(float(ga))**2 for z,ga in zip(g,GA))
    assert exact(x,g,top,y,np.arange(48))
    inside=[i for i,(_,b) in enumerate(s.boxes(top)) if np.all((x>=b[:,0])&(x<=b[:,1]))]
    assert inside==([c['truth']] if c['truth']>=0 else [])
print('PASS: 384 distinct generating states, exact gains/residuals and dictionary membership')
for f in ['in_library','gap_drift','double_fault','excess_parasitic']:
    for q in ['8','48']:
        rows=[r for r in screen if r['family']==f and r['budget']==q]
        assert len(rows)==96
        print(f,q,{m:dict(collections.Counter('0' if int(r[m])==0 else '1' if int(r[m])==1 else '2+' for r in rows)) for m in ['disk','coordinate','intersection']},'distance rejects',sum(int(r['distance_accept'])==0 for r in rows))
files=['exact_exclusions.csv','exact_singletons.csv']; old={f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in files}
subprocess.run([sys.executable,str(P/'certify.py')],cwd=P,check=True)
assert all(hashlib.sha256((P/f).read_bytes()).hexdigest()==old[f] for f in files)
print('PASS: exact certificate outputs reproduced byte-for-byte')
