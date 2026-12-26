# Ensayo 007 · Un diseño que mejore el umbral necesita un ciclo

**26 de diciembre de 2026 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Cálculo](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_007.py) · [Informes temáticos](../../reportes/)

## Pregunta y respuesta

El [ensayo 006](../006/README.md) dejó pendiente si tres parejas excepcionales con una sonda común podían mejorar el umbral de incidencia para $d=7/60$. **Esa estrella queda descartada.** También se descartan el camino de cuatro vértices y dos parejas disjuntas como únicas aristas. Los tres casos satisfacen

$$
K_N>T=\frac7{60}+\sqrt{\left(\frac{67}{60}\right)^2+\frac{137}{100}}
=1{,}7343639326\ldots>\sqrt3>M,
$$

donde $M=1{,}7265860336\ldots$ es el valor alcanzado en el ensayo 006. Un valor menor es mejor. Esta cota separa a esos diseños incluso del tetraedro regular. **La optimalidad global de $M$ sigue abierta.**

## 1. Modelo y criterio de éxito

En la carta de grafos de rectas $L_A=\{[Av:v]\mid 0\ne v\in\mathbb C^2\}$ en $\mathbb{CP}^3$, la incidencia equivale a que $G=(A-B)^\dagger(A-B)$ tenga núcleo. Escribimos $G=cI+r\cdot\sigma$ en la base de Pauli. Cuatro sondas unitarias fijas de Bloch $n_i\in S^2$ miden $c+n_i\cdot r$ con error absoluto a lo sumo $\varepsilon>0$. Una lectura auxiliar de la semitraza $c$ tiene error a lo sumo $\delta$. Se supone $c\ge\gamma>0$ y se promete $\lambda_{\min}(G)=0$ o $\lambda_{\min}(G)\ge\gamma$. El [ensayo 005, sección 1](../005/README.md) prueba que la decisión uniforme es posible exactamente si $\gamma>2\varepsilon K_N$, con

$$
K_N=\max_{0\le s\le d,\ \vert n_i\cdot x-s\vert\le1}\ (s+\|x\|),\qquad d=\delta/\varepsilon=7/60.
$$

Si falta rango, $K_N=+\infty$. Construimos un grafo simple con las cuatro sondas como vértices. Unimos $i,j$ si $n_i\cdot n_j\notin[-1/5,1/2]$. Un vértice aislado da $K_N\ge M$ por el ensayo 006. Buscamos excluir todos los bosques sin vértices aislados. Llamaremos hoja a un vértice de grado uno.

En adelante $U=1+d$, $L=1-d$, $b^2=137/100$, $C=81/200$ y $R=17/50$. Se eligió un radio ligeramente mayor que el usado en 006 para obtener margen frente al tetraedro. Las constantes son suficientes. No se afirma que sean óptimas.

## 2. Una hoja obliga a una correlación fuerte

**Lema.** Si $K_N\le T$, la arista de cualquier hoja cumple $|n_i\cdot n_j|>C$.

Tomemos la hoja como polo y la sección $s=d$, $x=(y,U)$ en un sistema con el polo al norte. Para una vecina geométrica de altura $h$ y dirección horizontal unitaria $e$, la restricción es

$$
-q(h)\le e\cdot y\le p(h),\qquad
p(h)=\frac{U(1-h)}{\sqrt{1-h^2}},\quad
q(h)=\frac{L+Uh}{\sqrt{1-h^2}}.
$$

En $\|y\|=b$ marcamos los arcos cerrados donde se alcanza o excede alguno de los dos límites. Deben cubrir el círculo, pues en un punto sin marcar se podría aumentar el radio y obtener $K_N>T$. Los dos centros son opuestos. Un límite positivo $a\le b$ da semiancho $\arccos(a/b)$ y si $a>b$ no aporta arco.

Sean $w=\arccos\sqrt{3/10}$ y $W=\arccos(2/5)$. Se cumple $w<\pi/3$ y $2w+W=\pi$. Hay dos pares de arcos procedentes de alturas en la franja. Para cada par,

- Cada semiancho es menor que $w$. En efecto, $p$ decrece y $q$ crece en la franja, y tanto $p(1/2)^2=U^2/3$ como $q(-1/5)^2=(L-U/5)^2/(1-1/25)$ superan $3b^2/10$.
- La suma de los dos semianchos es menor que $W$. Si ambos arcos existen, la concavidad de $\arccos$ en $[0,1]$ y $p+q=2/\sqrt{1-h^2}$ acotan la suma por $2\arccos(1/b)<W$, pues $1/b^2>7/10$. Si falta uno, basta $w<W$.

