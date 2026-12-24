# 2026-12-24 · La incidencia pierde 116 direcciones; 16 trazas recuperan la rama genérica

Fecha: 24 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito.

**Resultado.** En la cubierta doble Calabi–Yau lisa del flag, variar la rama cubre todas las deformaciones complejas locales y no altera la incidencia binaria. En contraste, dieciséis trazas completas de ramificación, elegidas de antemano, reconstruyen una rama genérica en coordenadas fijas. Quince no bastan. Otra medición, los períodos holomorfos marcados, proporciona coordenadas locales para las 116 deformaciones complejas.

## 1. Por qué la incidencia pierde todo el espacio local de deformaciones

Sea $F=\{(p,\ell):\ell(p)=0\}\subset\mathbb P^2\times(\mathbb P^2)^\vee$, $L=-K_F=\mathcal O_F(2,2)$, y $\pi:X\to F$ la cubierta con rama lisa $B\in|2L|$. La familia de curvas del flag se levanta por preimagen. Sus intersecciones no vacías equivalen a las de las curvas de abajo, por sobreyectividad de $\pi$. Al variar $B$ esta relación no cambia; véase el [control de incidencia sin marca](2026-12-22-incidencia-sin-marca-modelo-curvo.md). El modelo se apoya en [Altavilla–Ballico–Brambilla–Salamon](https://arxiv.org/abs/2112.11100) y [Lin–Wu–Yau](https://arxiv.org/abs/1412.8000).

Por el diferencial de la cubierta, los sumandos par e impar de $\pi_*T_X$ son $T_F(-\log B)$ y $T_F\otimes L^{-1}$. Para verlo en $s=w^2$, las derivaciones pares envían la coordenada normal $s$ a múltiplos de $s$; las impares la envían a múltiplos arbitrarios de $w$, pues $\partial_w s=2w$. En direcciones tangenciales dan, respectivamente, las derivaciones ordinarias y sus múltiplos por $w$. El factor impar se pega como el sumando impar de $\pi_*\mathcal O_X$, que es $L^{-1}$. Ahora $T_F\otimes L^{-1}\simeq\Omega_F^2$ y $H^1(\Omega_F^2)=0$ por la descomposición de Schubert, que solo produce clases de tipo $(p,p)$. Compárese la descripción general de [Pardini](https://www.numdam.org/item/ASNSP_1998_4_26_4_719_0/).

La sucesión logarítmica
$$
0\longrightarrow T_F(-\log B)\longrightarrow T_F\longrightarrow\mathcal O_B(B)\longrightarrow0
$$
da $h^1(T_X)=124-8=116$. En detalle:

- Si $A=\mathbb P^2\times(\mathbb P^2)^\vee$, $H^0(T_A|_F)$ tiene dimensión 16 y $H^1(T_A|_F)=0$: en la sucesión de restricción, cada sumando de $T_A(-1,-1)$ tiene un factor $\mathcal O_{\mathbb P^2}(-1)$ acíclico; la sucesión de Euler calcula el término restante. El mapa de $H^0(T_A|_F)$ al normal $H^0(\mathcal O_F(1,1))$ es sobreyectivo porque las formas bilineales no degeneradas forman una órbita abierta. Así $h^0(T_F)=8$ y $H^1(T_F)=0$.
- El sistema de ramas tiene $h^0(\mathcal O_F(4,4))=15^2-10^2=125$: se resta el ideal de la ecuación de incidencia en bidegrado $(4,4)$. Por la sucesión del divisor y $H^1(\mathcal O_F)=0$, $h^0(\mathcal O_B(B))=124$.
- No hay campo logarítmico global no nulo. Es un campo en $X$, y $H^0(T_X)\simeq H^0(\Omega_X^2)=0$ por contracción con el volumen holomorfo y $H^2(\mathcal O_X)=0$, que resulta de $\pi_*\mathcal O_X=\mathcal O_F\oplus K_F$, Kodaira y dualidad.

La flecha de conexión es el mapa de Kodaira–Spencer de la variación de rama: se trivializa localmente la variación con campos del flag y sus diferencias, tangentes al divisor, levantan las derivaciones de transición. Un corte analítico transversal a la órbita de cambios de coordenadas tiene dimensión 116 y mapa tangente isomorfo hacia Kuranishi. Al componer su mapa clasificante con una inmersión mínima del germen de Kuranishi en $\mathbb C^{116}$, la derivada es invertible. La imagen contiene un abierto por la función inversa holomorfa; las ecuaciones del germen se anulan en ese abierto. Por tanto el corte describe el germen liso completo, no solo un subespacio tangente. La afirmación es local, salvo isomorfismo, y no describe ramas singulares.

**Control independiente.** Si $a,b$ son clases hiperplano, $c_1(F)=2(a+b)$, $c_2(F)=a^2+5ab+b^2$, y $\int_F a^2b=\int_F ab^2=1$. Adjunción para $B=4(a+b)$ da
$$
e(B)=\int_F B[c_2(F)-c_1(F)B+B^2]=4[(9+21)+(21+9)]=240.
$$
Así $e(X)=2e(F)-e(B)=12-240=-228$. Junto con $h^{2,1}=116$ se obtiene $(h^{1,1},h^{2,1})=(2,116)$ y $b_3=234$.

**Qué sí detecta las direcciones.** Marquemos localmente una base plana de homología integral libre en grado tres. Dividimos los períodos de una forma de volumen por un período que sea no nulo en el punto base. La diferencial del período proyectivo es la contracción $H^1(T_X)\to H^{2,1}(X)$, isomorfa. Un menor no nulo de su jacobiano selecciona 116 cocientes con diferenciales independientes, luego coordenadas holomorfas locales. El número 116 es mínimo para coordenadas holomorfas; no se demuestra que cualquier elección de 116 ciclos sirva, ni Torelli global.

## 2. Umbral exacto para trazas completas en coordenadas fijas

Una traza completa significa el divisor de ceros de la rama restringida a una curva $C(q,m)$ lisa de bidegrado $(1,1)$: ocho ceros contando multiplicidad, no una sola respuesta binaria. Para medir el soporte en una traza transversal, dado un flag $(p,\ell)$ de esa curva se elige un segundo $q'\in\ell$ distinto de $q$ y otra recta $m'$ por $p$ que no contenga $q'$. Las dos curvas comparten exactamente el flag; al levantarlas se distingue un punto doble no reducido de dos puntos reducidos. Esto describe la información de una traza, no un algoritmo de un número finito de preguntas puntuales.

Cada restricción no nula es un octico binario conocido salvo escala. Por ello una traza impone a lo sumo ocho condiciones lineales homogéneas sobre la sección de rama de dimensión vectorial 125. Con quince trazas quedan al menos cinco dimensiones vectoriales, o cuatro proyectivas. Cerca de una rama lisa con restricciones no nulas, el espacio de soluciones conserva ramas lisas y sus trazas originales. La cota no divide por cambios de coordenadas.

Para certificar que dieciséis bastan genéricamente, usamos $p(t)=a+tb$, $\ell(t)=q\times p(t)$, con $\det(a,b,q)\ne0$. Sean $v_t$ las evaluaciones de los 225 monomios ambientales sobre $(p(t),\ell(t))$. Si los valores del octico medido son $h_t$, con $g=h_0\ne0$, las ocho filas $g v_t-h_t v_0$ para $t=1,\ldots,8$ son equivalentes a proporcionalidad de las restricciones, por interpolación en nueve puntos. El generador abajo usa una rama sintética para producir los datos de control; la inversión usa solo los divisores observados.

### Certificado reproducible (JavaScript sin dependencias)

~~~js
const mod = n => ((n % 101) + 101) % 101;
let seed = 0;
const next = () => ((seed = (Math.imul(1664525, seed) + 1013904223) >>> 0) % 101);
const exponents = [];
for (let i = 0; i <= 4; i++)
  for (let j = 0; j <= 4-i; j++) exponents.push([i,j,4-i-j]);
const dot = (a,b) => mod(a.reduce((r,x,i) => r + x*b[i],0));
const cross = (a,b) => a.map((_,i) =>
  mod(a[(i+1)%3]*b[(i+2)%3] - a[(i+2)%3]*b[(i+1)%3]));
const mon = x => exponents.map(e => mod(x.reduce((r,z,i) => r*z**e[i],1)));
const v = (p,q) => mon(p).flatMap(a => mon(cross(q,p)).map(b => mod(a*b)));
const coeff = Array.from({length:225},next), rows = [], probes = [];
while (probes.length < 16) {
  const [a,b,q] = Array.from({length:3},() => Array.from({length:3},next));
  if (!dot(q,cross(a,b))) continue;
  const v0 = v(a,q), g = dot(v0,coeff);
  if (!g) continue;
  probes.push([a,b,q]);
  for (let t=1; t<=8; t++) {
    const vt = v(a.map((x,i) => mod(x+t*b[i])),q), h = dot(vt,coeff);
    rows.push(vt.map((x,i) => mod(g*x-h*v0[i])));
  }
}
const span = (s,n) => Array.from({length:n},(_,i) => s+i);
const cols = [...span(0,80), ...[90,105,120,135,150,165,180,195]
  .flatMap(j => span(j,5)), ...span(210,4)];
const M = rows.slice(0,124).map(row => cols.map(j => row[j]));
let det = 1;
for (let k=0; k<124; k++) {
  const j = M.findIndex((r,i) => i>=k && r[k]);
  if (j<0) { det=0; break; }
  if (j!==k) { [M[k],M[j]] = [M[j],M[k]]; det=mod(-det); }
  const p=M[k][k], inv=span(1,100).find(x => mod(x*p)===1);
  det=mod(det*p);
  for (let i=k+1; i<124; i++) {
    const c=mod(M[i][k]*inv);
    for (let h=k; h<124; h++) M[i][h]=mod(M[i][h]-c*M[k][h]);
  }
}
if (det!==3) throw new Error("El menor debe valer 3 mod 101");
console.log({det, first:probes[0], last:probes[15]});
~~~

El menor vale 3 módulo 101 para las primeras 124 filas, así que el menor entero correspondiente no es nulo. Al fijar las 16 ternas enteras del certificado, esto demuestra rango al menos 124 en un abierto no vacío de las ramas complejas. El rango no supera 124: el núcleo ambiental contiene 100 múltiplos de la ecuación del flag y la línea de la rama. En el cociente queda exactamente esa línea. El abierto de rango máximo se intersecta con los abiertos de ramas lisas y de trazas transversales: el sistema es muy amplio y la restricción a cada curva lisa produce el sistema completo de octicas (los monomios de grado cuatro en cada proyección lineal generan juntos los de grado ocho). No se exige que la rama sintética sea lisa en el cuerpo finito.

**Decisión de investigación.** Antes de aumentar la cantidad de observaciones, distinguir qué registran. La incidencia binaria no varía ni al recorrer el germen completo; las trazas de ramificación sí lo hacen y tienen un umbral exacto para este modelo en coordenadas fijas. No se da una garantía numérica frente a errores, una inversión sobre todas las ramas, una reconstrucción de la realidad por períodos ni una equivalencia física.
