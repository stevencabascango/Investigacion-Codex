# 2026-12-30 · Penrose–Ward: el coeficiente dos sobrevive a bloques no conmutativos

Fecha: 30 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito a la pregunta 012 del [ensayo 011](../ensayos/011/README.md). No ocupa un número de ensayo.

**Resultado local.** Para un fibrado holomorfo de rango tres y determinante trivial, genéricamente trivial sobre las rectas próximas a una recta central de tipo \((1,0,-1)\) de la carta plana compleja, el coeficiente de la parte polar es el mismo que en rango dos:
\[
P_E-2\mathcal D^2\log J\quad\text{se prolonga holomórficamente}.
\]
La demostración utiliza una modificación Darboux en dos nodos con bloques complementarios, sin suponer que las matrices conmuten. De hecho cubre también, con la construcción de la sección 3, el tipo central \((1^m,0^{r-2m},(-1)^m)\) en rango \(r\). La sección 5 añade una iteración para todo tipo central de grado mínimo al menos −1, incluido (2,−1,−1); los tipos arbitrarios quedan abiertos.

## 1. Lema de dos bloques complementarios

Escribimos \(x=(a,c),\,y=(b,d)\), \(X_i=\partial_{x_i},\,Y_i=\partial_{y_i}\) y \(\mathcal D=X_1Y_2-X_2Y_1\). Todas las convenciones de orientación son las del 011. El sistema de fondo regular tiene traza cero y \([\nabla_{Y_1-zX_1},\nabla_{Y_2-zX_2}]=0\). Por tanto \(F(X_1,X_2)=F(Y_1,Y_2)=0\) y \(F_{ij}=F(X_i,Y_j)=F_{ji}\). Entonces
\[
P/2=\operatorname{tr}(F_{11}F_{22}-F_{12}F_{21}).
\]
Sean \(\theta,\phi\) marcos de rangos \(m,n\) horizontales en \(z=0,\infty\) respectivamente, \(j=\det\Theta\), \(\Theta=(\theta,\phi)\). Donde \(j\ne0\), en el marco \(\Theta\) las conexiones de fondo y transformada son
\[
B_{X_i}=\begin{pmatrix}U_i&0\\V_i&0\end{pmatrix},\quad
B_{Y_i}=\begin{pmatrix}0&L_i\\0&M_i\end{pmatrix},\qquad
B'_{X_i}=\begin{pmatrix}U_i&-L_i\\0&0\end{pmatrix},\quad
B'_{Y_i}=\begin{pmatrix}0&0\\-V_i&M_i\end{pmatrix}.
\]
La transformación procede de \(\operatorname{diag}(I_m,zI_n)\) en la base \(\Theta\); esta matriz es independiente de \(x,y\). En particular los bloques puros siguen siendo cero y los mixtos simétricos. Aquí \(U_i,M_i\) son matrices cuadradas y \(L_i,V_i\) rectangulares de tamaños \(m\times n,n\times m\).

Como el marco previo tiene traza cero,
\[
X_i\log j=\operatorname{tr}U_i,\qquad Y_i\log j=\operatorname{tr}M_i .
\]
Sea \(H_{ij}=Y_jU_i\), \(G_{ij}=X_iM_j\). Por simetría del bloque superior de \(F_{ij}\), \(H_{12}-H_{21}=L_1V_2-L_2V_1\). Así
\[
\mathcal D\log j=\operatorname{tr}(L_1V_2-L_2V_1).
\]
Podemos anular \(U_i,M_i\) **en el punto de cálculo**, usando cambios de marco de los dos bloques que dependan de \(x\) y de \(y\), respectivamente. Se conservan horizontalidad, densidades y \(\mathcal D\log j\), pues los determinantes de esos cambios dependen solo de uno de los grupos de variables.

## 2. Igualdad diferencial sin conmutar matrices