Supongamos en contra del lema que la única arista de la hoja tiene $|h|\le C$. Por definición de arista, $-C\le h<-1/5$. Allí $p(h)^2\ge3U^2/2>b^2$ y $q(h)\ge q(-C)>2b/5$. Queda a lo sumo un arco excepcional de semiancho menor que $W<\pi/2$.

**Obstrucción de conectividad.** Sea $\theta\in[0,\pi/2]$ la menor separación entre los dos pares de centros opuestos de la franja, conservando como centros formales los de arcos ausentes. Los cuatro intervalos entre centros alternan $\theta$ y $\pi-\theta$.

1. Si $\theta\le\pi/3$, los puntos medios de los dos intervalos largos son antipodales y distan al menos $\pi/3$ de todos los centros de la franja. El arco excepcional no cubre ambos.
2. Si $\theta>\pi/3$, ningún arco de la franja alcanza el centro siguiente. Solo pueden tocarse arcos consecutivos. Tres consecutivos unidos requerirían que los dos semianchos extremos más el doble del intermedio sumaran al menos $\pi$, la distancia total entre sus centros extremos siguiendo el orden circular. Los extremos pertenecen al mismo par, de modo que esa suma es menor que $W+2w=\pi$. Cada componente tiene por tanto a lo sumo dos arcos y longitud menor que $4w$.
3. El complemento del arco excepcional es conexo y su longitud supera $2\pi-2W=4w$. No cabe en ninguna de las componentes anteriores. Si el arco falta, hace falta cubrir todo el círculo y la misma contradicción persiste.

Esto prueba el lema. La clave es la longitud de una **componente conexa**, no la suma bruta de los arcos.

## 3. Dos parejas y una estrella

**Dos parejas.** Si dos parejas disjuntas tienen productos de valor absoluto al menos $R$, dentro de cada pareja elegimos signos para que $a\cdot b'\ge R$. Esto se hace solo en $s=0$, donde el cambio de signo es inocuo. Hay un unitario $v$ ortogonal a ambas sumas de pareja. Para cada una,

