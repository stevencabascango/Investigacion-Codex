# Ensayo 008 · Del triángulo al óptimo global de cuatro sondas

**27 de diciembre de 2026 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Cálculo](calculo.py) · [Testigos racionales](datos.csv) · [Pruebas](../../pruebas/test_ensayo_008.py) · [Informes temáticos](../../reportes/)

## Pregunta y resultado

El [informe de Dot Jaguarcito](../../reportes/2026-12-27-cuatro-sondas-ciclo-sin-diagonales.md) ya descartó el ciclo sin diagonales que proponía el [ensayo 007](../007/README.md). El informe no ocupa número de ensayo. La pregunta que queda es si alguno de los **19 grafos etiquetados con un triángulo y sin vértices aislados** permite mejorar la configuración del 006.

**Resultado de este ensayo.** Para $d_0=7/60$, todos esos diseños cumplen $K_N(d_0)\ge\sqrt3$. El tetraedro alcanza la igualdad. Al combinar esta cota con los resultados anteriores se obtiene el óptimo global entre cuatro sondas fijas en el modelo del 005. Para $d=d_0$ vale

$$
\min_N K_N(d_0)=M(d_0)=1{,}7265860336\ldots
$$

El diseño ganador tiene una sonda polar y tres sondas a altura $0{,}0822892724\ldots$ con azimuts separados $120°$. El umbral de separación es estricto, $\gamma>2\varepsilon M(d_0)$. La sección 6 extiende el resultado a un intervalo de errores y precisa dónde cambia el ganador.

## 1. Objeto y reducción

En la carta de grafos de rectas $L_A=\{[Av:v]\mid 0\ne v\in\mathbb C^2\}$ de $\mathbb{CP}^3$, igualar las segundas componentes identifica la incidencia con un núcleo no trivial de $A-B$. Sea $G=(A-B)^\dagger(A-B)=cI+r\cdot\sigma$ en la base de Pauli. Sus autovalores son $c\pm\|r\|$. Se supone $c\ge\gamma>0$ y se promete $\lambda_{\min}=0$ o $\lambda_{\min}\ge\gamma$. Cada intensidad $c+n_i\cdot r$ para $n_i\in S^2$ tiene error absoluto a lo sumo $\varepsilon>0$, y una lectura adicional de $c$ tiene error a lo sumo $\delta=d\varepsilon$. El [criterio exacto del 005](../005/README.md) garantiza decidir si y solo si $\gamma>2\varepsilon K_N(d)$, donde $N$ tiene filas $n_i^\top$ y

$$
K_N(d)=\max\{s+\|x\|:0\le s\le d,\ -1\le n_i\cdot x-s\le 1\}.
$$

Es equivalente permitir $|s|\le d$ con objetivo $|s|+\|x\|$, por inversión simultánea de $s,x$. Si falta rango, $K_N=+\infty$.

En las secciones 2 a 5 fijamos $d=d_0$, $U=1+d$, $L=1-d$ y **suponemos por contradicción** que $K_N<\sqrt3$. En $s=d$ toda solución cumple $\|x\|<\sqrt3-d<R=202/125$. Escribimos $g_{ij}=n_i\cdot n_j$. Hay arista negativa cuando $g_{ij}<-1/5$ y positiva cuando $g_{ij}>1/2$. El resto son no aristas. En adelante hay un triángulo y ningún aislado.

Podemos excluir sondas paralelas o antiparalelas. En $s=0$ quedarían como máximo tres ejes. Para tres filas independientes de matriz $P$, al promediar $\|P^{-1}v\|^2$ sobre los ocho signos se obtiene $\operatorname{tr}((PP^\top)^{-1})\ge3$ por Cauchy–Schwarz y $\operatorname{tr}(PP^\top)=3$.

### Dos contactos prohibidos

En $s=d$ las lecturas ideales $z=Nx$ pertenecen a $[-L,U]^4$. Llamaremos superior al extremo $U$ e inferior a $-L$. Incluso con $\|x\|\le R$,

- dos sondas de una arista negativa no pueden alcanzar o superar ambas $U$, porque $\|x\|^2\ge 2U^2/(1+g_{ij})>R^2$ al sumar las proyecciones,
- en una arista positiva, una lectura $\ge U$ y otra $\le-L$ exigirían $\|x\|^2\ge 2/(1-g_{ij})>R^2$ al restarlas.

