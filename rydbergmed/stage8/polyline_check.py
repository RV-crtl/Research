"""Exact (floating-point) segment-intersection checks for piecewise linear empirical curves.
No guarantee for true physical response outside interpolated curves.
"""
import sys,io,zipfile,pathlib
import numpy as np,pandas as pd
from scipy.interpolate import interp1d,PchipInterpolator
src=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
with zipfile.ZipFile(src) as z:
 v=np.loadtxt(io.BytesIO(z.read('Run_1_UCA.txt')));p=(np.loadtxt(io.BytesIO(z.read('Run_1_Powers_on.npy')))-np.loadtxt(io.BytesIO(z.read('Run_1_Powers_off.npy')))).mean(0)
 d=pd.read_csv(z.open('run4_means.csv'));d['signal']=d.on_mean_counts-d.off_mean_counts;g=d.pivot(index='voltage_V',columns='repeat',values='signal')
cal={'linear':interp1d(v,p),'pchip':PchipInterpolator(v,p)};lo=.005;hi=.8
# pchip interpolates voltage->power only; signal interpolation in power remains linear.
def curve(calname,rep,a):
 x=cal[calname](g.index)[::-1];y=g.to_numpy()[::-1,rep] if rep<3 else g.mean(1).to_numpy()[::-1];q=np.unique(np.r_[lo,hi,x[(x>lo)&(x<hi)],x[(x/a>lo)&(x/a<hi)]/a]);return q,np.array([np.interp(q,x,y),np.interp(a*q,x,y)]).T
# solve parametric intersection; endpoints counted once via rounded power pairs; parallel overlap detected separately.
def intersect(q,z,r,w,same):
 pairs=[];parallel=0
 for i in range(len(q)-1):
  for j in range(i+2 if same else 0,len(r)-1):
   a=z[i+1]-z[i];b=w[j+1]-w[j];c=w[j]-z[i];M=np.column_stack([a,-b]);det=np.linalg.det(M)
   if abs(det)<1e-10:
    if abs(a[0]*c[1]-a[1]*c[0])<1e-8 and np.any(a):
     u=np.dot(c,a)/np.dot(a,a);vv=np.dot(w[j+1]-z[i],a)/np.dot(a,a)
     if max(min(u,vv),0)<min(max(u,vv),1):parallel+=1
    continue
   t,s=np.linalg.solve(M,c)
   if -1e-9<=t<=1+1e-9 and -1e-9<=s<=1+1e-9:
    P=q[i]+t*(q[i+1]-q[i]);Q=r[j]+s*(r[j+1]-r[j])
    if abs(np.log(P/Q))>1e-8:pairs.append((round(P,10),round(Q,10)))
 return sorted(set(pairs)),parallel
rows=[];examples=[]
for a in (.25,.5,.75):
 for rep in range(4):
  for k,l in [('linear','linear'),('pchip','pchip'),('linear','pchip')]:
   q,z=curve(k,rep,a);r,w=curve(l,rep,a);pairs,parallel=intersect(q,z,r,w,k==l);ratios=[max(P/Q,Q/P) for P,Q in pairs]
   rows.append(dict(alpha=a,repeat=rep,cal1=k,cal2=l,intersections=len(pairs),overlap_segments=parallel,max_power_ratio=max(ratios,default=1)))
   for P,Q in pairs:examples.append(dict(alpha=a,repeat=rep,cal1=k,cal2=l,P_mW=P,Q_mW=Q,ratio=max(P/Q,Q/P)))
D=pd.DataFrame(rows);D.to_csv(out/'polyline_summary.csv',index=False);pd.DataFrame(examples).to_csv(out/'polyline_intersections.csv',index=False);print(D.to_string(index=False))
