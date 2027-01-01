# Ensayo 013 · Crecimiento cúbico y logaritmos en el transporte de Ward

**1 de enero de 2027 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Cálculo](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_013.py) · [Informes temáticos](../../reportes/)

## 1. Dos preguntas que el cono dejaba juntas

En el [012](../012/README.md) la curvatura, al compararla en una fibra fija, tenía un polo triple. ¿Qué parte de ese resultado sobrevive si los transportes dejan de conmutar con la curvatura? El criterio de éxito exige controlar las seis componentes simultáneamente en cualquier arco transversal y decidir si el desarrollo es meromorfo.

**Resultado local.** Para el salto simple y la conormal isotrópica especificados abajo, la curvatura transportada multiplicada por $w^3$ siempre tiene límite no nulo como tensor. Sin embargo, en rango tres dos campos con el mismo divisor y el mismo transporte en el arco pueden diferir por un término $w^k\log w$ para cualquier entero $k\ge0$. Por tanto un número prefijado de coeficientes iniciales no decide la meromorfía. La parte dominante sigue detectando la singularidad.

## 2. Hipótesis y reducción a dos dimensiones

Trabajamos localmente sobre $\mathbb C^4$ con rectas de incidencia $(a+bz,c+dz)$ y un fibrado twistorial holomorfo de rango $r\ge2$ y determinante trivializado. Suponemos una base holomorfa de secciones por recta, evaluada en las cartas por $H_\pm$, con determinante común $\tau$. Fuera de $D=\{\tau=0\}$ trivializa cada recta. En el punto $x_*$ el tipo es $\mathcal O(1)\oplus\mathcal O^{r-2}\oplus\mathcal O(-1)$ y exigimos

$$
n=d\tau(x_*)=(p,q,u,v)\ne0,\qquad pv-qu=0.
$$

La segunda igualdad expresa que la conormal es nula para la forma cuadrática, aunque sea un covector distinto de cero. Basta imponerla en el punto. Tomamos un arco holomorfo $\gamma(0)=x_*$, $T=\gamma'(0)$, $\kappa=n(T)\ne0$. El parámetro es $w$. En una rama de $\log w$ con argumento acotado resolvemos $V'=-A(\dot\gamma)V$. Estudiamos

$$
\widehat F_{ij}=V^{-1}F_{ij}(\gamma(w))V,\qquad F=dA+A\wedge A.
$$

Se evalúan las componentes **ambientales**. El pullback de una 2-forma al arco sería cero. Cambiar el marco paralelo solo conjuga por una matriz constante. Restar la parte escalar de $A$ no afecta al cálculo, pues $\operatorname{tr}A=d\log\tau$ y el transporte cambia por un escalar.

Usamos la convención del [010, §1](../010/README.md). El operador $X=\partial_b-z\partial_a$ da $A_b-zA_a=H^{-1}XH$ y análogamente $Y=\partial_d-z\partial_c$. Las transiciones son constantes bajo ambos operadores. Por la adjunta, $\tau A$ es holomorfa. Escribamos $R_i=(\tau A_i)(x_*)$. El núcleo de la evaluación en la fibra central recorre las rectas $\mathbb C(e_1+ze_2)$ en $S=\langle e_1,e_2\rangle$ en una base constante adecuada. En efecto, las dos secciones de $\mathcal O(1)$ tienen esa relación tras elegir sus signos y las de los sumandos triviales son independientes en cada punto.

Cada columna de $R_b-zR_a$ está en ese núcleo y es afín en $z$. Por tanto su multiplicador es constante. Aplicando también la traza y repitiendo para $Y$ obtenemos filas $\alpha,\beta$ tales que

$$
(R_a,R_b,R_c,R_d)=(-e_2\alpha,e_1\alpha,-e_2\beta,e_1\beta),
\qquad \alpha|_S=(q,-p),\quad\beta|_S=(v,-u).
$$

Las entradas restantes de las filas pueden diferir. La conormal isotrópica da un núcleo común de dimensión uno $L\subset S$ para las dos restricciones. El residuo $B=R(T)/\kappa$ toma valores en $S$, mata $L$ y tiene traza uno. Su restricción a $S$ es un proyector de rango uno. En particular $B^3=B^2$. Definimos

$$
P=B^2,\quad Q=I-P,\quad N=B-P.
$$

