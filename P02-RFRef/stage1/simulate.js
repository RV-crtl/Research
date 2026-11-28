"use strict";
function experiment(){
 const A=(x,y)=>[x[0]+y[0],x[1]+y[1]], N=x=>[-x[0],-x[1]], B=(x,y)=>A(x,N(y)), S=(x,k)=>[x[0]*k,x[1]*k], M=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]], mag=x=>Math.hypot(...x), Q=(x,y)=>S(M(x,[y[0],-y[1]]),1/(mag(y)**2)), one=[1,0], zero=[0,0];
 let state=20261129;const rng=()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return(state>>>0)/4294967296};
 const diskSample=r=>{let a=2*Math.PI*rng();return S([Math.cos(a),Math.sin(a)],r*Math.sqrt(rng()))};
 const ds=(c,r=0)=>({c,r}), da=(a,b)=>ds(A(a.c,b.c),a.r+b.r), dn=a=>ds(N(a.c),a.r), db=(a,b)=>da(a,dn(b)), dm=(a,b)=>ds(M(a.c,b.c),mag(a.c)*b.r+mag(b.c)*a.r+a.r*b.r), dk=(a,k)=>ds(S(a.c,k),Math.abs(k)*a.r), dd=(a,b)=>{let v=mag(b.c);if(v<=b.r)return null;return dm(a,ds(Q(one,b.c),b.r/(v*(v-b.r))))};
 const model=(d,g,s,x)=>A(d,Q(M(g,x),B(one,M(s,x))));
 function coeff(v){const [n0,m0,p0]=v,p=B(p0,m0),n=B(n0,m0),den=B(n,p);return {d:m0,g:Q(S(M(p,n),2),den),s:Q(N(A(n,p)),den)}}
 function invert(c,y){const w=B(y,c.d);return Q(w,A(c.g,M(c.s,w)))}
 function cert(v,y){const [n0,m0,p0]=v,p=db(p0,m0),n=db(n0,m0),w=db(y,m0);return dd(dm(w,db(n,p)),db(dk(dm(p,n),2),dm(da(n,p),w)))}
 const lerp=(a,b,w)=>A(S(a,1-w),S(b,w));
 const rows=[],summary=[],checks={inModel:0,finite:0,violations:0,maxRatio:0,oracleRoundtrip:0,twoRefAmbiguity:0,stress:0,stressFinite:0,stressViolations:0};
 // Construct a nonidentity automorphism fixing the two references +/-1.
 const k=[.12,.03],T=x=>Q(A(x,k),A(one,M(k,x)));
 checks.twoRefFixedError=Math.max(mag(B(T([-1,0]),[-1,0])),mag(B(T([1,0]),[1,0])));
 checks.twoRefAmbiguity=mag(B(T(zero),zero));
 for(const mode of ["in_model","transient_stress"])for(const omega of [.005,.05,.2])for(const noise of [.0005,.002]){
  const count=mode==="in_model"?200:50, group=[];
  for(let run=0;run<count;run++){
   const mk=(base,amp)=>({base,amp:diskSample(amp),phase:2*Math.PI*rng()});
   const d=mk([.035,-.02],.035),g=mk([.91,.11],.12),s=mk([.12,-.08],.055);
   const at=(p,t)=>A(p.base,S(p.amp,Math.sin(omega*t+p.phase)));
   const h=(t,x)=>model(at(d,t),at(g,t),at(s,t),x);
   const sd=mag(s.base)+mag(s.amp),G=mag(g.base)+mag(g.amp),G1=omega*mag(g.amp),G2=omega**2*mag(g.amp),S1=omega*mag(s.amp),S2=omega**2*mag(s.amp),D2=omega**2*mag(d.amp);
   const curv=r=>{let u=1-sd*r;return D2+r*G2/u+2*r*r*G1*S1/u**2+r*r*G*S2/u**2+2*r**3*G*S1*S1/u**3};
   const refUnc=noise/2, refBound=G*refUnc/(1-sd*(1+refUnc))**2;
   const refs=[[-1,0],[0,0],[1,0]], times=[[-3,1],[-2,2],[-1,3]];
   const pre=[],post=[],interp=[],avg=[],disks=[];
   for(let i=0;i<3;i++){
    const [l,r]=times[i], actual=A(refs[i],diskSample(refUnc)), wl=-l/(r-l);
    const p=A(h(l,actual),diskSample(noise)),q=A(h(r,actual),diskSample(noise));
    pre.push(p);post.push(q);avg.push(lerp(p,q,.5));interp.push(lerp(p,q,wl));
    disks.push(ds(interp[i],noise+refBound+curv(mag(refs[i]))*(-l)*r/2));
   }
   const truth=diskSample(.93), impulse=mode==="transient_stress"?diskSample(.08):zero;
   const y=A(A(h(0,truth),diskSample(noise)),impulse);
   const trueC={d:at(d,0),g:at(g,0),s:at(s,0)};
   const oracleCheck=mag(B(invert(trueC,h(0,truth)),truth));checks.oracleRoundtrip=Math.max(checks.oracleRoundtrip,oracleCheck);
   const prevC=coeff(pre),nextC=coeff(post);
   const coeffMid={d:lerp(prevC.d,nextC.d,.5),g:lerp(prevC.g,nextC.g,.5),s:lerp(prevC.s,nextC.s,.5)};
   const ests={previous:invert(prevC,y),next:invert(nextC,y),mean_refs:invert(coeff(avg),y),mean_coeff:invert(coeffMid,y),interp_refs:invert(coeff(interp),y),affine:Q(B(y,interp[1]),S(B(interp[2],interp[0]),.5)),oracle:invert(trueC,y)};
   const errors=Object.fromEntries(Object.entries(ests).map(([n,v])=>[n,mag(B(v,truth))]));
   const c=cert(disks,ds(y,noise)), radius=c?.r??null, err=c?mag(B(c.c,truth)):null, violation=c?err>radius+1e-12:false;
   if(mode==="in_model"){checks.inModel++;if(c){checks.finite++;checks.violations+=+violation;checks.maxRatio=Math.max(checks.maxRatio,err/radius)}}else{checks.stress++;if(c){checks.stressFinite++;checks.stressViolations+=+violation}}
   const row={mode,omega,noise,run,truth_re:truth[0],truth_im:truth[1],meas_re:y[0],meas_im:y[1],...errors,radius,cert_error:err,violation:+violation,useful:+(radius!==null&&radius<=.03)};
   for(let i=0;i<3;i++){for(const [n,v] of [["pre",pre[i]],["post",post[i]]]){row[n+i+"_re"]=v[0];row[n+i+"_im"]=v[1]}row["ref"+i+"_radius"]=disks[i].r}
   rows.push(row);group.push(row);
  }
  const ss={mode,omega,noise,runs:count};for(const m of ["previous","next","mean_refs","mean_coeff","interp_refs","affine","oracle"])ss[m+"_rmse"]=Math.sqrt(group.reduce((a,b)=>a+b[m]**2,0)/count);
  const valid=group.filter(x=>x.radius!==null);const rad=valid.map(x=>x.radius).sort((a,b)=>a-b);
  ss.finite=valid.length;ss.median_radius=rad.length?rad[Math.floor(rad.length/2)]:null;ss.useful=group.reduce((a,b)=>a+b.useful,0);ss.violations=group.reduce((a,b)=>a+b.violation,0);summary.push(ss)
 }
 function csv(r){let keys=Object.keys(r[0]);return keys.join(",")+"\n"+r.map(x=>keys.map(k=>x[k]??"").join(",")).join("\n")+"\n"}
 const pooled={};for(const mode of ["in_model","transient_stress"]){let g=rows.filter(r=>r.mode===mode);pooled[mode]={n:g.length};for(const m of ["previous","next","mean_refs","mean_coeff","interp_refs","affine","oracle"])pooled[mode][m]=Math.sqrt(g.reduce((a,b)=>a+b[m]**2,0)/g.length);pooled[mode].useful=g.reduce((a,b)=>a+b.useful,0)}
 return {runs:csv(rows),summary:csv(summary),summaryObjects:summary,checks,pooled}
}
const fs=require("node:fs"); const path=require("node:path"); const out=path.join(__dirname,"results"); fs.mkdirSync(out,{recursive:true}); const r=experiment(); fs.writeFileSync(path.join(out,"runs.csv"),r.runs); fs.writeFileSync(path.join(out,"summary.csv"),r.summary); fs.writeFileSync(path.join(out,"verification.json"),JSON.stringify({checks:r.checks,pooled:r.pooled},null,2)+"\n"); console.log(r.checks,r.pooled);