Antes de normalizar, para un par de matrices \(w=(w_1,w_2)\) escribimos \(C_X(w)=X_1w_2-X_2w_1\), y análogamente \(C_Y\). La planitud y simetría del fondo dan las cuatro identidades:
\[
\begin{aligned}
C_X(V)&=V_2U_1-V_1U_2,& C_Y(V)&=M_2V_1-M_1V_2,\\
C_X(L)&=U_2L_1-U_1L_2,& C_Y(L)&=L_2M_1-L_1M_2 .
\end{aligned}
\]
Aplicamos \(\mathcal D w_i=Y_i C_X(w)-X_i C_Y(w)\) **antes de imponer** \(U=M=0\). En el punto normalizado queda
\[
\begin{aligned}
\mathcal DV_i&=V_2 H_{1i}-V_1 H_{2i}+G_{i1}V_2-G_{i2}V_1,\\
\mathcal DL_i&=H_{2i}L_1-H_{1i}L_2-L_2 G_{i1}+L_1 G_{i2}.
\end{aligned}
\]
Ahora las cuatro colecciones de derivadas \(X_iL_j,Y_iL_j,X_iV_j,Y_iV_j\) son simétricas en \(i,j\). Definimos \(\mathcal Q(A,B)=\operatorname{tr}(A_{11}B_{22}+A_{22}B_{11}-A_{12}B_{21}-A_{21}B_{12})\), para colecciones de matrices rectangulares de tamaños compatibles. Por la regla del producto, la parte cruzada de \(\mathcal D\operatorname{tr}(L_1V_2-L_2V_1)\) es
\[
\mathcal Q(L_X,V_Y)-\mathcal Q(L_Y,V_X).
\]

Por otro lado, los bloques diagonales antiguos y nuevos de la curvatura mixta son
\[
\begin{array}{c|cc}
 & \text{superior} & \text{inferior}\\
F_{ij}&-H_{ij}-L_jV_i &G_{ij}+V_iL_j\\
F'_{ij}&-H_{ij}+L_iV_j &G_{ij}-V_jL_i .
\end{array}
\]
Al expandir la diferencia de \(\operatorname{tr}(F_{11}F_{22}-F_{12}F_{21})\), los términos cuárticos se cancelan por **ciclicidad de la traza**. Por ejemplo, el término superior con índices cruzados solo cambia de \(\operatorname{tr}(L_2V_1L_1V_2)\) a \(\operatorname{tr}(L_1V_2L_2V_1)\), que son iguales por una rotación de dos factores, sin intercambiar factores vecinos.

Los términos diagonales restantes son exactamente
\[
\begin{aligned}
T_H={}&\operatorname{tr}\big[(H_{12}+H_{21})(L_1V_2+L_2V_1)
-2H_{11}L_2V_2-2H_{22}L_1V_1\big],\\
T_G={}&\operatorname{tr}\big[(G_{12}+G_{21})(V_1L_2+V_2L_1)
-2G_{11}V_2L_2-2G_{22}V_1L_1\big].
\end{aligned}
\]
Sustituir las fórmulas de \(\mathcal DL_i,\mathcal DV_i\) muestra que \(T_H+T_G\) es precisamente la parte de
\(\mathcal D\operatorname{tr}(L_1V_2-L_2V_1)\) donde las dos derivadas recaen en un solo factor. En los bloques no diagonales, al punto normalizado, las entradas antiguas son \(X_iL_j,-Y_jV_i\) y las nuevas \(Y_jL_i,-X_iV_j\). Su contribución a la diferencia de las trazas es \(\mathcal Q(L_X,V_Y)-\mathcal Q(L_Y,V_X)\), la misma parte cruzada de Leibniz.

