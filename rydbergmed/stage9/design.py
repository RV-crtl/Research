"""Finite-grid maximin illumination design and held-out response evaluation.
Usage: python design.py FIG13_RETURN.zip [output_dir]
No original paired acquisitions; calibration interpolants are illustrative.
"""
import sys,io,zipfile,pathlib,hashlib,json
import numpy as np,pandas as pd
from scipy.interpolate import interp1d,PchipInterpolator
from scipy.optimize import linprog
from scipy.spatial.distance import cdist
from scipy.stats import chi2
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else 'results');out.mkdir(exist_ok=True,parents=True)
with zipfile.ZipFile(src) as z:
 assert z.testzip() is None
 v=np.loadtxt(io.BytesIO(z.read('Run_1_UCA.txt')));p=(np.loadtxt(io.BytesIO(z.read('Run_1_Powers_on.npy')))-np.loadtxt(io.BytesIO(z.read('Run_1_Powers_off.npy')))).mean(0)
 d=pd.read_csv(z.open('run4_means.csv'));d['signal']=d.on_mean_counts-d.off_mean_counts; g=d.pivot(index='voltage_V',columns='repeat',values='signal');assert g.shape==(26,3)
cal=[interp1d(v,p),PchipInterpolator(v,p)]
x=np.array([f(g.index)[::-1] for f in cal]); y=g.to_numpy()[::-1].T
assert np.all(np.diff(x,axis=1)>0)
lo,hi=.005,.8; eps=.1;ratio=(1+eps)/(1-eps); factors=np.linspace(.05,1,20);sigma=15.
assert lo*factors.min()>=x[:,0].max() and hi<=x[:,-1].min()

def predictions(q,yy,fac):
 return np.stack([np.array([np.interp(q*a,xx,yy) for a in fac]).T for xx in x])

def pairmat(q,yy,fac):
 f=predictions(q,yy,fac).reshape(-1,len(fac)); powers=np.tile(q,2)
 i,j=np.where(powers[None,:]>ratio*powers[:,None]);return ((f[i]-f[j])/sigma)**2,powers[i],powers[j]

def optimize(q,yy):
 A,_,_=pairmat(q,yy,factors);m=len(factors)
 # Constraint generation: t <= sum w_i D_i^2 for every disjoint relative-error pair.
 chosen=np.unique(np.argmin(A,axis=0))
 for k in range(300):
  res=linprog(np.r_[np.zeros(m),-1.],A_ub=np.vstack([np.c_[-A[chosen],np.ones(len(chosen))],np.r_[factors,0.]]),b_ub=np.r_[np.zeros(len(chosen)),.75],A_eq=[np.r_[np.ones(m),0]],b_eq=[1],bounds=[(0,1)]*m+[(0,None)],method='highs');assert res.success
  w=res.x[:-1]; distances=A@w; ix=np.argsort(distances)[:20];gap=res.x[-1]-distances.min()
  if gap<1e-7:break
  chosen=np.unique(np.r_[chosen,ix])
 else:raise RuntimeError('constraint generation did not converge')
 assert abs(w.sum()-1)<1e-8 and w@factors<=.75000001
 # A convex mixture of active pairs gives a direct upper bound for all allocations.
 lam=np.maximum(0,-res.ineqlin.marginals[:-1]);lam/=lam.sum()
 mu=max(0,-res.ineqlin.marginals[-1]); upper=float(np.max(lam@A[chosen]-mu*factors)+.75*mu)
 assert upper+1e-8>=distances.min() and upper-distances.min()<1e-6
 return w,float(np.sqrt(max(0,distances.min()))),float(gap),k+1,len(A),upper

def design_weights(items):
 w=np.zeros(len(factors))
 for a,t in items:w[np.argmin(abs(factors-a))]=t
 return w
