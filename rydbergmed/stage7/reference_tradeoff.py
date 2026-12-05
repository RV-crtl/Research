"""Signal-retention-constrained reference subtraction on archived 2020 noise.
Usage: python reference_tradeoff.py STAGE5_EVIDENCE_B.zip OUTPUT_DIR
The leakage bound is assumed, not measured tissue leakage.
"""
import sys, io, zipfile, pathlib
import numpy as np
import pandas as pd
out=pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(sys.argv[1]) as z:
    hits=[n for n in z.namelist() if n.endswith("/mdp_data.npz")]
    assert len(hits)==1 and z.testzip() is None
    with np.load(io.BytesIO(z.read(hits[0])),allow_pickle=False) as f:
        a,p,s=f["data_array"],f["power_n"],f["thz_state_n"]
u=np.unique(p);low=u[u<640];assert len(low)==10
rows=[]
for state in (0,1):
    groups=np.array([a[(p==q)&(s==state),115:136,115:136].mean((1,2)) for q in low])
    refs=np.array([a[(p==q)&(s==state),115:136,155:176].mean((1,2)) for q in low])
    t=groups-groups.mean(1,keepdims=True);r=refs-refs.mean(1,keepdims=True)
    for fold in (0,1):
        test=np.arange(10)%2==fold;train=~test
        beta=float(np.sum(t[train]*r[train])/np.sum(r[train]**2))
        for L in (0,.025,.05,.1,.25,.5,1):
            b=np.clip(beta,0,.05/L if L>0 else np.inf)
            retention=1-b*L
            reduction=np.sqrt(np.mean(t[test]**2)/np.mean((t[test]-b*r[test])**2))
            rows.append(dict(state=state,fold=fold,leakage_bound=L,beta=b,min_signal_retention=retention,heldout_noise_reduction=reduction,conditional_min_CNR_ratio=retention*reduction))
d=pd.DataFrame(rows);d.to_csv(out/"reference_tradeoff.csv",index=False)
print(d.groupby("leakage_bound").agg({"min_signal_retention":"min","heldout_noise_reduction":["min","max"],"conditional_min_CNR_ratio":["min","max"]}).to_string())
