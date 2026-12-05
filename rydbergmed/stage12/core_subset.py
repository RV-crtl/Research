"""Stage 12 compact reproducible triplet design. Conditional computational model."""
import numpy as np
from itertools import combinations, product
from scipy.constants import epsilon_0
from scipy.optimize import minimize
w=2*np.pi*434e6;c=w*epsilon_0
raw=[('G20',74,4.6,14.6,.00072,.078),('G40',69.2,4.2,26.6,.00053,.087),('G60',63.5,3.9,63.2,.00021,.130),('G20-1',72.8,4.6,14.1,.629,.082),('G40-1',67.4,4.2,26.9,.317,.091),('G60-1',62.5,3.9,63.8,.125,.135),('G20-2',71.4,4.6,14.2,1.204,.093),('G40-2',66.5,4.2,27.5,.604,.093),('G60-2',61.4,3.9,65.3,.232,.139),('G20-3',70.4,4.6,13.7,1.692,.096),('G40-3',65.9,4.2,27.3,.870,.100),('G60-3',60.2,3.9,65.6,.314,.142)]
def cc(es,ei,t,sig,a):return ei+(es-ei)/(1+(-1j*w*t*1e-12)**(1-a))+1j*sig/c
names=['air']+[r[0] for r in raw]; liquids=np.array([1]+[cc(*r[1:]) for r in raw])
hosts=np.array([a+1j*b/c for a,b in product([40,55.9,65],[.6,.94,1.3])])
external=np.array([a+1j*b/c for a,b in [(74,.755),(75.5,1.07),(78.4,.51),(77.4,.66),(76.6,.54)]])
nominal=55.9+1j*.94/c
def kb(s,q):
 p=np.ones_like(np.asarray(s),dtype=complex);g=np.ones_like(p)
 for layer,r in [(4.5,.8),(s,q),(4.5,.95)]:
  f=r**3;d=p+2*layer-f*(p-layer);g*=3*layer/d;p=layer*(p+2*layer+2*f*(p-layer))/d
 return 1.5*g,p/2
def H(k,b,e):return k*e/(e+b)
def circle(b):
 z=np.c_[b.real,b.imag];o=np.linalg.solve(2*(z[1:]-z[0]),np.sum(z[1:]**2,axis=1)-np.sum(z[0]**2));r=np.linalg.norm(z[0]-o)
 return o,r,np.linalg.norm(np.maximum(o,0))-r
def jac(b,e):
 d=b/(e*(e+b));return np.stack([np.ones_like(d.real),(d*e.real).real,(d*1j*e.imag).real],axis=-1)
def amp(b,e):return np.sqrt(len(b))*np.linalg.norm(np.array([2,0,1])@np.linalg.pinv(jac(b,e)))
def exact3(y,k,b):
 s=max(abs(b));x=b/s;M=np.column_stack([np.ones(3),2*x.real,2*x.imag,abs(x)**2])
 inv=np.linalg.inv(M[:,:3]);a,u,v=inv@(abs(k)/y)**2;qa,qu,qv=inv@M[:,3]
 out=[]
 for d in np.roots([qu*qu+qv*qv+qa,-2*(u*qu+v*qv)-a,u*u+v*v]):
  if abs(d.imag)>1e-9 or d.real<=0:continue
  d=d.real;aa=a-qa*d;e=s*((u-qu*d)+1j*(v-qv*d))/d
  if aa>0 and e.real>0 and e.imag>0:out.append((e,1/np.sqrt(aa)))
 assert len(out)==1;return out[0]
if __name__=='__main__':
 rows=[]
 for q in [.35,.5,.65,.8]:
  k,b=kb(liquids,q)
  for ix in combinations(range(len(b)),3):
   ix=np.array(ix)
   try:o,r,m=circle(b[ix])
   except np.linalg.LinAlgError:continue
   if m>0:rows.append((max(amp(b[ix],e) for e in hosts),q,ix,m))
 worst,q,ix,m=min(rows,key=lambda v:v[0]);k,b=kb(liquids[ix],q)
 print('best',q,[names[i] for i in ix],worst,amp(b,nominal),circle(b))
 for e in np.r_[hosts,external]:
  es,E=exact3(100*abs(H(k,b,e)),k,b);assert abs(es-e)<1e-7 and abs(E-100)<1e-7
 g=np.array([np.array([2,0,1])@np.linalg.inv(jac(b,e)) for e in hosts])**2
 opt=minimize(lambda z:z[3],np.r_[np.repeat(1/3,3),max(np.sum(g*3,axis=1))],method='SLSQP',bounds=[(.001,1)]*3+[(0,None)],constraints=[{'type':'eq','fun':lambda z:z[:3].sum()-1},{'type':'ineq','fun':lambda z:z[3]-np.sum(g/z[:3],axis=1)}],options={'maxiter':300,'ftol':1e-8})
 p=opt.x[:3];assert opt.success
 print('allocation',p,'worst',np.sqrt(max(np.sum(g/p,axis=1))))
 print('external worst',max(np.sqrt(np.sum((np.array([2,0,1])@np.linalg.inv(jac(b,e)))**2/p)) for e in external))
