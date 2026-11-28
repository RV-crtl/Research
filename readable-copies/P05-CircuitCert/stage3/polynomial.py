from stage3 import *
from scipy.optimize import differential_evolution
# degree-2 Bernstein lower bounds for exact disk residual, using outward interval arithmetic.
def bernstein(b,top,y):
 d=len(b);grid=np.array(list(it.product(range(3),repeat=d)));lo=b[:,0];hi=b[:,1];m=(lo+hi)/2
 # bound true dyadic midpoint; one ulp outward is sufficient for binary64 sum /2 in tested range
 a=np.stack([lo,down(m),hi],axis=1);c=np.stack([lo,up(m),hi],axis=1);x=a[np.arange(d),grid];xh=c[np.arange(d),grid]
 N,D=dets(x,top,'interval',xh);yr=(y.real,y.real);yi=(y.imag,y.imag);r=add(N[0],neg(add(mul(yr,D[0]),neg(mul(yi,D[1])))));s=add(N[1],neg(add(mul(yr,D[1]),mul(yi,D[0]))));e2=mul((EPS,EPS),(EPS,EPS));p=add(add(mul(r,r),mul(s,s)),neg(mul(e2,add(mul(D[0],D[0]),mul(D[1],D[1])))))
 # interpolation-to-Bernstein tensor transform b1=2f(.5)-.5(f(0)+f(1)); b0/f0 and b2/f1.
 l,u=[v.reshape((3,)*d+(len(Q),)) for v in p]
 for axis in range(d):
  l=np.moveaxis(l,axis,0);u=np.moveaxis(u,axis,0);v=add(mul((l[1],u[1]),(2.,2.)),neg(mul(add((l[0],u[0]),(l[2],u[2])),(.5,.5))));l=np.moveaxis(np.stack([l[0],v[0],l[2]]),0,axis);u=np.moveaxis(np.stack([u[0],v[1],u[2]]),0,axis)
 M=l.reshape((-1,len(Q))).T
 if np.any(M.min(1)>0):return True,'coordinate'
 # common Bernstein weights: nonnegative weighted polynomial positivity is independently verified by outward rounding.
 sc=np.maximum(np.max(abs(M),axis=1),1e-15);A=M/sc[:,None];m=len(A);r=linprog(np.r_[np.zeros(m),-1.],A_ub=np.c_[-A.T,np.ones(A.shape[1])],b_ub=np.zeros(A.shape[1]),A_eq=[np.r_[np.ones(m),0]],b_eq=[1.],bounds=[(0,None)]*m+[(None,None)],method='highs')
 if r.success and r.x[-1]>1e-10:
  z=np.maximum(r.x[:-1]/sc,0);v=np.zeros(M.shape[1]);u=v.copy()
  for i in range(m):v,u=add((v,u),mul((z[i],z[i]),(M[i],M[i])))
  if v.min()>0:return True,'joint'
 return False,'unresolved'
def main():
 cases=json.loads((OUT/'cases.json').read_text());rows=[];pc=[];witness_count=0
 for ca in cases:
  top=TOP[ca['topology']];hs=hypotheses(top);y=np.array([complex(*v) for v in ca['measurements']]);keep=ca['survivors']['joint_branch'];ws=ca['witnesses'];left=[]
  for j in keep:
   if str(j) in ws:left.append(j);continue
   b=hs[j][1];t=time.perf_counter();ex,why=bernstein(b,top,y);dt=time.perf_counter()-t
   if ex:assert j!=ca['truth']
   # global heuristic witness search; never interpret failure as exclusion.
   def obj(x):return np.max(abs(nodal(x,top)-y))/EPS
   tt=time.perf_counter();r=differential_evolution(obj,b.tolist(),seed=1000+ca['rep']+j,maxiter=45,popsize=7,tol=.001,polish=False);found=r.fun<=1 and exact_witness(r.x,top,y,EPS) and np.all(r.x>=b[:,0]) and np.all(r.x<=b[:,1]);dtime=time.perf_counter()-tt
   assert not (ex and found)
   if found:ws[str(j)]=r.x.tolist();witness_count+=1
   if not ex:left.append(j)
   rows.append(dict(topology=ca['topology'],rep=ca['rep'],kind=ca['kind'],hypothesis=j,truth=int(j==ca['truth']),bernstein_excluded=int(ex),certificate=why,bernstein_seconds=dt,global_best=r.fun,global_witness=int(found),global_seconds=dtime));print(ca['topology'],ca['rep'],j,why,round(r.fun,3),found,flush=True)
  ca['survivors']['bernstein']=left;ca['witnesses']=ws
  pc.append(dict(topology=ca['topology'],rep=ca['rep'],kind=ca['kind'],remaining=len(left),correct_singleton=int(ca['truth'] is not None and left==[ca['truth']]),witnessed_singleton=int(len(left)==1 and str(left[0]) in ws),out_of_model_singleton=int(ca['truth'] is None and len(left)==1),empty=int(not left)))
 for file,rs in [('polynomial_checks.csv',rows),('polynomial_summary.csv',pc)]:
  with (OUT/file).open('w',newline='') as f:wr=csv.DictWriter(f,fieldnames=list(rs[0]));wr.writeheader();wr.writerows(rs)
 (OUT/'cases_extended.json').write_text(json.dumps(cases,indent=2));print('extra exact witnesses',witness_count,'polynomial exclusions',sum(r['bernstein_excluded'] for r in rows),flush=True)
if __name__=='__main__':main()
