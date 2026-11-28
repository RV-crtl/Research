import numpy as np, itertools as it, csv, time
from fractions import Fraction as F
from pathlib import Path
OUT=Path(__file__).parent/'results';OUT.mkdir(exist_ok=True)
TOP={'RC2':'RR','RC3':'RRR','RLC2':'RL'}; Q=np.array(list(it.product([.125,.25,.5,.75,1.,1.5,2.,4.],[0.,.5,1.,2.])))
TOL=1/64; BUDGET=8

def dn(x,q,t):
 x=np.asarray(x); w,g=np.asarray(q).T; a=1.+0j;b=0j
 for i,k in enumerate(t):
  z=x[...,2*i,None]*(1 if k=='R' else 1j*w); y=1j*w*x[...,2*i+1,None]; b=b+a*z;a=a+b*y
 return a+b*g

def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
def add(a,b):return down(a[0]+b[0]),up(a[1]+b[1])
def neg(a):return -a[1],-a[0]
def mul(a,b):
 c=np.stack([a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]]);return down(c.min(axis=0)),up(c.max(axis=0))
def enclosure(lo,hi,t,corner,queries=Q):
 if corner:
  bits=np.array(list(it.product([False,True],repeat=lo.shape[-1])));lo=np.where(bits[None,:,:],hi[:,None,:],lo[:,None,:]);hi=lo
 else:lo=lo[:,None,:];hi=hi[:,None,:]
 w,g=queries.T; shape=(len(lo),lo.shape[1],len(w));zero=np.zeros(shape);one=np.ones(shape);ar=(one,one);ai=br=bi=(zero,zero)
 for i,k in enumerate(t):
  z=(lo[...,2*i,None],hi[...,2*i,None]);c=(lo[...,2*i+1,None],hi[...,2*i+1,None]);y=mul(c,(w,w))
  if k=='R':br,bi=add(br,mul(ar,z)),add(bi,mul(ai,z))
  else:
   z=mul(z,(w,w));br,bi=add(br,neg(mul(ai,z))),add(bi,mul(ar,z))
  ar,ai=add(ar,neg(mul(bi,y))),add(ai,mul(br,y))
 gi=(down(g*(1-TOL)),up(g*(1+TOL)));dr,di=add(ar,mul(br,gi)),add(ai,mul(bi,gi))
 return np.stack([dr[0].min(axis=1),dr[1].max(axis=1),di[0].min(axis=1),di[1].max(axis=1)],axis=-1)
def hypotheses(d):
 hs=['healthy']+[f'{i}{s}' for i in range(d) for s in '-+'];bs=[]
 for h in hs:
  a=np.tile([.95,1.05],(d,1))
  if h!='healthy':a[int(h[:-1])]=[.5,.8] if h[-1]=='-' else [1.2,1.5]
  bs.append(a)
 return hs,np.array(bs)
def cells(boxes,div):
 d=boxes.shape[1];grid=np.array(list(it.product(range(div),repeat=d)));lo=[];hi=[];lab=[]
 for i,b in enumerate(boxes):
  e=np.linspace(b[:,0],b[:,1],div+1).T;lo.append(e[np.arange(d),grid]);hi.append(e[np.arange(d),grid+1]);lab.extend([i]*len(grid))
 return np.vstack(lo),np.vstack(hi),np.array(lab)
def invbox(y,eps):
 a,b,e=F(float(y.real)),F(float(y.imag)),F(float(eps));k=a*a+b*b-e*e
 if k<=0:return [-np.inf,np.inf,-np.inf,np.inf]
 v=[(a-e)/k,(a+e)/k,(-b-e)/k,(-b+e)/k];return [down(float(v[0])),up(float(v[1])),down(float(v[2])),up(float(v[3]))]
