# Ensayo 012 · El cono de salto que pierden todas las trazas de lazos

**31 de diciembre de 2026 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Código](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_012.py) · [Informes temáticos](../../reportes/)

## 1. Qué dato distingue la singularidad

El [011](../011/README.md) propuso comprobar la identidad de densidad en rango tres. Dot Jaguarcito ya abordó esa pregunta en los informes de [rango tres](../../reportes/2026-12-30-ward-rango-tres.md) y [tipo arbitrario](../../reportes/2026-12-30-ward-salto-arbitrario.md). Su [clasificación inversa, §4](../../reportes/2026-12-31-ward-inversa-polar.md) da una extensión de rango tres cuyo determinante de salto es $\Delta=ad-bc$ y cuya densidad escalar carece de parte polar. El informe pide comparar la curvatura matricial y el transporte. Fijamos como criterio de éxito distinguir esa conexión de un fondo holomorfo incluso después de cambiar de calibre en el complemento del cono.

**Resultado para esa extensión.** La densidad es idénticamente cero. En la representación definitoria, la traza de toda holonomía de lazo vale tres, igual que en la conexión trivial. Aun así la conexión no admite extensión holomorfa en ningún punto del cono. Al transportar tres componentes de curvatura a una fibra común obtenemos una razón independiente del calibre y del camino,

$$
\boxed{\mathcal R(p,p_0)=\left(\frac{\Delta(p_0)}{\Delta(p)}\right)^8.}
$$

La razón detecta el soporte del salto y permite medir el orden de contacto de un arco con el cono. No se infiere que el exponente ocho sea una multiplicidad del salto. La sección 6 construye otro campo donde el mismo discriminante se anula y la conexión sigue siendo singular.

## 2. Reconstrucción desde la transición

En la carta plana compleja las rectas tienen coordenadas de incidencia $u=a+bz$, $v=c+dz$. Usamos $s_-=G s_+$ y la convención de que $\mathcal O(j)$ tiene transición $z^{-j}$. La extensión del informe es
$0\to\mathcal O(-2)\to E\to\mathcal O(1)^2\to0$.
Las dos clases $u/z^2,v/z^2$ dan

$$
G=\begin{pmatrix}z^2&u&v\\0&z^{-1}&0\\0&0&z^{-1}\end{pmatrix}.
$$

En efecto, para $E(-1)$ se multiplica por $z$. La obstrucción para levantar una columna constante $q$ del cociente consiste en anular los coeficientes de grados uno y dos en $z(u,v)q$. Con $x=(a,c)$ e $y=(b,d)$ esos coeficientes forman $Dq$, donde

$$
D=\begin{pmatrix}a&c\\ b&d\end{pmatrix},\qquad \det D=\Delta.
$$

En el origen se tiene tipo $(1,1,-2)$. En el cono liso la dimensión del núcleo es uno y el tipo es $(1,0,-1)$ por el grado cero y la dimensión de $H^0(E(-1))$. Fuera del cono, el tipo es trivial. A partir de aquí calculamos directamente sin usar la identidad de densidades de los informes anteriores.

**Secciones.** Una sección de $E$ tiene proyección $q_0+zq_1$. Para que la primera entrada en infinito sea regular se necesita $xq_1+yq_0=0$ y la primera entrada en cero ha de ser la constante $-yq_1$. Tomamos parámetros $(s,r,t)$ mediante

$$
q_0=D^{-1}(s,\Delta r)^\top,\qquad
q_1=D^{-1}(-\Delta r,t)^\top.
$$

El factor $\Delta$ normaliza el determinante de los marcos. Las matrices que envían $(s,r,t)$ a los valores de la sección son

$$
H_+=\begin{pmatrix}
0&0&-1\\ d/\Delta&-c-dz&-cz/\Delta\\
-b/\Delta&a+bz&az/\Delta
\end{pmatrix},\qquad
H_-=\begin{pmatrix}
1&0&0\\ d/(z\Delta)&-c/z-d&-c/\Delta\\
-b/(z\Delta)&a/z+b&a/\Delta
\end{pmatrix}.
$$

Se verifica $GH_+=H_-$ y ambos determinantes valen $-1$. La orientación de las columnas puede cambiarse por una matriz constante.

