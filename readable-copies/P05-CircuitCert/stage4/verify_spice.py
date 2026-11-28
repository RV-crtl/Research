import stage4 as s, json,csv,math,sys,shutil,subprocess
import numpy as np
from pathlib import Path
P=Path(__file__).parent/'spice';P.mkdir(exist_ok=True)
G0=1e-3;W0=1e5;C0=G0/W0;L0=1/(W0*G0)
def main():
 cases=json.loads((s.OUT/'cases.json').read_text());ds=list(csv.DictReader((s.OUT/'designs.csv').open()));rows=[];md=0.;noise=0.;n=0
 s.pm.Q=s.Q[:,:2];s.pm.CURRENT=s.Q[:,2].astype(bool)
 for ca in cases:
  t=s.pm.TOP[ca['topology']];ext=s.extended(t);x=np.array(ca['params']);h=s.resp(x,t);v=s.pm.nodal(s.full(x),ext);md=max(md,np.max(abs(h-v)));cal=np.array([complex(*a) for a in ca['calibration']]);y=np.array([complex(*a) for a in ca['measurements']]);noise=max(noise,np.max(abs(y-v*cal[s.Q[:,2].astype(int)])/s.EPS));n+=len(y)
  if ca['case'] not in (0,30):continue
  sel=[int(a) for r in ds if r['topology']==ca['topology'] and r['method']=='mixed_E' for a in r['queries'].split(';')];out=max(max(a,b) for a,b,k in t)
  for j in sel:
   w,g,port=s.Q[j];freq=w*W0/(2*math.pi);name=f'{ca["topology"]}_{ca["case"]}_{j}';lines=['* Stage 4 passive network with parasitics','VIN in 0 AC 1']
   for k,(a,b,typ) in enumerate(ext):
    nd=lambda v:'in' if v==-1 else str(v);key={'G':'R','C':'C','L':'L'}[typ];val={'G':lambda:1/(G0*x[k]),'C':lambda:C0*x[k],'L':lambda:L0/x[k]}[typ]();lines.append(f'{key}{k+1} {nd(a)} {nd(b)} {val:.17g}')
   if g:lines.append(f'RL {out} 0 {1/(G0*g*x[len(ext)]):.17g}')
   # get independent full nodal V and I for the query
   prev=s.pm.CURRENT.copy();s.pm.CURRENT[:]=False;vv=s.pm.nodal(s.full(x),ext)[j];s.pm.CURRENT[:]=True;ii=s.pm.nodal(s.full(x),ext)[j];s.pm.CURRENT=prev
   lines+=['.control','set wr_singlescale','set numdgt=15',f'ac lin 1 {freq:.17g} {freq:.17g}',f'wrdata {name}.dat v({out}) i(VIN)','quit','.endc','.end'];(P/(name+'.cir')).write_text('\n'.join(lines)+'\n');rows.append(dict(deck=name+'.cir',frequency_hz=freq,v_re=vv.real,v_im=vv.imag,i_source_re=-G0*ii.real,i_source_im=-G0*ii.imag))
 assert md<1e-11 and noise<=1+1e-10
 with (P/'expected.csv').open('w',newline='') as f:wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
 msg=f'Independent direct nodal checks: {n}; maximum absolute discrepancy {md:.6g}; max normalized observed additive error {noise:.9g}; generated {len(rows)} SPICE decks; ngspice executable {shutil.which("ngspice")}';print(msg);(s.OUT/'verification.txt').write_text(msg+'\n')
 if '--run' in sys.argv:
  exe=shutil.which('ngspice');assert exe,'ngspice not installed';maxerr=0
  for r in rows:
   subprocess.run([exe,'-b',r['deck']],cwd=P,check=True,capture_output=True,text=True);data=np.loadtxt(P/r['deck'].replace('.cir','.dat')).reshape(-1);assert len(data)==5;actual=np.array([data[1]+1j*data[2],data[3]+1j*data[4]]);expected=np.array([complex(r['v_re'],r['v_im']),complex(r['i_source_re'],r['i_source_im'])]);maxerr=max(maxerr,np.max(abs(actual-expected)/[1,G0]))
  print('SPICE discrepancy',maxerr);assert maxerr<1e-5
if __name__=='__main__':main()