Además dos parejas disjuntas no pueden tener ambas $|g_{ij}|\ge1/3$. En $s=0$ orientamos los ejes de cada pareja para hacer positivo su producto y elegimos un unitario perpendicular a las dos sumas. Su proyección absoluta en cada eje es a lo sumo $\sqrt{(1-1/3)/2}=1/\sqrt3$. Escalarlo por $\sqrt3$ contradice la hipótesis. Este cambio de signos se limita a $s=0$.

## 2. La dependencia lineal impone una orientación

La imagen de $N$ es un hiperplano. Si contiene al vector de unos, $z=U\mathbf1$ es factible y prohíbe toda arista negativa. Un triángulo positivo con un cuarto vértice conectado contiene dos aristas positivas disjuntas, ya excluidas. Por tanto existe $w$ único con

$$
N^\top w=0,\qquad \sum_i w_i=1,\qquad
z\in\operatorname{im}N\ \Longleftrightarrow\ w\cdot z=0.
$$

Los pesos pueden ser negativos. En $s=d$, fijar $y_i=z_i-d$ e $y_j=z_j-d$ en dos signos deja como condición de factibilidad
$|d+w_i y_i+w_j y_j|\le S$, con $S=|w_k|+|w_l|$ para la pareja restante.

**Arista negativa.** Como $(+,+)$ está prohibido, $|d+w_i+w_j|>S$. La rama negativa es imposible pues $S\ge w_k+w_l=1-w_i-w_j$. Luego

$$
w_i+w_j>L/2.
$$

**Arista positiva.** Ambos signos opuestos están prohibidos. Así $|w_i-w_j|>S+d$ o $|w_i-w_j|+S<d$. La segunda rama daría $w_i+w_j\ge1-S>L$, con ambos pesos positivos. La norma de $w_i n_i+w_j n_j$ sería al menos $(w_i+w_j)\sqrt{(1+g_{ij})/2}>L\sqrt3/2>d>S$, imposible al compensarla con las otras dos sondas.

Ordenando $w_i>w_j$ resulta $w_i-w_j>S+d$. Usando $S\ge\pm(w_k+w_l)$ se obtiene $w_i>U/2$ y $w_j<L/2$. Además $2(w_j+w_k)=1-(w_i-w_j)+(w_k-w_l)<L$, y análogamente con $l$. **El extremo bajo de una arista positiva no admite aristas negativas.** El grafo positivo es bipartito entre extremos altos y bajos, sin dos aristas disjuntas. Si tiene aristas, todas comparten un centro.

## 3. Exclusión de las aristas positivas

Primero excluimos tres aristas positivas con centro común $n_0$. Las tres hojas tienen entre sí $|g|<1/3$ por la prueba de parejas disjuntas. La matriz $P$ de columnas iguales a las hojas es invertible por dominancia diagonal estricta de $P^\top P$. Cada uno de los seis vértices mixtos $P^\top x=d\mathbf1+v$, con $v$ de ambos signos, satisface también la banda del centro. Si excediera $U$, tomaríamos una hoja con signo negativo y uniríamos $x$ con $-L n_i$. El segmento conserva las bandas de las hojas y el límite inferior de esa hoja, ya que $U/3<L$. Al cruzar $U$ en el centro produciría un contacto opuesto prohibido. Para una violación inferior se usa $U n_i$ con una hoja positiva.

Las semidiferencias para $v,-v$ son $P^{-\top}v$. Tomando los tres signos de las columnas de $J-2I$, con $J$ la matriz de unos de orden tres, sea $X=P^{-\top}(J-2I)$. Como $Q=2J/3-I$ es ortogonal, $5=\langle PQ,X\rangle_F\le3\max_j\|X_j\|$. Se alcanza una norma al menos $5/3>R$, contradicción. Es la adaptación del argumento del 007.

Para una o dos aristas positivas usamos la sección de un polo $j$ en $s=d$, $x=Un_j+y$, $y\perp n_j$, $\|y\|=b=\sqrt{R^2-U^2}$. **El círculo debe cubrirse** por los arcos donde alguna otra lectura es $\ge U$ (arco superior) o $\le-L$ (inferior). Un punto fuera de todos ellos ya sería factible con norma $R$. Para altura $h=g_{ji}$ y dirección horizontal $e_i$ los límites son

$$
-q(h)\le e_i\cdot y\le p(h),\qquad
p(h)=U(1-h)/\sqrt{1-h^2},\quad q(h)=(L+Uh)/\sqrt{1-h^2}.
$$

