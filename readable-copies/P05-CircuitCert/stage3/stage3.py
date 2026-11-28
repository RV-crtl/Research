import itertools as it, time, json, csv
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog, least_squares
from stage2_reference import add,neg,mul,down,up
OUT=Path(__file__).parent/'results'; OUT.mkdir(exist_ok=True)
TOP={'RC2':[(-1,1,'G'),(1,0,'C'),(1,2,'G'),(2,0,'C')], 'RC3':[(-1,1,'G'),(1,0,'C'),(1,2,'G'),(2,0,'C'),(2,3,'G'),(3,0,'C')], 'RCmesh':[(-1,1,'G'),(-1,2,'G'),(1,0,'C'),(2,0,'G'),(1,2,'C')], 'RLCmesh':[(-1,1,'G'),(1,0,'C'),(1,2,'L'),(2,0,'C'),(-1,2,'G')]}
Q=np.array(list(it.product([.25,.5,1.,2.],[0.,1.]))); EPS=.002; SCALE=1/64; GAIN=1/128
@lru_cache(None)
def bits(d):return np.array(list(it.product([0,1],repeat=d)),bool)
@lru_cache(None)
def perms(n):return [(p,(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))) for p in it.permutations(range(n))]
def vertices(b):return np.where(bits(len(b)),b[:,1],b[:,0])
def dets(x,top,kind='float',xhi=None):
 n=max(max(a,b) for a,b,k in top);d=len(top);w,g=Q.T
 if kind=='interval':
  sh=(len(x),len(w)); zero=np.zeros(sh); one=np.ones(sh)
  def c(a,b):return ((a,a),(b,b))
  def plus(a,b):return add(a[0],b[0]),add(a[1],b[1])
  def minus(a):return neg(a[0]),neg(a[1])
  def prod(a,b):return add(mul(a[0],b[0]),neg(mul(a[1],b[1]))),add(mul(a[0],b[1]),mul(a[1],b[0]))
  z=c(zero,zero);o=c(one,zero)
  def cx(j):return (x[:,j,None]*one,(x if xhi is None else xhi)[:,j,None]*one)
  def branch(j,k):return prod((cx(j),(zero,zero)),c(one,zero) if k=='G' else c(zero,one*(w if k=='C' else -1/w)))
  load=prod((cx(d),(zero,zero)),c(one*g,zero)); gain=(cx(d+1),cx(d+2))
 else:
  sh=x.shape[:-1]+(len(w),);z=np.zeros(sh,complex);o=np.ones(sh,complex)
  plus=lambda a,b:a+b;minus=lambda a:-a;prod=lambda a,b:a*b
  def branch(j,k):return x[...,j,None]*(1 if k=='G' else 1j*w if k=='C' else -1j/w)
  load=x[...,d,None]*g;gain=x[...,d+1,None]+1j*x[...,d+2,None]
 Y=[[z for _ in range(n)] for _ in range(n)];I=[z]*n
 for j,(a,b,k) in enumerate(top):
  v=branch(j,k)
  for a,b in [(a,b),(b,a)]:
   if a>0:
    Y[a-1][a-1]=plus(Y[a-1][a-1],v)
    if b>0:Y[a-1][b-1]=plus(Y[a-1][b-1],minus(v))
    if b==-1:I[a-1]=plus(I[a-1],v)
 Y[-1][-1]=plus(Y[-1][-1],load)
 def det(M):
  v=z
  for p,s in perms(n):
   t=o
   for i,j in enumerate(p):t=prod(t,M[i][j])
   v=plus(v,t if s>0 else minus(t))
  return v
 return prod(gain,det([row[:-1]+[I[i]] for i,row in enumerate(Y)])),det(Y)
def response(x,top):
 n,d=dets(x,top);return n/d
def nodal(x,top):
 n=max(max(a,b) for a,b,k in top);w,g=Q.T;Y=np.zeros((len(w),n,n),complex);I=np.zeros((len(w),n),complex)
 for j,(a,b,k) in enumerate(top):
  v=x[j]*(1 if k=='G' else 1j*w if k=='C' else -1j/w)
  for a,b in [(a,b),(b,a)]:
   if a>0:
    Y[:,a-1,a-1]+=v
    if b>0:Y[:,a-1,b-1]-=v
    if b==-1:I[:,a-1]+=v
 Y[:,-1,-1]+=x[len(top)]*g
 return np.linalg.solve(Y,I[...,None])[:,-1,0]*(x[-2]+1j*x[-1])