Sumando queda demostrada la identidad
\[
\boxed{P'-P=2\mathcal D^2\log\det\Theta}.
\]
El argumento vale para bloques de tamaños arbitrarios complementarios. En ningún punto sustituimos un producto matricial por el producto invertido sin una traza.

## 3. Aplicación local al salto \((1,0,-1)\) y extensión de tipo corto

Sea \(E|_{L_0}=\mathcal O(1)\oplus\mathcal O\oplus\mathcal O(-1)\). En dos superficies espectrales distintas tomamos cocientes holomorfos de \(E(1)\) de rangos 1 y 2. En la recta central los escogemos como las proyecciones sobre \(\mathcal O(2)\) en el primer nodo y sobre \(\mathcal O(2)\oplus\mathcal O(1)\) en el segundo. Se prolongan localmente por trivializaciones y, según el argumento del 011, el núcleo \(B\) es localmente libre, de determinante trivial tras ajustar una unidad.

Sobre \(L_0\) los grados de los tres sumandos de \(E(1)\) pasan de \(2,1,0\) a \(0,0,0\). Por semicontinuidad, la restricción de \(B\) permanece trivial sobre todas las rectas cercanas. La reconstrucción de Ward da un fondo holomorfo. Multiplicar por la sección del divisor de los dos nodos da \(E\hookrightarrow B(1)\), cuya imagen en cada nodo es de rango 1 y 2, con secciones horizontales \(\theta,\phi\). Un cambio de coordenadas espectrales de determinante uno, como en el 011, pone los nodos en \(0,\infty\) conservando orientación y \(\mathcal D\).

Al torcer por \(-1\), el complejo que calcula \(E|_L(-1)\) es
\[
H^0(B|_L)\longrightarrow (B_0/\langle\theta\rangle)\oplus(B_\infty/\langle\phi\rangle).
\]
Ambos lados tienen dimensión tres. Su determinante \(J\), con multiplicidades, es \(j=\det(\theta,\phi)\) hasta una unidad holomorfa. Para ver la unidad incluso en el salto, completamos \(\theta\) a un marco \((\theta,\psi)\) del fondo y \(\phi\) a otro marco \((\phi,\eta)\). Escogemos los complementos de modo que sus imágenes por los respectivos cocientes sean bases. En el primer marco, el determinante del mapa de cocientes es, hasta signo y unidad, el determinante de la imagen de \(\theta\) en el segundo cociente. En el segundo marco, ese mismo determinante es \(\det(\theta,\phi)\) dividido por la unidad \(\det(\phi,\eta)\). Son cambios de marco invertibles sobre toda la vecindad, no solo fuera del divisor. Es asimismo una presentación del ideal de Fitting del haz de cohomología, como en 011.

Aplicar el lema da \(P_E=P_B+2\mathcal D^2\log j\). Como \(P_B\) es holomorfo, el enunciado respecto de \(J\) se sigue. No se necesita que sea liso el divisor ni que la conormal no sea característica.

**Generalización directa de la construcción.** Para \(E|_{L_0}\) con \(m\) sumandos \(+1\), \(r-2m\) de grado cero y \(m\) de grado \(-1\), se eligen cocientes de \(E(1)\) de rangos \(m,r-m\): todos los sumandos positivos del fibrado original en los dos nodos y los de grado cero solo en el segundo. El núcleo central vuelve a tener todos los grados cero. Las dimensiones de los dos subespacios de la modificación suman \(r\); la misma prueba del determinante y el lema de bloques se aplican. Esta extensión no resuelve las factorizaciones con exponentes mayores o con rangos distintos en múltiples nodos.

## 4. Control mixto de rango tres, independiente de la identidad de trazas

Sea \(s=a+c\), \(H_0=\operatorname{diag}(1,0,-1)\), \(K_0=E_{12}+E_{23}+E_{31}\) y
\[
A_a=A_c=0,\quad A_b=A_d=B(s)=sH_0+s^2K_0.
\]
Todos los mixtos de fondo son \(B'(s)\), así \(P_B=0\). Este fondo no es reducible a una suma paralela de un sistema de rango dos y una recta: para \(y\) fijo, la horizontalidad en \(x\) hace constante un subespacio paralelo, y la invariancia por las curvaturas \(H_0+2sK_0\) para \(s\) variable exige invariancia simultánea por \(H_0,K_0\). El primero tiene autovalores distintos y el segundo permuta cíclicamente sus tres direcciones propias, sin subespacio propio no trivial común.

Tomamos
\[
\theta=e^{-(b+d)B(s)}(1,1,a)^\top,\quad \phi=(e_1-de_3,e_2),\quad j=(d,0,1)\theta.
\]
Son horizontales en los dos nodos. En el origen la recta está contenida en el plano; la modificación tiene un sumando \(\mathcal O(1)\) de intersección, un sumando \(\mathcal O\) y uno \(\mathcal O(-1)\). En \((1,0,0,0)\), \(j=1\). Con \(\Pi=\theta(d,0,1)/j,\ Q=I-\Pi\), usamos el Darboux \(D(z)=\Pi+zQ\). Su inversa es \(\Pi+z^{-1}Q\). Calculamos directamente \((\Pi+z^{-1}Q)\nabla_{Y_i-zX_i}(\Pi+zQ)\); las potencias fuera de \(0,1\) se anulan por horizontalidad. Con derivadas enteras hasta orden total cuatro, sin recurrir a la identidad de trazas, el [verificador reproducible](../pruebas/test_ward_rango_tres_2026-12-30.js) obtiene en el punto regular
\[
F'_{ab}=\begin{pmatrix}1&1&-5\\0&-1&-2\\0&-1&0\end{pmatrix},\quad
F'_{ad}=\begin{pmatrix}-1&2&0\\-2&0&3\\0&0&1\end{pmatrix},\quad
F'_{cd}=\begin{pmatrix}1&3&-3\\0&1&0\\2&1&-2\end{pmatrix}.
\]
Los puros se anulan y se verifica la simetría mixta. Por separado, expandimos \(j\) y su logaritmo. Resultado: \(P_B=0,\ P'=-12,\ 2\mathcal D^2\log j=-12\). Ejecutar:

    node pruebas/test_ward_rango_tres_2026-12-30.js

**Siguiente pregunta discriminante.** Probar un tipo central de rango tres con exponente de valor absoluto mayor que uno, por ejemplo \((2,-1,-1)\). La identidad de un paso está resuelta; el desafío pasa a ser factorizar la modificación general y sus determinantes sin perder las multiplicidades. No basta añadir una línea trivial al ejemplo de rango dos.

Contexto bibliográfico: [ensayo 011](../ensayos/011/README.md), [Nimmo–Gilson–Ohta, Darboux y Yang–Mills](https://doi.org/10.1007/BF02551200), [Li, densidad determinantal](https://arxiv.org/abs/2611.30433). No se afirma prioridad, realidad física, prolongación de la conexión singular ni solución del problema de Googly. El resultado es estrictamente local, complejo y de Yang–Mills.


## 5. Continuación: el salto \((2,-1,-1)\) por un fondo intermedio que también salta

La pregunta anterior admite una respuesta sin exigir un fondo intermedio regular sobre la recta central. Esto extiende la conclusión polar a cualquier rango cuyo tipo central tenga **todos los exponentes \(\ge-1\)** (y determinante trivial). La demostración conserva el determinante de cohomología del fondo intermedio.

**Reducción del tipo.** Si el tipo no es trivial, escogemos un sumando de grado \(k\ge1\) y otro de grado \(-1\). Tomamos dos cocientes de \(E(1)\): en el primer nodo un cociente de rango uno sobre el sumando positivo elegido; en el segundo, uno de rango \(r-1\) que incluye ese mismo sumando y todos los demás salvo el sumando negativo elegido. El núcleo \(B\) es de determinante trivial. Sobre \(L_0\) sus grados son:

- el positivo elegido: \(k\mapsto k-1\) (dos condiciones);
- el negativo elegido: \(-1\mapsto0\) (ninguna condición);
- todos los demás: sin cambio (una condición).

En particular el número de sumandos de grado \(-1\) baja en uno y el grado mínimo continúa siendo \(\ge-1\). Para \((2,-1,-1)\) obtenemos \((1,0,-1)\).

Podemos prolongar los cocientes de modo que \(B\) sea genéricamente trivial. En efecto, por hipótesis hay una recta próxima \(L_*\) donde \(E\) es trivial, y podemos escogerla de modo que sus intersecciones con ambas superficies espectrales difieran de las de \(L_0\): excluir esas dos condiciones propias no altera la genericidad. En cada superficie, las prolongaciones holomorfas de los mapas de cociente pueden tomar valores prescritos en esos dos puntos mediante interpolación local en coordenadas, conservando la sobreyectividad. Más explícitamente, cerca de los valores centrales usamos trivializaciones y cartas de Grassmanniana de los cocientes. En \(L_*\), el espacio de secciones de \(E(-1+1)=E\) es de dimensión \(r\). Para un par genérico de cocientes de rangos \(1,r-1\) en sus dos fibras, el mapa desde esas secciones constantes es invertible (elegir sus núcleos complementarios lo demuestra). Esa condición abierta y densa puede alcanzarse con una perturbación arbitrariamente pequeña de los mapas de cociente de \(L_*\), sin cambiar sus valores en \(L_0\). Las perturbaciones se interpolan en la carta local y la sobreyectividad se conserva al reducir la vecindad. Por la sucesión exacta que define \(B(-1)\), esto hace \(H^0(B|_{L_*}(-1))=0\), luego \(B|_{L_*}\) es trivial. Así \(E\) y \(B\) son ambos triviales en un abierto denso de parámetros próximo a \(L_0\).

**El factor que faltaba.** A diferencia de la sección 3, \(B\) puede saltar. Pero el tipo central de \(B\) tiene grados \(\ge-1\); por tanto \(H^1(B|_{L_0})=0\). Por semicontinuidad y cambio de base, \(H^0(B|_L)\) forma un fibrado de rango \(r\) sobre una vecindad de \(L_0\). Tomamos una base holomorfa \(e(x,z)\) de sus secciones. Sea \(\tau_B=\det e(x,z)\) en un marco de determinante trivial del fondo. La función es independiente de la posición espectral \(z\) en cada recta, pues es una sección holomorfa de \(\mathcal O\). La evaluación en un punto de la recta y \(H^1(B|_L)=0\) muestran que \(\tau_B\) genera el ideal de Fitting del complejo de \(B(-1)\), con multiplicidades.

Multiplicando por la sección del divisor de los dos nodos se recupera \(E(-1)\hookrightarrow B\). Sea \(Q_i:B_{z_i}\to B_{z_i}/S_i\) el cociente por la imagen, de dimensiones \(r-1,1\), y \(S_i\) sus subespacios de rangos \(1,r-1\). Ahora el complejo de \(E(-1)\) tiene matriz
\[
T_E(x)=\begin{pmatrix}Q_1e(x,z_1)\\ Q_2e(x,z_2)\end{pmatrix},\qquad J_E=\det T_E,
\]
ya que \(H^1(B|_L)=0\). Es una presentación holomorfa también en los puntos de salto. Donde \(\tau_B\ne0\), normalizamos el marco de secciones \(\widehat e=e\,\operatorname{diag}(\tau_B^{-1},1,\ldots,1)\), de determinante uno. Los marcos holomorfos de \(S_1,S_2\) escritos en \(\widehat e\) son horizontales en los dos nodos, y denotamos por \(j\) el determinante conjunto. El mismo cálculo con complementos de la sección 3 da
\[
\det\begin{pmatrix}Q_1\widehat e(x,z_1)\\ Q_2\widehat e(x,z_2)\end{pmatrix}=u(x)j(x)
\]
con \(u\) holomorfa invertible incluso donde el fondo salta: sus factores son determinantes de completaciones de marcos de \(S_i\) en las fibras de \(B\), medidos con el determinante trivial del propio fibrado. No son determinantes de bases de secciones que puedan degenerar. De aquí, en el abierto donde el fondo es trivial,
\[
\boxed{J_E=u\,\tau_B\, j}.
\]
Este paso evita atribuir toda la multiplicidad al determinante de subespacios \(j\) cuando el marco de secciones del fondo degenera.

Sobre el abierto donde \(E,B\) son triviales, el lema de bloques da \(P_E=P_B+2\mathcal D^2\log j\). Luego
\[
P_E-2\mathcal D^2\log J_E
=P_B-2\mathcal D^2\log\tau_B-2\mathcal D^2\log u.
\]
Por inducción en el número de sumandos de grado \(-1\), el primer resto de la derecha es holomorfo: el caso base no tiene sumandos negativos y por grado total cero todos los sumandos son triviales. El último término es holomorfo por ser \(u\) unidad. Cada generador de cohomología puede sustituirse por otro hasta una unidad, sin afectar la conclusión polar. El resultado queda demostrado para todos los tipos con grado mínimo \(\ge-1\), incluso \((2,-1,-1)\).

**Límite de este nuevo argumento.** Si un fondo intermedio tiene exponentes \(\le-2\), puede ocurrir \(H^1(B|_{L_0})\ne0\); entonces no se justifica representar \(R\Gamma(B)\) por una única base holomorfa de secciones. Antes de afirmar el paso para tipos arbitrarios, se necesita una comparación de los complejos de cohomología completos (determinantes y unidades) que cubra ese caso. La prueba de bloques sigue siendo válida fuera del salto, pero no por sí sola la comparación de multiplicidades. El test que ahora distingue los métodos es un tipo con grados positivos y negativos de módulo mayor que uno en rango general.

**Continuación del 30 de diciembre de 2026.** Se resolvió la comparación de los complejos completos y la inducción para tipos centrales arbitrarios en la carta plana compleja. Véase [el informe de salto arbitrario](2026-12-30-ward-salto-arbitrario.md). Es indispensable conservar el denominador del determinante del fondo intermedio.
