"use strict";
function sharpen(csv){
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],scale=(a,k)=>[a[0]*k,a[1]*k],sub=(a,b)=>add(a,scale(b,-1)),mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],abs=a=>Math.hypot(...a),div=(a,b)=>scale(mul(a,[b[0],-b[1]]),1/abs(b)**2),one=[1,0];
 const [header,...lines]=csv.trimEnd().split("\n"),keys=header.split(","),rows=lines.map(l=>Object.fromEntries(l.split(",").map((x,i)=>[keys[i],i===0?x:x===""?null:Number(x)])));
 const S= Math.hypot(.12,.08)+.055,G=Math.hypot(.91,.11)+.12;
 function radiusGlobal(w,n,i){const r=i===1?0:1,u=1-S*r,du=1-S*(1+n/2); const L=w*w*.035+r*w*w*.12/u+2*r*r*w*w*.12*.055/u**2+r*r*G*w*w*.055/u**2+2*r**3*G*w*w*.055**2/u**3;return n+G*n/2/du**2+L*(i===1?4:3)/2;}
 const records=[]; let independentCheck=0;
 for(const r of rows){
   const m=[.75,.5,.25].map((w,i)=>add(scale([r["pre"+i+"_re"],r["pre"+i+"_im"]],1-w),scale([r["post"+i+"_re"],r["post"+i+"_im"]],w)));
   const [n,d,p]=m, y=[r.meas_re,r.meas_im],truth=[r.truth_re,r.truth_im];
   // Independent linear calibration in (a,b,c), rather than (d,g,s).
   const c=div(sub(add(n,p),scale(d,2)),sub(p,n)),b=sub(sub(p,d),mul(p,c)),den=add(b,mul(y,c)),x=div(sub(y,d),den),err=abs(sub(x,truth));
   independentCheck=Math.max(independentCheck,Math.abs(err-r.interp_refs));
   const k=div(sub(y,p),sub(p,n)),v1=[k,sub(scale(k,-2),one),add(one,k)],v0=[[0,0],one,[0,0]],v=v1.map((v,i)=>add(v0[i],mul(x,v)));
   function bound(R,e){
    const E=R.map((a,i)=>a*(i===1?1:1+S)), L=v1.reduce((a,q,i)=>a+abs(q)*E[i],0), denom=abs(den);
    const crude=(e*(1+S)+v1.reduce((a,q,i)=>a+(abs(q)+abs(v0[i]))*E[i],0))/denom;
    const local=denom>L?(e*(1+S)+v.reduce((a,q,i)=>a+abs(q)*E[i],0))/(denom-L):Infinity;
    return Math.min(crude,local);
   }
   const per=[r.ref0_radius,r.ref1_radius,r.ref2_radius],glob=[0,1,2].map(i=>radiusGlobal(r.omega,r.noise,i));
   records.push({mode:r.mode,omega:r.omega,noise:r.noise,run:r.run,error:err,disk_radius:r.radius,structured_per_case:bound(per,r.noise),structured_global:bound(glob,r.noise),stress_inflated_global:bound(glob,r.noise+(r.mode==="transient_stress"?.08:0)),estimate_re:x[0],estimate_im:x[1]});
 }
 const fields=["disk_radius","structured_per_case","structured_global","stress_inflated_global"],groups=[];
 for(const mode of ["in_model","transient_stress"])for(const omega of [.005,.05,.2])for(const noise of [.0005,.002]){
   const g=records.filter(r=>r.mode===mode&&r.omega===omega&&r.noise===noise), out={mode,omega,noise,runs:g.length};
   for(const f of fields){const a=g.map(r=>r[f]).sort((a,b)=>a-b);out[f+"_median"]=a[Math.floor(a.length/2)];out[f+"_useful"]=g.filter(r=>r[f]<=.03).length;out[f+"_violations"]=g.filter(r=>r.error>r[f]+1e-12).length;}
   groups.push(out);
 }
 const pooled={};for(const mode of ["in_model","transient_stress"]){const g=records.filter(r=>r.mode===mode);pooled[mode]={};for(const f of fields){pooled[mode][f]={useful:g.filter(r=>r[f]<=.03).length,violations:g.filter(r=>r.error>r[f]+1e-12).length,median:g.map(r=>r[f]).sort((a,b)=>a-b)[Math.floor(g.length/2)],maxErrorRatio:Math.max(...g.map(r=>r.error/r[f]))}}}
 function encode(r){const keys=Object.keys(r[0]);return keys.join(",")+"\n"+r.map(x=>keys.map(k=>x[k]??"").join(",")).join("\n")+"\n"}
 return {runs:encode(records),summary:encode(groups),groups,pooled,independentCheck}
}
const fs=require("node:fs"), path=require("node:path");const p=path.join(__dirname,"results");const r=sharpen(fs.readFileSync(path.join(p,"runs.csv"),"utf8"));fs.writeFileSync(path.join(p,"sharpened_runs.csv"),r.runs);fs.writeFileSync(path.join(p,"sharpened_summary.csv"),r.summary);fs.writeFileSync(path.join(p,"sharpened_verification.json"),JSON.stringify({pooled:r.pooled,independentCheck:r.independentCheck},null,2)+"\n");console.log(r.pooled,r.independentCheck);
