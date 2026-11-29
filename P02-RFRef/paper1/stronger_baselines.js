"use strict";
function audit(stage,stress,results){
 const parse=s=>{let [h,...l]=s.trimEnd().split("\n"),k=h.split(",");return l.map(r=>Object.fromEntries(r.split(",").map((v,i)=>[k[i],v])))};
 const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],scale=(x,a)=>[x[0]*a,x[1]*a],sub=(x,y)=>add(x,scale(y,-1)),mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],abs=x=>Math.hypot(...x),div=(x,y)=>scale(mul(x,[y[0],-y[1]]),1/abs(y)**2);
 const ds=(c,r=0)=>({c,r}),da=(x,y)=>ds(add(x.c,y.c),x.r+y.r),dk=(x,k)=>ds(scale(x.c,k),x.r*Math.abs(k)),db=(x,y)=>da(x,dk(y,-1)),dm=(x,y)=>ds(mul(x.c,y.c),abs(x.c)*y.r+abs(y.c)*x.r+x.r*y.r);
 // Exact reciprocal disk, then standard circular multiplication. Radius about fixed nominal estimate.
 function quotient(x,y,f){let v=abs(y.c)**2-y.r**2;if(v<=0)return null;let inv=ds(scale([y.c[0],-y.c[1]],1/v),y.r/v),z=dm(x,inv);return z.r+abs(sub(z.c,f))}
 const rows=[];const old=parse(results);
 const src=[...parse(stage).map(r=>({study:"stage2",C:["mminus","mzero","mplus","y"].map(k=>[+r[k+"_re"],+r[k+"_im"]]),R:[+r.Rminus,+r.Rzero,+r.Rplus,+r.e]})),...parse(stress).map(r=>({study:"tracking_stress",C:["n","m","p","y"].map(k=>[+r[k+"_re"],+r[k+"_im"]]),R:Array(4).fill(+r.e)}))];
 const pairs=[[0,1,1,1],[0,2,0,-2],[0,3,-1,1],[1,2,-1,1],[1,3,0,-2],[2,3,1,1]];
 for(let i=0;i<src.length;i++){let {study,C,R}=src[i],P=[0,0],Q=[0,0],p=Array.from({length:4},()=>[0,0]),q=Array.from({length:4},()=>[0,0]),hp=0,hq=0;
 for(let [j,k,a,b] of pairs){let z=mul(C[j],C[k]);P=add(P,scale(z,a));Q=add(Q,scale(z,b));p[j]=add(p[j],scale(C[k],a));p[k]=add(p[k],scale(C[j],a));q[j]=add(q[j],scale(C[k],b));q[k]=add(q[k],scale(C[j],b));hp+=Math.abs(a)*R[j]*R[k];hq+=Math.abs(b)*R[j]*R[k]}
 for(let j=0;j<4;j++){hp+=abs(p[j])*R[j];hq+=abs(q[j])*R[j]}
 let f=div(P,Q),[n,m,o,y]=C.map((x,j)=>ds(x,R[j])),pd=db(o,m),nd=db(n,m),wd=db(y,m),np=dm(wd,db(nd,pd)),nq=db(dk(dm(pd,nd),2),dm(da(nd,pd),wd));
 let ex=quotient(np,nq,f),poly=quotient(ds(P,hp),ds(Q,hq),f),u=old[i].centered_upper===""?null:+old[i].centered_upper,lower=+old[i].lower_witness;
 rows.push({study,index:i,centered:u,exact_inverse_compositional:ex,exact_inverse_polynomial:poly,lower,violation:+([ex,poly].some(v=>v!==null&&v+1e-10<lower))});
 }
 const med=a=>{a.sort((x,y)=>x-y);return a.length?(a[(a.length-1)>>1]+a[a.length>>1])/2:null};
 const summary=["stage2","tracking_stress"].map(study=>{let g=rows.filter(r=>r.study===study),c=g.filter(r=>r.centered!==null&&r.exact_inverse_compositional!==null),p=g.filter(r=>r.centered!==null&&r.exact_inverse_polynomial!==null);return {study,n:g.length,finite_compositional:g.filter(r=>r.exact_inverse_compositional!==null).length,finite_polynomial:g.filter(r=>r.exact_inverse_polynomial!==null).length,common_compositional:c.length,median_compositional:med(c.map(r=>r.exact_inverse_compositional)),median_centered_compositional:med(c.map(r=>r.centered)),common_polynomial:p.length,median_polynomial:med(p.map(r=>r.exact_inverse_polynomial)),median_centered_polynomial:med(p.map(r=>r.centered)),violations:g.reduce((s,r)=>s+r.violation,0)}});
 const csv=a=>Object.keys(a[0]).join(",")+"\n"+a.map(r=>Object.values(r).map(v=>v??"").join(",")).join("\n")+"\n";return {summary,rows:csv(rows),summaryCsv:csv(summary)}
}
const fs=require("node:fs"),p=require("node:path");const read=f=>fs.readFileSync(p.join(__dirname,f),"utf8");const r=audit(read("../stage2/results/runs.csv"),read("results/stress_inputs.csv"),read("results/exact_bounds.csv"));fs.writeFileSync(p.join(__dirname,"results/stronger_baselines.csv"),r.rows);fs.writeFileSync(p.join(__dirname,"results/stronger_baselines_summary.csv"),r.summaryCsv);console.log(r.summary);
