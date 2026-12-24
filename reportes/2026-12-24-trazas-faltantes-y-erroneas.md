# 2026-12-24 · Una traza faltante cuesta una curva; una traza errónea, dos

Fecha: 24 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito.

En el modelo curvo del flag, **16 trazas completas** recuperan una rama genérica sin errores, **17** toleran una traza faltante en una posición conocida y **18** toleran una traza sustituida en una posición desconocida. Los tres umbrales son exactos en coordenadas fijas. Cada traza es un divisor completo de grado ocho sobre su curva de prueba, no una consulta binaria. Véase el [modelo y certificado sin errores](2026-12-24-incidencia-deformaciones-y-16-trazas.md).

## Umbrales y control de ambigüedad

Fijamos curvas de prueba lisas de bidegrado $(1,1)$. Para una configuración genérica existe un abierto común $U$ de ramas lisas con trazas transversales en el que todo subconjunto de 16 trazas determina la rama. En efecto, para cada subconjunto, el rango máximo es un abierto no vacío en el espacio conjunto de curvas y ramas por el certificado de 16; por irreducibilidad, vale simultáneamente en un abierto no vacío. El certificado de abajo da además una configuración concreta de 18 curvas para la que existe tal abierto $U$.

Dos ramas distintas de $U$ no pueden coincidir en 16 posiciones. Sí pueden coincidir en 15 posiciones prescritas: cada condición de tener la misma restricción proyectiva impone a lo sumo ocho ecuaciones lineales en el espacio vectorial de dimensión 125. Queda dimensión proyectiva al menos cuatro, y como la rama de referencia está en $U$, también hay otras ramas de $U$ en ese espacio. Por tanto para $n\ge16$ la distancia mínima, medida como el número de posiciones en que difieren las trazas, es exactamente $n-15$.

- **Posición faltante conocida.** Con 17 queda un subconjunto de 16. Con 16 queda uno de 15, insuficiente aun para ramas de $U$.
- **Una sustitución en posición desconocida.** Con 17, tomamos dos ramas que coinciden en 15 posiciones y, en las dos restantes, usamos un dato de cada rama. La lista observada se obtiene desde cualquiera de las dos por una única sustitución. Con 18, dos ramas compatibles con la misma lista tendrían que coincidir en al menos 16 posiciones, imposible. Un procedimiento de recuperación prueba quitar cada posición, resuelve con 16 de las restantes y comprueba si la rama está en $U$ y coincide con al menos 17 datos. Cuando se cumple la hipótesis solo se acepta una rama, aunque varias posiciones descartadas puedan producirla.

## Verificador exacto de las 18 curvas

Se extiende el generador anterior, conservando los mismos coeficientes de prueba y orden de filas. Las últimas ternas $(a,b,q)$ son $((28,6,38),(28,34,60),(40,53,8))$ y $((50,76,48),(54,75,10),(28,29,74))$. Cada terna define la curva mediante $p(t)=a+tb$, $\ell(t)=q\times p(t)$; hay ocho filas por curva.

Sobre $\mathbb F_{101}$, una eliminación de $[A\mid I_{144}]$ con pivotes solo en $A$ da rango 124 y una base de 20 dependencias izquierdas. Al borrar dos bloques quedan 128 filas. Si su rango es $r$, las dependencias soportadas en las filas retenidas tienen dimensión $128-r$; son el núcleo de la proyección de las 20 dependencias a las 16 coordenadas borradas. Por eso el rango proyectado es $r-108$. Las 153 proyecciones tienen rango 16, luego todas las submatrices retenidas tienen rango 124. En cada caso existe un menor cuya reducción no se anula. Levantadas a enteros las curvas, el máximo rango vale en un abierto común de ramas complejas; ese abierto intersecta el de suavidad y transversalidad. No se deduce de aquí el buen condicionamiento numérico de esas curvas.

~~~js
const mod = n => ((n % 101) + 101) % 101;
const inv = Array.from({length:101},(_,i) => i &&
  Array.from({length:100},(_,j)=>j+1).find(j=>mod(i*j)===1));
