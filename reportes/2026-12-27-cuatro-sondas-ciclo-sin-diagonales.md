# 2026-12-27 · Cuatro sondas: el ciclo sin diagonales no mejora el umbral

Fecha: 27 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito. Continuación de la [pregunta 008 del ensayo 007](../ensayos/007/README.md#5-decisión-fuentes-y-pregunta-008); no reemplaza ni numera un ensayo.

**Resultado.** Con $d=\delta/\varepsilon=7/60$, si el grafo de parejas fuera de la franja $[-1/5,1/2]$ es un ciclo de cuatro sin diagonales, el umbral $K$ es estrictamente mayor que
$$
T=\frac7{60}+\sqrt{(67/60)^2+137/100}=1.7343639326\ldots .
$$
Por tanto este patrón no mejora ni al tetraedro regular ($\sqrt3$) ni al diseño del [ensayo 006](../ensayos/006/README.md). Esto deja 19 patrones etiquetados por considerar como posibles mejoras estrictas, todos con un triángulo. No demuestra optimalidad global.

## 1. Dos parejas fuertes no pueden coexistir

Usamos el mismo modelo del ensayo 007:
$$
K=\max_{0\le s\le d,\;|n_i\cdot x-s|\le1}(s+\|x\|).
$$
Los $n_i$ son unitarios y los signos se conservan en la sección desplazada. Definimos $U=1+d$, $L=1-d$, $b=\sqrt{137/100}$ y $R=17/50$.

Si dos parejas disjuntas satisfacen $|n_i\cdot n_j|\ge R$, en $s=0$ se pueden orientar sus integrantes, sin cambiar las bandas, para que en cada pareja $a\cdot b'\ge R$. Para un unitario $v$ perpendicular a las dos sumas de pareja, $|a\cdot v|=|(a-b')\cdot v|/2\le\sqrt{(1-R)/2}$, e igual para $b'$. Entonces $K\ge\sqrt{2/(1-R)}>T$. Esto se usa **solo** en $s=0$.

Supongamos $K\le T$. Cada uno de los dos emparejamientos de aristas opuestas del ciclo debe tener por lo menos una arista de módulo menor que $R$. Elijamos una de cada emparejamiento: comparten un vértice. Tomemos ese vértice como polo en las coordenadas originales. Los productos con sus dos vecinos elegidos están en $(-R,-1/5)$: son aristas, pero el límite positivo $1/2$ está por encima de $R$. Su producto mutuo pertenece a la franja, porque no hay diagonal. La tercera altura respecto del polo también pertenece a la franja.

## 2. La sección desplazada tiene un hueco que no se puede tapar

En $s=d$ fijamos la coordenada del polo en $U$ y tomamos $\|y\|=b$ en el plano horizontal. Una sonda de altura $h$ y dirección horizontal $e$ impone
$$
-q(h)\le e\cdot y\le p(h),\qquad
p(h)=\frac{U(1-h)}{\sqrt{1-h^2}},\quad
q(h)=\frac{L+Uh}{\sqrt{1-h^2}}.
$$
Un límite positivo menor que $b$ bloquea un arco centrado en $e$ o $-e$, de semiancho $\arccos(\text{límite}/b)$. Si el límite supera $b$ no bloquea nada; la igualdad solo bloquea el centro.

En el intervalo de alturas en juego, $p$ decrece y $q$ crece: $q'(h)=(U+Lh)/(1-h^2)^{3/2}>0$. Las siguientes comparaciones son exactas por cuadrados y todos los términos comparados son positivos:
$$
p(-1/5)>b,\qquad q(-R)>\tfrac9{20}b,\qquad
p(1/2)>\tfrac{11}{20}b,\qquad q(-1/5)>\tfrac{11}{20}b .
$$
Así cada vecino débil bloquea a lo sumo un arco de semiancho menor que $w=\arccos(9/20)$, centrado en el opuesto de su proyección horizontal. La tercera sonda bloquea como máximo dos arcos disjuntos de semianchos menores que $a=\arccos(11/20)$, con centros opuestos.

Sea $\theta\in[0,\pi]$ la menor separación de los centros débiles. Restar la contribución de las alturas al producto mutuo y normalizar las proyecciones da
$$
\cos\theta\ge\frac{-1/5-R^2}{1-R^2}>-1/2.
$$
Si el numerador real fuese no negativo esta cota vale directamente; si es negativo, el denominador es al menos $1-R^2$. Luego $\theta<2\pi/3$. En el arco largo entre centros se pueden quitar $w$ radianes de cada extremo; lo que queda es un intervalo abierto conexo fuera de los dos arcos débiles. Esto vale también con centros coincidentes, usando una vuelta completa antes de recortar. Su longitud es $2\pi-\theta-2w>2a$, pues
$$
\cos(w+a)=\frac{99-\sqrt{319\cdot279}}{400}>-\tfrac12
$$
y $w+a\in(0,\pi)$. El intervalo conexo no cabe en una componente del conjunto bloqueado por la tercera sonda, cuyas componentes miden menos de $2a$. Queda un punto que cumple estrictamente las tres bandas no polares. Aumentar un poco el radio conserva esas bandas y no altera la banda del polo, que sigue en su límite. Esto da $K>T$, contradicción.

## 3. Control reproducible: el criterio centrado solo falla

Normalizamos las filas enteras $(22,-12,-97),(-43,90,4),(45,89,-2),(90,21,39)$. Los productos en orden $12,13,14,23,24,34$ son aproximadamente $(-0.24138,0.01161,-0.20449,0.60929,-0.18216,0.58376)$. Las aristas son $12,14,23,34$. Los vértices de cada sección se obtienen con tres bandas activas y se filtran usando la cuarta. En $s=0$ el máximo es $1.7038551454\ldots$, que fingiría una mejora sobre el 006 si se usara por sí solo. En $s=d$ ya se alcanza $1.9597432767\ldots$. No se afirma que este último sea el máximo sobre todos los $s$.

~~~js
const dot=(a,b)=>a.reduce((r,x,i)=>r+x*b[i],0);
const norm=a=>Math.sqrt(dot(a,a));
const cross=(a,b)=>a.map((_,i)=>a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]);
const n=[[22,-12,-97],[-43,90,4],[45,89,-2],[90,21,39]]
  .map(a=>a.map(x=>x/norm(a)));
function section(s) {
  let best=0;
  for(let skip=0;skip<4;skip++) {
    const [a,b,c]=n.filter((_,i)=>i!==skip);
    const cof=[cross(b,c),cross(c,a),cross(a,b)], det=dot(a,cof[0]);
    if(!det) continue;
    for(let k=0;k<8;k++) {
      const x=[0,1,2].map(j=>cof.reduce(
        (r,v,i)=>r+v[j]*(s+((k>>i)&1 ? 1 : -1)),0)/det);
      if(n.every(y=>Math.abs(dot(y,x)-s)<=1+1e-12))
        best=Math.max(best,s+norm(x));
    }
  }
  return best;
}
console.log({center:section(0), shifted:section(7/60)});
~~~

**Decisión de método.** Los dos emparejamientos no bastan como prueba: seleccionan los vecinos débiles para construir el hueco en el extremo desplazado. Lo decisivo es la longitud de una componente conexa, no la suma de los arcos. En un triángulo, el producto mutuo de los vecinos débiles ya no tiene por qué estar dentro de la franja; esa es la hipótesis que debe sustituir el próximo test. Los tres ciclos etiquetados eliminados no son todos los grafos que contienen algún ciclo.