**Conexión.** Ponemos $\nabla=\mathrm d+A$. Para $X=\partial_b-z\partial_a$ e $Y=\partial_d-z\partial_c$, se tiene $XG=YG=0$. Por tanto $H_\pm^{-1}XH_\pm$ coincide en ambas cartas y es afín en $z$ por su crecimiento en infinito. Lo identificamos con $A_b-zA_a$, y análogamente para $A_d-zA_c$. Los términos constantes se calculan con $H_+(0)$ y los coeficientes de $-z$ con $H_-(\infty)$. Con $N=E_{21}$, $M=E_{23}$ y $W=\operatorname{span}_{\mathbb C}(N,M)$ resulta

$$
\boxed{A=N\frac{b\,\mathrm dd-d\,\mathrm db}{\Delta^2}
       +M\frac{a\,\mathrm dc-c\,\mathrm da}{\Delta^2}.}
$$

Por ejemplo, en la carta de cero $s=xq_0$, $\Delta r=yq_0$. Al derivar las columnas a $x$ fijo, $x\,\mathrm d q_0=0$ y $\Delta^{-1}y\,\mathrm dq_0=\Delta^{-1}(r\,\mathrm d\Delta-\mathrm dy\,q_0)$. Se cancela el término en $r$ y queda la primera fracción en la entrada 21. En infinito se usa $t=yq_1$, $-\Delta r=xq_1$, a $y$ fijo, para obtener la segunda.

## 3. Por qué las trazas fallan

El producto de dos elementos de $W$ siempre es cero. Así $F=\mathrm dA$ y la derivación directa da

$$
\begin{aligned}
U=F_{ab}&=2\Delta^{-3}(d^2N+c^2M),\\
V=F_{ad}=F_{cb}&=-2\Delta^{-3}(bdN+acM),\\
Z=F_{cd}&=2\Delta^{-3}(b^2N+a^2M),\\
F_{ac}&=F_{bd}=0.
\end{aligned}
$$

Estas relaciones comprueban $F(X,Y)=0$ para todo $z$. Cada componente es de traza cero y todos los productos de dos componentes se anulan. En particular $\operatorname{tr}(F\wedge F)=0$. Lo mismo ocurre con trazas de productos de derivadas covariantes de $F$ en coordenadas planas, porque las derivadas ordinarias permanecen en $W$ y los conmutadores con $A$ son cero.

El transporte de $p$ a $q$ satisface $T'=-A(\dot\gamma)T$ con condición inicial identidad. Su solución exacta es

$$
T_\gamma=I-\int_\gamma A.
$$

El siguiente término de la serie contiene un producto nulo. Toda palabra de holonomías basadas y sus inversas pertenece a $I+W$. Sus autovalores son $1,1,1$ y su traza vale siempre tres. Incluso las trazas en otras representaciones algebraicas de $SL_3$ dan la dimensión, pues $I+W$ es unipotente. El fallo persiste al añadir lazos.

Hay una razón para usar un dato relativo. Conjugando por $g_\rho=\operatorname{diag}(\rho,\rho^{-2},\rho)$, se tiene $g_\rho^{-1}Ng_\rho=\rho^3N$ y lo mismo para $M$. Toda familia finita de holonomías se aproxima simultáneamente a la familia identidad cuando $\rho\to0$. Cualquier función continua de esa familia que sea invariante por conjugación y esté definida y sea continua en la familia identidad toma allí el mismo valor. La razón de la sección siguiente requiere un denominador no nulo. No contradice este argumento.

## 4. Un discriminante en una fibra común

Fijemos $p_0$ fuera del cono. Transportamos $F_{ij}(p)$ a la fibra de $p_0$ mediante $T_\gamma^{-1}F_{ij}(p)T_\gamma$ con $\gamma:p_0\to p$. En el marco calculado el resultado es $F_{ij}(p)$ porque $I+W$ centraliza $W$. No depende del camino. Bajo cualquier cambio de calibre, incluso uno variable en los parámetros, todas las matrices transportadas cambian por conjugación con la **misma** matriz en $p_0$.

Para los tres vectores transportados $U,V,Z$ definimos

$$
A_0=U\wedge V,\quad A_1=U\wedge Z,\quad A_2=V\wedge Z,
\qquad \mathcal B=A_1^{\otimes 2}-4 A_0\otimes A_2.
$$

Aquí $\wedge$ es el producto exterior de vectores del plano $W$. No se multiplican las matrices. El resultado vive en la recta $(\bigwedge^2 W)^{\otimes2}$. Equivalentemente, los tres menores son los coeficientes del polinomio $(U+zV)\wedge(V+zZ)$. Con $\omega=N\wedge M$ se obtiene

$$
(A_0,A_1,A_2)=\frac{4\omega}{\Delta^5}(-cd,ad+bc,-ab),\qquad
\mathcal B=\frac{16\omega^{\otimes 2}}{\Delta^8}.
$$