def exact_witness(x,top,y,eps):
 xx=list(map(lambda v:F(float(v)),x));n=max(max(a,b) for a,b,k in top);z=(F(0),F(0));o=(F(1),F(0))
 def a(u,v):return u[0]+v[0],u[1]+v[1]
 def m(u,v):return u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]
 def neg(u):return -u[0],-u[1]
 def det(M):
  d=z
  for p,s in perms(n):
   t=o
   for i,j in enumerate(p):t=m(t,M[i][j])
   d=a(d,t if s>0 else neg(t))
  return d
 for (w,g),yy in zip(Q,y):
  w,g=F(float(w)),F(float(g));Y=[[z for _ in range(n)] for _ in range(n)];I=[z]*n
  for j,(u,v,k) in enumerate(top):
   b=(xx[j],F(0)) if k=='G' else (F(0),xx[j]*w if k=='C' else -xx[j]/w)
   for u,v in [(u,v),(v,u)]:
    if u>0:
     Y[u-1][u-1]=a(Y[u-1][u-1],b)
     if v>0:Y[u-1][v-1]=a(Y[u-1][v-1],neg(b))
     if v==-1:I[u-1]=a(I[u-1],b)
  Y[-1][-1]=a(Y[-1][-1],(xx[len(top)]*g,F(0)));D=det(Y);N=m((xx[-2],xx[-1]),det([r[:-1]+[I[i]] for i,r in enumerate(Y)]));r=a(N,neg(m((F(float(yy.real)),F(float(yy.imag))),D)));dn=D[0]**2+D[1]**2
  if dn==0 or r[0]**2+r[1]**2>F(float(eps))**2*dn:return False
 return True
def constraints(N,D,y,eps):
 yr=(y.real,y.real);yi=(y.imag,y.imag);r=add(N[0],neg(add(mul(yr,D[0]),neg(mul(yi,D[1])))));s=add(N[1],neg(add(mul(yr,D[1]),mul(yi,D[0]))));a=np.maximum(abs(D[0][0]),abs(D[0][1]));b=np.maximum(abs(D[1][0]),abs(D[1][1]));rad=up(eps*up(np.sqrt(up(up(a*a)+up(b*b)))));rr=up(1.4142135623730952*rad)
 return np.concatenate([down(t[0]-rad) for t in [r,neg(r),s,neg(s)]]+[down(add(t,u)[0]-rr) for t in [r,neg(r)] for u in [s,neg(s)]],axis=1).T
def lp(M):
 sc=np.maximum(np.max(abs(M),axis=1),1e-15);A=M/sc[:,None];m=len(A);r=linprog(np.r_[np.zeros(m),-1.],A_ub=np.c_[-A.T,np.ones(A.shape[1])],b_ub=np.zeros(A.shape[1]),A_eq=[np.r_[np.ones(m),0]],b_eq=[1.],bounds=[(0,None)]*m+[(None,None)],method='highs')
 if r.success and r.x[-1]>1e-10:
  v=r.x[:-1]/sc;nz=[(i,F(float(a))) for i,a in enumerate(v) if a>0]
  if nz and all(sum((a*F(float(M[i,j])) for i,a in nz),F(0))>0 for j in range(M.shape[1])):return True,None
 if r.success:
  w=np.maximum(-r.ineqlin.marginals,0);return False,w/w.sum() if w.sum()>0 else None
 return False,None
def hypotheses(top):
 d=len(top);base=np.array([[.95,1.05]]*d+[[1-SCALE,1+SCALE],[1-GAIN,1+GAIN],[-GAIN,GAIN]]);out=[]
 for k in range(3):
  for ids in it.combinations(range(d),k):
   for signs in it.product([-1,1],repeat=k):
    b=base.copy();lab=tuple(zip(ids,signs))
    for i,s in lab:b[i]=[.5,.8] if s<0 else [1.2,1.5]
    out.append((lab,b))
 return out
def witness(b,top,y,start=None):
 lo,hi=b.T
 def fun(x):
  r=(response(x,top)-y)/EPS;return np.r_[r.real,r.imag]
 x0=np.clip(b.mean(1) if start is None else start,lo,hi);r=least_squares(fun,x0,bounds=(lo,hi),max_nfev=45)
 if np.max(abs(response(r.x,top)-y))<=EPS and np.all(r.x>=lo) and np.all(r.x<=hi) and exact_witness(r.x,top,y,EPS):return r.x
 return None
