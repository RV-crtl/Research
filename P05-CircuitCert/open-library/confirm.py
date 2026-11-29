import csv,json,time,sys
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
import stage4 as s
from stage2_reference import up,down,add,neg,mul
from joint_check2 import setq,exact,witness
held='--heldout' in sys.argv
OUT=Path(__file__).parent/('results-heldout' if held else 'results-confirm');OUT.mkdir(exist_ok=True)
TOP={'RCbridge':[(-1,1,'G'),(-1,2,'G'),(1,2,'G'),(1,0,'C'),(2,0,'C')],'RLCseries':[(-1,1,'G'),(1,0,'C'),(1,2,'L'),(2,0,'G')]} if held else {k:s.pm.TOP[k] for k in ['RC2','RC3']}
FAMS=['in_library','gap_drift','double_fault','excess_parasitic']; N=8 if held else 40
SELECT={8:np.array([0,1,10,11,36,37,46,47]),48:np.arange(48)}
def save(name,rows):
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def retain(N,D,y,eps):
 yr=(y.real[:,None,:],)*2;yi=(y.imag[:,None,:],)*2
 r=add(N[0],neg(add(mul(yr,D[0]),neg(mul(yi,D[1])))))
 t=add(N[1],neg(add(mul(yr,D[1]),mul(yi,D[0]))))
 a=np.maximum(abs(D[0][0]),abs(D[0][1]));b=np.maximum(abs(D[1][0]),abs(D[1][1]));rad=up(eps[:,None,:]*up(np.sqrt(up(up(a*a)+up(b*b)))));rr=up(1.4142135623730952*rad)
 tests=[down(v[0]-rad) for v in [r,neg(r),t,neg(t)]]+[down(add(v,w)[0]-rr) for v in [r,neg(r)] for w in [t,neg(t)]]
 return ~np.any(np.stack([v.min(axis=1)>0 for v in tests]),axis=(0,2))
def make(rng,hs,top,fam):
 d=len(top); X=[];Y=[];G=[];T=[]
 for i in range(N):
  t=i%len(hs) if fam=='in_library' else -1;b=hs[t][1].copy() if t>=0 else hs[0][1].copy()
  if fam=='gap_drift':b[rng.integers(d)]=[.82,.93] if rng.integers(2)==0 else [1.07,1.18]
  if fam=='double_fault':
   for j in rng.choice(d,2,replace=False):b[j]=[.5,.8] if rng.integers(2)==0 else [1.2,1.5]
  if fam=='excess_parasitic':b[d]=[.015,.05];b[d+1]=[.03,.08]
  x,g,y=s.data(rng,b,1,top);X.append(x[0]);G.append(g[0]);Y.append(y[0]);T.append(t)
 return np.array(X),np.array(G),np.array(Y),np.array(T)
def main():
 tr=np.random.default_rng(902782 if held else 902781);te=np.random.default_rng(29112028 if held else 29112027);rows=[];cases=[];audits=[];joint=[]
 for name,top in TOP.items():
  setq(np.arange(48));hs=s.boxes(top);C,R=map(np.array,zip(*[s.disks(b,top) for _,b in hs]));train=np.concatenate([s.data(tr,b,32,top)[2] for _,b in hs]);cal=np.concatenate([s.data(tr,b,32,top)[2] for _,b in hs]);groups=[];err=0.;exacts=0
  for fam in FAMS:
   X,G,Y,T=make(te,hs,top,fam);groups.append((fam,X,G,Y,T))
   for i,(x,g,y,t) in enumerate(zip(X,G,Y,T)):
    cases.append(dict(topology=name,family=fam,case=i,truth=int(t),parameters=x.tolist(),gain=[[v.real,v.imag] for v in g],measurements=[[v.real,v.imag] for v in y]))
    h=s.pm.nodal(s.full(x),s.extended(top));err=max(err,float(np.max(abs(h-s.resp(x,top)))))
    if i==0:assert exact(x,g,top,y,np.arange(48));exacts+=1;setq(np.arange(48))
  for k,sel in SELECT.items():
   setq(sel);pre=[s.pm.dets(s.full(s.vtx(b)),s.extended(top),'interval') for _,b in hs];gam=s.GAMMA[sel]
   def feat(Y):
    a=Y[:,sel]/s.EPS[sel];return np.concatenate([a.real,a.imag],1)
   A=feat(train);threshold=float(np.quantile(cdist(feat(cal),A).min(1),.95,method='higher'))
   for fam,X,G,Y,T in groups:
    y=Y[:,sel];rad=up(up(up(gam*s.normup(abs(y.real),abs(y.imag)))+s.EPS[sel])/down(1-gam));disk=(abs(y[:,None,:]-C[None,:,sel])<=R[None,:,sel]+1e-12).all(-1)
    co=np.stack([np.concatenate([retain(a,b,y[i:i+4],rad[i:i+4]) for i in range(0,N,4)]) for a,b in pre],axis=1)
    for j,(a,b) in enumerate(pre):assert co[0,j]==(not np.any(s.pm.constraints(a,b,y[0],rad[0]).min(1)>0))
    dist=cdist(feat(Y),A);nearest=dist.argmin(1)//32;accept=dist.min(1)<=threshold
    if fam=='in_library':assert disk[np.arange(N),T].all() and co[np.arange(N),T].all()
    for i in range(N):rows.append(dict(topology=name,family=fam,case=i,budget=k,truth=int(T[i]),disk=int(disk[i].sum()),coordinate=int(co[i].sum()),intersection=int((co[i]&disk[i]).sum()),nearest=int(nearest[i]),distance_accept=int(accept[i]),threshold=threshold))
    if k==48:
     i=0;keep=[];ex=0
     for j in np.flatnonzero(co[i]&disk[i]):
      M=s.pm.constraints(*pre[j],y[i],rad[i]);reject,_=s.pm.lp(M)
      if reject:ex+=1
      else:keep.append(int(j))
     if fam=='in_library':assert int(T[i]) in keep
     joint.append(dict(topology=name,family=fam,case=i,intersection=int((co[i]&disk[i]).sum()),joint=len(keep),lp_exclusions=ex))
  audits.append(dict(topology=name,independent_nodal_checks=4*N,max_abs_response_difference=err,exact_generating_witnesses=exacts));print(name,'done',flush=True);save('screening.csv',rows);save('joint.csv',joint);save('audit.csv',audits);(OUT/'cases.json').write_text(json.dumps(cases,separators=(',',':')))
 summary=[]
 for fam in FAMS:
  for k in SELECT:
   a=[r for r in rows if r['family']==fam and r['budget']==k]
   for m in ['disk','coordinate','intersection','distance_accept']:
    z=np.array([r[m] for r in a]);summary.append(dict(family=fam,budget=k,method=m,n=len(a),empty=int(sum(z==0)),singleton=int(sum(z==1)),multiple=int(sum(z>1))))
 save('summary.csv',summary);print((OUT/'summary.csv').read_text(),flush=True)
if __name__=='__main__':main()
