"""Stage 13: independent high-precision check of the 16-state ambiguity witness.
Requires mpmath. Synthetic fields only; no experimental probe performance.
Liquid parameters: doi:10.3390/app16083661 Table 2; 434 MHz extrapolation.
"""
import mpmath as mp
mp.mp.dps=70
D=lambda x:mp.mpf(str(x))
w=2*mp.pi*D(434e6); c=w*D('8.8541878188e-12')
raw=[(74,4.6,14.6,.00072,.078),(69.2,4.2,26.6,.00053,.087),(63.5,3.9,63.2,.00021,.130),(72.8,4.6,14.1,.629,.082),(67.4,4.2,26.9,.317,.091),(62.5,3.9,63.8,.125,.135),(71.4,4.6,14.2,1.204,.093),(66.5,4.2,27.5,.604,.093),(61.4,3.9,65.3,.232,.139),(70.4,4.6,13.7,1.692,.096),(65.9,4.2,27.3,.870,.100),(60.2,3.9,65.6,.314,.142),(72.5,4.6,13.6,.605,.086),(72.6,4.6,13.2,.591,.087),(71.8,4.6,14.2,.757,.083)]
def cc(p):
    es,ei,t,sig,a=map(D,p)
    return ei+(es-ei)/(1+(-1j*w*t*D('1e-12'))**(1-a))+1j*sig/c
def h(s,e):
    p=g=mp.mpc(1)
    for layer,r in [(D(4.5),D(.8)),(s,D(.5)),(D(4.5),D(.95))]:
        f=r**3; de=p+2*layer-f*(p-layer)
        g*=3*layer/de; p=layer*(p+2*layer+2*f*(p-layer))/de
    return D(1.5)*g*e/(e+p/2)
e1=D(80)+1j*D(.5)/c
e2=D('78.90433065066638')+1j*D('0.6480004241731229')/c
states=[mp.mpc(1)]+[cc(p) for p in raw]
dh=[mp.log(abs(h(s,e2)/h(s,e1))) for s in states]
le=-(max(dh)+min(dh))/2
E2=100*mp.exp(le); residual=max(abs(t+le) for t in dh)/2
S1=D(5); S2=e2.imag*c*E2**2/1000; err=(S2-S1)/(S2+S1)
assert residual<D('.001') and err>D('.126')
for n,v in [('max_log_residual',residual),('field2',E2),('SAR1',S1),('SAR2',S2),('relative_minimax_lower',err)]:
    print(n,mp.nstr(v,25))
