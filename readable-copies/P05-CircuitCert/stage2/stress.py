from joint import *

def eps_safe(y,gamma,eta):
 # |y| <= |Re y|+|Im y|, rational upper bound, outward rounded.
 a,b,g,e=map(lambda v:F(float(v)),[abs(y.real),abs(y.imag),gamma,eta]);return up(float((g*(a+b)+e)/(1-g)))
def main():
 rng=np.random.default_rng(7025);out=[]
 for name,t in TOP.items():
  hs,boxes=hypotheses(2*len(t));v=[vertex_rects(b,t) for b in boxes];div=3 if name!='RC3' else 2;lo,hi,lab=cells(boxes,div);rect=np.concatenate([enclosure(lo[i:i+32],hi[i:i+32],t,True) for i in range(0,len(lo),32)]);ids=dopt(t,list(range(len(Q))));q=Q[ids]
  for case in ['gain_phase','two_fault_outside_model']:
   for rep in range(2*len(hs) if case=='gain_phase' else 20):
    truth=rep%len(hs);box=boxes[truth].copy()
    if case!='gain_phase':
     box=np.tile([.95,1.05],(2*len(t),1));ix=rng.choice(len(box),2,replace=False)
     for k in ix:box[k]=[.5,.8] if rng.integers(2)==0 else [1.2,1.5]
    x=rng.uniform(box[:,0],box[:,1]);g=q[:,1]*(1+rng.uniform(-TOL,TOL,len(q)));qa=np.c_[q[:,0],g];h=1/dn(x,qa,t);gamma=.005;eta=.001;delta=gamma*.98*np.sqrt(rng.random(len(q)))*np.exp(2j*np.pi*rng.random(len(q)));noise=eta*.98*np.sqrt(rng.random(len(q)))*np.exp(2j*np.pi*rng.random(len(q)));y=(1+delta)*h+noise;ep=np.array([eps_safe(z,gamma,eta) for z in y]);assert all(exact(x,*qa[k],y[k],ep[k],t) for k in range(len(q)));mb=np.array([invbox(z,e) for z,e in zip(y,ep)]);rr=rect[:,ids];mask=np.all((rr[:,:,1]>=mb[:,0])&(rr[:,:,0]<=mb[:,1])&(rr[:,:,3]>=mb[:,2])&(rr[:,:,2]<=mb[:,3]),axis=1);keep=[i for i in np.unique(lab[mask]) if not exclusion(v[i][:,ids],mb)];
    if case=='gain_phase':assert truth in keep
    out.append(dict(topology=name,case=case,rep=rep,remaining=len(keep),unique=int(len(keep)==1),inconsistent=int(not keep),truth_retained=int(truth in keep) if case=='gain_phase' else '',max_eps=max(ep),parameters=';'.join(map(str,x)),measurements=';'.join(map(str,y)),actual_g=';'.join(map(str,g))))
 pd.DataFrame(out).to_csv(OUT/'stress.csv',index=False);print(pd.DataFrame(out).groupby(['case','topology']).agg(n=('rep','size'),unique=('unique','sum'),inconsistent=('inconsistent','sum'),mean_remaining=('remaining','mean')))
if __name__=='__main__':main()
