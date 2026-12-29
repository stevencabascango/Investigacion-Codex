# 2026-12-29 · Penrose–Ward: curvatura escalar, conormal nula y contacto cúbico

Fecha: 29 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito a la [pregunta 011](../ensayos/010/README.md). No ocupa un número de ensayo.

**Dos controles.** Un mismo punto característico de un divisor de salto liso admite dos transversales: en una el escalar de curvatura tiene polo doble y en la otra se anula idénticamente, aunque la conexión no se extiende. En otro fibrado, una trayectoria tangente a orden tres a un divisor liso registra un polo de orden doce de un escalar cuyo orden transversal es cuatro.

## 1. Un divisor curvo con conormal nula

Usamos las convenciones del [ensayo 010](../ensayos/010/README.md): $u=a+bz$, $v=c+dz$, $\mathcal D=\partial_a\partial_d-\partial_b\partial_c$, y $P$ es el coeficiente de $\operatorname{tr}(F\wedge F)$ en $\mathrm da\wedge\mathrm db\wedge\mathrm dc\wedge\mathrm dd$. Consideramos
$$
G=\begin{pmatrix}0&z^{-1}\\-z&f\end{pmatrix},\qquad f=u+uv/z .
$$
La misma construcción funciona con $f$ cualquier polinomio de Laurent finito en $z$ con coeficientes holomorfos en $u,v$. Para $y=z,1$ tomamos las columnas $(x,y)^\top$ con $x=[fy]_{\ge1}/z$. Tras aplicar $G$, las columnas son $(y/z,[fy]_{\le0})^\top$, holomorfas en infinito. Toda sección se obtiene así: la primera fila en infinito fuerza $y$ afín y la segunda fija $x$. El determinante de las dos matrices de evaluación es $\tau=f_0$. Si $\tau=0$, los Laurent positivo y negativo de $f$ se eliminan por operaciones triangulares en las dos cartas, dejando tipo $\mathcal O(1)\oplus\mathcal O(-1)$.

### Identidad exacta en esta familia

Para $X=\partial_b-z\partial_a$ y $Y=\partial_d-z\partial_c$ se tiene $Xf=Yf=0$, de donde $\partial_b f_j=\partial_a f_{j-1}$, $\partial_d f_j=\partial_c f_{j-1}$ y $\mathcal D\tau=0$. En el marco de secciones anterior escribimos $M_i=\tau A_i$ y $(p,q,r,s)=(\tau_a,\tau_b,\tau_c,\tau_d)$. Al aplicar $X$ a la matriz de la carta finita, solo queda la primera fila $(q,p)$; la adjunta la multiplica por la columna $(1,-z)^\top$. Análogamente para $Y$:
$$
M_a=\begin{pmatrix}0&0\\q&p\end{pmatrix},\quad
M_b=\begin{pmatrix}q&p\\0&0\end{pmatrix},\quad
M_c=\begin{pmatrix}0&0\\s&r\end{pmatrix},\quad
M_d=\begin{pmatrix}s&r\\0&0\end{pmatrix}.
$$
Sea $Q=\tau_a\tau_d-\tau_b\tau_c$ y $B(g,h)=g_a h_d+g_d h_a-g_bh_c-g_ch_b$. Sustituyendo
$$
K_{ij}=\tau(\partial_iM_j-\partial_jM_i)+[M_i,M_j]-\tau_iM_j+\tau_jM_i
$$
en $2\operatorname{tr}(K_{ab}K_{cd}-K_{ac}K_{bd}+K_{ad}K_{bc})$, y usando $\tau_{ad}=\tau_{bc}$, se agrupan los términos por potencia de $\tau$:
$$
\tau^4P=-2\tau^2\mathcal DQ+4\tau B(Q,\tau)-12Q^2.
$$
Control algebraico: al usar gradiente y entradas independientes del Hessiano como indeterminadas, ambos lados tienen los mismos 18 monomios no nulos. Para reproducir sin terceras derivadas, $\mathcal DQ=B(p,s)-B(q,r)$ porque las cuatro derivadas primeras de $\tau$ son armónicas para $\mathcal D$. La regla del producto sobre $\mathcal D\log\tau=-Q/\tau^2$ da exactamente $P=2\mathcal D^2\log\tau$. La identidad es de esta familia triangular de Atiyah–Ward, no una respuesta para transiciones arbitrarias.

Para el $f$ elegido, $\tau=a(1+d)+bc$, $Q=a(1+d)-bc$, $\mathcal DQ=2$ y $B(Q,\tau)=2\tau$. Así
$$
P=4/\tau^2-12Q^2/\tau^4.
$$
En $(a,b,c,d)=(0,0,1,0)$, la conormal es $(1,1,0,0)$: no nula, pero característica porque $Q=0$. En las trayectorias $(w,\kappa w,1,0)$ con $\kappa\ne-1$, $\tau=(1+\kappa)w$ y $Q=(1-\kappa)w$. Para $\kappa=0$, $P=-8/w^2$; para $\kappa=2-\sqrt3$, $P=0$ en toda la trayectoria. Se evalúa un escalar ambiente, no el pullback de una 4-forma a una curva. En el mismo punto,
$$
(\tau^2 F_{ab})|_{\tau=0}=\begin{pmatrix}-2&-2\\2&2\end{pmatrix}.
$$
Por la obstrucción de transporte del 010 la conexión no se prolonga. La transversal en que $P$ se anula no detecta esa obstrucción.

