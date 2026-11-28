import stage4 as s, csv,itertools as it,json
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from fractions import Fraction as F
rows=list(csv.DictReader((s.OUT/'separation_certificates.csv').open()));out=[]
for row in rows:
 a=complex(float(row['center1_re']),float(row['center1_im']));b=complex(float(row['center2_re']),float(row['center2_im']));assert s.exact_disjoint(a,b,float(row['radius1']),float(row['radius2']))
for name,top in s.pm.TOP.items():
 hs=s.boxes(top);labels=[l for l,_ in hs];pairs=list(it.combinations(labels,2));cv=np.zeros((len(pairs),len(s.Q)),bool)
 for r in rows:
  if r['topology']==name:cv[pairs.index((r['h1'],r['h2'])),int(r['query'])]=1
 cov=cv[cv.any(1)];res=milp(np.ones(len(s.Q)),integrality=np.ones(len(s.Q)),bounds=Bounds(0,1),constraints=LinearConstraint(cov.astype(float),1,np.inf));sel=np.flatnonzero(res.x>.5);assert cov[:,sel].any(1).all(); masks=[sum(1<<i for i,b in enumerate(cov[:,q]) if b) for q in range(len(s.Q))];target=(1<<len(cov))-1
 # independently prove smaller sets cannot cover when <=3; if more, solver optimality only.
 def check(k):
  for ids in it.combinations(range(len(masks)),k):
   union=0
   for i in ids:union|=masks[i]
   if union==target:return False
  return True
 exact_min=len(sel)<=4 and check(len(sel)-1)
 out.append(dict(topology=name,pairs=len(pairs),certifiable=len(cov),minimum_queries=len(sel),selected=';'.join(map(str,sel)),solver_optimal=res.status==0,exhaustive_minimality=exact_min));print(out[-1],flush=True)
s.write('cover_optimum.csv',out);print('Exact rational pair checks',len(rows))
