"use strict";
function stage2(){
 const A=(x,y)=>[x[0]+y[0],x[1]+y[1]],S=(x,k)=>[x[0]*k,x[1]*k],B=(x,y)=>A(x,S(y,-1)),M=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],abs=x=>Math.hypot(...x),Q=(x,y)=>S(M(x,[y[0],-y[1]]),1/abs(y)**2),one=[1,0],zero=[0,0],refs=[[-1,0],[0,0],[1,0]];
 let seed=0x7266b329;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}function disk(r){let a=2*Math.PI*rng();return S([Math.cos(a),Math.sin(a)],r*Math.sqrt(rng()))}
 const G=abs([.91,.11])+.12,Smax=abs([.12,-.08])+.055,amp=[.035,.12,.055],base=[[.035,-.02],[.91,.11],[.12,-.08]];
 const perms=[[-3,-2,-1],[-3,-1,-2],[-2,-3,-1],[-2,-1,-3],[-1,-3,-2],[-1,-2,-3]],posts=perms.map(x=>x.map(y=>-y)),schedules=perms.flatMap(l=>posts.map(r=>({l,r,id:l.join(":")+"|"+r.join(":")})));
 const original=schedules.find(x=>x.id==="-3:-2:-1|1:2:3");
 function model(p,x){return A(p[0],Q(M(p[1],x),B(one,M(p[2],x))))}
 function coeff(m){let [n,d,p]=m,c=Q(B(A(n,p),S(d,2)),B(p,n)),b=B(B(p,d),M(p,c));return {a:d,b,c,g:A(b,M(d,c))}}
 function geom(m,y){let c=coeff(m),D=A(c.b,M(y,c.c)),x=Q(B(y,c.a),D),k=Q(B(y,m[2]),B(m[2],m[0])),v0=[zero,one,zero],v1=[k,B(S(k,-2),one),A(one,k)];return {x,D:abs(D),v0,v1,c}}
 function rad(w,e,sc){let u=1-Smax,du=1-Smax*(1+e/2),D2=2*w*w*amp[0],G1=1.2*w*amp[1],G2=2*w*w*amp[1],S1=1.2*w*amp[2],S2=2*w*w*amp[2],L=D2+G2/u+2*G1*S1/u**2+G*S2/u**2+2*G*S1*S1/u**3;return refs.map((_,i)=>e+G*e/2/du**2+(i===1?D2:L)*(-sc.l[i])*sc.r[i]/2)}
 function Efrom(R){return R.map((x,i)=>x*(i===1?1:1+Smax))}
 function bound(g,R,e){const E=Efrom(R),L=g.v1.reduce((a,v,i)=>a+abs(v)*E[i],0),v=g.v1.map((v,i)=>A(g.v0[i],M(g.x,v)));return Math.min((e*(1+Smax)+g.v1.reduce((a,v,i)=>a+(abs(v)+abs(g.v0[i]))*E[i],0))/g.D,g.D>L?(e*(1+Smax)+v.reduce((a,v,i)=>a+abs(v)*E[i],0))/(g.D-L):Infinity)}
 // Enclose the relaxed feasible set using polar angular sectors. For r<=B, angular displacement
 // <=2*r*sin(pi/(2*N)); residual RHS Lipschitz in angle with factor (sum |v1|E + e*S).
 // Radial RHS Lipschitz too, hence if D>L, the residual margin is strictly increasing in r.
 function sector(g,R,e,N=128){let E=Efrom(R),L=g.v1.reduce((a,v,i)=>a+abs(v)*E[i],0)+e*Smax,hi=bound(g,R,e);if(!(g.D>L&&Number.isFinite(hi)))return hi;let max=0;
  function F(x){return e*(1+Smax*Math.min(1,abs(x)))+g.v1.reduce((a,v,i)=>a+abs(A(g.v0[i],M(x,v)))*E[i],0)}
  const ang=2*Math.sin(Math.PI/(2*N)),slack=L*hi*ang;
  for(let j=0;j<N;j++){let a=2*Math.PI*j/N,dir=[Math.cos(a),Math.sin(a)],l=0,h=hi;for(let q=0;q<26;q++){let r=(l+h)/2;if(g.D*r>F(A(g.x,S(dir,r)))+slack)h=r;else l=r;}max=Math.max(max,h)}
  return Math.min(hi,max+1e-12)
 }
 // Choose schedules using only nominal model and fixed envelopes, no random data.
 const nominal=refs.map(x=>model(base,x)),targets=[zero,...Array.from({length:12},(_,i)=>S([Math.cos(i*Math.PI/6),Math.sin(i*Math.PI/6)],.9))];
 const designs=[],designMap={};
 for(const w of [.05,.2])for(const e of [.0005,.002]){const ranked=schedules.map(sc=>({sc,score:Math.max(...targets.map(x=>bound(geom(nominal,model(base,x)),rad(w,e,sc),e)))})).sort((a,b)=>a.score-b.score);designMap[w+"|"+e]=ranked[0].sc;for(const x of ranked)designs.push({w,e,schedule:x.sc.id,score:x.score,chosen:+(x===ranked[0])})}
 const runs=[],pilots=[];
 for(const family of ["quadratic","tanh"])for(const w of [.05,.2])for(const e of [.0005,.002])for(let run=0;run<100;run++){
  // Each drift is bounded for |t|<=3 and w<=.2; derivative bounds 1.2*w and 2*w^2.
  const p=base.map((b,i)=>{let a=disk(amp[i]),r=rng()*2-1,q=rng()*2-1,s=rng()*2-1,n=Math.abs(r)+Math.abs(q)+Math.abs(s)||1;return {b,a,r:r/n,q:q/n,s:s/n,phase:(rng()*2-1)}});
  const at=t=>p.map(o=>A(o.b,S(o.a,family==="quadratic"?o.r+o.q*w*t+o.s*(w*t)**2:Math.tanh(w*t+o.phase))));
  const x=disk(.93),actual=refs.map(v=>A(v,disk(e/2))),noise=refs.map(()=>[disk(e),disk(e)]),yn=disk(e),y=A(model(at(0),x),yn);
  let mOpt=null,gOpt=null,ROpt=null;
  for(const [label,sc] of [["original",original],["nominal_minimax",designMap[w+"|"+e]],["symmetric",{l:[-3,-2,-1],r:[3,2,1]}]]){
   let m=refs.map((_,i)=>{let l=sc.l[i],r=sc.r[i],a=A(model(at(l),actual[i]),noise[i][0]),b=A(model(at(r),actual[i]),noise[i][1]);return S(A(S(a,r),S(b,-l)),1/(r-l))}),R=rad(w,e,sc),g=geom(m,y),error=abs(B(g.x,x)),b=bound(g,R,e),tight=sector(g,R,e);
   runs.push({family,w,e,run,design:label,schedule:sc.id,truth_re:x[0],truth_im:x[1],y_re:y[0],y_im:y[1],mminus_re:m[0][0],mminus_im:m[0][1],mzero_re:m[1][0],mzero_im:m[1][1],mplus_re:m[2][0],mplus_im:m[2][1],Rminus:R[0],Rzero:R[1],Rplus:R[2],error,bound:b,sector:tight});
   if(label==="nominal_minimax"){mOpt=m;gOpt=g;ROpt=R}
  }
  // Same two complex observations at DUT time: duplicate DUT or simultaneous matched pilot.
  // Matched pilot sees d(t)+common disturbance + bounded path mismatch; a separate residual acts on DUT only.
  const common=disk(.08),diff=disk(.08),small=disk(.002),mismatch=disk(.002),pn=disk(e),dn=disk(e);
  for(const kind of ["clean","common","mixed","dut_only"]){
   const u=(kind==="common"||kind==="mixed")?common:zero, v=kind==="mixed"?small:kind==="dut_only"?diff:zero, vBound=kind==="mixed"?.002:kind==="dut_only"?.08:0;
   const yd=A(A(y,u),v),dup=A(A(A(model(at(0),x),u),v),dn),yp=A(A(A(at(0)[0],u),mismatch),pn),z=B(yd,yp),corr=A(z,mOpt[1]),g=geom(mOpt,corr),g0=geom(mOpt,yd),gd=geom(mOpt,S(A(yd,dup),.5)),E=Efrom(ROpt),L=g.v1.reduce((a,v,i)=>a+abs(v)*E[i],0)+Smax*E[1];
   // D=x denominator in corrected reflection; use |x|<=1, or |x|<=|xhat|+err.
   function pilotBound(extra){let n=(2*e+.002+extra)*(1+Smax);return Math.min((n+L)/g.D,g.D>L?(n+abs(g.x)*L)/(g.D-L):Infinity)}
   const pred=abs(B(yp,mOpt[1])),detected=pred>ROpt[1]+e+.002;
   pilots.push({family,w,e,run,kind,truth_re:x[0],truth_im:x[1],yd_re:yd[0],yd_im:yd[1],yp_re:yp[0],yp_im:yp[1],common_abs:abs(u),diff_abs:abs(v),single_error:abs(B(g0.x,x)),duplicate_error:abs(B(gd.x,x)),pilot_error:abs(B(g.x,x)),pilot_bound_assumed:pilotBound(kind==="mixed"?.002:0),pilot_bound_full:pilotBound(vBound),pilot_alarm:+detected});
  }
 }
 function csv(a){let k=Object.keys(a[0]);return k.join(",")+"\n"+a.map(x=>k.map(y=>x[y]??"").join(",")).join("\n")+"\n"}
 const median=a=>{let b=a.slice().sort((x,y)=>x-y);return (b[(b.length-1)>>1]+b[b.length>>1])/2},rms=a=>Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length);
 const summaries=[];for(const design of ["original","nominal_minimax","symmetric"])for(const family of ["all","quadratic","tanh"]){let a=runs.filter(r=>r.design===design&&(family==="all"||r.family===family));summaries.push({design,family,n:a.length,rmse:rms(a.map(x=>x.error)),median_bound:median(a.map(x=>x.bound)),median_sector:median(a.map(x=>x.sector)),bound_useful:a.filter(x=>x.bound<=.03).length,sector_useful:a.filter(x=>x.sector<=.03).length,bound_violations:a.filter(x=>x.error>x.bound+1e-10).length,sector_violations:a.filter(x=>x.error>x.sector+1e-10).length})}
 const ps=[];for(const kind of ["clean","common","mixed","dut_only"]){let a=pilots.filter(r=>r.kind===kind);ps.push({kind,n:a.length,single_rmse:rms(a.map(x=>x.single_error)),duplicate_rmse:rms(a.map(x=>x.duplicate_error)),pilot_rmse:rms(a.map(x=>x.pilot_error)),median_bound:median(a.map(x=>x.pilot_bound_full)),alarms:a.filter(x=>x.pilot_alarm).length,assumed_violations:a.filter(x=>x.pilot_error>x.pilot_bound_assumed+1e-10).length,full_violations:a.filter(x=>x.pilot_error>x.pilot_bound_full+1e-10).length,full_useful:a.filter(x=>x.pilot_bound_full<=.03).length})}
 return {runs:csv(runs),pilots:csv(pilots),designs:csv(designs),summary:csv(summaries),pilotSummary:csv(ps),summaries,ps,chosen:Object.fromEntries(Object.entries(designMap).map(([k,v])=>[k,v.id]))}
}
const fs=require("node:fs"),p=require("node:path").join(__dirname,"results");fs.mkdirSync(p,{recursive:true});const r=stage2();for(const [k,f] of Object.entries({runs:"runs.csv",pilots:"pilot_runs.csv",designs:"design_scores.csv",summary:"summary.csv",pilotSummary:"pilot_summary.csv"}))fs.writeFileSync(require("node:path").join(p,f),r[k]);console.log(r.summaries,r.ps,r.chosen);