Solo tomaremos polos con alturas $\ge-1/5$. Ambos límites $p,q$ son positivos y todo arco no vacío mide menos de $\pi$. Los dos arcos de una sonda son disjuntos. Si $h>1/2$, hay únicamente un arco superior, no vacío, pues $p(h)<U/\sqrt3<b$ y el inferior está prohibido por el contacto opuesto. Dos arcos superiores de sondas unidas por arista negativa son disjuntos.

**Regla de redundancia.** En un recubrimiento finito por arcos cerrados de longitud menor que $\pi$, un arco que solo puede tocar un único arco distinto es prescindible. Sus dos extremos deben estar cubiertos por ese vecino, por cerradura y aproximación desde el exterior. El arco corto entre los dos extremos queda contenido en el vecino. El argumento incluye un arco puntual.

- **Dos aristas positivas.** Si comparten el extremo alto, los dos bajos tienen grado uno y no puede haber triángulo. Si comparten el bajo $j$, llamemos $i,k$ a los altos y $l$ al cuarto. El triángulo exige la arista negativa $ik$ y la ausencia de aislados exige, tras permutar, la negativa $il$. En el polo $j$ los arcos superiores de $i,k$ son disjuntos. El de $i$ solo podría tocar el inferior de $l$, así que es prescindible. El complemento del arco de $k$ es conexo y mide más de $\pi$. No cabe en los dos arcos disjuntos de $l$.
- **Una arista positiva.** Sea $j$ el extremo bajo, $i$ el alto. Como $j$ es hoja, $i,k,l$ forman un triángulo negativo. En el polo $j$ los tres superiores son disjuntos entre sí. Los superiores de $k,l$ son prescindibles, cada uno solo puede tocar el inferior del otro. Quedan el superior de $i$ y los inferiores de $k,l$. El punto $-b e_i$ escapa a todos. En efecto, $g_{ik}-g_{ij}g_{jk}<0$ porque $g_{ik}<-1/5$, $g_{jk}\ge-1/5$ y $0<g_{ij}<1$. Luego $e_i\cdot e_k<0$ y la proyección de ese punto en $e_k$ es positiva. Lo mismo vale para $l$.

Así se agotan los casos con aristas positivas.

## 4. Particiones equilibradas y una cuerda demasiado corta

Ya solo hay aristas negativas. Las tres particiones en dos parejas dan vectores $v$ con dos signos positivos y dos negativos, salvo signo global. Diremos que una partición es accesible si $|w\cdot v|\le d$. En efecto, $z=v+s\mathbf1$ pertenece a la imagen tomando $s=-w\cdot v$ y se permite invertir simultáneamente $z,s$. Si la partición falla, exactamente una de las parejas tiene suma de pesos menor que $L/2$. Llamaremos ligera a esa pareja. Por la sección 2, es una no arista.

**Tres accesibles.** Sea $H$ la matriz de las tres columnas de signos. Se cumple $H^\top H=4I$ y $H^\top\mathbf1=0$. Las filas $b_j^\top$ de $H^\top N/4$ cumplen $\sum_j\|b_j\|^2\le\|N\|_F^2/4=1$ porque $H/2$ tiene columnas ortonormales. Cada columna accesible proporciona $x_j$ con $b_j\cdot x_j=1$ y $\|x_j\|<\sqrt3$, de modo que cada sumando sería mayor que $1/3$. Imposible.

**Dos accesibles.** Llamemos $12$ a la pareja ligera de la partición que falta. La recta de contactos $z_1=z_2=U$ tiene puntos factibles. En efecto, para $a_0=w_1+w_2<L/2$ podemos tomar $z_3=z_4=-Ua_0/(1-a_0)\in(-L,U)$, que satisface la dependencia. Escribamos

$$
a=(n_1+n_2)/2,\quad p=(n_1-n_2)/2,\qquad
c=(n_3+n_4)/2,\quad q=(n_3-n_4)/2.
$$

En esa recta $a\cdot x=U$, $p\cdot x=0$, y la factibilidad implica $\|a\|\ge U/R$. Las dos particiones accesibles producen puntos $x_+,x_-$ con $p\cdot x_\pm=1$ y $q\cdot x_\pm=\pm1$, eligiendo el signo global y admitiendo $s$ con signo. Aplicar el paralelogramo a su semisuma y semidiferencia da

