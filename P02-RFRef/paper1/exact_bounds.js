"use strict";
function paperExperiment(input){
 const T=10n**40n, K=10n**15n, zero=[0n,0n], add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[0],-a[1]], sub=(a,b)=>add(a,neg(b)), scale=(a,k)=>[a[0]*k,a[1]*k], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], sq=a=>a[0]*a[0]+a[1]*a[1];
 function isqrt(n){if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}}
 const lo=a=>isqrt(sq(a)),hi=a=>{let n=sq(a),s=isqrt(n);return s*s===n?s:s+1n},ceil=(n,d)=>(n+d-1n)/d;
 function dec(s){let m=String(s).match(/^(-?)(\d+)(?:\.(\d*))?(?:e([+-]?\d+))?$/i);if(!m)throw Error("bad "+s);let a=BigInt(m[2]+(m[3]||"")),p=40+Number(m[4]||0)-(m[3]||"").length;if(p<0){let d=10n**BigInt(-p);if(a%d!==0n)throw Error("precision");a/=d}else a*=10n**BigInt(p);return m[1]?-a:a}
 const fc=a=>[Number(a[0]),Number(a[1])],fa=(a,b)=>[a[0]+b[0],a[1]+b[1]],fs=(a,b)=>[a[0]-b[0],a[1]-b[1]],fm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],fk=(a,k)=>[a[0]*k,a[1]*k],fmag=a=>Math.hypot(...a),fd=(a,b)=>fk(fm(a,[b[0],-b[1]]),1/fmag(b)**2);
 const pairs=[[0,1,1,1],[0,2,0,-2],[0,3,-1,1],[1,2,-1,1],[1,3,0,-2],[2,3,1,1]]; // n,m,p,y; P=(y-m)(p-n) -> m*n +1, n*y -1
 function polys(x){let P=zero,Q=zero;for(const [i,j,p,q] of pairs){let a=mul(x[i],x[j]);P=add(P,scale(a,BigInt(p)));Q=add(Q,scale(a,BigInt(q)))}return [P,Q]}
 function coeff(x){let P=Array.from({length:4},()=>zero),Q=Array.from({length:4},()=>zero);for(const [i,j,p,q] of pairs){P[i]=add(P[i],scale(x[j],BigInt(p)));P[j]=add(P[j],scale(x[i],BigInt(p)));Q[i]=add(Q[i],scale(x[j],BigInt(q)));Q[j]=add(Q[j],scale(x[i],BigInt(q)))}return [P,Q]}
 function ratioU(n,d){return Number(ceil(n*K,d))/Number(K)}
 function ratioL(n,d){return Number(n*K/d)/Number(K)}
 function calc(C,R,truth,meta){
  const x=C.map(z=>z.map(dec)),r=R.map(dec),[P,Q]=polys(x),[p,q]=coeff(x),qL=lo(Q),qH=hi(Q);
  if(qL===0n)return {...meta,singular:1};
  const L=p.map((v,i)=>sub(mul(v,Q),mul(P,q[i]))),V=pairs.map(([i,j,a,b])=>[i,j,sub(scale(Q,BigInt(a)),scale(P,BigInt(b)))]);
  let dQ=0n,dP=0n,lin=0n,quad=0n;
  for(let i=0;i<4;i++){dQ+=hi(q[i])*r[i];dP+=hi(p[i])*r[i];lin+=hi(L[i])*r[i]}
  for(const [i,j,a,b] of pairs){const rr=r[i]*r[j];dQ+=BigInt(Math.abs(b))*rr;dP+=BigInt(Math.abs(a))*rr}
  for(const [i,j,c] of V)quad+=hi(c)*r[i]*r[j];
  let first=ratioU(lin,qL*qL),bound=null,uncentered=null,lower=0,cert=0,truthChecked=0,truthCovered=null,exactWitnesses=0;
  // Exact lower witnesses in independent input-disk product, not necessarily physical DUT model.
  for(let h=0;h<8;h++){let phi=h*Math.PI/4,rot=[Math.cos(phi),Math.sin(phi)];let delta=L.map((v,i)=>{let z=fc(v),a=fmag(z);if(!a)return zero;let u=fk(fm([z[0],-z[1]],rot),Number(r[i])/Number(T)/a*.999999999999);let d=u.map(v=>dec(v.toExponential(16)));if(sq(d)>r[i]*r[i])throw Error("outside");return d});let [PP,QQ]=polys(x.map((v,i)=>add(v,delta[i])));if(sq(QQ)===0n)continue;let z=sub(mul(PP,Q),mul(P,QQ));lower=Math.max(lower,ratioL(lo(z),qH*hi(QQ)));exactWitnesses++}
  if(qL>dQ){bound=ratioU(lin+quad,qL*(qL-dQ));uncentered=ratioU(dP*qH+hi(P)*dQ,qL*(qL-dQ));cert=1;}
  // Exact check of reported rational estimate against serialized ground truth (not a proof of simulation input model).
  if(truth&&cert){let tr=truth.map(dec),res=sub(scale(P,T),mul(tr,Q)),b=BigInt(Math.round(bound*Number(K)));truthCovered=sq(scale(res,K))<=sq(scale(Q,b*T));truthChecked=1}
  const xf=C.map(z=>z.map(Number)),rf=R.map(Number),[n,m,pp,y]=xf,c=fd(fs(fa(n,pp),fk(m,2)),fs(pp,n)),bb=fs(fs(pp,m),fm(pp,c)),D=fa(bb,fm(y,c)),est=fd(fs(y,m),D),S=Math.hypot(.12,.08)+.055,k=fd(fs(y,pp),fs(pp,n)),v0=[[0,0],[1,0],[0,0]],v1=[k,fs(fk(k,-2),[1,0]),fa([1,0],k)],E=rf.slice(0,3).map((a,i)=>a*(i===1?1:1+S)),l=v1.reduce((a,v,i)=>a+fmag(v)*E[i],0),d=fmag(D),term=rf[3]*(1+S);
  const struct=Math.min((term+v1.reduce((a,v,i)=>a+(fmag(v)+fmag(v0[i]))*E[i],0))/d,d>l?(term+v1.reduce((a,v,i)=>a+fmag(fa(v0[i],fm(est,v)))*E[i],0))/(d-l):Infinity);
  // Standard compositional disk arithmetic, same uncertainty input.
  const disk=(c,r=0)=>({c,r}),da=(a,b)=>disk(fa(a.c,b.c),a.r+b.r),dn=a=>disk(fk(a.c,-1),a.r),db=(a,b)=>da(a,dn(b)),dm=(a,b)=>disk(fm(a.c,b.c),fmag(a.c)*b.r+fmag(b.c)*a.r+a.r*b.r),dk=(a,k)=>disk(fk(a.c,k),Math.abs(k)*a.r),dd=(a,b)=>{if(!a||!b||fmag(b.c)<=b.r)return null;return dm(a,disk(fd([1,0],b.c),b.r/(fmag(b.c)*(fmag(b.c)-b.r))))};
  const [nd,md,pd,yd]=xf.map((v,i)=>disk(v,rf[i])),pd0=db(pd,md),nd0=db(nd,md),wd=db(yd,md),diskB=dd(dm(wd,db(nd0,pd0)),db(dk(dm(pd0,nd0),2),dm(da(nd0,pd0),wd)));
  return {...meta,cert,first_order:first,centered_upper:bound,uncentered_upper:uncentered,lower_witness:lower,structure_float:struct,disk_float:diskB?.r??null,truth_covered:truthChecked?+truthCovered:null,exact_witnesses:exactWitnesses,denominator_margin:ratioL(qL>dQ?qL-dQ:0n,qH),observed_error:truth?fmag(fs(est,truth.map(Number))):null};
 }
 const [head,...lines]=input.trimEnd().split("\n"),keys=head.split(","),rows=lines.map(s=>Object.fromEntries(s.split(",").map((v,i)=>[keys[i],v]))),out=[];
 for(const r of rows){out.push(calc([[r.mminus_re,r.mminus_im],[r.mzero_re,r.mzero_im],[r.mplus_re,r.mplus_im],[r.y_re,r.y_im]],[r.Rminus,r.Rzero,r.Rplus,r.e],[r.truth_re,r.truth_im],{study:"stage2",family:r.family,w:r.w,e:r.e,run:r.run,design:r.design}))}
 let seed=0x3712ac9d;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}function randomDisk(r){let a=2*Math.PI*rng();return fk([Math.cos(a),Math.sin(a)],r*Math.sqrt(rng()))}
 const stressInputs=[];for(const g of [.02,.1,.9])for(const e of [.0005,.005,.02])for(let run=0;run<100;run++){let d=randomDisk(.05),s=randomDisk(.19),gg=fk([Math.cos(.4),Math.sin(.4)],g),truth=randomDisk(.93);const model=x=>fa(d,fd(fm(gg,x),fs([1,0],fm(s,x)))),C=[[-1,0],[0,0],[1,0],truth].map(x=>fa(model(x),randomDisk(e))),meta={study:"tracking_stress",family:"static",w:g,e,run,design:"same_input_disks"};stressInputs.push({...meta,d_re:d[0],d_im:d[1],g_re:gg[0],g_im:gg[1],s_re:s[0],s_im:s[1],x_re:truth[0],x_im:truth[1],n_re:C[0][0],n_im:C[0][1],m_re:C[1][0],m_im:C[1][1],p_re:C[2][0],p_im:C[2][1],y_re:C[3][0],y_im:C[3][1]});out.push(calc(C,[e,e,e,e],truth,meta))}
 function median(a){a=a.slice().sort((a,b)=>a-b);return a.length?(a[(a.length-1)>>1]+a[a.length>>1])/2:null}
 const groups=[];for(const study of ["stage2","tracking_stress"]){let a=out.filter(x=>x.study===study);for(const [name,b] of [["all",a],...(study==="stage2"?["original","nominal_minimax","symmetric"].map(v=>[v,a.filter(x=>x.design===v)]):[.02,.1,.9].map(v=>[String(v),a.filter(x=>x.w===v)]))]){let c=b.filter(x=>x.cert),common=c.filter(x=>x.disk_float!==null),valid=c.filter(x=>x.lower_witness>0);groups.push({study,group:name,n:b.length,cert:c.length,disk_finite:b.filter(x=>x.disk_float!==null).length,median_centered:median(c.map(x=>x.centered_upper)),median_uncentered:median(c.map(x=>x.uncentered_upper)),median_disk_common:median(common.map(x=>x.disk_float)),median_centered_common:median(common.map(x=>x.centered_upper)),median_struct_common:median(c.map(x=>x.structure_float)),median_upper_lower_ratio:median(valid.map(x=>x.centered_upper/x.lower_witness)),max_upper_lower_ratio:valid.length?Math.max(...valid.map(x=>x.centered_upper/x.lower_witness)):null,first_order_below_witness:b.filter(x=>x.first_order+1e-12<x.lower_witness).length,centered_below_witness:c.filter(x=>x.centered_upper+1e-12<x.lower_witness).length,truth_violations:c.filter(x=>x.truth_covered===0).length,centered_useful:c.filter(x=>x.centered_upper<=.03).length,exact_witnesses:b.reduce((s,x)=>s+(x.exact_witnesses||0),0)})}}
 function csv(a){let k=[...new Set(a.flatMap(Object.keys))];return k.join(",")+"\n"+a.map(x=>k.map(y=>x[y]??"").join(",")).join("\n")+"\n"}
 return {runs:csv(out),stress:csv(stressInputs),summary:csv(groups),groups}
}
const fs=require("node:fs"),path=require("node:path"),root=__dirname,p=path.join(root,"results");fs.mkdirSync(p,{recursive:true});const r=paperExperiment(fs.readFileSync(path.join(root,"../stage2/results/runs.csv"),"utf8"));for(const [k,f] of Object.entries({runs:"exact_bounds.csv",stress:"stress_inputs.csv",summary:"summary.csv"}))fs.writeFileSync(path.join(p,f),r[k]);console.log(r.groups);
