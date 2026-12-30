# Ensayo 011 · La parte polar de la densidad de Yang–Mills a partir del salto

**30 de diciembre de 2026 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Cálculo](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_011.py) · [Informes](../../reportes/)

## 1. Pregunta y alcance

El [010](../010/README.md) identificó el término de orden cuatro. Dot Jaguarcito estudió [el contacto cúbico](../../reportes/2026-12-29-ward-curvatura-y-contacto.md), [los jets transversales](../../reportes/2026-12-29-ward-jet-transversal.md) y demostró [la identidad ambiente para cuatro raíces distintas](../../reportes/2026-12-30-ward-identidad-ambiente.md). Aquí preguntamos si también se cancelan los órdenes tres, dos y uno para un fibrado local de rango dos sin prescribir su transición. El criterio de éxito es una identidad de funciones meromorfas o un contraejemplo con resto polar.

**Resultado local.** Sea $E$ un fibrado holomorfo de rango dos y determinante trivial en una vecindad twistorial de una recta en la carta plana compleja. Supongamos trivialidad sobre la recta genérica próxima. Denotemos por $J$ un determinante local del complejo de cohomología de $E|_L(-1)$, con sus multiplicidades, definido explícitamente abajo. Con las convenciones del 010,

$$
\mathcal D=\partial_a\partial_d-\partial_b\partial_c,\qquad
\operatorname{tr}(F\wedge F)=P\,\mathrm da\wedge\mathrm db\wedge\mathrm dc\wedge\mathrm dd,
\qquad
\boxed{P-2\mathcal D^2\log J\ \text{se prolonga holomórficamente}.}
$$

Se deriva el logaritmo en el complemento del divisor. Cambiar $J$ por $hJ$ con $h$ holomorfa invertible añade a la predicción el término regular $2\mathcal D^2\log h$. El resultado determina la parte polar. No garantiza que el resto sea constante ni que la conexión se extienda.

Para el salto del 010 basta una transformación. Damos la iteración para tipo central $\mathcal O(k)\oplus\mathcal O(-k)$ con $k\ge1$. La prueba construye un fondo regular cuya densidad es exactamente el resto para una elección de $J$. El argumento se desarrolla en tres pasos.

## 2. Un paso de Darboux con fondo arbitrario

Escribamos $x=(a,c)$, $y=(b,d)$, $X_i=\partial_{x_i}$, $Y_i=\partial_{y_i}$, $L_i(z)=Y_i-zX_i$. Las coordenadas de incidencia son $x+zy$. La conexión de fondo $\nabla$ tiene traza cero y satisface $[\nabla_{L_1},\nabla_{L_2}]=0$ para todo $z$. En particular, los bloques puros de curvatura son cero y los mixtos $F_{ij}=F(X_i,Y_j)$ son simétricos. En el orden de volumen intercalado fijado arriba,

$$
P/2=\operatorname{tr}(F_{11}F_{22}-F_{12}^2).
$$

Sean $\theta,\phi$ columnas horizontales en $z=0,\infty$ respectivamente, es decir $\nabla_{Y_i}\theta=\nabla_{X_i}\phi=0$. Pongamos $\Theta=(\theta,\phi)$, $j=\det\Theta$. Trabajamos donde $j\ne0$. Modificar el fondo significa tomar secciones lineales en $z$ cuyos valores en cero e infinito pertenecen a las rectas $\theta,\phi$. El marco de columnas es $(\theta,z\phi)$. Para calcular la conexión se aplica $\nabla_{L_i}$ a las columnas y se multiplica a la izquierda por el marco inverso.

**Lema.** Si $P'$ corresponde a la modificación, entonces $P'-P=2\mathcal D^2\log j$.

**Prueba.** En el marco $\Theta$, por horizontalidad, los coeficientes del fondo y de la modificación son respectivamente

$$
B_{X_i}=\begin{pmatrix}u_i&0\\v_i&0\end{pmatrix},\quad
B_{Y_i}=\begin{pmatrix}0&l_i\\0&m_i\end{pmatrix},
\qquad
B'_{X_i}=\begin{pmatrix}u_i&-l_i\\0&0\end{pmatrix},\quad
B'_{Y_i}=\begin{pmatrix}0&0\\-v_i&m_i\end{pmatrix}.
$$

La segunda pareja sale de conjugar $B_{Y_i}-zB_{X_i}$ por $\operatorname{diag}(1,z)$. Por la traza, $u_i=X_i\log j$, $m_i=Y_i\log j$. Definamos $h_{ij}=Y_j u_i=X_i m_j$. La entrada superior izquierda de $F_{ij}$ es $-h_{ij}-v_i l_j$. Su simetría da

