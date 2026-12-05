"""Quasistatic dielectric-diversity design and exact inversion.
Core subset of Stage 11 downloadable analysis. No experimental precision claim.
"""
import itertools
import numpy as np
from scipy.constants import epsilon_0
f=434e6; omega=2*np.pi*f
host=55.9+1j*.94/(omega*epsilon_0)
S=list(itertools.product([4.5,10,20,40,80],[.5,.65,.8,.9]))
def coeff(s,r):
    t=r**3; B=2*((1-t)+(2+t)*s)
    return 9*s/B,s*((1+2*t)+2*(1-t)*s)/B
def H(e,s,r):
    K,b=coeff(s,r)
    return K*e/(e+b)
def polar(e,s,r):
    _,b=coeff(s,r)
    return (2*b-e)/(2*b+2*e)
def boundary(e,s,r):
    M=np.array([[r,-r,-1/r**2,0],[1,-s,2*s/r**3,0],[0,1,1,-1],[0,s,-2*s,2*e]],complex)
    return np.linalg.solve(M,[0,0,1,e])
def inverse(z,states):
    K,b=np.array([coeff(*t) for t in states]).T; z=z/K
    e=(b[1]*z[...,1]-b[0]*z[...,0])/(z[...,0]-z[...,1])
    return e,z[...,0]*(e+b[0])/e
def magnitude_inverse(y,states):
    K,b=np.array([coeff(*t) for t in states]).T; bs=max(b)
    M=np.column_stack([np.ones(3),b/bs,(b/bs)**2]); A,B,C=np.linalg.solve(M,(K/y)**2)
    u=B/(2*A*bs); v2=C/(A*bs**2)-u*u
    assert A>0 and v2>0 and u>0
    return 1/(u-1j*np.sqrt(v2)),1/np.sqrt(A)
def jacobian(states,e,coherent):
    j=[]
    for s,r in states:
        _,b=coeff(s,r); d=b/(e*(e+b)); z=np.array([1,d*e.real,d*1j*e.imag,1j])
        j.append(z.real if coherent else z.real[:3])
        if coherent:j.append(z.imag)
    return np.array(j)
def amplification(states,e,coherent):
    j=jacobian(states,e,coherent)
    l=np.array([2,0,1,0] if coherent else [2,0,1])
    return np.sqrt(len(states))*np.linalg.norm(l@np.linalg.pinv(j))
hosts=[a+1j*b/(omega*epsilon_0) for a in [40,55.9,65] for b in [.6,.94,1.3]]
err=[]
for s,r in S:
    for e in [5+.8j,host,80+80j,1+0j]:
        x=boundary(e,s,r)
        err.extend([abs(x[0]-H(e,s,r)),abs(-x[3]-polar(e,s,r))])
assert max(err)<1e-12
print("boundary check",max(err))
for coherent,n in [(True,2),(False,3)]:
    rows=[]
    for st in itertools.combinations(S,n):
        if len({round(coeff(*t)[1],10) for t in st})!=n: continue
        rows.append((max(amplification(st,e,coherent) for e in hosts),st))
    for cap in [4.5,10,20,40,80]:
        worst,st=min((q for q in rows if max(t[0] for t in q[1])<=cap),key=lambda q:q[0])
        print(coherent,cap,st,amplification(st,host,coherent),worst)
    z=100*np.array([H(host,*t) for t in st])
    e,E=inverse(z,st) if coherent else magnitude_inverse(abs(z),st)
    assert abs(e-host)<1e-7 and abs(E-100)<1e-7
