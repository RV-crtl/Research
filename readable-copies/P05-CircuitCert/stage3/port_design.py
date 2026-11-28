from port_model import *
import stage3 as old
# Compare same 8 queries with 4 voltage + 4 normalized input-current observations.
def main():
 cases=json.loads((OUT/'cases.json').read_text());out=[];mx=0.;ncert=0;checks=0
 for name,top in TOP.items():
  hs=hypotheses(top);pre=[dets(vertices(b),top,'interval') for _,b in hs]
  for ca in [c for c in cases if c['topology']==name]:
   x=np.array(ca['params']);oldy=np.array([complex(*v) for v in ca['measurements']]);noise=oldy-old.nodal(x,top);y=nodal(x,top)+noise;mx=max(mx,max(abs(nodal(x,top)-response(x,top))));assert exact_witness(x,top,y,EPS);checks+=len(Q);ks=[];ws={};t=time.perf_counter()
   for j,((l,b),(N,D)) in enumerate(zip(hs,pre)):
    M=constraints(N,D,y,EPS)
    if np.any(M.min(1)>0):continue
    ex,w=lp(M)
    if ex:ncert+=1;continue
    ks.append(j);v=witness(b,top,y,None if w is None else w@vertices(b))
    if v is not None:ws[j]=v.tolist()
   truth=ca['truth'];assert truth is None or truth in ks;oldks=ca['survivors']['joint'];out.append(dict(topology=name,rep=ca['rep'],kind=ca['kind'],voltage_remaining=len(oldks),mixed_remaining=len(ks),voltage_unique=int(truth is not None and oldks==[truth]),mixed_unique=int(truth is not None and ks==[truth]),mixed_outside_singleton=int(truth is None and len(ks)==1),mixed_empty=int(not ks),mixed_witnessed_singleton=int(len(ks)==1 and ks[0] in ws),seconds=time.perf_counter()-t,retained=';'.join(map(str,ks)),witnesses=json.dumps(ws),measurements=json.dumps([[z.real,z.imag] for z in y])));print(name,ca['rep'],len(oldks),len(ks),len(ws),flush=True)
 with (OUT/'port_design.csv').open('w',newline='') as f:wr=csv.DictWriter(f,fieldnames=list(out[0]));wr.writeheader();wr.writerows(out)
 print('nodal vs Cramer',mx,'exact true checks',checks,'exact LP certificates',ncert,flush=True)
if __name__=='__main__':main()