def exact(x,w,g,y,eps,t):
 x=list(map(lambda a:F(float(a)),x));w,g,u,v,e=map(lambda a:F(float(a)),[w,g,y.real,y.imag,eps]);a,b,c,d=F(1),F(0),F(0),F(0)
 for i,k in enumerate(t):
  z=x[2*i];h=w*x[2*i+1]
  if k=='R':c,d=c+a*z,d+b*z
  else:c,d=c-b*w*z,d+a*w*z
  a,b=a-d*h,b+c*h
 a,b=a+c*g,b+d*g;return (u*a-v*b-1)**2+(u*b+v*a)**2<=e*e*(a*a+b*b)
def nodal(x,q,t):
 w,g=q;n=len(t);Y=np.zeros((n,n),complex);I=np.zeros(n,complex)
 for i,k in enumerate(t):
  z=x[2*i]*(1 if k=='R' else 1j*w);y=1/z;Y[i,i]+=y+1j*w*x[2*i+1]
  if i==0:I[i]+=y
  else:Y[i-1,i-1]+=y;Y[i-1,i]-=y;Y[i,i-1]-=y
 Y[-1,-1]+=g;return np.linalg.solve(Y,I)[-1]
def dopt(t,allowed):
 d=2*len(t);x=np.ones(d);delta=1e-5;J=np.array([(1/dn(x+delta*np.eye(d)[i],Q,t)-1/dn(x-delta*np.eye(d)[i],Q,t))/(2*delta) for i in range(d)]).T;M=np.einsum('qi,qj->qij',J.real,J.real)+np.einsum('qi,qj->qij',J.imag,J.imag);A=np.eye(d)*1e-8;chosen=[]
 for _ in range(BUDGET):
  q=max(allowed,key=lambda k:np.linalg.slogdet(A+M[k])[1]);chosen.append(q);A+=M[q]
  allowed=[k for k in allowed if k!=q]
 return chosen

def pick(mask,lab,rect,centers,used,eps,policy):
 ids=np.unique(lab[mask]);avail=[q for q in range(len(Q)) if q not in used];score=np.zeros(len(Q))
 if len(ids)<2:return avail[0]
 if policy=='adaptive_envelope':
  rr=np.array([np.stack([rect[mask&(lab==h),:,0].min(0),rect[mask&(lab==h),:,1].max(0),rect[mask&(lab==h),:,2].min(0),rect[mask&(lab==h),:,3].max(0)],-1) for h in ids]);mag=np.maximum(abs(rr[...,0]),abs(rr[...,1]))**2+np.maximum(abs(rr[...,2]),abs(rr[...,3]))**2;rad=eps*mag/np.maximum(1-eps*np.sqrt(mag),.01);rr[:,:,0]-=rad;rr[:,:,1]+=rad;rr[:,:,2]-=rad;rr[:,:,3]+=rad
  for i,j in it.combinations(range(len(ids)),2):
   a,b=rr[i],rr[j];gap=np.maximum(np.maximum(a[:,[0,2]]-b[:,[1,3]],b[:,[0,2]]-a[:,[1,3]]),0);dist=np.linalg.norm(gap,axis=1);width=np.linalg.norm(a[:,[1,3]]-a[:,[0,2]]+b[:,[1,3]]-b[:,[0,2]],axis=1);mid=np.linalg.norm((a[:,[0,2]]+a[:,[1,3]]-b[:,[0,2]]-b[:,[1,3]])/2,axis=1);score+=(dist>0)+.1*np.minimum(mid/(width+1e-15),2)
 else:
  m=np.array([centers[mask&(lab==h)].mean(0) for h in ids]);v=np.array([np.mean(abs(centers[mask&(lab==h)]-m[i])**2,0) for i,h in enumerate(ids)])
  for i,j in it.combinations(range(len(ids)),2):score+=np.log1p(abs(m[i]-m[j])**2/(v[i]+v[j]+eps**2))
 return max(avail,key=lambda q:score[q])
def sim(rect,centers,lab,ys,eps,truth,p,sched):
 mask=np.ones(len(lab),bool);used=[];first=0;counts=[]
 for step in range(BUDGET):
  q=sched[step] if sched is not None else pick(mask,lab,rect,centers,used,eps,p);used.append(q);a,b,c,d=invbox(ys[q],eps);r=rect[:,q];mask &= (r[:,1]>=a)&(r[:,0]<=b)&(r[:,3]>=c)&(r[:,2]<=d);ids=np.unique(lab[mask]);counts.append(len(ids))
  if len(ids)==1 and first==0:first=step+1
  assert truth in ids
 return len(ids),first,used,counts

