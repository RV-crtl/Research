"""Exact complex-rational MNA check of all positive gap witnesses and original certified examples.
No determinant, fitting, or interval implementation is used by the exact solver.
"""
from fractions import Fraction as F
from pathlib import Path
import csv,json
from collections import Counter
from itertools import product
P=Path(__file__).resolve().parent
TOP={'RC2':[(-1,1,'G'),(1,0,'C'),(1,2,'G'),(2,0,'C')], 'RC3':[(-1,1,'G'),(1,0,'C'),(1,2,'G'),(2,0,'C'),(2,3,'G'),(3,0,'C')], 'RCbridge':[(-1,1,'G'),(-1,2,'G'),(1,2,'G'),(1,0,'C'),(2,0,'C')], 'RLCseries':[(-1,1,'G'),(1,0,'C'),(1,2,'L'),(2,0,'G')]}
Q=list(product([.125,.25,.5,1.,2.,4.],[0.,.5,1.,2.],[0,1])); ZERO=(F(0),F(0)); ONE=(F(1),F(0))
def c(x,y=0):return F(x),F(y)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def mag2(a):return a[0]**2+a[1]**2
def div(a,b):d=mag2(b);return (a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d

def solve(A,b):
 n=len(A);a=[list(r)+[v] for r,v in zip(A,b)]
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i]!=ZERO);a[i],a[j]=a[j],a[i]
  pivot=a[i][i];a[i]=[div(v,pivot) for v in a[i]]
  for j in range(n):
   if j!=i:
    factor=a[j][i]
    if factor!=ZERO:a[j]=[sub(v,mul(factor,u)) for v,u in zip(a[j],a[i])]
 return [r[-1] for r in a]

def mna(top,x,q):
 w,g,port=q;w,g=F(w),F(g);n=max(max(i,j) for i,j,k in top);N=n+2;A=[[ZERO for _ in range(N)] for _ in range(N)];rhs=[ZERO]*N;rhs[-1]=ONE;A[0][-1]=A[-1][0]=ONE
 branches=top+[(n,0,'G'),(n,0,'C'),(n,0,'load')]
 for (i,j,k),z in zip(branches,x):
  z=F(z);y=c(z) if k=='G' else c(0,w*z) if k=='C' else c(0,-z/w) if k=='L' else c(z*g)
  for a,b in [(i,j),(j,i)]:
   if a==0:continue
   ai=0 if a==-1 else a;A[ai][ai]=add(A[ai][ai],y)
   if b!=0:
    bi=0 if b==-1 else b;A[ai][bi]=sub(A[ai][bi],y)
 v=solve(A,rhs);return v[n] if port==0 else sub(ZERO,v[-1])

def check(t,x,g,y):
 for z,gamma in zip(g,[.008,.012]):assert mag2(sub(z,ONE))<=F(gamma)**2
 for query,yy in zip(Q,y):
  port=query[2];eps=[.002,.004][port];assert mag2(sub(mul(g[port],mna(TOP[t],x,query)),c(*yy)))<=F(eps)**2

def check_gap(t,x,k,side):
 d=len(TOP[t]);assert 0<=k<d
 for j,z in enumerate(x):
  z=F(z)
  if j==k:
   lo,hi=map(F,(.8,.95) if side<0 else (1.05,1.2));assert lo<z<hi
  else:
   lo,hi=map(F, (.95,1.05) if j<d else (0,.005) if j==d else (0,.01) if j==d+1 else (1-1/64,1+1/64));assert lo<=z<=hi
cases=sum([json.loads((P/f'cases_{k}.json').read_text()) for k in ['original','new']],[]);ix={(r['topology'],r['family'],int(r['case'])):r for r in cases};rows=list(csv.DictReader((P/'gap_challenge_fits.csv').open()));hits=0;keys=set();counts=Counter()
for r in rows:
 if r['found']!='1':continue
 key=r['topology'],r['family'],int(r['case']);z=json.loads(r['parameters']);x=z[:-4];g=[c(*z[-4:-2]),c(*z[-2:])];check_gap(key[0],x,int(r['component']),int(r['side']));check(key[0],x,g,ix[key]['measurements']);hits+=1;keys.add(key);counts[key[1]]+=1
assert hits==23 and len(keys)==15
print('PASS: all 23 gap witnesses (15 cases) independently verified by rational full MNA; 1104 response residuals; strict gap membership and shared gain bounds.')
print('Witness counts:',dict(counts));print('Case counts:',dict(Counter(k[1] for k in keys)))
fits=list(csv.DictReader((P/'all_fit_hypotheses.csv').open()));certkeys=[('RC3','gap_drift',0),('RC3','gap_drift',12),('RCbridge','gap_drift',4)]
for key in certkeys:
 r=ix[key];check(key[0],r['parameters'],[c(*z) for z in r['gain']],r['measurements']);f=[x for x in fits if (x['topology'],x['family'],int(x['case']))==key and x['witness']=='1'];assert len(f)==1;z=json.loads(f[0]['parameters']);check(key[0],z[:-4],[c(*z[-4:-2]),c(*z[-2:])],r['measurements'])
print('PASS: all three generating and three compatible original witnesses independently checked (288 residuals).')