def branch(b,top,y,M,weights,use_lp,budget=3):
 pending=[(b,M,weights)];n=0;cert=0
 while pending and n<budget:
  c,A,w=pending.pop();n+=1
  if A is None:
   A=constraints(*dets(vertices(c),top,'interval'),y,EPS)
   if np.any(A.min(1)>0):continue
   if use_lp:
    ex,w=lp(A)
    if ex:cert+=1;continue
  widths=(c[:,1]-c[:,0])/(b[:,1]-b[:,0]);marg=w@bits(len(b)) if w is not None else np.full(len(b),.5);k=int(np.argmax(widths*np.r_[np.ones(len(top)),[.3,.3,.3]]*(.8+.8*marg*(1-marg))));mid=c[k].mean();l=c.copy();r=c.copy();l[k,1]=mid;r[k,0]=mid;pending.extend([(l,None,None),(r,None,None)])
 return not pending,n,cert
def main():
 rng=np.random.default_rng(20261129);rows=[];cases=[];checks=0;maxdiff=0.;start=time.perf_counter()
 for name,top in TOP.items():
  hs=hypotheses(top);pre=[dets(vertices(b),top,'interval') for _,b in hs];d=len(top);print(name,len(hs),flush=True)
  for rep,kind in enumerate(['healthy']*2+['single']*3+['double']*3+['triple']+['gap']):
   k={'healthy':0,'single':1,'double':2,'triple':3,'gap':1}[kind];ix=sorted(rng.choice(d,k,replace=False));sg=rng.choice([-1,1],k);lab=tuple(zip(ix,sg));b=hs[0][1];x=rng.uniform(b[:,0],b[:,1]);
   for i,s in lab:x[i]=rng.uniform(.5,.8) if s<0 else rng.uniform(1.2,1.5)
   if kind=='gap':x[ix[0]]=rng.uniform(.84,.91) if sg[0]<0 else rng.uniform(1.09,1.16)
   h=nodal(x,top);maxdiff=max(maxdiff,max(abs(h-response(x,top))));y=h+EPS*.8*np.sqrt(rng.random(len(Q)))*np.exp(2j*np.pi*rng.random(len(Q)));assert exact_witness(x,top,y,EPS);checks+=len(Q);truth=next((j for j,(l,b) in enumerate(hs) if l==lab),None) if kind not in ['triple','gap'] else None
   keep={m:[] for m in ['coordinate','interval_branch','joint','joint_branch']};ws={};certs=0;stats={'interval_nodes':0,'joint_nodes':0};t0=time.perf_counter()
   for j,((l,b),(N,D)) in enumerate(zip(hs,pre)):
    M=constraints(N,D,y,EPS)
    if np.any(M.min(1)>0):continue
    keep['coordinate'].append(j);ex,n,_=branch(b,top,y,M,None,False);stats['interval_nodes']+=n
    if not ex:keep['interval_branch'].append(j)
    ex,w=lp(M)
    if ex:certs+=1;continue
    keep['joint'].append(j);v=witness(b,top,y,None if w is None else w@vertices(b))
    if v is not None:ws[j]=v.tolist();keep['joint_branch'].append(j);continue
    ex,n,c=branch(b,top,y,M,w,True);stats['joint_nodes']+=n;certs+=c
    if not ex:keep['joint_branch'].append(j)
   for m,ks in keep.items():
    if truth is not None:assert truth in ks,(name,rep,m,truth,ks)
    rows.append(dict(topology=name,rep=rep,kind=kind,method=m,remaining=len(ks),correct_singleton=int(truth is not None and ks==[truth]),out_of_model_singleton=int(truth is None and len(ks)==1),witnessed_singleton=int(len(ks)==1 and ks[0] in ws),empty=int(not ks),truth_retained='' if truth is None else int(truth in ks),seconds_case=time.perf_counter()-t0,exact_lp_certificates=certs,**stats))
   cases.append(dict(topology=name,rep=rep,kind=kind,truth=truth,params=x.tolist(),measurements=[[v.real,v.imag] for v in y],survivors=keep,witnesses=ws));print(rep,kind,[len(v) for v in keep.values()],len(ws),round(time.perf_counter()-t0,2),flush=True)
  with (OUT/'cases.json').open('w') as f:json.dump(cases,f,indent=2)
  with (OUT/'runs.csv').open('w',newline='') as f:wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
 print('exact measurement checks',checks,'max nodal discrepancy',maxdiff,'elapsed',time.perf_counter()-start,flush=True)
if __name__=='__main__':main()