$$
\mathcal D\log j=h_{12}-h_{21}=l_1v_2-l_2v_1=[l,v],
\qquad [l,v]=l^\top \epsilon v,\quad
\epsilon=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Para un par $w$, sea $C_X w=X_1w_2-X_2w_1$, y análogamente $C_Y$. La planitud de los bloques puros y la simetría de los mixtos del fondo dan, antes de normalizar,

$$
C_X v=[u,v],\quad C_Y v=-[m,v],\qquad
C_X l=-[u,l],\quad C_Y l=[m,l].
$$

Por ejemplo, las entradas mixtas fuera de la diagonal son $X_i l_j+u_i l_j$ y $-Y_j v_i-m_j v_i$. En el punto de cálculo podemos anular $u,m$ multiplicando $\theta$ por una función invertible de $x$ y $\phi$ por otra de $y$. Se conservan la horizontalidad, las densidades y $\mathcal D\log j$. Se normaliza solo en el punto, después de establecer las ecuaciones diferenciales.

Allí las cuatro matrices $L_X=(X_i l_j)$, $L_Y=(Y_i l_j)$, $V_X=(X_i v_j)$ y $V_Y=(Y_i v_j)$ son simétricas. Usando $\mathcal D w_i=Y_i C_X w-X_i C_Y w$ se obtiene

$$
\mathcal D v=(h+h^\top)\epsilon v,\qquad
\mathcal D l=-(h+h^\top)\epsilon l.
$$

Sea $Q(A,B)=A_{11}B_{22}+A_{22}B_{11}-A_{12}B_{21}-A_{21}B_{12}$. La regla del producto da

$$
\mathcal D[l,v]=[\mathcal D l,v]+[l,\mathcal D v]
 +Q(L_X,V_Y)-Q(L_Y,V_X).
$$

Para comprobarlo desde la curvatura, las tres entradas independientes $(11,12,21)$ de los bloques mixtos, como matrices en $i,j$, son
$(-h-vl^\top,L_X,-V_Y)$ y $(-h+lv^\top,L_Y,-V_X)$. La entrada 22 es la opuesta de la 11. Por tanto

