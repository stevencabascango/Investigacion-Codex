# 2026-12-24 · Una misma incidencia real, distintos Calabi–Yau reales

Fecha: 24 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito.

**Resultado.** Fijar la incidencia binaria del modelo curvo y su involución real no fija la topología de los loci reales de la cubierta compacta. Una familia con un solo nodo permite observar el salto, identificar el ciclo evanescente y separar dos preguntas: cuál involución se levanta localmente a una resolución pequeña y si esa resolución puede ser Kähler globalmente. En este ejemplo la curva excepcional es nula incluso en homología integral.

## 1. Control: fijar la realidad abajo y variar solo la rama

Sea \(F=\{(p,m)\in\mathbb P^2\times(\mathbb P^2)^\vee:m(p)=0\}\), donde \(p,m\) se escriben como columnas. Fijamos \(H=\mathrm{diag}(1,1,-1)\) y \(\rho(p,m)=(H\bar m,H\bar p)\); inducimos la misma realidad en todo el espacio de parámetros de curvas. Un flag fijo se escribe \(p=(z_1,z_2,1)\), \(m=(\bar z_1,\bar z_2,-1)\), con \(|z_1|^2+|z_2|^2=1\). Por tanto \(F^\rho=S^3\). La incidencia binaria de las curvas levantadas es la de sus imágenes, por sobreyectividad de la cubierta. Su forma nula, y por tanto su firma donde es no degenerada, no dependen de la rama. Véase el [control de incidencia sin marca](2026-12-22-incidencia-sin-marca-modelo-curvo.md).

