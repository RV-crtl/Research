from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import linprog, least_squares
import csv,time
OUT=Path(__file__).resolve().parent/'results'; OUT.mkdir(exist_ok=True)
NAMES=['R1','R2','C1','C2']; HYP=['healthy']+[n+s for n in NAMES for s in ('-','+')]
normal=(F(95,100),F(105,100)); down=(F(50,100),F(80,100)); up=(F(120,100),F(150,100))
def bounds(h):
    v=[normal]*4
    if h!='healthy': v[NAMES.index(h[:-1])]=down if h[-1]=='-' else up
    return v

def lift(x):
    r1,r2,c1,c2=x; r=r1+r2; p=r1*r2*c1
    return [r1*c1+r*c2,p*c2,r,p]
def response(x,q):
    a,b,r,p=lift(x); w,g=np.asarray(q).T
    return 1/(1+g*r-w*w*b+1j*w*(a+g*p))
def nodal(x,q):
    r1,r2,c1,c2=x; result=[]
    for w,g in q:
        Y=np.array([[1/r1+1/r2+1j*w*c1,-1/r2],[-1/r2,1/r2+g+1j*w*c2]])
        result.append(np.linalg.solve(Y,[1/r1,0])[1])
    return np.array(result)
def data_constraints(q,y,eps):
    A=[]; b=[]; eps=F(float(eps))
    for (w,g),v in zip(q,y):
        w,g=F(float(w)),F(float(g)); u,t=F(float(v.real)),F(float(v.imag)); k=u*u+t*t-eps*eps
        if k<=0: continue
        for row,center in [([0,-w*w,g,0],u/k-1),([w,0,0,w*g],-t/k)]:
            rad=eps/k; A += [row,[-x for x in row]]; b += [center+rad,-center+rad]
    return A,b
def hyp_constraints(h):
    box=bounds(h); lo=lift([x[0] for x in box]); hi=lift([x[1] for x in box]); A=[]; b=[]
    for i in range(4):
        row=[0]*4; row[i]=1; A += [row,[-x for x in row]]; b += [hi[i],-lo[i]]
    r2l,r2u=box[1]; c2l,c2u=box[3]
    A += [[0,1,0,-c2u],[0,-1,0,c2l],[1,0,-c2u,-1/r2l],[-1,0,c2l,1/r2u]]; b += [0]*4
    return A,b,lo,hi
HC={h:hyp_constraints(h) for h in HYP}
def exclude(A,b,h):
    ah,bh,lo,hi=HC[h]; A=A+ah; b=b+bh; An=np.array(A,float); bn=np.array(b,float); m=len(b)
    sol=linprog(bn,A_eq=np.vstack([An.T,np.ones(m)]),b_eq=[0,0,0,0,1],bounds=(0,None),method='highs')
    if not sol.success or sol.fun>=-1e-10: return False
    nz=[(i,F(float(v))) for i,v in enumerate(sol.x) if v>0]
    r=[sum((v*A[i][j] for i,v in nz),F(0)) for j in range(4)]
    rhs=sum((v*b[i] for i,v in nz),F(0))
    lower=sum((x*(l if x>=0 else u) for x,l,u in zip(r,lo,hi)),F(0))
    return lower>rhs

def certificate(q,y,eps):
    A,b=data_constraints(q,y,eps); return [h for h in HYP if not exclude(A,b,h)]
def bounded_fit(q,y,eps):
    keep=[]; best=None; minerr=np.inf
    for h in HYP:
        lo,hi=np.array(bounds(h),float).T
        def fun(x):
            d=response(x,q)-y; return np.r_[d.real,d.imag]
        fit=least_squares(fun,(lo+hi)/2,bounds=(lo,hi),max_nfev=120,ftol=1e-9,xtol=1e-9,gtol=1e-9)
        err=np.max(np.abs(response(fit.x,q)-y))
        if err<=eps+1e-10: keep.append(h)
        if err<minerr: best,minerr=h,err
    return keep,best

def design():
    w=[.2,.5,1.,2.]
    return {'unloaded':np.array([(f,0.) for f in w for _ in range(2)]),'fixed_load':np.array([(f,1.) for f in w for _ in range(2)]),'switched_load':np.array([(f,g) for f in w for g in [0.,1.]])}
