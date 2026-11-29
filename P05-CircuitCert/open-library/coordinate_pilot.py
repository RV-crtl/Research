"""Compare existing determinant coordinate screen on fixed first 4 per group/topology."""
import csv,json
from pathlib import Path
import numpy as np
import stage4 as s
from stage2_reference import up,down
from joint_check2 import setq
root=Path(__file__).parent/'results';raw=json.loads((root/'cases.json').read_text());prior=list(csv.DictReader((root/'prior_designs.csv').open()));out=[]
for name,top in s.pm.TOP.items():
 hs=s.boxes(top); subset=[c for c in raw if c['topology']==name and c['case']<4]
 sel8=np.array([int(x) for r in prior if r['topology']==name and r['method']=='mixed_E' for x in r['queries'].split(';')]);
 for method,sel in [('8_mixed_E',sel8),('48_all',np.arange(48))]:
  setq(sel);pre=[s.pm.dets(s.full(s.vtx(b)),s.extended(top),'interval') for _,b in hs];gam=s.GAMMA[sel]
  for c in subset:
   y=np.array([complex(*z) for z in c['measurements']])[sel];rad=up(up(up(gam*s.normup(abs(y.real),abs(y.imag)))+s.EPS[sel])/down(1-gam));keep=[]
   for j,(N,D) in enumerate(pre):
    M=s.pm.constraints(N,D,y,rad)
    if not np.any(M.min(1)>0):keep.append(j)
   if c['family']=='in_library':assert c['truth'] in keep
   out.append(dict(topology=name,family=c['family'],case=c['case'],method=method,remaining=len(keep),retained=';'.join(map(str,keep))))
 print(name,'done',flush=True)
with (root/'coordinate.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
for fam in sorted(set(r['family'] for r in out)):
 for m in ['8_mixed_E','48_all']:
  a=np.array([r['remaining'] for r in out if r['family']==fam and r['method']==m]);print(fam,m,len(a),np.mean(a==0),np.mean(a==1),np.mean(a>1))