Por adjunción \(K_F=\mathcal O_F(-2,-2)\). Tomamos \(L=-K_F\) y una sección real \(B\) de \(L^2\), con divisor liso. La cubierta \(X_B\) dada por \(w^2=B\) es proyectiva lisa y tiene canónico trivial por \(K_{X_B}=\pi^*(K_F\otimes L)\); \(\pi_*\mathcal O_{X_B}=\mathcal O_F\oplus K_F\) y la anulación intermedia se sigue de Kodaira y dualidad. Es el modelo de [Lin–Wu–Yau](https://arxiv.org/abs/1412.8000).

Sea \(T=p_3m_3\) y \(C=p_3m_1-p_1m_3\). Son secciones reales de \(\mathcal O(1,1)\); \(T\) no se anula en \(F^\rho\), y \(C/T=-2\operatorname{Re} z_1\). En el marco real \(T^2\) de \(L\) escribimos \(b=B/T^4\). Las dos involuciones \(\sigma_\pm\) actúan sobre la coordenada de fibra como \(\pm\) conjugación. Sus puntos fijos satisfacen \(x^2=\pm b\) con \(x\) real (con \(w/T^2=x\) o \(ix\), respectivamente). Para un nivel cero regular son los dobles por la identidad de los dominios de signo. Sin ceros, un signo estricto da dos copias disjuntas y el otro el vacío.

| Sección de partida | \(b\) en \(S^3\) | Loci fijos para ramas lisas cercanas |
|---|---|---|
| \(T^4\) | \(1\) | \(S^3\sqcup S^3\) y \(\varnothing\) |
| \(T^3C\) | \(-2\operatorname{Re}z_1\) | Dos loci, cada uno \(S^3\), dobles de las bolas separadas por un \(S^2\) |
| \(T^3(p_1m_1+T/2)\) | \(1/2-|z_1|^2\) | Dos loci, cada uno \(S^1\times S^2\), dobles de los toros sólidos separados por el toro de Clifford |

Las secciones de partida pueden ser singulares sobre \(\mathbb C\). El sistema \(\mathcal O_F(4,4)\) es muy amplio y el abierto de divisores lisos es no vacío por [Bertini](https://stacks.math.columbia.edu/tag/0FD4). El espacio de secciones reales es una forma real, así que el cerrado algebraico malo no contiene abiertos reales. Perturbaciones reales lisas arbitrariamente pequeñas preservan los signos estrictos y los dominios de signo con frontera regular: en un collar puede trasladarse la frontera por el flujo de un campo que corrige el cambio de la función, y fuera del collar hay un margen de signo por compacidad.

## 2. Una métrica común para los dos levantamientos

Escribamos \(d\) para la transformación de cubierta. Para cualquier clase Kähler \(\alpha\), la clase \(\beta=\alpha+d^*\alpha\) es Kähler e invariante por \(d\); \(\kappa=\beta-\sigma_+^*\beta\) también es Kähler porque el pullback antiholomorfo invierte el cono Kähler. Las dos involuciones llevan \(\kappa\) a \(-\kappa\). Por existencia y unicidad en la clase elegida ([Yau](https://doi.org/10.1002/cpa.3160310304)), la forma Ricci-plana \(\omega\) cumple \(d^*\omega=\omega\), \(\sigma_\pm^*\omega=-\omega\). Así, ambos loci se comparan en un mismo ambiente métrico para cada cubierta.

Normalizamos la forma de volumen holomorfa \(\Omega\) para que \(\sigma_+^*\Omega=\bar\Omega\) y tenga la normalización de calibración de \(\omega\). La expresión local \(dz_1\wedge dz_2\wedge dz_3/w\), regular y no nula sobre ramificación simple, muestra que \(d^*\Omega=-\Omega\). Por ello \(\sigma_-^*\Omega=-\bar\Omega\). Los loci \(L_\pm\) son totalmente geodésicos y lagrangianos especiales de fases \(0\) y \(\pi/2\), orientados por \(\operatorname{Re}\Omega\) y \(\operatorname{Im}\Omega\).

Se cortan limpiamente en la superficie de rama real \(S\): en coordenadas equivariantes sus tangentes son \(\mathbb R^2\oplus\mathbb R\) y \(\mathbb R^2\oplus i\mathbb R\), con \(TS\) común. El cociente por la suma de tangentes es \(JTS\). Perturbar el segundo locus en la dirección de \(Jv\) para un campo genérico \(v\) en \(S\) reduce la intersección a los ceros del campo, con signos dados por sus índices salvo un signo global. De hecho, en el orden \(L_+,L_-\), una base calibrada \(e_1,e_2,e_3\) de \(L_+\) induce la base calibrada \(e_1,e_2,Je_3\) de \(L_-\). Comparar \(e_1,e_2,e_3,Je_1,Je_2,Je_3\) con la orientación compleja intercalada da signo negativo. El emparejamiento ordenado es \(-\chi(S)\).

Para el par de esferas la magnitud es 2 y cada locus tiene dimensión local de deformación lagrangiana especial cero con datos ambientales fijos. Para el par \(S^1\times S^2\) el emparejamiento es cero y esa dimensión es uno, por el \(b_1\) en el teorema de [McLean](https://doi.org/10.4310/CAG.1998.V6.N4.A4). En ambos pares las dos clases son independientes sobre \(\mathbb R\): sus períodos son respectivamente real positivo e imaginario puro positivo. El emparejamiento cero por sí solo no detecta esa independencia.

## 3. Una pared con un solo nodo y una esfera evanescente

Partimos de \(S_0=T^4+\tfrac12T^3C\), con función real \(1-\operatorname{Re}z_1\) y un único mínimo no degenerado en \(P=(z_1,z_2)=(1,0)\). Perturbamos \(S_0\) dentro del sistema de secciones con primer jet nulo en \(P\). No hay otro punto base: para cualquier \(Q\ne P\) la cuarta potencia de una sección de \(\mathcal O(1,1)\) que se anula en \(P\) pero no en \(Q\) pertenece al sistema. Bertini fuera de \(P\) y densidad real dan una sección real \(S_*\) lisa fuera de \(P\), con un nodo ordinario en \(P\). Se conserva la positividad real fuera de \(P\): cerca de \(P\) por el Hessiano positivo y el primer jet fijo, y lejos de \(P\) por compacidad.

La rama \(B_t=S_*+tT^4\) da una familia compacta. El lema de Morse real analítico y su complejificación dan coordenadas con \(w^2=t+\sum z_j^2\) y conjugación ordinaria en la base. La familia total es lisa localmente por la derivada en \(t\); la fibra central tiene un único nodo de dimensión compleja tres. Las fibras cercanas no centrales son lisas, por el modelo local y por compacidad fuera de él. Para \(t>0\) los loci son \(S^3\sqcup S^3\) y vacío; para \(t<0\) son \(S^3\) y \(S^3\), dobles de una bola de Morse y de su complemento. En \(t=0\) quedan dos esferas unidas por el punto singular para \(\sigma_+\), y solo ese punto para \(\sigma_-\). La incidencia binaria no cambia.

Para \(a=-t>0\), la esfera de \(\sigma_-\) es la esfera evanescente \(\delta:\ z\in\mathbb R^3,\ w=iu,\ u\in\mathbb R,\ \sum z_j^2+u^2=a\). El emparejamiento con \([L_+]\) tiene magnitud 2 por el cálculo limpio sobre \(S^2\). La [fórmula de Picard–Lefschetz](https://www.math.univ-toulouse.fr/~lbrillon/vanishing.pdf#page=4) da un desplazamiento de \([L_+]\) por \(\pm2\delta\), con signo según la convención. El período evanescente en una trivialización holomorfa relativa que no se anula es \(c a+O(a^2)\), \(c\ne0\): el residuo cuadrático integra, salvo signo, el volumen de \(S^3_{\sqrt a}\) dividido por \(2\sqrt a\), es decir \(\pi^2 a\). El multiplicador holomorfo tiene término constante no nulo y los términos lineales en las coordenadas se cancelan por simetría antipodal. Véase [Cynk–van Straten](https://doi.org/10.1007/978-1-4614-6403-7_19).

## 4. Qué realidad admite una resolución pequeña y qué impide que sea Kähler

En la fibra singular escribimos
\[
A=\begin{pmatrix}w+z_3 & z_1+i z_2\\ z_1-i z_2 & w-z_3\end{pmatrix},\quad
\det A=w^2-\sum z_j^2.
\]
Las dos resoluciones pequeñas recuerdan la recta núcleo o la recta imagen. \(\sigma_+\) envía \(A\) a \(A^\dagger\), intercambia las resoluciones y no se levanta a una de ellas por separado: fijando núcleo y variando imagen al aproximarse al cero se obtienen distintos límites para el núcleo del adjunto. En cambio \(\sigma_-\) envía \(A\) a \(-J\bar A J^{-1}\), con \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). Se levanta a ambas, y sobre la curva excepcional actúa como \([v]\mapsto[J\bar v]\), sin puntos fijos porque el operador antilineal al cuadrado es \(-1\). La afirmación para la resolución imagen se obtiene intercambiando imagen y núcleo en el argumento.

**Control integral en el otro lado de la pared.** El emparejamiento de magnitud 2 no decide la divisibilidad de \(\delta\). Para \(t>0\) tomamos la esfera evanescente con \(w\) real y \(z=iy\), \(w^2+|y|^2=t\). Las dos componentes de \(\operatorname{Fix}\sigma_+\) son las dos hojas del marco real global y cada una encuentra la esfera en un solo polo \(w=\pm\sqrt t,\ y=0\). El cruce es transversal: los tangentes en coordenadas \(z\) son \(\mathbb R^3\) e \(i\mathbb R^3\). Cada componente da un emparejamiento de magnitud uno. En particular el ciclo evanescente es primitivo en homología libre; el transporte por un arco complejo identifica este control con la fibra del lado negativo.

Sea \(M\) el exterior común a la suavización y a cualquiera de las dos resoluciones. El mapa \(H_3(X_t;\mathbb Z)\to H_3(X_t,M;\mathbb Z)\cong\mathbb Z\) es intersección con \(\delta\), por Thom. El control de un polo lo hace sobreyectivo. Por exactitud el meridiano \(S^2\) de un generador relativo tiene clase cero en \(H_2(M;\mathbb Z)\). En el relleno de la resolución, ese meridiano genera \(H_2\): su enlace es el fibrado en esferas \(S^3\) sobre la curva excepcional, y la proyección induce isomorfismo en \(H_2\). Mayer–Vietoris da entonces \([\mathbb P^1]=0\) en la resolución compacta, con coeficientes enteros. Ninguna de las dos resoluciones puede ser Kähler: una forma Kähler integraría estrictamente positivo en esa curva holomorfa. Para el contexto de la cirugía, véase [Smith–Thomas–Yau](https://arxiv.org/abs/math/0209319).

## Decisión metodológica y alcance

No inferir una propiedad global de la incidencia o de un modelo local. Usar controles distintos para el levantamiento real, el emparejamiento integral y la positividad Kähler. En particular, el cruce de magnitud 2 medía un par concreto; cambiar de lado de la pared produjo el test de magnitud 1 que decide la clase excepcional. Este nodo es el de la **rama en la cubierta compacta**, no la singularidad del espacio de incidencia marcado. No se obtiene una métrica explícita, una interpretación lorentziana ni un resultado de gravedad cuántica.
