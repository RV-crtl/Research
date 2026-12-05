"""Core Fig 13 reconstruction and branch analysis; original source data not bundled."""
import sys, io, zipfile, pathlib
import numpy as np
import pandas as pd
from scipy.interpolate import interp1d, PchipInterpolator
out=pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(sys.argv[1]) as z:
    assert z.testzip() is None
    v=np.loadtxt(io.BytesIO(z.read("Run_1_UCA.txt")))
    on=np.loadtxt(io.BytesIO(z.read("Run_1_Powers_on.npy")))
    off=np.loadtxt(io.BytesIO(z.read("Run_1_Powers_off.npy")))
    assert on.shape==off.shape==(3,51)
    p=(on-off).mean(0)
    cal={"linear":interp1d(v,p),"pchip":PchipInterpolator(v,p)}
    runs={}
    sums=[]
    for run in (3,4):
        d=pd.read_csv(z.open(f"run{run}_means.csv"))
        assert len(d)==78 and d.groupby("voltage_V").size().eq(3).all()
        d["signal"]=d.on_mean_counts-d.off_mean_counts
        runs[run]=d
        g=d.groupby("voltage_V").signal.agg(["mean","sem"]).reset_index()
        g["power_mW"]=cal["linear"](g.voltage_V);g["run"]=run;sums.append(g)
pd.concat(sums).to_csv(out/"reconstructed_response.csv",index=False)
def roots(p,y,S):
    ix=np.flatnonzero((y[:-1]-S)*(y[1:]-S)<0)
    return p[ix]+(S-y[ix])*(p[ix+1]-p[ix])/(y[ix+1]-y[ix])
r=[];examples=[];contrast=[]
g=sums[1]
for name,cf in cal.items():
    p=cf(g.voltage_V.to_numpy());y=g["mean"].to_numpy()
    f=interp1d(p[::-1],y[::-1],bounds_error=True)
    for S in (150,300,450,600):
        q=roots(p,y,S);assert len(q)==2
        examples.append((name,S,*q))
    for q in (.005,.01,.02,.05,.08,.12,.15,.2,.3,.5,.75):
        contrast.append((name,q,float(f(q)),float(f(1.121429718432838*q)-f(q))))
    for rep,grp in runs[4].groupby("repeat"):
        grp=grp.sort_values("voltage_V")
        p=cf(grp.voltage_V.to_numpy());y=grp.signal.to_numpy()
        assert np.all(np.diff(p)<0)
        f=interp1d(p[::-1],y[::-1],bounds_error=True)
        for S in np.linspace(150,650,101):
            q=roots(p,y,S);assert len(q)==2
            for a in (.25,.5,.75):
                r.append((name,rep,S,a,*q,float(abs(f(a*q[0])-f(a*q[1])))))
r=pd.DataFrame(r,columns=["calibration","repeat","signal_counts","attenuation","high_mW","low_mW","second_signal_separation_counts"])
r.to_csv(out/"branch_separation.csv",index=False)
r.groupby("attenuation").second_signal_separation_counts.agg(["min","median","max"]).to_csv(out/"branch_summary.csv")
pd.DataFrame(examples,columns=["calibration","signal_counts","high_mW","low_mW"]).to_csv(out/"ambiguous_power_examples.csv",index=False)
pd.DataFrame(contrast,columns=["calibration","baseline_source_mW","baseline_counts","contrast_counts"]).to_csv(out/"conditional_tissue_contrast.csv",index=False)
print(r.groupby("attenuation").second_signal_separation_counts.agg(["min","median","max"]))