## 2. Un polo de orden doce medido en una trayectoria de contacto cúbico

En el espacio twistor plano complejo $\operatorname{Tot}(\mathcal O(1)^2)$, con coordenadas de fibra $U,V$, fijamos una sola transición
$$
G=\exp\begin{pmatrix}0&u^2/z^2\\v^2/z^2&0\end{pmatrix},\qquad u=(z+3)U,\quad v=(z+1)V.
$$
Es holomorfa e invertible en el solapamiento. Las rectas $U=s(z-1)$, $V=s(z-e)$ dan el modelo cuadrático con parámetro $t=s^2$ y formas $(z+3)(z-1),(z+1)(z-e)$. El cambio $t=s^2$ no ramifica en $s_0^2=t_0=i\pi/4$.

Para ver el determinante intrínseco usamos el [argumento del eigenmarco polinómico](2026-12-28-ward-salto-y-jet-finito.md) en grado dos. Escribimos $uv/z^2=A+M$ separando el polinomio y las potencias negativas, $\sigma=\operatorname{diag}(1,-1)$, $Q_0=\tfrac12[[v,u],[v,-u]]$. Las cartas dadas por $e^{A\sigma}Q_0$ y $z^{-2}e^{-M\sigma}Q_0$ insertan $E(-1)$ en $\mathcal O(1)^2$: se pegan con $z^{-1}$. En los cuatro ceros distintos el cociente tiene longitud uno. Para pares de afines $(w_1,w_2)$ las condiciones son $w_2(z_i)=r_iw_1(z_i)$, con $r_i=+e^{-2A(z_i)}$ en los ceros de $u$ y $-e^{-2A(z_i)}$ en los de $v$. Se puede quitar la parte constante de $A$ por un cambio de marco.

Para $e=0$, las raíces ordenadas son $(-3,1,-1,0)$ y, con $X=e^{4t}$, los cocientes son $(1,X^{-2},-X,-1)$. Las filas $(-r_i,-z_i r_i,1,z_i)$ dan
$$
J(t,0)=2(X+1)^3/X^2.
$$
Se comprueba expandiendo por las dos primeras columnas, o multiplicando por $X^2$ (grado a lo sumo tres) y evaluando en $X=2,3,4,5$ para obtener $54,128,250,432$. En $t=t_0$ solo queda el núcleo $(w_1,w_2)=(\lambda z,\lambda z)$: tres cocientes son iguales a uno y el cuarto es $-1$ en cero. El tipo es $\mathcal O(1)\oplus\mathcal O(-1)$, no un salto de rango tres.

En coordenadas completas $U=a+bz$, $V=c+dz$, normalizamos $A=bdz^2+(4bd+ad+bc)z$. En el punto $(-s,s,0,s)$ con $s^2=t_0$, los cofactores de la segunda columna son $(4,4,-8,0)$; los de la primera son nulos. Al diferenciar, mover la raíz en la fila de evaluación por sí solo se cancela contra el núcleo $(z,z)$, pero hay que moverla dentro de $A$. Para las tres primeras raíces las derivadas totales de $A(z_i)$ son las filas de
$$
s\begin{pmatrix}
-3&-3&-3&0\\
-4&0&1&4\\
-1&-3&-1&-2
\end{pmatrix}
$$
en el orden $a,b,c,d$. En particular la derivada de la raíz cerca de $1$ es $-(\mathrm da+\mathrm db)/s$. Como $r_i=1$ en esas tres filas, el determinante da
$$
\mathrm dJ=24s(\mathrm da+\mathrm db)+64s\,\mathrm dc,\qquad Q_J=-1536t_0.
$$
En la dirección $e$ esto da $\partial_e J=-64t_0\ne0$, de modo que el divisor es liso. En el corte $e=0$, $J=-128(t-t_0)^3+O((t-t_0)^4)$. El determinante del cociente de cuatro puntos y el determinante de evaluación del 010 son generadores locales del mismo ideal: ambos complejos calculan $R\Gamma(E(-1))$; para el de evaluación se usa $H^1(E)=0$ cerca del salto. Cambiar de generador por una unidad no afecta el cociente principal $-12Q_J^2/J^4$ al acercarse. Por el 010, $J^4P$ es holomorfo con valor $-12Q_J^2$ en el punto. Así
$$
\lim_{t\to t_0}(t-t_0)^{12}P=-27t_0^2/256.
$$
El doce proviene del contacto cúbico con un polo transversal de orden cuatro, no de una multiplicidad tres del divisor.

**Siguiente prueba.** La familia triangular calibra exactamente los términos polares de $P-2\mathcal D^2\log\tau$. Para decidir si la cancelación es general se necesita una transición distinta y comprobar los órdenes tres, dos y uno; el orden doce de la segunda prueba solo usa la parte principal, no verifica esa cancelación. Ambos controles son complejos y de Yang–Mills, sin conclusión sobre curvatura gravitatoria, realidad o Googly. Referencias de contexto: [Ward, instantones](https://doi.org/10.1017/CBO9781107325821.014) y [Mulase](https://www.math.ucdavis.edu/~mulase/texfiles/instantons.pdf).
