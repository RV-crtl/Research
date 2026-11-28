"""Bounded event log for on-demand filter reconstruction; synthetic tests only."""
from study import *
from collections import deque
import time
LAM=.9999

def cross(A,B,F,G):
    n,m=len(B),len(G)
    return np.linalg.solve(np.eye(n*m)-np.kron(F,A)/LAM,np.outer(B,G).ravel(order='F')).reshape((n,m),order='F')
def advance(X,A,B,F,G,d):
    P=cross(A,B,F,G)
    return P+np.linalg.matrix_power(A,d)@(X-P)@np.linalg.matrix_power(F,d).T/LAM**d

def models(family,params):
    out=[]
    for t in params:
        if family=='notch': sos=signal.tf2sos(*signal.iirnotch(.06+.65*t,15+35*t))
        elif family=='mixed': sos=signal.butter(2+2*int(t>.5),.06+.7*(t if t<=.5 else t-.5),btype='lowpass' if t<=.5 else 'highpass',output='sos')
        else: sos=signal.butter(4,[.06+.42*t,.19+.42*t],btype='bandpass',output='sos')
        A,B,C,D=realization(sos); assert max(abs(np.linalg.eigvals(A)))**2 < LAM; out.append((A,B[:,0],C[0],D.item()))
    return out

def memory(family,r):
    train=models(family,np.linspace(.02,.98,12)); A=linalg.block_diag(*[v[0] for v in train]); B=np.concatenate([v[1] for v in train])[:,None]
    F,G=balanced(A,B,r); assert max(abs(np.linalg.eigvals(F)))**2 < LAM; G=G[:,0]; T=linalg.cholesky(sym(cross(F,G,F,G)),lower=True); F=linalg.solve_triangular(T,F@T,lower=True); G=linalg.solve_triangular(T,G,lower=True)
    assert norm(cross(F,G,F,G)-np.eye(r))<1e-7
    return F,G

def decoder(m,F,G):
    A,B,_,_=m; R=cross(A,B,F,G); V=sym(cross(A,B,A,B)-R@R.T); return R,V

class Tracker:
    def __init__(self,m,F,G,cap):
        self.F,self.G,self.cap=F,G,cap; self.base=m; self.baseR=None; self.old=m; self.log=[]; self.Z=cross(F,G,m[0],m[1]); self.W=cross(m[0],m[1],m[0],m[1]); self.resets=0
    def query(self,m,d):
        A,B=m[:2]; F,G=self.F,self.G; R=cross(A,B,F,G)
        X=cross(A,B,self.base[0],self.base[1]) if self.baseR is None else R@self.baseR.T
        for old,d0,R0,S0 in self.log:
            X=advance(X,A,B,old[0],old[1],d0); X=R@R0.T+X@S0.T
        return advance(X,A,B,self.old[0],self.old[1],d)
    def switch(self,m,d,z,x,E):
        F,G=self.F,self.G; A,B=self.old[:2]; R,V=decoder(m,F,G)
        Z=advance(self.Z,F,G,A,B,d); W=sym(advance(self.W,A,B,A,B,d)); rad0=E-z@z
        if rad0 < -1e-8: raise ArithmeticError('negative residual energy')
        b0=np.sqrt(ev(V)*max(0,rad0)); b=b0; R0=R; S=np.zeros((len(R),len(x)))
        if len(self.log)>=self.cap: self.resets+=1
        else:
            X=self.query(m,d); Vx=sym(W-Z.T@Z); vals,U=np.linalg.eigh(Vx); keep=vals>max(1e-10,1e-9*max(0,vals[-1])); N=(U[:,keep]/np.sqrt(vals[keep])).T
            w=N@(x-Z.T@z); T=(X-R@Z)@N.T; residual=sym(V-T@T.T); rad=rad0-w@w
            if rad < -1e-7: raise ArithmeticError('negative innovation residual')
            b=np.sqrt(ev(residual)*max(0,rad)); S=T@N; R0=R-S@Z.T
            if not np.isfinite(b) or b>b0+1e-9: R0=R; S=np.zeros_like(S); b=b0
        xn=R0@z+S@x
        self.Z=R0.T+Z@S.T; self.W=sym(R0@R0.T+S@W@S.T+R0@Z@S.T+S@Z.T@R0.T)
        self.lastR,self.lastS=R0,S
        if not np.any(S): self.base=m; self.baseR=R0.copy(); self.log=[]
        else: self.log.append((self.old,d,R0.copy(),S.copy()))
        self.old=m
        return xn,b,b0