fixed={'single_75':design_weights([(.75,1)]),'dual_half':design_weights([(1,.5),(.5,.5)]),'triple':design_weights([(1,1/3),(.5,1/3),(.1,1/3)])}
# Compare on three held-out repetitions. Optimize on mean of remaining two.
q=np.geomspace(lo,hi,241); qdense=np.geomspace(lo,hi,1201); truth=np.geomspace(lo,hi,81)
rows=[];alloc=[];metrics=[]
for fold in range(3):
 yy=y[np.arange(3)!=fold].mean(0); test=y[fold];w,score,gap,niter,nconstraints,upper=optimize(q,yy);print('fold',fold,'w',[(round(a,2),round(t,5)) for a,t in zip(factors,w) if t>1e-7],'score',score,'gap',gap,'iterations',niter,flush=True)
 for a,t in zip(factors,w):alloc.append(dict(fold=fold,alpha=a,time_fraction=t,training_separation=score,lp_gap=gap,iterations=niter,pair_constraints=nconstraints,dual_upper_D_squared=upper))
 for name,weights in {**fixed,'robust_lp':w}.items():
  use=weights>1e-8; fac=factors[use]; frac=weights[use];sqrt=np.sqrt(frac);n=len(fac)
  # denser validation grid (still sampled, not certified continuous minimum)
  for source,curve in [('training',yy),('heldout',test)]:
   A,P,Q=pairmat(qdense,curve,fac);ds=A@frac;ix=ds.argmin();rows.append(dict(fold=fold,design=name,curve=source,channels=n,energy=fac@frac,min_separation=np.sqrt(ds[ix]),P_mW=P[ix],Q_mW=Q[ix],noise_ball_diameter=2*np.sqrt(chi2.ppf(.95,n))))
  T=predictions(qdense,yy,fac)*sqrt; qs=np.tile(qdense,2);T=T.reshape(-1,n)
  for actual in range(2):
   S=predictions(truth,test,fac)[actual]*sqrt;rng=np.random.default_rng(92841+fold*100+actual); tr=np.repeat(truth,80);Y=np.repeat(S,80,axis=0)+rng.normal(0,sigma,(len(tr),n))
   threshold=chi2.ppf(.95,n)*sigma*sigma
   N=0;cov=0;accept=0;accept_good=0;point_good=0;gross=0;bad=[]
   for i in range(0,len(tr),256):
    yy0=Y[i:i+256];tt=tr[i:i+256];cost=cdist(yy0,T,'sqeuclidean');est=qs[cost.argmin(1)];good=cost<=threshold;valid=good.any(1);L=np.min(np.where(good,qs,np.inf),axis=1);U=np.max(np.where(good,qs,-np.inf),axis=1);r=np.full(len(tt),np.inf);h=np.full(len(tt),np.nan);r[valid]=(U[valid]-L[valid])/(U[valid]+L[valid]);h[valid]=2*U[valid]*L[valid]/(U[valid]+L[valid]);accepted=valid&(r<=eps);N+=len(tt);cov+=np.sum(valid&(L<=tt)&(tt<=U));accept+=accepted.sum();accept_good+=np.sum(accepted&(abs(h/tt-1)<=eps));point_good+=np.sum(abs(est/tt-1)<=eps);gross+=np.sum(abs(est/tt-1)>=.5)
   metrics.append(dict(fold=fold,design=name,actual=actual,n=N,point_within10=point_good/N,gross=gross/N,hull_coverage=cov/N,accept_fraction=accept/N,accepted_within10=accept_good/accept if accept else np.nan))
   print(name,actual,metrics[-1],flush=True)
pd.DataFrame(rows).to_csv(out/'dense_separation.csv',index=False);pd.DataFrame(alloc).to_csv(out/'allocations.csv',index=False);pd.DataFrame(metrics).to_csv(out/'heldout.csv',index=False)
print(pd.DataFrame(rows).groupby(['curve','design']).min_separation.agg(['min','max']));print(pd.DataFrame(metrics).groupby('design')[['point_within10','gross','hull_coverage','accept_fraction','accepted_within10']].mean())
(out/'metadata.json').write_text(json.dumps(dict(input_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),numpy=np.__version__,training_grid=241,validation_grid=1201,factors=factors.tolist(),relative_tol=eps,sigma=sigma,seed=92841,notes='Finite grids, illustrative calibration alternatives; synthetic noise, no paired experiments; no continuous upper guarantee or clinical claim.'),indent=2))
