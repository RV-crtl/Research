import itertools as it,json,csv,time
from pathlib import Path
from fractions import Fraction as Fr
import numpy as np
from scipy.spatial.distance import cdist
import port_model as pm
from stage2_reference import add,neg,mul,up
OUT=Path(__file__).parent/'results';OUT.mkdir(exist_ok=True)
Q=np.array(list(it.product([.125,.25,.5,1.,2.,4.],[0.,.5,1.,2.],[0,1])),float)
EPS=np.where(Q[:,2]==0,.002,.004); GAMMA=np.where(Q[:,2]==0,.008,.012); K=8
pm.Q=Q[:,:2];pm.CURRENT=Q[:,2].astype(bool)
def extended(top):
 n=max(max(a,b) for a,b,k in top);return top+[(n,0,'G'),(n,0,'C')]
def boxes(top):
 d=len(top);base=np.array([[.95,1.05]]*d+[[0,.005],[0,.01],[1-1/64,1+1/64]])
 out=[('healthy',base.copy())]
 for i in range(d):
  for sign in [-1,1]:
   b=base.copy();b[i]=[.5,.8] if sign<0 else [1.2,1.5];out.append((f'{i}:{sign}',b))
 return out
def full(x):return np.concatenate([x,np.ones(x.shape[:-1]+(1,)),np.zeros(x.shape[:-1]+(1,))],axis=-1)
def resp(x,top):return pm.response(full(x),extended(top))
def vtx(b):return np.where(pm.bits(len(b)),b[:,1],b[:,0])
def normup(a,b):return up(np.sqrt(up(up(a*a)+up(b*b))))
def absmax(a):return np.maximum(abs(a[0]),abs(a[1]))
def disks(b,top):
 N,D=pm.dets(full(vtx(b)),extended(top),'interval');nc,dc=pm.dets(full(b.mean(1)),extended(top));c=nc/dc
 rot=np.conj(dc)/abs(dc)*.999999999999; assert np.all(normup(abs(rot.real),abs(rot.imag))<=1)
 lo=add(mul((rot.real,rot.real),D[0]),neg(mul((rot.imag,rot.imag),D[1])))[0].min(0)
 nr=add(N[0],neg(add(mul((c.real,c.real),D[0]),neg(mul((c.imag,c.imag),D[1])))))
 ni=add(N[1],neg(add(mul((c.real,c.real),D[1]),mul((c.imag,c.imag),D[0]))))
 r=np.full(len(Q),np.inf);ok=lo>0;r[ok]=up(normup(absmax(nr),absmax(ni)).max(0)[ok]/lo[ok]);r=up(up(r+up(GAMMA*up(normup(abs(c.real),abs(c.imag))+r)))+EPS)
 return c,r

def exact_disjoint(a,b,r,s):
 if not np.isfinite(r+s):return False
 ar,ai,br,bi,rr,ss=map(lambda x:Fr(float(x)),[a.real,a.imag,b.real,b.imag,r,s]);return (ar-br)**2+(ai-bi)**2>(rr+ss)**2
def coverage(C,R):
 pairs=list(it.combinations(range(len(C)),2));cv=np.zeros((len(pairs),len(Q)),bool)
 for k,(i,j) in enumerate(pairs):
  for q in np.flatnonzero(abs(C[i]-C[j])>R[i]+R[j]):cv[k,q]=exact_disjoint(C[i,q],C[j,q],R[i,q],R[j,q])
 return pairs,cv
def data(rng,b,n,top):
 x=rng.uniform(b[:,0],b[:,1],size=(n,len(b)));h=resp(x,top);cal=np.empty((n,2),complex)
 for j,ga in enumerate([.008,.012]):cal[:,j]=1+ga*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
 y=h*cal[:,Q[:,2].astype(int)]+EPS*np.sqrt(rng.random((n,len(Q))))*np.exp(2j*np.pi*rng.random((n,len(Q))))
 return x,cal,y
