import stage4 as s
import numpy as np,json,time,csv
from scipy.optimize import least_squares, minimize, milp, Bounds, LinearConstraint
from fractions import Fraction as Fr
from stage2_reference import up,down
pm=s.pm; OUT=s.OUT

def setq(sel):pm.Q=s.Q[sel,:2];pm.CURRENT=s.Q[sel,2].astype(bool)
def exact(x,cal,top,y,sel):
 for port in [0,1]:
  idx=s.Q[sel,2]==port
  if not idx.any():continue
  setq(sel[idx]);xx=np.r_[x,cal[port].real,cal[port].imag]
  if not pm.exact_witness(xx,s.extended(top),y[idx],s.EPS[sel[idx]][0]):return False
 return True

def witness(b,top,y,sel,start=None):
 # independent complex gains with disk constraint; optimize in rectangular relaxation, verify disk exactly
 lo,hi=b.T;lo=np.r_[lo,1-.008,-.008,1-.012,-.012];hi=np.r_[hi,1+.008,.008,1+.012,.012];ports=s.Q[sel,2].astype(int);setq(sel)
 def fun(x):
  c=np.array([complex(*x[-4:-2]),complex(*x[-2:])]);r=(s.resp(x[:-4],top)*c[ports]-y)/s.EPS[sel];return np.r_[r.real,r.imag,100*np.maximum(0,abs(c-1)-[.008,.012])]
 x0=np.r_[b.mean(1) if start is None else np.clip(start,b[:,0],b[:,1]),1,0,1,0];r=least_squares(fun,x0,bounds=(lo,hi),max_nfev=80);x=r.x
 def constraints(x):
  c=np.array([complex(*x[-4:-2]),complex(*x[-2:])]);res=(s.resp(x[:-4],top)*c[ports]-y)/s.EPS[sel];return np.r_[.999999-abs(res)**2,.999999-(abs(c-1)/[.008,.012])**2]
 if np.min(constraints(x))<0:
  rr=minimize(lambda v:0.,x,bounds=list(zip(lo,hi)),constraints=[{'type':'ineq','fun':constraints}],method='SLSQP',options={'maxiter':100,'ftol':1e-11});x=rr.x
 c=np.array([complex(*x[-4:-2]),complex(*x[-2:])]);
 if any((Fr(float(v.real))-1)**2+Fr(float(v.imag))**2>Fr(float(g))**2 for v,g in zip(c,[.008,.012])):return None
 if not np.all(x>=lo) or not np.all(x<=hi):return None
 if exact(x[:-4],c,top,y,sel):return [*x.tolist()]
 return None

def main():
 cases=json.loads((OUT/'cases.json').read_text());ds=list(csv.DictReader((OUT/'designs.csv').open()));out=[];t=time.time()
 for name,top in pm.TOP.items():
  hs=s.boxes(top);subset=[c for c in cases if c['topology']==name and c['case']%30 in (0,1)];
  for method in ['voltage_D','mixed_D','mixed_E','robust_proxy']:
   sel=np.array([int(x) for r in ds if r['topology']==name and r['method']==method for x in r['queries'].split(';')]);setq(sel);pre=[pm.dets(s.full(s.vtx(b)),s.extended(top),'interval') for _,b in hs];
   for c in subset:
    t0=time.perf_counter();y=np.array([complex(*a) for a in c['measurements']])[sel];x=np.array(c['params']);cal=np.array([complex(*a) for a in c['calibration']]);assert exact(x,cal,top,y,sel)
    # derive conservative radius for uncalibrated H using observed y, independent relaxation
    gam=s.GAMMA[sel];rad=up(up(up(gam*s.normup(abs(y.real),abs(y.imag)))+s.EPS[sel])/down(1-gam));keep=[];coords=[];ncert=0;weights={}
    for j,((_,b),(N,D)) in enumerate(zip(hs,pre)):
     M=pm.constraints(N,D,y,rad)
     if np.any(M.min(1)>0):continue
     coords.append(j);ex,w=pm.lp(M)
     if ex:ncert+=1;continue
     keep.append(j);weights[j]=None if w is None else w@s.vtx(b)
    assert c['truth'] in keep;v=None
    if len(keep)==1:v=witness(hs[keep[0]][1],top,y,sel,weights[keep[0]])
    out.append(dict(topology=name,method=method,case=c['case'],truth=c['truth'],coordinate_remaining=len(coords),joint_remaining=len(keep),joint_singleton=int(len(keep)==1),witnessed_singleton=int(v is not None),exact_lp_exclusions=ncert,seconds=time.perf_counter()-t0,retained=';'.join(map(str,keep)),witness=json.dumps(v)))
   print(name,method,'cases',len(subset),'singletons',sum(r['joint_singleton'] for r in out if r['topology']==name and r['method']==method),'witnessed',sum(r['witnessed_singleton'] for r in out if r['topology']==name and r['method']==method),flush=True)
   s.write('joint_subset_v2.csv',out)
 print('elapsed',time.time()-t,flush=True)
if __name__=='__main__':main()