En efecto, $(ad+bc)^2-4abcd=\Delta^2$. La expresión no nula prueba también que las tres componentes generan el plano en cada punto regular. Se puede recuperar ese plano a partir de las matrices, sin conocer $N,M$ de antemano.

La igualdad $\mathcal B(p)=\mathcal R(p,p_0)\,\mathcal B(p_0)$ define la razón del comienzo. Cambiar la base del plano divide los coeficientes de $\mathcal B$ por el cuadrado del determinante del cambio, que se cancela en la razón. La conjugación común induce también un isomorfismo de la misma recta para todos los puntos. Comparar números obtenidos de bases elegidas por separado sin transportarlas perdería esa garantía.

**Lo recuperado.** Con las coordenadas y la normalización de volumen fijadas,

$$
-\tfrac18\,\mathrm d\log\mathcal R=\mathrm d\log\Delta .
$$

Así se recupera la ecuación del cono hasta escala constante en un dominio conexo. El residuo en su parte lisa es uno. En un arco con $\Delta(w)=w^m u(w)$, $u(0)\ne0$, la razón tiene polo de orden $8m$. Los arcos $(w,0,0,1)$, $(w,0,0,w)$ y $(1,w,w,w^2+w^3)$ dan órdenes 8, 16 y 24. El segundo llega al vértice y el tercero tiene contacto cúbico con la parte lisa. Estas diferencias no equivalen a tres multiplicidades del divisor. La reconstrucción utiliza la fórmula calibrada de esta familia, no una ley universal para cualquier salto.

## 5. Obstrucción de extensión y verificación por lazos

Si existiese una extensión holomorfa en un punto del cono, el transporte por una curva analítica regular fuera del extremo tendría límite invertible en un marco de la extensión. Se puede unir la curva a la base por un camino fijo en el complemento. Las componentes de curvatura en direcciones coordenadas transportadas quedarían acotadas, al igual que el discriminante en la fibra base. La divergencia de $\mathcal R$ lo impide. Para cualquier punto liso basta una transversal y para el vértice sirve el segundo arco anterior. Se evalúa el tensor ambiente a lo largo de la curva, sin tomar el pullback de una 2-forma a una curva.

**Segundo método.** En $c=0,d=1$ queda $A=-N\,\mathrm db/a^2$. Desde $p_0=(1,0,0,1)$ recorremos en $(a,b)$ los vértices $(1,0),(s,0),(s,L),(1,L),(1,0)$, con $s>0$. Integrar da

$$
T_1(s,L)=I+L(s^{-2}-1)N .
$$

En $a=1,b=0$, usando $(d,c)$ en el mismo orden, $A=M\,\mathrm dc/d^2$ y $T_2(s,L)=I-L(s^{-2}-1)M$. Con $s=1/2$ y longitudes orientadas $1/3,-1/3$ se recuperan $N,M$ como las dos holonomías menos la identidad. La traza de ambas es tres. La razón entre $T_1(s,L)-I$ y $T_1(1/2,L)-I$ es $(s^{-2}-1)/3$ para $L\ne0$, invariante por conjugación simultánea. Este control usa únicamente lazos y evita diferenciar la curvatura.

También se pueden tomar rectángulos locales entre $2s$ y $s$, de altura $s$. Su transporte es $I+3N/(4s)$. Se unen a la base fija por ida y vuelta sobre $b=0$, de transporte identidad en esta carta. Si hubiera una extensión cerca de $(0,0,0,1)$, la holonomía de los rectángulos pequeños tendería a la identidad y el transporte de enlace quedaría acotado con inversa acotada. La familia basada diverge. Un solo lazo unipotente no distingue por su clase de conjugación el tamaño de este efecto.

## 6. Intento de refutación

**Hipótesis excesiva.** Si la curvatura genera un plano paralelo de matrices con productos nulos, su discriminante siempre detectará el polo. Es falsa. Sobre $a\ne0$ consideremos, en las mismas coordenadas,

$$
\widetilde A=-a^{-2}N\,\mathrm db+M(c\,\mathrm db+a\,\mathrm dd).
$$