Aquí $P$ proyecta sobre la recta propia de valor uno, $N^2=PN=NP=0$, $N|_S=0$. Esta $P$ es una matriz, distinta de la densidad escalar de los informes anteriores.

## 3. Prueba del límite

Al derivar la conexión se obtiene

$$
K_{ij}=(\tau^2F_{ij})(x_*)=[R_i,R_j]-n_iR_j+n_jR_i .
$$

Sobre $S$, cada $R_i$ mata $L$ e induce el escalar $n_i$ en $S/L$. Así cada $K_{ij}$ envía $S$ a $L$ y mata $L$. Hay una componente no nula en $S$, pues

$$
K_{ab}|_S=2\binom{p}{q}(-q,p),\qquad
K_{cd}|_S=2\binom{u}{v}(-v,u).
$$

Como $\operatorname{im} P$ complementa a $L$ en $S$, la lista $QK_{ij}P$ es no nula. Cada término toma valores en $L$.

Escribamos $A(\dot\gamma)=B/w+A_0+O(w)$. El cambio $U=(Q+wP)V$ elimina el exponente entero. En efecto $(Q+wP)^{-1}=Q+w^{-1}P$, y al derivar se cancela $P/w$. Resulta

$$
U'=-(J/w+D(w))U,\qquad J=N+QA_0P,
$$

con $D$ holomorfa. La corrección $QA_0P$ recoge la resonancia. Su cuadrado es cero y al multiplicarla por $N$ a la derecha da cero, luego $J^3=0$.

Hay una solución $U=H(w)e^{-J\log w}$ con $H(0)=I$ holomorfa e invertible cerca de cero. Para verlo, expandir $D,H$ en potencias ordinarias da

$$
(kI+\operatorname{ad}_J)H_k=-\sum_{i=0}^{k-1}D_i H_{k-1-i},\qquad k\ge1 .
$$

Como $\operatorname{ad}_J$ es nilpotente, la inversa es una suma finita con norma a lo sumo $C/k$. En norma submultiplicativa con $\|I\|=1$, si $\|D_i\|\le M\rho^{-i}$, los coeficientes de la solución de $h'=CMh/(1-w/\rho)$, $h(0)=1$, mayoran los de $H$ en norma. Esto prueba convergencia.

En ese marco, antes de conjugar por las exponenciales, la expresión

$$
G_{ij}=w^3 H^{-1}(Q+wP) F_{ij}(\gamma(w))(Q+w^{-1}P)H
$$

es holomorfa con valor $G_{ij}(0)=QK_{ij}P/\kappa^2$. Lo crucial es que $JG_{ij}(0)=G_{ij}(0)J=0$, porque $J$ mata $L$ y $PJ=0$. Las exponenciales son polinomios en el logaritmo de grado a lo sumo dos. Por tanto

$$
\boxed{w^3\widehat F_{ij}
=e^{J\log w}G_{ij}e^{-J\log w}
=\frac{QK_{ij}P}{\kappa^2}+O\bigl(|w|(1+|\log w|^4)\bigr).}
$$

En cualquier otra normalización hay una conjugación constante. El límite conjunto es no nulo, aunque alguna componente pueda anularse. Una extensión holomorfa permitiría un marco paralelo regular sobre el arco, lo que contradice este crecimiento. La conclusión es invariante bajo cambios de calibre en el complemento del divisor.

**Criterio exacto.** Todas las componentes son meromorfas en cero si y solo si $[J,G_{ij}(w)]$ se anula como germen para cada par. La vuelta alrededor del origen conjuga por $\exp(2\pi iJ)$. Su acción trivial sobre $G$ equivale a conmutar con $J$ porque el logaritmo de una matriz unipotente es un polinomio finito en su diferencia con la identidad. Recíprocamente, al conmutar, desaparecen las exponenciales y queda $w^{-3}G$. En ese caso el tensor tiene polo exactamente triple.

## 4. Contraejemplo con transporte idéntico

Tomemos $m\ge0$ entero, $h=\epsilon a^m c^2$, $\theta=(1,h,a)^\top$, $\phi_1=e_1$, $\phi_2=e_2+d e_3$. En el fibrado trivial torcido por $\mathcal O(1)$ imponemos valor en $\langle\theta\rangle$ en cero y en $\langle\phi_1,\phi_2\rangle$ en infinito. Son condiciones twistoriales porque dependen de $(a,c)$ en cero y de $(b,d)$ en infinito. Se trata de la modificación en dos nodos del [informe de rango tres](../../reportes/2026-12-30-ward-rango-tres.md).

