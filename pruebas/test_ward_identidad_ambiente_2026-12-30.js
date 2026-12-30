// 2026-12-30 · Identidad ambiente en el modelo Ward de cuatro raíces.
// Ejecutar con Node.js: node pruebas/test_ward_identidad_ambiente_2026-12-30.js
// Polinomios dispersos en (p,q,t,r1,r2,r3,r4) sobre Z.
// Los coeficientes son BigInt; las claves codifican exponentes en base 64.
// Toda multiplicación comprueba que no hay acarreo de exponentes.
// D implementa derivación total sobre r_i, según r_i = const * exp(-2t*a_i).
// Esta prueba comprueba la identidad polinómica, no evalúa puntos ni usa floats.
"use strict";
const V=7, B=64, units=Array.from({length:V},(_,i)=>B**i);
const P=n=>n===0?new Map():new Map([[0,BigInt(n)]]),v=i=>new Map([[units[i],1n]]);
function inc(f,k,c){if(!c)return;let x=(f.get(k)||0n)+c;if(x)f.set(k,x);else f.delete(k)}
const sc=(f,n)=>new Map([...f].map(([k,c])=>[k,c*BigInt(n)]).filter(([k,c])=>c!==0n));
function add(...fs){let f=new Map;for(let g of fs)for(let [k,c] of g)inc(f,k,c);return f}
const sub=(a,b)=>add(a,sc(b,-1));
function maxDegrees(f){const a=Array(V).fill(0);for(const k of f.keys())for(let i=0;i<V;i++)a[i]=Math.max(a[i],deg(k,i));return a}
function mul(f,g){const a=maxDegrees(f), b=maxDegrees(g);if(a.some((x,i)=>x+b[i]>=B))throw Error("exponent overflow");let r=new Map;for(let [k,c] of f)for(let [l,d] of g)inc(r,k+l,c*d);return r}
const prod=(...fs)=>fs.reduce(mul,P(1)), pow=(f,n)=>Array.from({length:n},()=>f).reduce(mul,P(1));
function deg(k,i){return Math.floor(k/units[i])%B}
function partial(f,i){let r=new Map;for(let [k,c] of f){let e=deg(k,i);if(e)inc(r,k-units[i],c*BigInt(e))}return r}
const [p,q,t,r1,r2,r3,r4]=Array.from({length:7},(_,i)=>v(i));
const r=[r1,r2,r3,r4],z=[P(-3),p,P(-1),q],pq=mul(p,q);
const a=[sub(sub(pq,p),q),sub(P(3),sc(q,4)),sub(sub(pq,sc(p,3)),sc(q,3)),sub(P(3),sc(p,4))];
const ex=a.map(x=>sc(mul(t,x),-2)),logs=Array.from({length:3},(_,i)=>ex.map(x=>partial(x,i)));
function D(f,i){let result=partial(f,i);for(let j=0;j<4;j++){let tf=new Map;for(let [k,c] of f){let e=deg(k,j+3);if(e)tf.set(k,c*BigInt(e))}result=add(result,mul(tf,logs[i][j]))}return result}
const diff=(f,...is)=>is.reduce(D,f);
const theta=r.map((r,i)=>[sc(r,-1),P(1),sc(mul(r,z[i]),-1),z[i]]);
let perms=[];function perm(v){if(v.length===4){let n=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(v[i]>v[j])n++;perms.push([v,n%2?-1:1]);return}for(let j=0;j<4;j++)if(!v.includes(j))perm([...v,j])}perm([]);
const det=T=>add(...perms.map(([v,s])=>sc(prod(...v.map((j,i)=>T[i][j])),s)));
const J=det(theta),N=[2,3].map(k=>[0,1].map(h=>det(theta.map((row,i)=>row.map((x,j)=>j===k?sc(prod(z[i],z[i],row[h]),-1):x)))));
const J2=mul(J,J),J3=mul(J2,J),J4=mul(J2,J2);
const H=(i,j)=>N.map(row=>row.map(n=>add(mul(J2,diff(n,i,j)),sc(mul(J,add(mul(D(J,i),D(n,j)),mul(D(J,j),D(n,i)),mul(diff(J,i,j),n))),-1),sc(prod(D(J,i),D(J,j),n),2))));
const Hpp=H(0,0),Hqq=H(1,1),Hpq=H(0,1);
console.log({J:J.size,N:N.map(row=>row.map(x=>x.size)),Hpp:Hpp.map(row=>row.map(x=>x.size)),Hpq:Hpq.map(row=>row.map(x=>x.size))});
const tr=(X,Y)=>add(...X.flatMap((row,i)=>row.map((x,j)=>mul(x,Y[j][i]))));
const P6c=sub(sub(tr(Hpp,Hqq),tr(Hpq,Hpq)),sc(prod(t,J3,sub(Hpq[0][0],Hpq[1][1])),8));
console.log({P6c:P6c.size});
// K = t * D_t*(D_q-D_p)+(q-p)*D_pD_q. 
// For a polynomial numerator U and denominator J^e:
// D_i (U/J^e) = ( J D_i U - e U D_i J ) / J^(e+1).
const E=f=>sub(D(f,1),D(f,0)),K=f=>add(mul(t,D(E(f),2)),mul(sub(q,p),diff(f,0,1)));
const C= sub(mul(J,K(J)),add(prod(t,D(J,2),E(J)),prod(sub(q,p),D(J,0),D(J,1))));
function rationalD(U,e,i){return sub(mul(J,D(U,i)),sc(mul(U,D(J,i)),e))}
const Cp=rationalD(C,2,0),Cq=rationalD(C,2,1);
const D4= sub(add(mul(t,rationalD(sub(Cq,Cp),3,2)),mul(sub(q,p),rationalD(Cp,3,1))),mul(J,sub(Cq,Cp)));
console.log({C:C.size,D4:D4.size});
const diff6=sub(P6c,mul(J2,D4));
console.log({identity:diff6.size===0,nonzero:diff6.size,maxDegrees:maxDegrees(P6c)});if(diff6.size!==0)throw Error("polynomial mismatch");