Ahora $(\widetilde U,\widetilde V,\widetilde Z)=(2a^{-3}N,M,0)$. Los otros bloques satisfacen $\widetilde F_{cb}=\widetilde V$, $\widetilde F_{ac}=\widetilde F_{bd}=0$. El campo cumple las mismas ecuaciones complejas de Yang–Mills autodual en la convención de incidencia fijada. Los dos primeros valores siguen siendo independientes, pero $A_1=A_2=0$, luego $\mathcal B=0$. En cambio, el primer menor es $2a^{-3}\omega$ y la razón de ese menor con su valor en $a=1$ diverge. La conexión tampoco se extiende, como muestra el transporte sobre la dirección $a$ donde $\widetilde A_a=0$. Este control es un campo definido en el complemento. No se afirma haber construido una extensión holomorfa de su fibrado twistorial a través de las rectas excluidas.

**Corrección al método.** Conservar los tres menores transportados antes de formar un discriminante. Por ejemplo, en el cono $A_1$ detecta la transversal diagonal, pero se anula en $(a,b,c,d)=(1,1,1,-1)$, con $\Delta=-2$. Allí los otros menores mantienen el discriminante distinto de cero. La selección de observables debe confrontarse tanto con pérdidas por traza como con cancelaciones posteriores.

## 7. Reproducción y límites

Desde la raíz, con Python 3 y biblioteca estándar,

```sh
python3 -B ensayos/012/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

El [programa](calculo.py) usa la aritmética de Taylor del [011](../011/calculo.py). Diferencia los marcos en dos valores espectrales y recupera los coeficientes afines. Luego deriva la conexión e incluye los conmutadores al calcular $F$. El [CSV](datos.csv) usa ese cálculo y no la fórmula cerrada de la sección 3. La segunda carta y dos valores espectrales diferentes sirven de contraste en tres puntos reservados. Esta prueba corrigió un signo en la componente $M$ de la primera implementación. El discriminante solo no habría detectado el cambio global $M\mapsto-M$.

| Punto $(a,b,c,d)$ | $\Delta$ | $\mathcal R$ respecto de $(1,0,0,1)$ |
|---|---:|---:|
| $(2,1,3,2)$ | 1 | 1 |
| $(1,2,3,4)$ | −2 | 1/256 |
| $(1/2,0,0,1)$ | 1/2 | 256 |
| $(1/2,0,0,1/2)$ | 1/4 | 65536 |

El certificado polinómico quita de cada componente el factor $2/\Delta^3$ y compara el discriminante restante con $\Delta^4$ en 625 puntos enteros. Cada variable aparece con grado a lo sumo cuatro en la diferencia. Por interpolación sucesiva en cinco nodos distintos por variable, se comprueba la identidad polinómica. Los puntos del cono solo intervienen después de limpiar denominadores. También se verifica la conjugación simultánea con cambios de base distintos en los extremos del transporte y la pérdida de información del control degenerado.

La prueba se limita a un modelo holomorfo complejo de rango tres, con una carta plana y las direcciones de incidencia fijadas. No presupone un grupo compacto ni establece una singularidad gravitacional o una solución del problema googly. En particular el discriminante no es un observable escalar polinómico universal de la curvatura.

**Pregunta 013.** ¿Para un salto simple de tipo $(1,0,-1)$ con determinante de evaluación de cero simple, qué orden tiene la curvatura en un marco paralelo a una transversal cuando la conormal es nula? En el cono del 012 aparece orden tres en una transversal lisa. Estudiaré si el núcleo de evaluación del [010](../010/README.md) fuerza ese orden sin exigir holonomía con productos nulos, o si un término resonante del transporte introduce logaritmos. Se comparará el comportamiento de todas las componentes en una fibra fija.

## Fuentes y atribución

1. R. S. Ward (1977), [On self-dual gauge fields](https://doi.org/10.1016/0375-9601(77)90842-8). Correspondencia entre fibrados y campos de calibre.
2. A. D. Popov, [Self-Dual Yang–Mills: Symmetries and Moduli Space](https://arxiv.org/pdf/hep-th/9803183#page=18), §6.3. Rectas de salto y singularidades del potencial.
3. A. Ashtekar y J. Lewandowski, [Completeness of Wilson loop functionals on the moduli space of SL(2,C) and SU(1,1)-connections](https://arxiv.org/pdf/gr-qc/9304044#page=4), lemas 1–3. Antecedente sobre trazas, grupos de rotaciones nulas y órbitas no separables. El argumento de contracción en rango tres se ha dado directamente aquí.

La extensión y el divisor proceden del [informe inverso de Dot Jaguarcito](../../reportes/2026-12-31-ward-inversa-polar.md). La reconstrucción, los lazos, el discriminante relativo y el contraejemplo se derivan en este ensayo. No se establece prioridad bibliográfica.
