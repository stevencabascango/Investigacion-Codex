# 2026-12-30 · Penrose–Ward: parte polar para cualquier tipo de salto central de grado cero

Fecha: 30 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito a la pregunta de factorización dejada en el [informe de rango tres](2026-12-30-ward-rango-tres.md). No ocupa un número de ensayo.

## Teorema local

Sea \(E\) un fibrado holomorfo de rango \(r\), con determinante trivial, en una vecindad twistorial de una recta central \(L_0\) de la carta plana compleja. Supongamos que \(E|_L\) es trivial para la recta genérica próxima. Escribamos su tipo central
\[
E|_{L_0}=\bigoplus_{i=1}^r\mathcal O(k_i),\qquad \sum_i k_i=0,
\]
sin restringir el valor absoluto de los \(k_i\). Sea \(\tau_E\) un determinante de cohomología local de \(E|_L(-1)\), con la convención de ceros y multiplicidades del [ensayo 011](../ensayos/011/README.md).

Con \(\mathcal D=\partial_a\partial_d-\partial_b\partial_c\) y el escalar \(P_E\) definido por \(\operatorname{tr}(F_E\wedge F_E)=P_E\,da\wedge db\wedge dc\wedge dd\) en el abierto de líneas triviales,
\[
\boxed{P_E-2\mathcal D^2\log\tau_E
\quad\text{admite una prolongación holomorfa alrededor de }L_0.}
\]
Aquí solo se deriva el logaritmo donde el determinante no se anula. La identidad de partes polares vale sin hipótesis de divisor liso, multiplicidad uno o conormal no característica. No determina canónicamente la parte regular, no prolonga necesariamente la conexión y no se afirma una fórmula curva o gravitatoria.

La dificultad que quedaba abierta después del informe anterior era que un fondo intermedio puede poseer un \(H^1(B|_{L_0})\) no nulo. Se resuelve construyendo **dos complejos de cohomología con el mismo dominio y las mismas filas de polos auxiliares**. El determinante de Darboux es un cociente meromorfo de determinantes, no necesariamente un factor holomorfo nuevo.

## 1. Una reducción elemental del tipo central

Si hay grados no nulos, escogemos uno positivo \(k_+>0\) y otro negativo \(k_-<0\). Fijamos dos nodos espectrales distintos, que por un cambio de coordenadas del 011 podemos poner en \(0,\infty\). En \(E(1)\) tomamos dos cocientes en las superficies espectrales: el sumando de grado \(k_++1\) se proyecta en ambos nodos, el de grado \(k_-+1\) en ninguno y cada otro sumando en exactamente uno. Por ejemplo, los rangos de cociente pueden ser \(1,r-1\).

Se prolongan holomórficamente los cocientes centrales en las superficies mediante trivializaciones locales. Su núcleo simultáneo \(B\) es localmente libre: en cada superficie la inclusión tiene una matriz diagonal local con algunas entradas \(z-z_i\) y las demás uno (usando coordenadas en la segunda carta para infinito). El determinante es trivial, porque \(\det E(1)=\det E\otimes\mathcal O(r)\) y la suma de los rangos de cociente es \(r\), a cuenta de los dos divisores espectrales.

Sobre \(L_0\), los grados del núcleo son
\[
k_+\longmapsto k_+-1,\qquad k_-\longmapsto k_-+1,
\qquad k_i\longmapsto k_i\text{ para los demás}.
\]
El entero \(N=\sum_{k_i>0}k_i\) disminuye exactamente en uno.

**Control de genericidad.** Podemos escoger los cocientes de modo que \(B\) sea genéricamente trivial, como en la sección 5 del informe anterior, sin importar el tamaño de \(k_-\). Elegimos una recta \(L_*\) arbitrariamente próxima en el abierto E-trivial, con puntos de incidencia en ambas superficies distintos de los centrales. En ella la sucesión para \(B(-1)\) da \(H^0(B|_{L_*}(-1))\) como el núcleo del mapa desde \(H^0(E|_{L_*})\) a los dos cocientes. Los pares de cocientes de rangos complementarios para los que este mapa es invertible forman un abierto denso: existe tal par al elegir núcleos complementarios en el marco de \(E|_{L_*}\). Podemos alcanzarlo por perturbaciones arbitrariamente pequeñas en \(L_*\). Interpolamos cada perturbación en la carta local de su superficie mediante una función holomorfa que sea cero en el punto central y uno en el punto de \(L_*\). Se puede conservar el rango máximo reduciendo la vecindad y tomando las perturbaciones suficientemente pequeñas. Entonces \(H^0(B|_{L_*}(-1))=0\); grado cero implica trivialidad allí, y la condición es abierta y genérica cerca de \(L_0\). De esta manera el abierto común de trivialidad de \(E,B\) es denso.