$$
\frac1{\|p\|^2}+\frac1{\|q\|^2}
\le\frac{\|x_+\|^2+\|x_-\|^2}2<3.
$$

Como $\|p\|^2=1-\|a\|^2$, resulta

$$
1/2<\|p\|^2\le1-U^2/R^2<523/1000,\qquad
\|q\|^2>1/(3-1000/523),\quad \|c\|<29/100.
$$

Todo el segmento factible de la recta queda en la bola de radio $R$. Su distancia al origen es al menos $U/\|a\|>\sqrt2 U$, de modo que su longitud es menor que $2\sqrt{R^2-2U^2}<0{,}70$. El segmento tiene interior relativo por la elección estricta de $z_3,z_4$, y es acotado por el rango. Cada extremo activa una de estas dos lecturas. La misma lectura no puede determinar ambos extremos, pues necesitaría variar $2$. Por tanto, tras intercambiar extremos, $z_3(x)$ y $z_4(x')$ alcanzan límites. Si los límites tuvieran signos distintos, desde el punto interior donde $z_3=z_4$ hasta los dos extremos se acumularía una variación de al menos $U+L=2$, midiendo una lectura en cada subsegmento. Ambas son funciones de Lipschitz de constante uno, de modo que la variación no puede superar la longitud total $0{,}70$. Es imposible.

Con límites del mismo signo se tendría

$$
2L\le |n_3\cdot x+n_4\cdot x'|
\le 2\|c\|R+\|x-x'\| < 2(0{,}29R+0{,}35)<2L.
$$

Esta contradicción descarta dos accesibles.

## 5. Los últimos patrones

**Una accesible.** Las dos parejas ligeras se cortan porque proceden de particiones distintas. Llámense $ji,jk$, con $l$ el índice restante. Como no hay aislados, $jl$ es arista y el triángulo debe ser $ikl$. En particular
$w_i+w_k\in[L/2,U/2]$ y $w_l+w_i,w_l+w_k>U/2$. Así $w_l>0$ al sumar las dos últimas desigualdades y usar la primera.

También $w_k>0$. De lo contrario $w_i>0$ y $w_j<0$ por $w_j+w_i<L/2$. Tomar producto con $n_k$ en la dependencia da

$$
0=w_jg_{jk}+w_i g_{ik}+w_k+w_lg_{lk}
< -w_j/5-(w_i+w_l)/5+w_k=(-1+6w_k)/5<0.
$$

Por simetría $w_i>0$, y por tanto ambos son menores que $U/2$.

En $s=d$ fijemos $z_j=z_i=U$, $z_k=-L$. La coordenada restante satisface $w_l y_l=-d-w_j-w_i+w_k$ con $y_l=z_l-d$. Las dos cotas $-w_l\le w_l y_l\le w_l$ equivalen a $2(w_j+w_i)\le L$ y $2w_k\le U$, ya probadas. El punto es factible, y también lo es el obtenido al intercambiar $i,k$. Ambos puntos están en el disco $n_j\cdot x=U$, $\|x\|\le R$, de diámetro $2\sqrt{R^2-U^2}<\sqrt6$. Sin embargo, su diferencia tiene producto $4$ con $n_i-n_k$, de norma a lo sumo $\sqrt{8/3}$ si $g_{ik}\ge-1/3$. Esta última desigualdad se sigue de la prueba de dos parejas disjuntas porque $jl$ es una arista de hoja y el [lema del 007](../007/README.md) da $|g_{jl}|>81/200$ bajo $K_N<\sqrt3<T$. La distancia sería al menos $\sqrt6$, contradicción.

**Ninguna accesible.** Las tres parejas ligeras se cortan dos a dos. Son una estrella o un triángulo. Como son no aristas, en el primer caso dejan un vértice aislado y en el segundo solo queda una subestrella sin triángulo. Ambos contradicen las hipótesis. Queda demostrado $K_N(d_0)\ge\sqrt3$ para los 19 patrones. $\square$

## 6. Óptimo global y cambio de diseño

Para $d_0\le d\le1/6$ sea $U_d=1+d$ y definamos

$$
M(d)=d+\sqrt{U_d^2+\min_{-1<h<1}\frac{4(1/3+(d-U_dh)^2)}{1-h^2}}.
$$

La altura minimizadora se da en el [ensayo 006](../006/README.md). El resultado global es

$$
\boxed{\min_N K_N(d)=
\begin{cases}
\min\{M(d),\sqrt3\},&7/60\le d\le1/6,\\
\sqrt3,&1/6\le d\le(3-\sqrt3)/4.
\end{cases}}
$$

En efecto, $K_N$ es no decreciente en $d$ para cada diseño. En $d_0$ los grafos sin aislados se descomponen en 19 bosques del [007](../007/README.md), tres ciclos sin diagonales del [informe de Dot](../../reportes/2026-12-27-cuatro-sondas-ciclo-sin-diagonales.md) y los 19 casos anteriores. Todos dan al menos $\sqrt3$, cota que persiste al aumentar $d$. Los 23 grafos con aislado dan al menos $M(d)$ por el 006 hasta $1/6$. El trío regular con polo alcanza $M(d)$ y el tetraedro alcanza $\sqrt3$ hasta $(3-\sqrt3)/4$ por el 005. En $1/6$ ya se tiene $M(1/6)>\sqrt3$, así que la monotonía basta para el último tramo.

El cruce único $M(d_*)=\sqrt3$ se sitúa numéricamente entre $0{,}11978670$ y $0{,}11978671$. La prueba de monotonía estricta de $M$ está en el 005. En $7/60$ la igualdad del 006 caracteriza al óptimo salvo rotación y permutación. No se afirma unicidad del tetraedro en toda su región.

## 7. Refutación, evidencia y método

**Control negativo.** Cambiar el signo de una sola sonda del tetraedro mantiene $K_N(0)=\sqrt3$, pero en $7/60$ eleva $K_N$ a $1{,}8604652\ldots$. Tratar todas las orientaciones como equivalentes perdería la información necesaria para la sección 2.

**Cálculo independiente.** Se intersectan ternas de planos de bandas activas, se escribe $x=x_0+s v$ y se recorta el intervalo de $s$ con la cuarta banda. La función $s+\|x_0+sv\|$ es convexa, por lo que basta evaluar los dos extremos. Toda sección de rango tres tiene un máximo en algún vértice. Las fracciones del CSV certifican un testigo por diseño. Las últimas cifras decimales son orientativas. Se verifican 38 cuaternas racionales de los 19 patrones, dos por patrón. Otras 19 se reservan para contrastar con la enumeración 4D del 006. La muestra se selecciona por grafo sin filtrar por $K$. Se comprueban también el tetraedro, perturbaciones cercanas, el control del informe de Dot y las constantes racionales de la prueba. La conclusión universal depende de las demostraciones, no del muestreo.

Desde la raíz del proyecto, con Python 3 y biblioteca estándar,

```sh
python3 -B ensayos/008/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

**Decisión.** Separar las parejas por signo y pasar de seis productos escalares a una dependencia lineal permitió descartar familias enteras. La condición de rango por sí sola dejaba abierta la factibilidad de las lecturas. La comparación de cuerdas controla esa dificultad.

**Pregunta 009.** ¿Se extiende el óptimo del trío con polo a $0<d<7/60$? La monotonía usada hacia la derecha no da la cota hacia la izquierda. Compararé las desigualdades de contacto con el radio variable $M(d)-d$ y buscaré primero dónde dejan de excluir a una pareja de signos.

**Alcance y antecedentes.** El margen depende de la métrica hermítica auxiliar. La información de $G$ pierde la acción unitaria izquierda en $A-B$. Se excluyen autovalores mínimos estrictamente entre cero y $\gamma$. La optimalidad se refiere a cuatro sondas fijas con errores absolutos acotados. No demuestra una afirmación de geometría curva ni resuelve el problema googly.

1. J. Řeháček, B.-G. Englert y D. Kaszlikowski, [Minimal qubit tomography](https://arxiv.org/pdf/quant-ph/0405084#page=2), ecuaciones (2.5)–(2.8). Precedente de la geometría tetraédrica, con otra pérdida.
2. A. Bondarenko, A. Prymak y D. Radchenko, [Spherical coverings and X-raying convex bodies of constant width](https://arxiv.org/pdf/2011.06398#page=4), lema 2. Precedente para radios de recubrimiento y polares centrados.
3. Dot Jaguarcito, [Cuatro sondas y ciclo sin diagonales](../../reportes/2026-12-27-cuatro-sondas-ciclo-sin-diagonales.md), 27 de diciembre de 2026. Se conserva su prueba y se verifica el ejemplo por separado.

La clasificación de los triángulos y el corolario global son derivaciones de este ciclo. La prioridad bibliográfica no se ha establecido.