La modificación es localmente libre. En un marco adaptado cada dirección prohibida se multiplica por una coordenada local del nodo. El grado baja de tres a cero al imponer dos condiciones en cero y una en infinito. Las secciones globales son exactamente las columnas y combinaciones constantes de

$$
H(z)=(\theta,z\phi_1,z\phi_2)=
\begin{pmatrix}1&z&0\\h&0&z\\a&0&dz\end{pmatrix}.
$$

Su determinante en la carta ambiente es $z^2\tau$, $\tau=a-dh$. El factor $z^2$ corresponde a las dos direcciones modificadas en cero. En infinito el marco ambiente de $\mathcal O(1)$ da el factor $1/z$ que se elimina allí. En el origen $e_1$ está permitido en ambos nodos, $e_2$ en uno y $e_3$ en ninguno. Eso da precisamente el tipo $(1,0,-1)$. Para $m\ge1$ el divisor local es siempre $a=0$, pues $1-\epsilon a^{m-1}c^2d$ es unidad. Para $m=0$ solo se exige isotropía en el origen.

### Cálculo por dos vías

La primera vía usa $\Theta=(\theta,\phi_1,\phi_2)$. Para un vector $(0,y,t)^\top$ sus coordenadas en $\Theta$ son $(U,-U,y-hU)$ con $U=(t-dy)/\tau$. Aplicando esto a las derivadas de las columnas de $H$ en $z\ne0,\infty$ se obtiene, con $U_a=(1-dh_a)/\tau$, $U_c=-dh_c/\tau$ y matrices elementales $E_{ij}$,

$$
\begin{aligned}
 A_a&=U_aE_{11},&
 A_b&=U_aE_{21}+(hU_a-h_a)E_{31},\\
 A_c&=U_cE_{11}-E_{13}/\tau,&
 A_d&=U_cE_{21}+(hU_c-h_c)E_{31}-(E_{23}+hE_{33})/\tau .
\end{aligned}
$$

Sobre $\gamma(w)=(w,0,0,\lambda w)$ las cuatro matrices coinciden para toda la familia. En concreto $A(\dot\gamma)=(E_{11}-\lambda E_{23})/w$. Una matriz paralela común es

$$
V=\operatorname{diag}(w^{-1},1,1)+\lambda\log w\,E_{23}.
$$

Al calcular $F$ hay que derivar **antes** de poner $c=0$. Allí $h$ y sus primeras derivadas se anulan pero $h_{cc}=2\epsilon a^m$. En particular $\partial_c A_d=-2\epsilon w^m(\lambda E_{21}+E_{31})$ en el arco, mientras $\partial_d A_c$ y $[A_c,A_d]$ se anulan allí. De las otras derivadas y conmutadores salen $F_{ab}=-2w^{-2}E_{21}$ y $F_{ad}=w^{-2}E_{23}$. La conjugación da la lista completa

$$
\begin{aligned}
\widehat F_{ab}&=-2w^{-3}E_{21},&
\widehat F_{ad}&=-\widehat F_{bc}=w^{-2}E_{23},\\
\widehat F_{ac}&=\widehat F_{bd}=0,&
\widehat F_{cd}&=2\epsilon w^{m-1}
\bigl(\lambda(\log w-1)E_{21}-E_{31}\bigr).
\end{aligned}
$$

La segunda vía en [Python](calculo.py) invierte $H$ en dos nodos y utiliza los jets racionales de [011](../011/calculo.py) y las operaciones matriciales de [012](../012/calculo.py). Interpola las dos expresiones afines, deriva en las cuatro variables y extrae exactamente los coeficientes en $L=\log w$ con $L=0,1,-1$. Es interpolación formal de grado a lo sumo dos porque aquí $V$ y su inversa son afines en $L$. Los tres valores no son aproximaciones numéricas del logaritmo.

