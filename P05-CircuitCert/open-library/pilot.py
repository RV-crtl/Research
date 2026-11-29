"""Exploratory open-library screening; synthetic only, no exact joint feasibility claim."""
import csv, json
from pathlib import Path
import numpy as np
import stage4 as s
ROOT=Path(__file__).parent; OUT=ROOT/'results'; N=200
rng=np.random.default_rng(29112026)
prior=list(csv.DictReader((OUT/'prior_designs.csv').open()))
rows=[]; samples=[]
for name,top in s.pm.TOP.items():
    d=len(top); hs=s.boxes(top); base=hs[0][1]; pre=[s.disks(b,top) for _,b in hs]
    C,R=map(np.array,zip(*pre)); assert not np.isnan(R).any()
    sel=np.array([int(x) for row in prior if row['topology']==name and row['method']=='mixed_E' for x in row['queries'].split(';')]); assert len(sel)==8
    remaining=np.setdiff1d(np.arange(48),sel); rr=np.random.default_rng(544)
    schedules=[np.r_[sel,rr.choice(remaining,8,replace=False)] for _ in range(10)]
    for kind in ['in_library','gap_drift','double_fault','excess_parasitic']:
        X=np.empty((N,len(base))); Y=np.empty((N,48),complex); truth=np.full(N,-1); gains=np.empty((N,2),complex)
        for i in range(N):
            b=base.copy()
            if kind=='in_library':
                truth[i]=i%len(hs); b=hs[truth[i]][1].copy()
            elif kind=='gap_drift':
                j=rng.integers(d); b[j]=[.82,.93] if rng.integers(2)==0 else [1.07,1.18]
            elif kind=='double_fault':
                for j in rng.choice(d,2,replace=False): b[j]=[.5,.8] if rng.integers(2)==0 else [1.2,1.5]
            else:
                b[d]=[.015,.05]; b[d+1]=[.03,.08]
            X[i],gains[i],Y[i]=[v[0] for v in s.data(rng,b,1,top)]
        inside=np.abs(Y[:,None,:]-C[None,:,:])<=R[None,:,:]+1e-12
        if kind=='in_library': assert inside[np.arange(N),truth,:].all()
        for i in range(N):
            samples.append(dict(topology=name,family=kind,case=i,truth=int(truth[i]),parameters=X[i].tolist(),gain=[[z.real,z.imag] for z in gains[i]],measurements=[[z.real,z.imag] for z in Y[i]]))
        sets=[('8_mixed_E',sel), *[(f'16_random_{k}',q) for k,q in enumerate(schedules)], ('48_all',np.arange(48))]
        for method,q in sets:
            retain=inside[:,:,q].all(axis=-1); count=retain.sum(axis=1)
            for i in range(N): rows.append(dict(topology=name,family=kind,case=i,method=method,remaining=int(count[i]),retained=';'.join(map(str,np.flatnonzero(retain[i])))))
    print(name,'done',flush=True)
with (OUT/'cases.json').open('w') as f:json.dump(samples,f,separators=(',',':'))
with (OUT/'screening.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
summary=[]
for fam in ['in_library','gap_drift','double_fault','excess_parasitic']:
    for method in ['8_mixed_E','16_random_mean','48_all']:
        a=[r['remaining'] for r in rows if r['family']==fam and (r['method'].startswith('16_random') if method=='16_random_mean' else r['method']==method)]; a=np.array(a)
        summary.append(dict(family=fam,method=method,n=len(a),empty=float(np.mean(a==0)),singleton=float(np.mean(a==1)),multiple=float(np.mean(a>1))))
with (OUT/'summary.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
print((OUT/'summary.csv').read_text())
