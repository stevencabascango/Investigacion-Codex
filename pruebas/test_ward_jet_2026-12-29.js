// Penrose–Ward, 2026-12-29 (Ecuador continental).
// Ejecutar: node pruebas/test_ward_jet_2026-12-29.js
// Aritmética exacta BigInt. Cada entrada almacena una derivada parcial
// (no un coeficiente de Taylor); la convolución usa Leibniz multinomial.
// Se comprueban solo los grados 0..7, aunque se guardan jets de grado 9.
// El parámetro L es una indeterminada probada por interpolación.
"use strict";
function exactCheck(L,degree=9){
 let exps=[], keys=[],idx=new Map();for(let n=0;n<=degree;n++)for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)for(let k=0;k<=n-i-j;k++){let a=[i,j,k,n-i-j-k];idx.set(a.join(','),exps.length);exps.push(a);keys.push(n)}
 let len=exps.length;const zero=()=>Array(len).fill(0n),C=x=>{let f=zero();f[0]=BigInt(x);return f},add=(...v)=>{let f=zero();for(const g of v)for(let i=0;i<len;i++)f[i]+=g[i];return f},sc=(f,x)=>f.map(y=>y*BigInt(x)),sub=(a,b)=>add(a,sc(b,-1));
 let choose=Array.from({length:degree+1},(_,i)=>Array.from({length:i+1},(_,j)=>{let r=1;for(let k=1;k<=j;k++)r=r*(i-k+1)/k;return r}));
 let rows=exps.map((a,i)=>{let r=[];for(let j=0;j<len && keys[j]+keys[i]<=degree;j++){let b=exps[j],c=a.map((x,k)=>x+b[k]);r.push([idx.get(c.join(',')),BigInt(c.reduce((x,n,k)=>x*choose[n][a[k]],1))])}return r});
 const mul=(a,b)=>{let f=zero();for(let i=0;i<len;i++)if(a[i])for(let j=0;j<rows[i].length;j++)if(b[j]){let [k,t]=rows[i][j];f[k]+=a[i]*b[j]*t}return f}, prod=(...v)=>v.reduce(mul,C(1)), power=(a,n)=>{let f=C(1);for(let i=0;i<n;i++)f=mul(f,a);return f},recip=a=>{if(a[0]!==1n)throw Error("reciprocal base");let b=sc(a,-1);b[0]=0n;let f=C(1),q=C(1);for(let i=1;i<=degree;i++){q=mul(q,b);f=add(f,q)}return f},exp0=a=>{a=a.slice();a[0]=0n;let f=C(1),q=C(1);for(let i=1;i<=degree;i++){q=mul(q,a).map(x=>{if(x%BigInt(i))throw Error("nonintegral");return x/BigInt(i)});f=add(f,q)}return f},diff=(a,k)=>{let f=zero();for(let i=1;i<len;i++)if(exps[i][k]){let b=exps[i].slice();b[k]--;f[idx.get(b.join(','))]=a[i]}return f},D=(a,...ks)=>ks.reduce(diff,a);
 const [a,b,c,d]=[-1,1,0,1].map((v,k)=>{let f=C(v),e=[0,0,0,0];e[k]=1;f[idx.get(e.join(','))]=1n;return f});
 const z=[C(-3),sc(mul(a,recip(b)),-1),C(-1),sc(mul(c,recip(d)),-1)];
 const A=z=>sc(add(prod(b,d,z,z),mul(add(sc(mul(b,d),4),mul(a,d),mul(b,c)),z),sc(mul(b,d),3),sc(add(mul(a,d),mul(b,c)),4),mul(a,c)),L);
 const r=z.map((t,i)=>sc(exp0(sc(A(t),-2)),[1,1,1,-1][i]));
 const T=r.map((r,i)=>[sc(r,-1),C(1),sc(mul(z[i],r),-1),z[i]]);
 let perms=[];function perm(v){if(v.length==4){let n=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(v[i]>v[j])n++;perms.push([v,n%2?-1:1]);return}for(let j=0;j<4;j++)if(!v.includes(j))perm([...v,j])}perm([]);
 const det=T=>add(...perms.map(([v,s])=>sc(prod(...v.map((j,i)=>T[i][j])),s)));
 const J=det(T),N=[2,3].map(k=>[0,1].map(h=>det(T.map((row,i)=>row.map((x,j)=>j===k?sc(prod(z[i],z[i],row[h]),-1):x)))));
 const J2=mul(J,J),J3=mul(J2,J),H=(i,j)=>N.map(row=>row.map(n=>add(mul(J2,D(n,i,j)),sc(mul(J,add(mul(D(J,i),D(n,j)),mul(D(J,j),D(n,i)),mul(D(J,i,j),n))),-1),sc(prod(D(J,i),D(J,j),n),2))));
 const Haa=H(0,0),Hcc=H(2,2),Hac=H(0,2);Hac[0][0]=add(Hac[0][0],sc(J3,4*L));Hac[1][1]=sub(Hac[1][1],sc(J3,4*L));
 const tr=(A,B)=>add(...A.flatMap((row,i)=>row.map((x,j)=>mul(x,B[j][i]))));
 const P6=sc(sub(tr(Haa,Hcc),tr(Hac,Hac)),2);
 const partitions=[];function part(v,k){if(k===4){partitions.push(v);return}for(let i=0;i<v.length;i++){let u=v.map(b=>b.slice());u[i].push(k);part(u,k+1)}part([...v,[k]],k+1)}part([],0);
 const log4=ks=>add(...partitions.map(blocks=>{let k=blocks.length,s=[0,1,-1,2,-6][k];return sc(prod(power(J,6-k),...blocks.map(b=>D(J,...b.map(i=>ks[i])))),s)}));
 let D6=sc(add(log4([0,0,3,3]),sc(log4([0,1,2,3]),-2),log4([1,1,2,2])),2),R=add(sub(P6,D6),sc(power(J,6),64*L*L));
 return {L,audit:[D(P6,2,2)[0].toString(),D(D6,2,2)[0].toString()],dJ:[0,1,2,3].map(i=>D(J,i)[0].toString()),nonzero:Array.from({length:degree+1},(_,n)=>exps.filter((e,i)=>keys[i]===n&&R[i]!==0n).length)};
}
const assert = require("node:assert/strict");
for (let L = 0; L <= 11; L++) {
  const r = exactCheck(L);
  assert.deepEqual(r.nonzero.slice(0,8), Array(8).fill(0));
  if (L === 1) {
    assert.deepEqual(r.audit, ["-231928233984","-231928233984"]);
    assert.deepEqual(r.dJ, ["-24","-24","-64","0"]);
  }
  console.log("L =", L, ": 330 coeficientes nulos (grados 0..7)");
}
console.log("OK: 12 valores enteros; aplicar cota de grado m+4.");