def designs(top,bs,cv,train,rng):
 x=bs[0].mean(1);d=len(top);J=np.stack([(resp(x+np.eye(len(x))[i]*1e-5,top)-resp(x-np.eye(len(x))[i]*1e-5,top))/2e-5/EPS for i in range(d)],-1);A=np.einsum('qi,qj->qij',J.real,J.real)+np.einsum('qi,qj->qij',J.imag,J.imag)
 def opt(allowed,crit):
  selected=[];M=np.eye(d)*1e-6
  for _ in range(K):
   score=lambda i:np.linalg.slogdet(M+A[i])[1] if crit=='D' else np.linalg.eigvalsh(M+A[i])[0]
   i=max((i for i in allowed if i not in selected),key=score);selected.append(int(i));M+=A[i]
  return selected
 dist=np.stack([abs(((train[i][:,None,:]-train[j][None,:,:])/EPS).reshape(-1,len(Q)))**2 for i,j in it.combinations(range(len(train)),2)]);selected=[];cov=np.zeros(len(cv),bool);D=np.zeros(dist.shape[:2])
 for _ in range(K):
  def score(q):
   m=(D+dist[:,:,q]).min(1);return (np.sum(cov|cv[:,q]),np.mean(np.log1p(m)),np.min(m))
  q=max((q for q in range(len(Q)) if q not in selected),key=score);selected.append(q);cov|=cv[:,q];D+=dist[:,:,q]
 return {'voltage_D':opt(np.flatnonzero(Q[:,2]==0),'D'),'current_D':opt(np.flatnonzero(Q[:,2]==1),'D'),'mixed_D':opt(range(len(Q)),'D'),'mixed_E':opt(range(len(Q)),'E'),'fixed_balanced':[int(np.flatnonzero(np.all(Q==[w,g,m],axis=1))[0]) for w,g in it.product([.25,2.],[0.,1.]) for m in [0,1]],'random':rng.choice(len(Q),K,replace=False).tolist(),'robust_proxy':selected}
def write(name,rows):
 if not rows:return
 with (OUT/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 rows=[];designrows=[];cases=[];certrows=[];rng=np.random.default_rng(4182026);test=np.random.default_rng(88029);t0=time.time()
 for name,top in pm.TOP.items():
  hs=boxes(top);bs=[b for _,b in hs];pre=[disks(b,top) for b in bs];C=np.array([p[0] for p in pre]);R=np.array([p[1] for p in pre]);pairs,cv=coverage(C,R);train=np.array([data(rng,b,24,top)[2] for b in bs]);ds=designs(top,bs,cv,train,rng)
  print(name,'pairs',len(pairs),'certifiable by any query',cv.any(1).sum(),'designs',ds,flush=True)
  X=[];Y=[];truth=[];cal=[]
  for i,b in enumerate(bs):
   x,c,y=data(test,b,30,top);X.extend(x);Y.extend(y);truth.extend([i]*len(y));cal.extend(c)
  X=np.array(X);Y=np.array(Y);truth=np.array(truth);cal=np.array(cal);assert np.all(abs(Y-C[truth])<=R[truth]+1e-12)
  for k,(i,j) in enumerate(pairs):
   for q in np.flatnonzero(cv[k]):certrows.append(dict(topology=name,h1=hs[i][0],h2=hs[j][0],query=int(q),frequency=Q[q,0],load=Q[q,1],port=int(Q[q,2]),center1_re=C[i,q].real,center1_im=C[i,q].imag,radius1=R[i,q],center2_re=C[j,q].real,center2_im=C[j,q].imag,radius2=R[j,q]))
  for method,sel in ds.items():
   sel=np.array(sel);covered=cv[:,sel].any(1);designrows.append(dict(topology=name,method=method,queries=';'.join(map(str,sel)),guaranteed_pairs=int(covered.sum()),total_pairs=len(pairs),current_queries=int(Q[sel,2].sum()),finite_disks=int(np.isfinite(R[:,sel]).sum()),total_disks=R[:,sel].size))
   a=train[:,:,sel]/EPS[sel];b=Y[:,sel]/EPS[sel];ar=np.concatenate([a.real,a.imag],-1);br=np.concatenate([b.real,b.imag],-1);dist=cdist(br,ar.reshape(-1,2*K)).reshape(len(Y),len(hs),24).min(-1);pred=dist.argmin(1)
   keep=np.all(abs(Y[:,None,sel]-C[None,:,sel])<=R[None,:,sel]+1e-12,axis=-1);assert np.all(keep[np.arange(len(Y)),truth]);cnt=keep.sum(1)
   for i in range(len(Y)):rows.append(dict(topology=name,method=method,case=i,truth=int(truth[i]),prediction=int(pred[i]),nearest_correct=int(pred[i]==truth[i]),disk_unique=int(cnt[i]==1),disk_remaining=int(cnt[i])))
  for i in range(len(Y)):cases.append(dict(topology=name,case=i,truth=int(truth[i]),params=X[i].tolist(),calibration=[[v.real,v.imag] for v in cal[i]],measurements=[[v.real,v.imag] for v in Y[i]]))
 write('designs.csv',designrows);write('heldout.csv',rows);write('separation_certificates.csv',certrows);(OUT/'cases.json').write_text(json.dumps(cases));np.savetxt(OUT/'queries.csv',Q,delimiter=',',header='normalized_omega,load_conductance,port_0V_1I',comments='');print('elapsed',time.time()-t0,flush=True)
if __name__=='__main__':main()