def main():
 rng=np.random.default_rng(20261130);rows=[];checks=[];audit=[];policies=['fixed_load_dopt','diverse_dopt','paired','adaptive_envelope','adaptive_centers','paired_natural']
 for name,t in TOP.items():
  hs,boxes=hypotheses(2*len(t));div=3 if name!='RC3' else 2;lo,hi,lab=cells(boxes,div)
  rect=np.concatenate([enclosure(lo[i:i+32],hi[i:i+32],t,True) for i in range(0,len(lo),32)]);nat=np.concatenate([enclosure(lo[i:i+128],hi[i:i+128],t,False) for i in range(0,len(lo),128)]);centers=1/dn((lo+hi)/2,Q,t)
  assert np.all(rect[:,:,0]>=nat[:,:,0]-1e-10) and np.all(rect[:,:,1]<=nat[:,:,1]+1e-10) and np.all(rect[:,:,2]>=nat[:,:,2]-1e-10) and np.all(rect[:,:,3]<=nat[:,:,3]+1e-10)
  w=rect[:,:,1]-rect[:,:,0]+rect[:,:,3]-rect[:,:,2];wn=nat[:,:,1]-nat[:,:,0]+nat[:,:,3]-nat[:,:,2];audit.append(dict(topology=name,cells=len(lo),divisions=div,median_width_ratio=np.median(w/wn),max_width_ratio=np.max(w/wn)))
  sched={'fixed_load_dopt':dopt(t,[i for i,q in enumerate(Q) if q[1]==1]),'diverse_dopt':dopt(t,list(range(len(Q)))),'paired':[int(np.where((Q[:,0]==f)&(Q[:,1]==g))[0][0]) for f in [.25,.5,1.,2.] for g in [0.,1.]]}
  for eps in [.002,.01]:
   for truth,box in enumerate(boxes):
    for rep in range(4):
     x=rng.uniform(box[:,0],box[:,1]);g=Q[:,1]*(1+rng.uniform(-TOL,TOL,len(Q)));qa=np.c_[Q[:,0],g];h=1/dn(x,qa,t);y=h+eps*.98*np.sqrt(rng.random(len(Q)))*np.exp(2j*np.pi*rng.random(len(Q)));disc=max(abs(h[k]-nodal(x,qa[k],t)) for k in range(len(Q)));nexact=sum(exact(x,*qa[k],y[k],eps,t) for k in range(len(Q)));assert nexact==len(Q)
     checks.append(dict(topology=name,eps=eps,truth=hs[truth],rep=rep,max_nodal_error=disc,exact_checks=nexact))
     for p in policies:
      start=time.perf_counter();n,first,used,counts=sim(nat if p=='paired_natural' else rect,centers,lab,y,eps,truth,p,sched.get('paired' if p=='paired_natural' else p));dt=time.perf_counter()-start;rows.append(dict(topology=name,eps=eps,truth=hs[truth],rep=rep,policy=p,remaining=n,unique=int(n==1),first_unique=first,seconds=dt,queries=';'.join(map(str,used)),counts=';'.join(map(str,counts)),parameters=';'.join(map(str,x)),actual_g=';'.join(map(str,g)),measurements=';'.join(map(str,y))))
  print(name,'complete',len(rows),flush=True)
 for file,data in [('runs.csv',rows),('verification.csv',checks),('enclosures.csv',audit)]:
  with (OUT/file).open('w',newline='') as f:wr=csv.DictWriter(f,fieldnames=data[0]);wr.writeheader();wr.writerows(data)
 for name in TOP:
  for p in policies:
   r=[x for x in rows if x['topology']==name and x['policy']==p];print(name,p,sum(x['unique'] for x in r),len(r),np.mean([x['remaining'] for x in r]),flush=True)
if __name__=='__main__':main()