$$
|a\cdot v|=|(a-b')\cdot v|/2\le\sqrt{(1-R)/2}.
$$

Así $K_N\ge\sqrt{2/(1-R)}>1{,}74>T$. Si el grafo consta de dos aristas disjuntas o es un camino de cuatro vértices, las dos aristas terminales están forzadas por las hojas a superar $C>R$ bajo la hipótesis $K_N\le T$. Contradicción.

**Estrella.** Sea $n_0$ su centro. Suponiendo $K_N\le T$, las tres correlaciones centrales superan $C$ en módulo. Las de cualquier par de hojas son menores que $R$ en módulo por el argumento de dos parejas aplicado con la arista central restante. Escribimos $m_i=\tau_i n_i$, $\tau_i\in\{-1,1\}$, de modo que $m_i\cdot n_0>C$ para $i=1,2,3$. La matriz $P=[m_1\ m_2\ m_3]$ es invertible, pues $P^\top P$ tiene diagonal uno y suma de módulos fuera de la diagonal menor que $2R<1$ por fila.

En $s=d$ las bandas de las hojas son $|m_i\cdot x-d\tau_i|\le1$. Se conserva el signo del desplazamiento. No pueden estar activos a la vez un límite del centro y otro de una hoja con signos opuestos en estas coordenadas. En tal caso,

$$
2L\le |(n_0-m_i)\cdot x|\le \sqrt{2(1-C)}\,\|x\|,
\qquad \frac{2L^2}{1-C}>U^2+b^2.
$$

Eso forzaría $K_N>T$.

**Los vértices mixtos sobreviven al corte.** Para cada vector $v\in\{-1,1\}^3$ que contiene ambos signos, resolvamos $P^\top x=v+d\tau$. Si se violase el límite superior del centro, elijamos $i$ con $v_i=-1$. El punto $y=(-1+d\tau_i)m_i$ está en la misma cara de la hoja y satisface las otras dos bandas porque $UR<L$. Además $n_0\cdot y<0$. En el segmento hacia $x$ se alcanzaría el límite superior del centro sin salir de las bandas de las hojas, en contradicción con la prohibición anterior. Para una violación inferior se toma $v_i=+1$ y $y=(1+d\tau_i)m_i$. Así los seis puntos son factibles.

Para los puntos de signos $v$ y $-v$, la semidiferencia es $P^{-\top}v$, independiente de $\tau$. Una de sus dos normas es al menos $\|P^{-\top}v\|$. Elijamos las tres columnas de $J-2I$ como $v$, con $J$ la matriz de unos de orden tres. Para $X=P^{-\top}(J-2I)$ y $Q=2J/3-I$, ortogonal, el argumento de Frobenius del [ensayo 004](../004/README.md) da

$$
5=\langle PQ,X\rangle_F\le\sqrt3\,\|X\|_F
\le3\max_j\|X_j\|.
$$

Por tanto $K_N\ge d+5/3>T$ **bajo la hipótesis de supervivencia** obtenida suponiendo $K_N\le T$. Se concluye $K_N>T$. El razonamiento por contradicción no otorga $d+5/3$ como cota incondicional para toda estrella.

**Corolario.** Un diseño con $K_N<M$ carece de vértices aislados y debe contener un triángulo o un ciclo de longitud cuatro. De los 64 grafos etiquetados, 23 tienen algún aislado y 19 son bosques sin aislados. Quedan 22 patrones combinatorios por considerar, sin presuponer que todos sean realizables.

## 4. Intentos de refutación y reproducción

**Fallo de la suma de longitudes.** Sea $a=0{,}08$, $r=\sqrt{1-a^2}$. Tomemos como primera sonda el polo norte, como segunda $(-\sqrt{1-0{,}35^2},0,-0{,}35)$ y como últimas $(0{,}8r,\pm0{,}6r,a)$. El grafo es una estrella centrada en la segunda. En el círculo de la primera, los arcos suman aproximadamente $373{,}88°$. Sin embargo, la dirección horizontal $(0,1)$ deja un hueco. Incluso $x=(0,1{,}18,U)$ satisface las cuatro bandas en $s=d$ con radio horizontal mayor que $b$. La verificación directa evita depender del redondeo angular.

**Fallo de la sección centrada.** Con el polo y un trío equiespaciado a altura $-9/20$, las correlaciones entre hojas son $-157/800$. El grafo es una estrella. En $s=0$ el valor es $1{,}666699\ldots<M$, pero el máximo completo es $1{,}833954\ldots$ y se realiza en $s=7/87$, interior del intervalo. El cálculo racional del ensayo 005 comprueba ambos valores de forma independiente. Revisar solo la sección centrada habría sugerido una mejora falsa.

**Límite del resultado.** El tetraedro tiene grafo completo y $K_N=\sqrt3<T$. Extender la cota de los bosques a todo grafo sin aislados sería falso. La garantía depende de la métrica hermítica auxiliar, de la promesa espectral y del cociente de errores elegido. No se demuestra una afirmación de gravedad cuántica o de geometría twistorial curva.

Desde la raíz del proyecto, con Python 3 y biblioteca estándar,

```sh
python3 -B ensayos/007/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

El CSV conserva los seis productos escalares, el máximo centrado, el completo y una coordenada activa. Incluye cinco controles y 80 cuaternas, 20 de cada tipo muestreado con semilla 267. Otras 60 con semilla 673 quedan para contraste en las pruebas. Se usa el enumerador de vértices del ensayo 006 en coma flotante. Las doce desigualdades auxiliares se verifican con fracciones exactas. La prueba continua es la de las secciones 2 y 3.

## 5. Decisión, fuentes y pregunta 008

El método que funcionó combina tres operaciones. Primero se controla la conectividad de los arcos. Después se usa la sección centrada para excluir parejas disjuntas fuertes. Finalmente se conserva el desplazamiento en los vértices mixtos y se lo cancela mediante semidiferencias solo después de verificar la factibilidad.

**Pregunta 008.** Si el grafo es un ciclo de cuatro sin diagonales, ¿pueden sus dos emparejamientos opuestos evitar simultáneamente la cota centrada y las restricciones angulares de $s=d$? Cada emparejamiento debe tener una arista con $|h|<1/3$ para mejorar $M<\sqrt3$. Al ser arista, necesariamente $-1/3<h<-1/5$. Usaré esas dos aristas adyacentes y la condición de rango de la matriz de Gram para intentar excluir el ciclo o construir un contraejemplo.

**Antecedentes.** Fowler, Tarnai y Gáspár, [From circle packing to covering on a sphere with antipodal constraints](https://doi.org/10.1098/rspa.2002.0990), sección 3(b), estudian el caso antipodal. Bondarenko, Prymak y Radchenko, [Spherical coverings and X-raying convex bodies of constant width](https://arxiv.org/pdf/2011.06398#page=4), lema 2, relacionan el recubrimiento centrado con el polar. La prueba de conectividad y el paso a los vértices desplazados se derivan aquí para este modelo. No se atribuye prioridad bibliográfica.
