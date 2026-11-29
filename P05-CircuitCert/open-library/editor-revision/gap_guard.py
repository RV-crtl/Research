"""Post-hoc adjacent-gap witness challenge; selection and fitting do not use truth."""
import csv,json
from pathlib import Path
import numpy as np
from validate import TOP,MNA,fit,verify
import stage4 as s
P=Path(__file__).resolve().parent
cases=sum([json.loads((P/f'cases_{k}.json').read_text()) for k in ['original','new']],[])
ix={(c['topology'],c['family'],int(c['case'])):c for c in cases}
rows=list(csv.DictReader((P/'all_fit_cases.csv').open()))
rng=np.random.default_rng(29112030);out=[];attempts=[]
for r in rows:
 if int(r['coordinate'])!=1 or int(r['witness_count'])!=1:continue
 key=r['topology'],r['family'],int(r['case']);c=ix[key];top=TOP[key[0]];hs=s.boxes(top);j=int(float(r['witness_ids']));lab=hs[j][0];y=np.array([complex(*v) for v in c['measurements']]);m=MNA(top,np.arange(48));candidates=[]
 for k in range(len(top)):
  for side in [-1,1]:candidates.append((k,side))
 hits=[]
 for k,side in candidates:
  b=hs[0][1].copy();b[k]=[np.nextafter(.8,np.inf),np.nextafter(.95,-np.inf)] if side<0 else [np.nextafter(1.05,np.inf),np.nextafter(1.2,-np.inf)]
  z,score,ne,ns=fit(m,b,top,y,rng)
  if z is not None:assert verify(np.array(z),b,top,y,np.arange(48));hits.append((k,side))
  attempts.append(dict(topology=key[0],family=key[1],case=key[2],candidate=j,component=k,side=side,found=int(z is not None),score=score,parameters=json.dumps(z) if z is not None else ''))
 out.append(dict(topology=key[0],family=key[1],case=key[2],candidate=j,boxes_tested=len(candidates),gap_witnesses=len(hits),gap_compatible=int(bool(hits))))
for name,data in [('gap_challenge.csv',out),('gap_challenge_fits.csv',attempts)]:
 with (P/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
from collections import Counter
print('cases',len(out),'fits',len(attempts));print(Counter((r['family'],r['gap_compatible']) for r in out));print([r for r in out if r['family']=='gap_drift'])
