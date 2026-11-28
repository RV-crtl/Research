from run import *
import pandas as pd
from scipy.optimize import linprog

def vertex_rects(box,t):
 bits=np.array(list(it.product([False,True],repeat=len(box))));v=np.where(bits,box[:,1],box[:,0]);return enclosure(v,v,t,False)

def exclusion(v,mb):
 # Shared convex coefficients across all observations. Independent per-query load uncertainties are enclosed.
 finite=np.isfinite(mb).all(1);v=v[:,finite];mb=mb[finite]
 if not len(mb):return False
 A=np.concatenate([v[:,:,0].T,-v[:,:,1].T,v[:,:,2].T,-v[:,:,3].T]);b=np.concatenate([mb[:,1],-mb[:,0],mb[:,3],-mb[:,2]])
 # Positive margin iff the LP's chosen separating combination excludes every vertex box.
 D=A-b[:,None];m=len(b);res=linprog(np.r_[np.zeros(m),-1.],A_ub=np.c_[-D.T,np.ones(D.shape[1])],b_ub=np.zeros(D.shape[1]),A_eq=[np.r_[np.ones(m),0]],b_eq=[1.],bounds=[(0,None)]*m+[(None,None)],method='highs')
 if not res.success or res.x[-1]<=1e-10:return False
 nz=[(i,F(float(x))) for i,x in enumerate(res.x[:-1]) if x>0];rhs=sum((w*F(float(b[i])) for i,w in nz),F(0))
 return all(sum((w*F(float(A[i,j])) for i,w in nz),F(0))>rhs for j in range(A.shape[1]))

def main():
 r=pd.read_csv(OUT/'runs.csv');out=[]
 for name,t in TOP.items():
  hs,boxes=hypotheses(2*len(t));vertices=[vertex_rects(b,t) for b in boxes];div=3 if name!='RC3' else 2;lo,hi,lab=cells(boxes,div);rect=np.concatenate([enclosure(lo[i:i+32],hi[i:i+32],t,True) for i in range(0,len(lo),32)])
  for _,row in r[(r.topology==name)&r.policy.isin(['paired','adaptive_envelope','adaptive_centers','fixed_load_dopt','diverse_dopt'])].iterrows():
   ids=list(map(int,row.queries.split(';')));y=np.array(list(map(complex,row.measurements.split(';'))));mb=np.array([invbox(y[q],row.eps) for q in ids]);v=rect[:,ids];mask=np.all((v[:,:,1]>=mb[:,0])&(v[:,:,0]<=mb[:,1])&(v[:,:,3]>=mb[:,2])&(v[:,:,2]<=mb[:,3]),axis=1);before=np.unique(lab[mask]);assert len(before)==row.remaining;start=time.perf_counter();keep=[i for i in before if not exclusion(vertices[i][:,ids],mb)];dt=time.perf_counter()-start;assert hs.index(row.truth) in keep;out.append(dict(topology=name,eps=row.eps,truth=row.truth,rep=row.rep,policy=row.policy,before=len(before),after=len(keep),unique=int(len(keep)==1),seconds=dt))
  print(name,'done',flush=True)
 pd.DataFrame(out).to_csv(OUT/'joint.csv',index=False);print(pd.DataFrame(out).groupby(['topology','policy']).agg({'before':'mean','after':'mean','unique':'sum','seconds':'median'}))
if __name__=='__main__':main()
