"""Independently verify true hypothesis/model membership using exact rational arithmetic."""
from fractions import Fraction as F
from pathlib import Path
import csv
from run import bounds, design, data_constraints, hyp_constraints
P=Path(__file__).resolve().parent/'results'
rows=list(csv.DictReader((P/'runs.csv').open()))
count=0; observations=0
for row in rows:
    x=list(map(lambda s:F(float(s)),row['parameters'].split(';')))
    box=bounds(row['hyp']); assert all(l<=v<=u for v,(l,u) in zip(x,box))
    r1,r2,c1,c2=x
    # Independent determinant from nodal analysis: denominator multiplied by r1*r2.
    a=r1*c1+(r1+r2)*c2; b=r1*r2*c1*c2; r=r1+r2; p=r1*r2*c1
    eps=F(float(row['eps'])); q=design()[row['design']]; y=list(map(complex,row['measurements'].split(';')))
    for (w,g),v in zip(q,y):
        w,g=F(float(w)),F(float(g)); u,t=F(v.real),F(v.imag)
        # Y11 = a11+j*b11; Y22 = a22+j*b22; Y12=-1/r2.
        a11=1/r1+1/r2; b11=w*c1; a22=1/r2+g; b22=w*c2
        dr=r1*r2*(a11*a22-b11*b22-1/r2**2); di=r1*r2*(a11*b22+b11*a22)
        assert dr==1+g*r-w*w*b and di==w*(a+g*p)
        assert (1-u*dr+t*di)**2+(u*di+t*dr)**2<=eps*eps*(dr*dr+di*di)
        observations+=1
    A,B=data_constraints(q,y,float(row['eps'])); ah,bh,*_=hyp_constraints(row['hyp'])
    for aa,bb in zip(A+ah,B+bh): assert sum(v*z for v,z in zip(aa,[a,b,r,p]))<=bb
    assert row['hyp'] in row['retained'].split(';'); count+=1
msg=f'Exact rational true-parameter membership and forward-model error checks passed: {count} cases, {observations} complex observations. All true lifted vectors satisfy the constructed outer inequalities.\n'
(P/'exact_checks.txt').write_text(msg); print(msg)