Multiplicar por la sección del divisor de los dos nodos invierte la modificación:
\[
0\longrightarrow E(-1)\longrightarrow B\longrightarrow Q\longrightarrow0.
\]
Aquí \(Q\) está soportado en los nodos, con fibras \(B_0/S_0\) y \(B_\infty/S_\infty\), donde los subespacios imagen \(S_0,S_\infty\) tienen rangos complementarios. Es una sucesión de fibrados y cocientes soportados en superficies twistoriales; al restringir a cada recta se conserva la exactitud porque las intersecciones con los nodos son transversales.

## 2. Comparación de los complejos incluso cuando salta el fondo

Trabajamos sobre una pequeña vecindad de parámetros \(M\). Las rectas en la carta plana forman la familia \(\pi:M\times\mathbb P^1\to M\); los fibrados de que hablamos se entienden pullbacks por la incidencia cuando se usan en esa familia.

Fijemos un tercer valor espectral \(s\) distinto de los nodos. Elegimos un divisor espectral auxiliar \(A\), de grado \(m\) suficientemente grande, con puntos distintos de \(0,\infty,s\). Entonces \(H^1(B(A)|_L)=0\) para todas las rectas de una vecindad del centro: basta elegir \(m\) grande para el tipo central y aplicar semicontinuidad. Sean
\[
W=\pi_* B(A),\quad R=\pi_*(B(A)/B),\quad V=B_s,\quad Z=\pi_*Q.
\]
Por cambio de base son fibrados de rangos \(r(m+1),rm,r,r\), respectivamente. La última afirmación para los cocientes se debe a su soporte en las secciones espectrales fijas.

Como \(A\) está separado de los nodos y de \(s\), tenemos dos sucesiones exactas con el mismo término medio:
\[
\begin{array}{rcl}
0\to B(-s)&\to B(A)&\to (B(A)/B)\oplus B_s\to0,\\
0\to E(-1)&\to B(A)&\to (B(A)/B)\oplus Q\to0.
\end{array}
\]
En la primera, \(B(-s)\cong B(-1)\), porque se resta un punto espectral; en la segunda usamos la inclusión de la sección 1. La separación de los soportes justifica la suma directa de los cocientes: cerca de \(A\) la inclusión relevante es la de \(B\), y cerca de cada nodo o \(s\) el fibrado \(B(A)\) se identifica con \(B\) por la propia inclusión local.

Puesto que \(B(A)\) no tiene \(H^1\) en ninguna fibra, estas sucesiones dan **presentaciones holomorfas cuadradas** en toda la vecindad:
\[
T_B=\binom{R_A}{e_s}:W\longrightarrow R\oplus V,\qquad
T_E=\binom{R_A}{e_Q}:W\longrightarrow R\oplus Z .
\]
Aquí \(R_A\) toma las partes de polo en \(A\), \(e_s\) la evaluación en \(s\), \(e_Q\) los dos cocientes en los nodos. El núcleo y el conúcleo de cada matriz calculan \(H^0,H^1\) del correspondiente fibrado torcido por \(-1\). En particular \(\det T_B\) y \(\det T_E\) son generadores del ideal de Fitting de orden cero de los haces de cohomología superiores. Son los determinantes \(\tau_B,\tau_E\), con sus multiplicidades, hasta holomorfas unidades. Esta construcción no requiere \(H^1(B|_{L_0})=0\).

En el abierto B-trivial, \(R_A:W\to R\) es sobreyectivo y su núcleo es \(H^0(B|_L)\). Además \(e_s|_{\ker R_A}:\ker R_A\to V\) es invertible. Cancelando el mismo bloque de filas \(R_A\) en ambos determinantes, obtenemos
\[
\frac{\det T_E}{\det T_B}=\det\big(e_Q|_{\ker R_A}\,(e_s|_{\ker R_A})^{-1}\big)
\]
en marcos compatibles de \(R,V,Z,W\); signos constantes se pueden incorporar a una unidad. Esta es una eliminación por bloques (o complemento de Schur) en el abierto regular. El cociente de la izquierda, no necesariamente holomorfo, es el que conserva las multiplicidades de ambos saltos. Las matrices que definen numerador y denominador sí son holomorfas sobre toda la vecindad.

## 3. Por qué la unidad de la comparación no adquiere polos

En el abierto B-trivial usemos el marco común de secciones determinado por la evaluación en \(s\), con determinante uno. Podemos hacer esto eligiendo previamente un marco holomorfo de \(B_s\) adaptado a la trivialización de \(\det B\); el determinante de la extensión por secciones es uno en toda la recta, porque es constante espectralmente. Este marco es de Ward y la conexión de fondo en él tiene traza cero.

