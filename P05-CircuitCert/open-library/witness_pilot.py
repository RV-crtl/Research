"""Test first 2 double-fault singleton cases per topology; exact witness if found."""
import csv,json
import numpy as np
import stage4 as s
from joint_check2 import witness,exact
from pathlib import Path
root=Path(__file__).parent/'results'
raw=json.loads((root/'cases.json').read_text()); ix={(c['topology'],c['family'],c['case']):c for c in raw}
rows=list(csv.DictReader((root/'screening.csv').open())); out=[]
for name,top in s.pm.TOP.items():
    subset=[r for r in rows if r['topology']==name and r['family']=='double_fault' and r['method']=='48_all' and r['remaining']=='1'][:2]
    for r in subset:
        c=ix[(name,r['family'],int(r['case']))];y=np.array([complex(*z) for z in c['measurements']]);sel=np.arange(48);h=int(r['retained']);box=s.boxes(top)[h][1]; x=np.array(c['parameters']); cal=np.array([complex(*z) for z in c['gain']]); assert exact(x,cal,top,y,sel)
        v=witness(box,top,y,sel);out.append(dict(topology=name,case=r['case'],retained=h,exact_true_ood=1,exact_alternative=int(v is not None),alternative_parameters=json.dumps(v)));print(name,r['case'],v is not None,flush=True)
with (root/'witness_pilot.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
