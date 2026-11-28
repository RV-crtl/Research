from run import *
import pandas as pd

def filter_boxes(lo,hi,t,corner,q,mb):
 r=np.concatenate([enclosure(lo[i:i+32],hi[i:i+32],t,corner,q) for i in range(0,len(lo),32)])
 return np.all((r[:,:,1]>=mb[:,0])&(r[:,:,0]<=mb[:,1])&(r[:,:,3]>=mb[:,2])&(r[:,:,2]<=mb[:,3]),axis=1)

def refine(lo,hi,lab,t,corner,q,mb,truth,rounds=5,budget=2048):
 start=time.perf_counter();n_eval=len(lo);mask=filter_boxes(lo,hi,t,corner,q,mb);lo,hi,lab=lo[mask],hi[mask],lab[mask];initial=len(np.unique(lab));assert truth in lab
 for step in range(rounds):
  if len(np.unique(lab))==1 or n_eval+2*len(lo)>budget:break
  ix=np.argmax(hi-lo,axis=1);mid=lo+(hi-lo)/2;lo2=lo.copy();hi1=hi.copy();lo2[np.arange(len(lo)),ix]=mid[np.arange(len(lo)),ix];hi1[np.arange(len(lo)),ix]=mid[np.arange(len(lo)),ix]
  lo,hi,lab=np.vstack([lo,lo2]),np.vstack([hi1,hi]),np.tile(lab,2);n_eval+=len(lo);mask=filter_boxes(lo,hi,t,corner,q,mb);lo,hi,lab=lo[mask],hi[mask],lab[mask];assert truth in lab
 return initial,len(np.unique(lab)),n_eval,len(lo),time.perf_counter()-start

def main():
 rows=pd.read_csv(OUT/'runs.csv');t=TOP['RC3'];hs,boxes=hypotheses(6);lo,hi,lab=cells(boxes,2);res=[]
 # One predetermined replicate per hypothesis and error level, two enclosure methods, identical query schedule.
 for _,r in rows[(rows.topology=='RC3')&(rows.policy=='paired')&(rows.rep==0)].iterrows():
  ids=list(map(int,r.queries.split(';')));q=Q[ids];ys=np.array(list(map(complex,r.measurements.split(';'))))[ids];mb=np.array([invbox(y,r.eps) for y in ys]);truth=hs.index(r.truth)
  for corner in [False,True]:
   a,b,c,d,e=refine(lo,hi,lab,t,corner,q,mb,truth);res.append(dict(eps=r.eps,truth=r.truth,method='vertex' if corner else 'natural',initial=a,remaining=b,unique=int(b==1),evaluated=c,surviving_cells=d,seconds=e))
 pd.DataFrame(res).to_csv(OUT/'refinement.csv',index=False);print(pd.DataFrame(res).groupby('method').agg({'initial':'mean','remaining':'mean','unique':'sum','evaluated':'mean','seconds':'median'}))
if __name__=='__main__':main()
