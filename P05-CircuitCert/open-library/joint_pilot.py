"""Exploratory selected-case comparison; exact checked LP certificates where returned."""
import csv,json
from pathlib import Path
import numpy as np
import stage4 as s
from stage2_reference import up,down
from joint_check2 import setq
root=Path(__file__).parent/'results'
raw=json.loads((root/'cases.json').read_text()); ix={(c['topology'],c['family'],c['case']):c for c in raw}
selected=list(csv.DictReader((root/'witness_pilot.csv').open()));out=[]
for r in selected:
 name=r['topology'];top=s.pm.TOP[name];c=ix[(name,'double_fault',int(r['case']))];y=np.array([complex(*z) for z in c['measurements']]);sel=np.arange(48);setq(sel);hs=s.boxes(top);gam=s.GAMMA[sel];rad=up(up(up(gam*s.normup(abs(y.real),abs(y.imag)))+s.EPS[sel])/down(1-gam));keep=[];coords=[];lp=[]
 for j,(_,b) in enumerate(hs):
  N,D=s.pm.dets(s.full(s.vtx(b)),s.extended(top),'interval');M=s.pm.constraints(N,D,y,rad)
  if np.any(M.min(1)>0):continue
  coords.append(j);ex,w=s.pm.lp(M)
  if ex:lp.append(j)
  else:keep.append(j)
 out.append(dict(topology=name,case=r['case'],coordinate_remaining=len(coords),joint_remaining=len(keep),exact_lp_exclusions=len(lp),retained=';'.join(map(str,keep))))
 print(out[-1],flush=True)
with (root/'joint_pilot.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