def scenario(family,M,dwell,seed):
    rng=np.random.default_rng(seed); params=rng.uniform(.003,.997,M); bk=models(family,params); n=M*dwell
    t=np.arange(n); u=signal.lfilter([1],[1,-.92],rng.normal(size=n)) if seed%2 else np.sin(.13*t)+.7*np.sin(.8*t)+.2*rng.normal(size=n); u/=np.sqrt(np.mean(u*u))
    true=[]; states=[]
    for j,(A,B,C,D) in enumerate(bk):
        k=j*dwell; x=np.zeros(len(A))
        # Offline full-history state reference using direct recurrence.
        if k:
            for uk in u[:k]: x=A@x+B*uk
        states.append(x.copy())
        for uk in u[k:k+dwell]: true.append(C@x+D*uk); x=A@x+B*uk
    return bk,u,np.array(true),states

def run(bk,u,truth,states,F,G,dwell,method,cap=4,L=64):
    x=np.zeros(len(bk[0][0])); z=np.zeros(len(G)); E=0.; track=Tracker(bk[0],F,G,cap) if method=='event' else None; delayed=np.zeros_like(z); Ed=0.; buf=deque(); errors=[]; bounds=[]; actual=[]; times=[]; maxlog=0; maxmeta=0; nviol=0
    for j,m in enumerate(bk):
        A,B,C,D=m
        if j:
            start=time.perf_counter_ns()
            if method=='event':
                x,b,b0=track.switch(m,dwell,z,x,E); maxlog=max(maxlog,len(track.log)); maxmeta=max(maxmeta,sum(R0.size+S0.size+old[0].size+old[1].size+1 for old,_,R0,S0 in track.log)+(0 if track.baseR is None else track.baseR.size)+track.Z.size+track.W.size+track.base[0].size+track.base[1].size)
            else:
                R,V=decoder(m,F,G)
                if method=='memory': x=R@z; b=np.sqrt(ev(V)*max(0,E-z@z))
                elif method=='hybrid':
                    x=R@delayed; residual=np.linalg.matrix_power(A,len(buf)); b=np.sqrt(ev(residual@V@residual.T)*max(0,Ed-delayed@delayed))
                    for v in buf: x=A@x+B*v
                elif method=='raw':
                    x=np.zeros(len(A)); residual=np.linalg.matrix_power(A,len(buf)); b=np.sqrt(ev(residual@cross(A,B,A,B)@residual.T)*Ed)
                    for v in buf: x=A@x+B*v
            times.append((time.perf_counter_ns()-start)/1e3); e=np.linalg.norm(x-states[j]); bounds.append(b); actual.append(e); nviol+=int(e>b+1e-7)
        for k,uk in enumerate(u[j*dwell:(j+1)*dwell],start=j*dwell):
            errors.append(C@x+D*uk-truth[k]); x=A@x+B*uk
            if method in ('event','memory'): z=F@z+G*uk; E=LAM*E+uk*uk
            else:
                buf.append(uk)
                if len(buf)>L:
                    v=buf.popleft(); Ed=LAM*Ed+v*v
                    if method=='hybrid': delayed=F@delayed+G*v
    return dict(rms=np.sqrt(np.mean(np.square(errors))),mean_bound=np.mean(bounds),switch_rms=np.sqrt(np.mean(np.square(actual))),violations=nviol,switches=len(bounds),max_excess=max(np.array(actual)-bounds),median_switch_us=np.median(times),p95_switch_us=np.percentile(times,95),max_log=maxlog,max_metadata_scalars=maxmeta,checkpoints=track.resets if track else 0)
METHODS=[('memory',0,0),('event',4,0),('event',16,0),('hybrid',0,16),('hybrid',0,128),('raw',0,128)]
def main():
    import sys
    fam=sys.argv[1]; M=int(sys.argv[2]); F,G=memory(fam,4); rows=[]
    for dw in [4,32]:
        for seed in [101,202]:
            bk,u,y,s=scenario(fam,M,dw,seed)
            for method,cap,L in METHODS:
                rows.append(dict(family=fam,modes=M,dwell=dw,seed=seed,method=method,cap=cap,L=L,**run(bk,u,y,s,F,G,dw,method,cap,L)))
    save(f'{fam}_{M}.csv',rows)
if __name__=='__main__': main()
