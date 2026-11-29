import stage4 as s
import numpy as np
from fractions import Fraction as F
from joint_check2 import setq
setq(np.arange(48));top=s.pm.TOP['RC2'];a=s.boxes(top)[0][1].mean(1);a[:4]=1;a[4:]=[0,0,1];b=a.copy();b[3]=.96875;b[5]=.03125
assert F(float(a[3]))+F(float(a[5]))==F(float(b[3]))+F(float(b[5]))
assert np.all((a>=s.boxes(top)[0][1][:,0])&(a<=s.boxes(top)[0][1][:,1]))
assert not any(np.all((b>=v[:,0])&(b<=v[:,1])) for _,v in s.boxes(top))
print('max response difference',np.max(abs(s.resp(a,top)-s.resp(b,top))))