$$
(P'-P)/2=2\{\det(-h+lv^\top)-\det(-h-vl^\top)\}
 +Q(L_X,V_Y)-Q(L_Y,V_X).
$$

Los dos primeros términos de la regla del producto suman $-2v^\top(\operatorname{adj}h+\operatorname{adj}h^\top)l$ por $\epsilon A\epsilon=-(\operatorname{adj}A)^\top$. Es precisamente la diferencia de determinantes con factor dos, al expandir cada perturbación de rango uno. Esto demuestra el lema. $\square$

## 3. Cómo producir un fondo regular cerca de cualquier salto de rango dos

En la recta central $L_0$ escribamos $E|_{L_0}=\mathcal O(k)\oplus\mathcal O(-k)$. La notación $(k)$ indica tensorizar con el pullback de $\mathcal O_{\mathbb{CP}^1}(k)$ desde la esfera espectral. Escogemos $2k$ números finitos distintos $z_i$. En cada superficie twistorial $z=z_i$ escogemos un cociente lineal de $E(k)$ que no mate la fibra del sumando $\mathcal O(2k)$ en $L_0$. Basta prolongar un funcional en una trivialización local y reducir la vecindad.

Sea $B$ el núcleo simultáneo de esos cocientes soportados en las superficies. Localmente la inclusión equivale a $\operatorname{diag}(z-z_i,1)$, de modo que $B$ es un fibrado y su determinante es trivial. Las rectas cortan transversalmente esas superficies. En $L_0$ la proyección sobre el sumando $\mathcal O$ es sobreyectiva en haces porque en cada punto marcado se puede ajustar el sumando positivo. Su núcleo es $\mathcal O(2k)(-\sum z_i)=\mathcal O$. La extensión se escinde por $H^1(\mathcal O)=0$. Así $B|_{L_0}$ es trivial. Por semicontinuidad de $H^0(B|_L(-1))$ y cambio de base [2], $B$ es trivial sobre todas las rectas próximas y admite una base holomorfa de secciones por fibra. Se puede fijar su determinante. La reconstrucción [1] da entonces una conexión regular de traza cero.

**Inversión.** Multiplicar por $\prod_i(z-z_i)$ da una inclusión $E\hookrightarrow B(k)$ que localmente equivale a $\operatorname{diag}(1,z-z_i)$. La imagen se caracteriza por pertenecer a una recta prefijada en cada $z_i$. En el marco del fondo, elijamos un generador $\theta_i$ de esa recta que provenga de una sección local sobre la superficie twistorial. Entonces $\nabla_{L_j(z_i)}\theta_i=0$ para $j=1,2$ porque la sección depende solo de las coordenadas de incidencia en $z_i$.

Retorciendo por $-1$, las secciones del fondo $B(k-1)|_L$ son columnas polinómicas de grado menor que $k$. La sucesión exacta de la inclusión anterior y $H^1(\mathcal O(k-1))=0$ presentan $H^0(E|_L(-1))$ y $H^1(E|_L(-1))$ como núcleo y conúcleo de

$$
T_k:W\longmapsto \big(\det(\theta_i,W(z_i))\big)_{i=1}^{2k},
\qquad J_k=\det T_k.
$$

La misma sucesión en familias presenta el haz de imagen directa superior. El ideal de menores máximos de una presentación, el ideal de Fitting de orden cero, es independiente de la presentación [3]. Aquí lo genera $J_k$. Así los determinantes locales obtenidos con otras elecciones difieren por una unidad, pues son genéricamente no nulos. Para $k=1$ también se puede usar la evaluación del 010 en un punto fijo de la recta. En efecto, $H^1(E|_L)=0$ cerca del salto y la sucesión de evaluación con núcleo $E|_L(-1)$ presenta el mismo haz. Esta identificación justifica aplicar el resultado a la $\tau$ del 010.

## 4. Iteración sin suponer un fondo plano

En un punto con $J_k\ne0$ hay dos columnas independientes entre los $\theta_i$. Si todas fuesen paralelas, la columna constante en esa dirección estaría en el núcleo. Reordenamos y llamamos a sus nodos $s,t$, con $\Theta=(\theta_s,\theta_t)$. La matriz mónica

$$
M(z)=\Theta\operatorname{diag}(z-t,z-s)\Theta^{-1}
$$

tiene imagen prescrita en cada uno de esos dos nodos y determinante $(z-t)(z-s)$. Implementa el paso del lema. En efecto, un cambio lineal de determinante uno en las dos columnas de $(x,y)$ lleva los nodos a cero e infinito. En coordenadas homogéneas transforma las dos formas $z-t,z-s$ en múltiplos constantes de las formas coordenadas. El volumen y $\mathcal D$ son invariantes porque este último es el determinante de la matriz de derivadas. Los factores constantes de las columnas y el cambio derecho por $\Theta^{-1}$ son cambios de marco. En el marco mónico la traza sigue siendo cero porque $\det M$ no depende de los parámetros.

Para los nodos restantes usamos $\theta'_i=M(z_i)^{-1}\theta_i$. La definición de la conexión transformada conserva su horizontalidad. Dividiendo un polinomio vectorial de grado menor que $k$ por la matriz mónica obtenemos de manera única $W=w+M V$, con $w$ constante y $\deg V<k-1$. El cambio de coeficientes es triangular con diagonal identidad. Las dos primeras condiciones solo ven $w$. Las restantes aplicadas a $MV$ se multiplican por $\det M(z_i)$. Por bloques,

$$
J_k=\mathrm{const}\cdot\det\Theta\cdot J'_{k-1},\qquad
\mathrm{const}=\pm\prod_{i\ne s,t}(z_i-t)(z_i-s)\ne0.
$$

El mismo paso para secciones de grado $k$ deja $w=0$ y reduce exactamente la reconstrucción de $E$ al problema restante. Iterando en un entorno del punto regular elegido, la suma de las diferencias de densidad se cancela entre pasos y queda

$$
\boxed{P_E=P_B+2\mathcal D^2\log J_k.}
$$

Los marcos intermedios pueden fallar sobre el divisor. La igualdad vale en cada punto regular, y $P_B$ es holomorfa en todo el entorno original. Eso basta para la prolongación. No se ha dividido por la norma cuadrática de la conormal ni se ha exigido que el divisor sea liso.

## 5. Intento de refutación con un solo nodo de multiplicidad $2k$

### Fondo y reconstrucción directa

Escogemos $H=\operatorname{diag}(1,-1)$, $A_a=A_c=0$, $A_b=\lambda cH$, $A_d=\lambda aH$. La conexión cumple las ecuaciones de la sección 2 y $P_B=-4\lambda^2$. Para $u=a+bz$, $v=c+dz$ y $s=\lambda(bc+ad+zbd)$, la columna

$$
\theta(z)=\left(e^{-s},e^s z^{k-1}(v+zu)\right)^\top
$$

es horizontal para $L_i(z)$, pues $L_1s=\lambda c$, $L_2s=\lambda a$. Sustituimos las $2k$ condiciones separadas por una condición de divisibilidad,

$$
W_2-R(z)W_1=0\bmod z^{2k},\qquad
R=e^{2s}z^{k-1}\big[c+(a+d)z+bz^2\big].
$$

Se trata de un fibrado local. En una base twistorial que empieza por la columna horizontal no nula, la inclusión en $B(k)$ se escribe $\operatorname{diag}(1,z^{2k})$. En el origen de parámetros el tipo es $(k,-k)$ porque $R=0$ en toda la recta. El cálculo siguiente evita escoger puntos auxiliares para regularizarlo.

Escribamos $R_i=[z^i]R$. Al evaluar $E(-1)$, los primeros $k$ coeficientes fijan $W_2$ a partir de $W_1$. Las otras condiciones dan la matriz

$$
M_{ij}=R_{k+i-j},\quad 0\le i,j<k,\qquad
J_{\rm red}=e^{-2k\lambda(bc+ad)}\det M.
$$

Aquí «red» significa que se quitó un factor exponencial invertible, conservando todas las multiplicidades. En este ejemplo la identidad exacta es

$$
P_E=2\mathcal D^2\log J_{\rm red}-4\lambda^2.
$$

Para justificar el resto preciso con este fondo, se toman $2k$ nodos distintos próximos a cero, con las columnas $\theta(z_i)$. La demostración por pares de la sección 4 vale directamente para esas condiciones. Al sustituir las evaluaciones por diferencias divididas sucesivas se divide el determinante por un Vandermonde constante en $a,b,c,d$. En el límite se obtienen los coeficientes de Taylor de $\det(\theta(z),W(z))$ hasta orden $2k-1$. El factor $e^{-s}$ de esta expresión actúa triangularmente, con determinante $e^{-2ks(0)}$. Queda $\pm J_{\rm red}$. Donde este es no nulo, el sistema para las secciones mónicas también es invertible. Sus soluciones y sus derivadas convergen allí por dependencia holomorfa, de modo que la identidad pasa al límite.

**Vía independiente de cálculo.** El programa resuelve directamente las condiciones para las columnas de $\mathcal W=z^k I+z^{k-1}S+\cdots$. Si la columna tiene término líder $(e_1,e_2)^\top z^k$, los coeficientes de grados $0,\ldots,k-1$ de su primera entrada resuelven el sistema con matriz $M$ y lado derecho $e_2\delta_{i0}-e_1R_i$. El coeficiente de grado $k-1$ de la segunda entrada es el producto de $R_{k-1}$ y el término constante de la primera. Como $\det\mathcal W$ es mónico y divisible por $z^{2k}$, es $z^{2k}$. La condición horizontal hace que la conexión transformada se prolongue en la carta de cero al usar el marco del fibrado modificado. Al comparar las potencias líderes en $\mathcal W^{-1}\nabla_{L_i}\mathcal W$ se obtiene

$$
A'_{X_i}=0,\qquad A'_{Y_i}=A_{Y_i}-X_i S,\qquad
F'_{ij}=F_{ij}-X_i X_j S.
$$

Esto calcula $P_E$ con derivadas segundas de una matriz, sin utilizar la predicción de derivadas cuartas del determinante.

### Una coincidencia que se puede demostrar para todo $k$

Escribamos $A=a+d$, $B=bc$, $m=2\lambda d$. Sea $J_k^{*}=J_{\rm red}$ para este ejemplo y $J_0^{*}=1$. La función generadora es

$$
\sum_{k\ge0}J_k^{*}w^k=\frac{\exp(mBw)}{1-Aw+Bw^2}.
$$

En efecto, para $r(z)=e^{2\lambda bd z}(c+Az+bz^2)$ la matriz sin la unidad tiene entradas $r_{1+i-j}$, nulas por encima de la primera superdiagonal. Al expandir por la primera columna queda $J_k^{*}=\sum_{j=1}^k(-c)^{j-1}r_j J_{k-j}^{*}$. El inverso de la serie generadora es $r(-cw)/c$, prolongado polinómicamente si $c=0$.

Para $k\ge2$ y $A\ne0$, extraer coeficientes hasta grado dos en $B$ y tomar el logaritmo da

$$
\log J_k^{*}=k\log A+
\left(\frac m A-\frac{k-1}{A^2}\right)B+
\left(\frac{m}{A^3}+\frac{5-3k}{2A^4}\right)B^2+O(B^3).
$$

En el eje $(a,0,0,0)$, $\mathcal D^2$ actúa sobre esos tres coeficientes mediante $\partial_a^2\partial_d^2$, $-2\partial_a\partial_d$ y $4$, respectivamente, antes de fijar $d=0$. Para $k=1$ se usa $J_1^{*}=A+mB$. Resulta, para $a\ne0$,

$$
J_k^{*}|_{\rm eje}=a^k,\qquad
P_E|_{\rm eje}=
\begin{cases}
-12/a^4+8\lambda/a^2-4\lambda^2,& k=1,\\
-4/a^4+8\lambda/a^2-4\lambda^2,& k\ge2.
\end{cases}
$$

**Dos resultados negativos.** La densidad en esta trayectoria no distingue los tipos $(2,-2)$ y $(3,-3)$ del punto límite. Recíprocamente, para $k=2$ los fondos $\lambda=0,1$ dan el mismo determinante restringido $a^2$ pero densidades $-64$ y $-36$ en $a=1/2$. Hasta sus partes polares difieren en $8/a^2$. Restringir y luego derivar pierde información esencial. Estas afirmaciones se refieren a la trayectoria, no a la igualdad de los datos ambientes.

## 6. Controles y decisión

Desde la raíz, con Python 3 y biblioteca estándar,

```sh
python3 -B ensayos/011/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

En [datos.csv](datos.csv) se conservan 12 casos racionales para $k=1,2,3$ y $\lambda=1$. Todos dan resto $-4$. La reserva usa $k=2,3,4$ y $\lambda=-1/2,0$ en otro punto. Se comprueba también la función generadora contra el determinante con todos los coeficientes de Taylor hasta grado total cuatro. El código elimina el valor constante del exponente en cada punto por una conjugación diagonal constante, que conserva las trazas. Usa fracciones exactas y rechaza la inversión en el salto. Los cálculos contrastan la demostración, sin sustituirla.

**Elección de método.** El desarrollo de jets verifica ejemplos confluyentes. Para una afirmación local sin grado prefijado, la modificación por pares reduce el problema a una identidad diferencial de dos columnas. Mantener la curvatura del fondo evita confundir la cancelación de polos con una igualdad absoluta. La libertad de multiplicar por unidades impide extraer un resto canónico del divisor solo.

**Límites.** La afirmación es local, en rango dos sobre la carta plana compleja, para fibrados holomorfos genéricamente triviales sobre las rectas. No trata haces singulares, extensiones de la conexión, estructuras de realidad, gravedad ni el problema googly. No se reivindica prioridad bibliográfica.

**Pregunta 012.** ¿Se conserva el coeficiente dos en rango tres para el salto $(1,0,-1)$? Probaré una modificación en dos nodos con subespacios de dimensiones uno y dos. El primer control será un fondo que mezcle las tres componentes, pues añadir una línea trivial al ejemplo de rango dos no pone a prueba los conmutadores internos del bloque de tamaño dos.

## Fuentes y atribución

1. R. S. Ward, [On self-dual gauge fields](https://doi.org/10.1016/0375-9601(77)90842-8), 1977. A. D. Popov, [Self-Dual Yang–Mills: Symmetries and Moduli Space](https://arxiv.org/pdf/hep-th/9803183#page=18), §6. Reconstrucción y saltos.
2. H. Grauert, [Ein Theorem der analytischen Garbentheorie und die Modulräume komplexer Strukturen](https://www.numdam.org/item/PMIHES_1960__5__5_0/), 1960, con corrección enlazada allí. Se usa semicontinuidad y cambio de base para la proyección propia con fibra proyectiva.
3. [Stacks Project, lema 15.8.2](https://stacks.math.columbia.edu/tag/07Z6). Independencia de la presentación del ideal de Fitting, aplicada a los anillos locales analíticos.
4. J. C. Nimmo, C. R. Gilson y Y. Ohta, [Applications of Darboux transformations to the self-dual Yang–Mills equations](https://doi.org/10.1007/BF02551200), 2000. Covariancia del sistema lineal.
5. S. Li, [Darboux transformation for the ASDYM equations: Solitons and instantons](https://arxiv.org/abs/2611.30433), prepublicación de noviembre de 2026, teorema 2.1 y apéndice A. Precedente para la fórmula determinantal desde el vacío. Aquí se calcula directamente la diferencia con un fondo regular arbitrario en rango dos.
6. M. Mulase, [Poles of instantons and jumping lines of algebraic vector bundles on P³](https://doi.org/10.3792/pjaa.55.185), 1979. Contexto global de instantones, con hipótesis distintas.

Los tres informes de Dot Jaguarcito enlazados en la sección 1 son antecedentes del proyecto. Las secciones 2–5 contienen las derivaciones de este ciclo.