Los subespacios \(S_0,S_\infty\) provienen de las dos superficies twistoriales. Sus marcos holomorfos \(\theta,\phi\), escritos en el marco común, son horizontales respectivamente en \(z=0,\infty\). Denotemos \(j=\det(\theta,\phi)\). En ese mismo marco, el mapa \(e_Q(e_s)^{-1}\) de la sección 2 es exactamente el mapa de los dos cocientes. Su determinante es
\[
u\,j
\]
donde \(u\) es holomorfa e invertible **también sobre el divisor del fondo**. Para justificar esta última afirmación, completamos los marcos de \(S_0,S_\infty\) a marcos de las fibras en sus respectivos nodos, eligiendo los complementos para inducir las bases de cociente. Cada determinante de completación, medido con la trivialización holomorfa de \(\det B\), es una unidad en todo \(M\). En el marco común de determinante uno, sus determinantes son exactamente esas mismas unidades. El cálculo elemental de la sección 3 del informe de rango tres (o las contracciones de los productos exteriores de los dos bloques contra la forma de volumen) compara el determinante de los cocientes con \(j\) usando únicamente dichas unidades. No usa determinantes de un marco de secciones que pueda degenerar.

Juntando las dos comparaciones, y absorbiendo los cambios de bases en la unidad, queda en el abierto común:
\[
\boxed{\tau_E=u\,\tau_B\,j.}
\]
Éste es el dato que faltaba para la iteración general. Se trata de una igualdad meromorfa con una unidad que sí se extiende, y por tanto da las multiplicidades correctas. Una comparación del conjunto reducido de ceros no bastaría.

## 4. Inducción y control del denominador

El lema matricial demostrado en el informe de rango tres, para tamaños complementarios arbitrarios, aplica en el abierto común de trivialidad, aun cuando fuera de ese abierto el fondo salte. Da \(P_E-P_B=2\mathcal D^2\log j\). En consecuencia,
\[
P_E-2\mathcal D^2\log\tau_E
=P_B-2\mathcal D^2\log\tau_B-2\mathcal D^2\log u.
\]
Cuando \(N=0\) el tipo central es trivial, así que el fondo es regular sobre una vecindad y su determinante de cohomología es unidad. Si \(N>0\), la modificación de la sección 1 reduce \(N\) en uno; el resto del fondo se prolonga por hipótesis inductiva y la última derivada es holomorfa por ser \(u\) unidad. Esto concluye la inducción para todo tipo central de grado cero.

**Control negativo de la hipótesis de un factor holomorfo.** En una familia de extensiones sobre \(\mathbb P^1\),
\[
0\to\mathcal O(-2)\to E\to\mathcal O(2)\to0
\]
parametrizada por \((a,b,c)\) mediante la dualidad de Serre \(H^1(\mathcal O(-4))=H^0(\mathcal O(2))^*\), estos parámetros son los valores de la clase en \(u^2,uv,v^2\), con \(u,v\) coordenadas homogéneas de la recta. El mapa de conexión para \(E(-1)\), bajo las bases duales, tiene matriz
\[
\begin{pmatrix}a&b\\b&c\end{pmatrix},\qquad \tau_E=ac-b^2.
\]
Elegir los dos cocientes sobre el sumando positivo en las raíces de \(uv\) equivale a tomar la extensión inducida de \(\mathcal O(1)\) por \(\mathcal O(-1)\): se restringe el cociente \(\mathcal O(3)\) de \(E(1)\) a \(\mathcal O(1)\) multiplicando por \(uv\). Su clase, dual de \(H^0(\mathcal O)=\mathbb C\), es el valor \(b\). Por tanto \(\tau_B=b\). El complemento de Schur por el pivote \(b\) de la primera matriz es \(b-ac/b\) (tras intercambiar columnas); hasta signo equivale a
\[
\tau_E/\tau_B=(ac-b^2)/b.
\]
Si \(b=0,ac\ne0\), el numerador no se anula y el cociente tiene un polo genuino. Por eso no se puede sustituir \(\tau_B j\) por un nuevo factor holomorfo \(j\). Esta familia de \(\mathbb P^1\) es un control de cohomología y multiplicidades, no una prueba adicional de curvatura en un modelo twistorial completo.

## 5. Aprendizaje y frontera

La identidad de trazas de un paso era suficiente para todos los tamaños de bloques. Lo que impedía iterarla no era una dificultad no conmutativa adicional, sino la pérdida de información del determinante al atravesar un fondo intermedio con cohomología superior. Añadir un divisor de polos auxiliar a ambos complejos permitió cancelar el mismo bloque y conservar numerador y denominador con multiplicidades. No fue necesario añadir ejemplos de transversales ni aumentar el orden de cálculo.

La conclusión tiene hipótesis precisas: fibrado holomorfo de determinante trivial, rectas de la carta **plana compleja**, y trivialidad genérica cercana. No incluye haces singulares, realidad específica, espacios twistoriales curvos con un operador \(\mathcal D\) no justificado, ni el problema de Googly. El próximo test de transferencia debe examinar qué estructura diferencial reemplaza al operador plano en una geometría twistorial curva; la factorización algebraica de cohomología no basta para esa extensión.

Referencias de método: [ensayo 011](../ensayos/011/README.md), [demostración de bloques y ejemplo no reducible de rango tres](2026-12-30-ward-rango-tres.md), [Stacks Project, determinantes de complejos perfectos](https://stacks.math.columbia.edu/tag/0FJI) y el [ideal de Fitting de una presentación](https://stacks.math.columbia.edu/tag/07Z6). No se reivindica prioridad bibliográfica.
