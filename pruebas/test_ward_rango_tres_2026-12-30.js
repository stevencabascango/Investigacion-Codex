// 2026-12-30 · Control mixto de rango tres para el paso Darboux.
// Ejecutar: node pruebas/test_ward_rango_tres_2026-12-30.js
// Derivadas parciales enteras hasta orden total cuatro, con Leibniz multinomial.
// No se usa la fórmula determinantal para reconstruir la curvatura.
"use strict";
const deg=4,exps=[],idx=new Map(),degrees=[];
for(let k=0;k<=deg;k++)for(let a=0;a<=k;a++)for(let b=0;b<=k-a;b++)for(let c=0;c<=k-a-b;c++){let e=[a,b,c,k-a-b-c];idx.set(e.join(),exps.length);exps.push(e);degrees.push(k)}
const N=exps.length, Z=()=>Array(N).fill(0n), C=x=>{let f=Z();f[0]=BigInt(x);return f}, sc=(f,x)=>f.map(v=>v*BigInt(x)),add=(...fs)=>fs.reduce((f,g)=>f.map((v,i)=>v+g[i]),Z()), sub=(f,g)=>add(f,sc(g,-1));
const choose=(n,k)=>{let x=1;for(let i=1;i<=k;i++)x=x*(n-i+1)/i;return x};
const pairs=exps.map((a,i)=>exps.slice(0,exps.findIndex((_,j)=>degrees[i]+degrees[j]>deg)<0?N:exps.findIndex((_,j)=>degrees[i]+degrees[j]>deg)).map(b=>{let c=a.map((v,k)=>v+b[k]);return [idx.get(c.join()),BigInt(c.reduce((x,v,k)=>x*choose(v,a[k]),1))]}));
function mul(f,g){let r=Z();for(let i=0;i<N;i++)if(f[i])for(let j=0;j<pairs[i].length;j++)if(g[j]){let [k,w]=pairs[i][j];r[k]+=w*f[i]*g[j]}return r}
const DD=(f,k)=>{let r=Z();for(let i=0;i<N;i++)if(exps[i][k]){let b=exps[i].slice();b[k]--;r[idx.get(b.join())]=f[i]}return r},D=(f,...ks)=>ks.reduce(DD,f), div=(f,d)=>f.map(x=>{if(x%BigInt(d))throw Error("not integer");return x/BigInt(d)});
const variable=(x,k)=>{let f=C(x),e=[0,0,0,0];e[k]=1;f[idx.get(e.join())]=1n;return f};
const [a,b,c,d]=[1,0,0,0].map(variable),s=add(a,c);
const ma=(A,B)=>A.map((row,i)=>row.map((x,j)=>add(x,B[i][j]))),ms=(A,B)=>A.map((row,i)=>row.map((x,j)=>sub(x,B[i][j]))), msc=(A,f)=>A.map(row=>row.map(x=>mul(x,f))), mm=(A,B)=>A.map(row=>B[0].map((_,j)=>add(...row.map((x,k)=>mul(x,B[k][j]))))),md=(A,k)=>A.map(row=>row.map(x=>DD(x,k))),mdiv=(A,k)=>A.map(row=>row.map(x=>div(x,k)));
const I=Array.from({length:3},(_,i)=>[0,1,2].map(j=>C(i===j?1:0))), B=[[s,mul(s,s),C(0)],[C(0),C(0),mul(s,s)],[mul(s,s),C(0),sc(s,-1)]];
let e=I,p=I,M=msc(B,sc(add(b,d),-1));for(let k=1;k<=deg;k++){p=mdiv(mm(p,M),k);e=ma(e,p)}
const theta=mm(e,[[C(1)],[C(1)],[a]]),line=[[d,C(0),C(1)]],j=mm(line,theta)[0][0];
if(j[0]!==1n)throw Error("base");
let jn=j.slice();jn[0]=0n;let log=Z(), inv=C(1), q=C(1);for(let k=1;k<=deg;k++){q=mul(q,jn);log=add(log,sc(div(q,k),k%2?1:-1));inv=add(inv,sc(q,k%2?-1:1))}
const Pi=msc(mm(theta,line),inv),Q=ms(I,Pi);
function connection(x,y){
 const DX=md(Pi,x),DY=md(Pi,y),BP=mm(B,Pi),BQ=mm(B,Q),K=ms(ms(BQ,DY),DX);
 const checkFirst=M=>M.every(row=>row.every(f=>f.every((v,i)=>degrees[i]>1||v===0n)));
 if(!checkFirst(mm(Q,ma(DY,BP)))||!checkFirst(mm(Pi,DX)))throw Error('spectral poles');
 const AY=ma(mm(Pi,ma(DY,BP)),mm(Q,K)),AX=msc(ma(mm(Pi,K),mm(Q,DX)),C(-1));
 return [AX,AY]
}
const A=[...connection(0,1),...connection(2,3)];
const F=(i,j)=>ma(ms(md(A[j],i),md(A[i],j)),ms(mm(A[i],A[j]),mm(A[j],A[i])));
const tr=M=>add(M[0][0],M[1][1],M[2][2]), P= sc(add(tr(mm(F(0,1),F(2,3))),sc(tr(mm(F(0,2),F(1,3))),-1),tr(mm(F(0,3),F(1,2)))),2)[0];
const pred=2n*(D(log,0,0,3,3)[0]-2n*D(log,0,1,2,3)[0]+D(log,1,1,2,2)[0]);
const zeroMatrix=I.map(row=>row.map(()=>Z()));
const AB=[zeroMatrix,B,zeroMatrix,B];
const FB=(i,j)=>ma(ms(md(AB[j],i),md(AB[i],j)),ms(mm(AB[i],AB[j]),mm(AB[j],AB[i])));
const PB=sc(add(tr(mm(FB(0,1),FB(2,3))),sc(tr(mm(FB(0,2),FB(1,3))),-1),tr(mm(FB(0,3),FB(1,2)))),2)[0]; 
const flatPure=[F(0,2),F(1,3)].every(M=>M.every(r=>r.every(x=>x[0]===0n)));
const symmetric=ms(F(0,3),F(2,1)).every(r=>r.every(x=>x[0]===0n));
if(P!==-12n||pred!==P||PB!==0n||!flatPure||!symmetric)throw Error("curvature or determinant mismatch");
const out={PB:PB.toString(),P:P.toString(),pred:pred.toString(),F_ab:F(0,1).map(r=>r.map(x=>Number(x[0]))),F_ad:F(0,3).map(r=>r.map(x=>Number(x[0]))),F_cd:F(2,3).map(r=>r.map(x=>Number(x[0]))),pure:[F(0,2),F(1,3)].map(M=>M.map(r=>r.map(x=>Number(x[0]))))};console.log(JSON.stringify(out,null,2));