let s=0;
function next() { s=(Math.imul(1664525,s)+1013904223)>>>0; return s%101; }
const ex=[];
for (let i=0;i<=4;i++) for(let j=0;j<=4-i;j++) ex.push([i,j,4-i-j]);
const cross=(a,b)=>[0,1,2].map(i=>mod(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]));
const dot=(a,b)=>mod(a.reduce((t,x,i)=>t+x*b[i],0));
const mon=a=>ex.map(([i,j,k])=>mod(a[0]**i*a[1]**j*a[2]**k));
const ev=(p,q)=>{ const u=mon(cross(q,p)); return mon(p).flatMap(a=>u.map(b=>mod(a*b))); };
const B=Array.from({length:225},next), A=[], probes=[];
while(probes.length<18) {
  const [a,b,q]=Array.from({length:3},()=>Array.from({length:3},next));
  if(!dot(q,cross(a,b))) continue;
  const v0=ev(a,q), g=dot(v0,B);
  if(!g) continue;
  probes.push([a,b,q]);
  for(let t=1;t<=8;t++) {
    const vt=ev(a.map((v,i)=>mod(v+t*b[i])),q), h=dot(vt,B);
    A.push(vt.map((v,i)=>mod(g*v-h*v0[i])));
  }
}
function rank(R,n) {
  let r=0;
  for(let j=0;j<n && r<R.length;j++) {
    const k=R.findIndex((x,i)=>i>=r && x[j]);
    if(k<0) continue;
    [R[r],R[k]]=[R[k],R[r]];
    const z=inv[R[r][j]];
    for(let i=r+1;i<R.length;i++) {
      const c=mod(z*R[i][j]);
      if(c) for(let h=j;h<R[i].length;h++) R[i][h]=mod(R[i][h]-c*R[r][h]);
    }
    r++;
  }
  return r;
}
const aug=A.map((r,i)=>[...r,...Array.from({length:A.length},(_,j)=>+(i===j))]);
const r=rank(aug,225), D=aug.slice(r).map(x=>x.slice(225));
let tested=0, min=16;
for(let i=0;i<18;i++) for(let j=i+1;j<18;j++) {
  const t=rank(D.map(x=>[...x.slice(8*i,8*(i+1)),...x.slice(8*j,8*(j+1))]),16);
  min=Math.min(min,t); tested++;
}
const direct=rank(A.slice(8,136).map(x=>x.slice()),225);
if (r!==124 || D.length!==20 || tested!==153 || min!==16 || direct!==124)
  throw new Error("Falló el certificado");
console.log({r, dependencies:D.length, tested, min, direct});
~~~

## Control separado para perturbaciones pequeñas

Este cálculo no modela una sustitución arbitraria. Fijemos normas hermíticas en el espacio de ramas y el de cada octica. Con $R_i$ la restricción y $P_i$ la proyección ortogonal a la línea verdadera de la traza, apilamos $A_i=(I-P_i)R_i$. Si el núcleo es la línea de la rama $B$, sea $\sigma>0$ su menor valor singular positivo. Al estimar $P_i$ por $\widehat P_i$, el cambio del operador apilado es a lo sumo
$$
\epsilon=\left(\sum_i\|R_i\|^2\|\widehat P_i-P_i\|^2\right)^{1/2}.
$$
Un vector unitario $\widehat B$ que minimice el residuo perturbado deja residuo verdadero a lo sumo $2\epsilon$: se compara con el vector unitario $B$ y luego se añade el error de operador. En consecuencia $\sin\angle(\widehat B,B)\le 2\epsilon/\sigma$. La norma de la diferencia de proyectores de rango uno es el seno del ángulo entre sus rectas. Esta cota es condicional: no da una cota uniforme de $\sigma$ ni combina ruido angular y sustituciones.

**Decisión de método.** Antes de sumar curvas, decidir si el fallo está marcado. El contraejemplo de 17 usa la misma información completa que la prueba de 18; no confunde un dato parcial con un dato reemplazado.
