"""Reproduce central MDP, saturation fits, linewidth and ROI covariance.
Usage: python reproduce_core.py EXTRACTED_DATA_ROOT
Requires numpy and scipy. Original data not bundled.
"""
import pathlib, sys
import numpy as np
from scipy.stats import sem
from scipy.optimize import curve_fit
root=pathlib.Path(sys.argv[1])
def find(name):
    hits=list(root.rglob(name))
    assert len(hits)==1,(name,hits)
    return hits[0]
z=np.load(find("mdp_data.npz"),allow_pickle=False)
a=z["data_array"]; p=z["power_n"]; state=z["thz_state_n"]; u=np.unique(p)
assert a.shape==(300,250,251) and len(u)==30
assert all(np.sum((p==q)&(state==s))==5 for q in u for s in (0,1))
v=a[:,125,125]
on=np.array([v[(p==q)&(state==1)] for q in u])
off=np.array([v[(p==q)&(state==0)] for q in u])
y=on.mean(1)-off.mean(1)
se=np.hypot(sem(on,axis=1),sem(off,axis=1))
low=u<640
m=np.sum(u[low]*y[low]/se[low]**2)/np.sum((u[low]/se[low])**2)
chi=np.sum(((y[low]-m*u[low])/se[low])**2)/(low.sum()-1)
mse=np.sqrt(chi/np.sum((u[low]/se[low])**2))
mdp=se[low].mean()/m
err=mdp*np.hypot(sem(se[low])/se[low].mean(),mse/m)
print("slope, chi2, MDP, formal error:",m,chi,mdp,err)
x=u/1000
models={"rational":lambda x,g,s:g*x/(1+x/s),
        "exponential":lambda x,g,s:g*s*(-np.expm1(-x/s))}
for name,fun in models.items():
    opt,cov=curve_fit(fun,x,y,p0=[m*1000,80],sigma=se,absolute_sigma=True,bounds=(0,np.inf))
    loo=[]
    for i in range(len(x)):
        k=np.arange(len(x))!=i
        b,_=curve_fit(fun,x[k],y[k],p0=opt,sigma=se[k],absolute_sigma=True,bounds=(0,np.inf))
        loo.append((y[i]-fun(x[i],*b))/se[i])
    print(name,opt,"weighted RMS",np.sqrt(np.mean(((fun(x,*opt)-y)/se)**2)),"LOO RMS",np.sqrt(np.mean(np.square(loo))))
for s in (0,1):
    groups=np.array([a[(p==q)&(state==s)] for q in u[low]])
    residual=groups-groups.mean(axis=1,keepdims=True)
    df=groups.shape[0]*(groups.shape[1]-1)
    for width in (1,3,5,9,15,21,31):
        lo=125-width//2; hi=lo+width
        block=residual[:,:,lo:hi,lo:hi]; N=width**2
        pix=np.sum(block**2)/(df*N)
        t=block.mean(axis=(-1,-2)); mv=np.sum(t**2)/df
        ref=residual[:,:,lo:hi,lo+40:hi+40].mean(axis=(-1,-2))
        print("state,width,N_eff,correlation:",s,width,pix/mv,np.corrcoef(t.ravel(),ref.ravel())[0,1])
        if width==21:
            for fold in (0,1):
                test=np.arange(10)%2==fold; train=~test
                beta=np.sum(t[train]*ref[train])/np.sum(ref[train]**2)
                print("fold,beta,SD reduction:",fold,beta,np.sqrt(np.mean(t[test]**2)/np.mean((t[test]-beta*ref[test])**2)))
f=np.loadtxt(find("Linewidth_THzFreqs.csv"),delimiter=",")
v=np.loadtxt(find("Pix_Vals.txt"),delimiter="\t")[1]
v=(v-v.min())/(v.max()-v.min())
def gaussian(x,b,h,c,w):
    return b+h*np.exp(-4*np.log(2)*(x-c)**2/w**2)
opt,cov=curve_fit(gaussian,(f-10.159526*54)*1000,v,p0=[0,1,0,20])
print("linewidth MHz, fit SE",abs(opt[3]),np.sqrt(cov[3,3]))