def main():
    rng=np.random.default_rng(20261129); records=[]; checks=[]; designs=design(); dictionary={h:np.mean(np.array(bounds(h),float),axis=1) for h in HYP}
    for eps in [.0005,.002,.01]:
        for h in HYP:
            box=np.array(bounds(h),float)
            for rep in range(10):
                x=rng.uniform(box[:,0],box[:,1]); noise=eps*.999*rng.uniform(0,1,8)**.5*np.exp(2j*np.pi*rng.random(8))
                for name,q in designs.items():
                    true=response(x,q); y=true+noise; assert np.max(np.abs(y-true))<=eps
                    checks.append(np.max(np.abs(true-nodal(x,q))))
                    t=time.perf_counter(); keep=certificate(q,y,eps); dt=time.perf_counter()-t
                    guess=min(HYP,key=lambda k: np.linalg.norm(response(dictionary[k],q)-y))
                    fitkeep,fitbest=bounded_fit(q,y,eps) if rep<2 else ([],None)
                    records.append(dict(eps=eps,hyp=h,rep=rep,design=name,retained=';'.join(keep),n_retained=len(keep),truth_retained=int(h in keep),unique_correct=int(keep==[h]),unique_wrong=int(len(keep)==1 and h not in keep),dictionary_correct=int(guess==h),fit_run=int(rep<2),fit_retained=';'.join(fitkeep),fit_truth_retained=int(h in fitkeep) if rep<2 else '',fit_unique_correct=int(fitkeep==[h]) if rep<2 else '',fit_unique_wrong=int(len(fitkeep)==1 and h not in fitkeep) if rep<2 else '',fit_best_correct=int(fitbest==h) if rep<2 else '',seconds=dt,parameters=';'.join(map(str,x)),measurements=';'.join(map(str,y))))
    with (OUT/'runs.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=records[0].keys()); w.writeheader(); w.writerows(records)
    summaries=[]
    for eps in [.0005,.002,.01]:
        for name in designs:
            v=[r for r in records if r['eps']==eps and r['design']==name]; fit=[r for r in v if r['fit_run']]; n=len(v)
            s=dict(eps=eps,design=name,n=n,unique_correct=sum(r['unique_correct'] for r in v),unique_wrong=sum(r['unique_wrong'] for r in v),truth_excluded=n-sum(r['truth_retained'] for r in v),mean_retained=np.mean([r['n_retained'] for r in v]),dictionary_correct=sum(r['dictionary_correct'] for r in v),fit_n=len(fit),fit_truth_excluded=len(fit)-sum(r['fit_truth_retained'] for r in fit),fit_unique_correct=sum(r['fit_unique_correct'] for r in fit),fit_unique_wrong=sum(r['fit_unique_wrong'] for r in fit),fit_best_correct=sum(r['fit_best_correct'] for r in fit),median_ms=1000*np.median([r['seconds'] for r in v])); summaries.append(s); print(s,flush=True)
    with (OUT/'summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=summaries[0].keys()); w.writeheader(); w.writerows(summaries)
    x1=[1,1.3,1,1]; x2=[1,1,1.3,1]; w=np.geomspace(.01,100,1000); ranks={}
    for k,q in designs.items():
        wq,g=q.T; M=np.vstack([np.c_[0*wq,-wq*wq,g,0*wq],np.c_[wq,0*wq,0*wq,wq*g]])
        ranks[k]=int(np.linalg.matrix_rank(M))
    msg=f'Max nodal vs polynomial discrepancy: {max(checks):.17g}\nDesign ranks: {ranks}\nUnloaded ambiguity max difference: {np.max(np.abs(response(x1,np.c_[w,0*w])-response(x2,np.c_[w,0*w]))):.17g}\nLoaded separation max difference: {np.max(np.abs(response(x1,np.c_[w,0*w+1])-response(x2,np.c_[w,0*w+1]))):.17g}\n'
    (OUT/'checks.txt').write_text(msg); print(msg)
if __name__=='__main__': main()