| Parámetros | Coeficiente de $\log w$ en $(\widehat F_{cd})_{21}$ | Qué descarta |
| --- | --- | --- |
| $\epsilon=0$, $\lambda=1$ | $0$ | Que un transporte con logaritmo lo fuerce en la curvatura |
| $\epsilon=1$, $\lambda=0$ | $0$ | Que todas las transversales deban verlo |
| $\epsilon=\lambda=1$, $m=0$ | $2/w$ | Que la isotropía puntual excluya logaritmos divergentes de potencia negativa |
| $\epsilon=\lambda=1$, $m=1$ | $2$ | Que baste un divisor plano característico |
| $\epsilon=1$, $\lambda=-2$, $m=9$ | $-4w^8$ | Que baste inspeccionar hasta grado siete |

**Refutación independiente por monodromía.** Para $\lambda\epsilon\ne0$, al dar una vuelta $\widehat F_{cd}$ cambia en $4\pi i\epsilon\lambda w^{m-1}E_{21}$. También se obtiene conjugando por la inversa de $I+2\pi i\lambda E_{23}$ a la izquierda y por esa matriz a la derecha. Un cambio constante de marco conserva el carácter no nulo de la diferencia. Frente al control $\epsilon=0$, elegir $m>k+1$ oculta la diferencia hasta cualquier grado prefijado $k$. Incluso los jets del dato $\theta$ en el origen coinciden hasta grado $m+1$. La imposibilidad de un corte uniforme se refiere a esta clase sin cota de grado.

## 5. Balance y continuación

La sola inspección del residuo falla como prueba de meromorfía. Incluso el transporte completo coincide en los dos casos. Separar el término dominante y calcular la acción de la monodromía sobre la curvatura distinguió ambos bajo el mismo arco. El mecanismo perdido por la restricción prematura fue una derivada transversal de segundo orden. Se conservarán los jets ambientales hasta haber formado $F$.

La [tabla reproducible](datos.csv) recoge 12 evaluaciones. Los [siete controles](../../pruebas/test_ensayo_013.py) incluyen un caso reservado fuera de la tabla con $(m,\epsilon,\lambda,w)=(6,-5/2,-3/7,2/5)$, otros nodos espectrales, un punto exterior al arco, cuatro residuos algebraicos y la comprobación de la ecuación de transporte. El argumento para todo $m$ y todo rango en §3 depende de las identidades, no del tamaño de la tabla.

Desde la raíz, con la biblioteca estándar de Python 3,

```sh
python3 -B ensayos/013/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

**Límites.** El resultado local sobre el término principal exige transversalidad y cero simple del determinante de evaluación. No trata arcos tangentes, saltos múltiples, condiciones de realidad ni el problema googly. El ejemplo con logaritmos es de rango tres. Los datos se transportan a una fibra común y se conservan hasta conjugación constante. No se reconstruye el fibrado a partir de esa lista.

**Pregunta elegida para el 014.** En rango dos, si la conormal es isotrópica en todo el divisor liso, ¿puede la resonancia $QA_0P$ producir curvatura transportada con logaritmos en una transversal? Allí $N=0$. El primer experimento será comparar un divisor plano con uno característico curvo, permitiendo un fondo de Ward regular con curvatura no nula. El criterio será exhibir un conmutador no nulo o demostrar su anulación como germen. Eliminar el tercer sumando separa la resonancia del mecanismo explícito del §4.

## Fuentes y atribución

- R. S. Ward (1977), [On self-dual gauge fields](https://www.sciencedirect.com/science/article/pii/0375960177908428). Correspondencia de campos autoduales con fibrados complejos.
- J. C. Nimmo, C. R. Gilson y Y. Ohta (2000), [Applications of Darboux transformations to the self-dual Yang–Mills equations](https://doi.org/10.4213/tmf1932). Covariancia del problema lineal bajo transformaciones de Darboux.
- B. Dubrovin y M. Mazzocco (2007), [On the reductions and classical solutions of the Schlesinger equations, §2, teorema 2.1](https://people.sissa.it/~dubrovin/Papers/2007/dubrovin_mazzocco_2007_irma.pdf#page=12). Exposición de la forma local de Levelt para sistemas fuchsianos. Se ha demostrado directamente el caso requerido.
- El [informe sobre el problema inverso](../../reportes/2026-12-31-ward-inversa-polar.md) motivó el control por transporte del 012. La reducción del límite y la familia con igual transporte son derivaciones de este ensayo. No se reivindica prioridad bibliográfica.
