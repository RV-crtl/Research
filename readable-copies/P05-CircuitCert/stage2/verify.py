from run import *

def rational_d(x,q,t):
 x=list(map(lambda z:F(float(z)),x));w,g=map(lambda z:F(float(z)),q);one=(F(1),F(0));zero=(F(0),F(0));M=[[one,zero],[zero,one]]
 def plus(a,b):return a[0]+b[0],a[1]+b[1]
 def times(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
 def mm(a,b):return [[plus(times(a[i][0],b[0][j]),times(a[i][1],b[1][j])) for j in range(2)] for i in range(2)]
 for i,k in enumerate(t):
  z=(x[2*i],F(0)) if k=='R' else (F(0),w*x[2*i]);y=(F(0),w*x[2*i+1]);M=mm(M,[[one,z],[zero,one]]);M=mm(M,[[one,zero],[y,one]])
 return plus(M[0][0],times(M[0][1],(g,F(0))))
def main():
 rng=np.random.default_rng(115);n=0
 for name,t in TOP.items():
  hs,boxes=hypotheses(2*len(t));lo,hi,lab=cells(boxes,2);ix=rng.choice(len(lo),30,replace=False);lo,hi=lo[ix],hi[ix];a=enclosure(lo,hi,t,True);b=enclosure(lo,hi,t,False)
  for i in range(len(lo)):
   for k in rng.choice(len(Q),8,replace=False):
    x=rng.uniform(lo[i],hi[i]);q=Q[k].copy();q[1]*=1+rng.uniform(-TOL,TOL);re,im=rational_d(x,q,t)
    for z in [a[i,k],b[i,k]]:
     l,u,m,v=map(lambda z:F(float(z)),z);assert l<=re<=u and m<=im<=v;n+=1
 msg=f'Independent exact rational ABCD matrix multiplication: {n} enclosure checks passed (both methods).\n';(OUT/'independent_checks.txt').write_text(msg);print(msg)
if __name__=='__main__':main()
