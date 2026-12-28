# 2026-12-28 · Penrose–Ward: un jet finito no detecta todas las rectas de salto

Fecha: 28 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito.

**Resultado.** En un corte complejo de un modelo de transición $SL_2$, la factorización exacta existe si y solo si $\cosh(tad)\ne0$. En sus ceros el fibrado restringido es $\mathcal O(1)\oplus\mathcal O(-1)$. Incluso un rival que coincide con la exponencial hasta cualquier orden prescrito en todo el solapamiento puede cambiar el conjunto de saltos. Esto comprueba trivialidad holomorfa en una recta, no reconstrucción gravitacional.

## Un criterio exacto en la recta

Usamos cartas con coordenadas $z$ y $z^{-1}$. Supongamos
$$
G=\begin{pmatrix}A&p/z\\qz&D\end{pmatrix},\qquad AD-pq=1,
$$
con $A,p,q,D$ constantes en $z$. Los marcos se relacionan por $s_-=G s_+$. Si $D\ne0$, multiplicar da
$$
G=\left(I+\frac{p}{Dz}E_{12}\right)
  \begin{pmatrix}D^{-1}&0\\0&D\end{pmatrix}
  \left(I+\frac{qz}{D}E_{21}\right).
$$
El primer factor es invertible y holomorfo en el infinito; los otros dos lo son en la carta de cero. Esto trivializa el fibrado. Si $D=0$, $pq=-1$. Multiplicar por la izquierda por $I-(A/qz)E_{12}$ cancela $A$. Un cambio constante de marco reduce la matriz antidiagonal restante a transiciones $z,z^{-1}$, con grados $1,-1$ en algún orden.

**Control independiente.** Una sección de $E(-1)$ satisface $s_-=zG s_+$. El lado derecho se extiende en cero y el izquierdo en infinito, luego es un vector constante. Su segunda componente en cero es nula, así que es $(c,0)^\top$. Multiplicar por $(zG)^{-1}$ da $s_+=(Dc/z,-qc)^\top$. Hay una sección no nula exactamente cuando $D=0$; en ese caso el espacio tiene dimensión uno. Esto distingue los dos tipos sin depender del marco usado para la factorización.

## Exponencial y controles de orden finito

Sea $f=(u^0)^2/z$, $g=(u^1)^2/z$ y $G_t=\exp(t(fE_{12}+gE_{21}))$. En el corte $u^0=a$, $u^1=dz$ (aquí $d$ es un parámetro complejo), el cuadrado del exponente es $x^2 I$ con $x=tad$. Entonces
$$
A=D=\cosh x,\qquad p=ta^2\,\frac{\sinh x}{x},\qquad q=td^2\,\frac{\sinh x}{x}.
$$
Se usa la extensión entera de $\sinh x/x$, sin elegir raíz. Para $ad\ne0$, los saltos están exactamente en $tad\in i\pi(\mathbb Z+1/2)$. El coeficiente $p/D$ del factor normalizado en infinito tiene polos genuinos allí; su Taylor alrededor de cero tiene radio $\pi/(2|ad|)$. Para $a=0$ o $d=0$ no hay salto. Un polo de ese factor no afirma por sí solo una singularidad de curvatura.

Para un control polinómico, fijemos $N\ge1$ y comparemos
$$
H_0=(I+tfE_{12})(I+tgE_{21}),\qquad
H_N=H_0(I+t^{N+1}fE_{12}).
$$
Las dos transiciones tienen determinante uno y coinciden hasta orden $N$ inclusive en cada punto del solapamiento. En el corte, la entrada inferior derecha es $1$ para $H_0$ y $1+t^{N+2}a^2d^2$ para $H_N$. Con $a=d=1$, $N=2$ y $t=e^{i\pi/4}$, solo salta $H_2$.

También se puede partir de la **propia exponencial**: $\widetilde G_t=G_t(I+\kappa t^{N+1}fE_{12})$ coincide con ella hasta orden $N$ en todo el solapamiento. En el corte su entrada inferior derecha es $D(t)+\kappa t^{N+1}a^2q(t)$. Elijamos $ad\ne0$ y $t_*\ne0$ con $D(t_*)q(t_*)\ne0$, y fijemos $\kappa=-D(t_*)/[t_*^{N+1}a^2q(t_*)]$. Entonces $G_{t_*}$ es trivial en la recta pero $\widetilde G_{t_*}$ salta. No se contradice la trivialidad local en un entorno del parámetro cero.

**Siguiente prueba.** Al descongelar los demás coeficientes de la recta, comprobar la multiplicidad transversal mediante el determinante local para secciones de $E(-1)$, no mediante el polo de un marco particular. Aquí solo se resuelve el corte indicado. Para el contexto matemático: [Ward, correspondencia original](https://doi.org/10.1016/0375-9601(77)90842-8) y [Popov, §6](https://arxiv.org/pdf/hep-th/9803183#page=18). No se obtiene un resultado lorentziano ni una solución del problema de Googly.

## Ampliación del 28 de diciembre: el divisor exacto en la familia de cuatro parámetros

El cálculo se extiende a $u=a+bz$, $v=c+dz$ con la transición $G=\exp(t[[0,u^2/z],[v^2/z,0]])$. **Para $t\ne0$ el divisor intrínseco de salto es**
$$
\cosh(t(ad-bc))=0.
$$
Es reducido y liso en cada punto, con tipo $\mathcal O(1)\oplus\mathcal O(-1)$; fuera de él el tipo es $\mathcal O^2$. El caso $t=0$ es trivial para todos los parámetros.

Pongamos $\sigma=\operatorname{diag}(1,-1)$, $A=t(ad+bc+bdz)$ y $M=tac/z$. En $uv\ne0$ las columnas de $P=\left(\begin{smallmatrix}u&u\\v&-v\end{smallmatrix}\right)$ diagonalizan el exponente con autovalores $\pm(A+M)$. Para no introducir polos al pasar por sus ceros, usamos la matriz polinómica
$$
Q=uvP^{-1}=\tfrac12\begin{pmatrix}v&u\\v&-u\end{pmatrix}.
$$
La identidad $QG=e^{(A+M)\sigma}Q$ se extiende por holomorfía. Para la glosa de $E(-1)$, $s_-=zG s_+$, las expresiones
$$
w_+=e^{A\sigma}Q s_+,\qquad w_-=z^{-1}e^{-M\sigma}Q s_-
$$
coinciden y definen una inyección $E(-1)\to\mathcal O^2$. El factor $z^{-1}Q$ es holomorfo en infinito porque $Q$ tiene grado a lo sumo uno.

Si $ad-bc\ne0$, las formas homogéneas tienen ceros distintos. En cada cero el mapa pierde un rango, y el determinante se anula simplemente, por lo que el cociente es un rascacielos de longitud uno en cada punto. En el cero de $u$ la imagen de $Q$ es la recta diagonal y $A=tbc$ si el cero es finito: se sustituye $z=-a/b$ (esto incluye cero). En infinito, $b=0$, el factor exponencial del marco de infinito evalúa a la identidad y $tbc=0$. Análogamente en el cero de $v$ se usa la recta antidiagonal y $A=tad$ (en infinito $d=0$). Un vector constante $w$ debe por tanto satisfacer
$$
e^{-tbc}w_1-e^{tbc}w_2=0,\qquad
e^{-tad}w_1+e^{tad}w_2=0.
$$
El determinante de estas dos condiciones es $2\cosh(t(ad-bc))$. Esto calcula la cohomología relativa: cerca de cada punto con formas independientes, los dos rascacielos se mueven en secciones disjuntas sobre el espacio de parámetros; tanto ellos como $\mathcal O^2$ tienen imagen directa superior nula en las fibras. Núcleo y conúcleo de la matriz de restricciones calculan $H^0$ y $H^1$ de $E(-1)$. No se está leyendo un polo de un marco elegido. En el cero, la matriz tiene rango uno. Además $\sinh$ no se anula en los ceros de $\cosh$ y $d(ad-bc)$, entendido como diferencial en los cuatro parámetros, es no nulo cuando $ad-bc\ne0$. Esto prueba lisura y multiplicidad uno para $t$ fijo no nulo. Por Birkhoff–Grothendieck y $\det E\simeq\mathcal O$, la dimensión de $H^0(E(-1))$ distingue exactamente los tipos indicados.

Si las formas son proporcionales y no nulas, el exponente es una matriz constante diagonalizable por un conjugado constante, multiplicada por un polinomio de Laurent; sus exponentes diagonales se dividen entre las dos cartas. Si una forma es nula, queda una transición unipotente cuyo polinomio de Laurent se divide aditivamente. No hay salto en ninguno de esos casos.

**Control transversal para el ensayo 010.** El corte $b=c=0$ no distingue $ad$ de $ad-bc$. En un salto del corte, manteniendo $t,a,d$ fijos y no nulos, el primer término sensible a $b,c$ del determinante normalizado arriba es $-2t\sinh(tad)\,bc$. Si $a=d=1$ y $b=c=1/10$, el primer salto para $t=iy$, $y>0$, es $y=\pi/(2\cdot0.99)$ en vez de $\pi/2$. Activar solo $b$ o solo $c$ no desplaza ese salto. Este control no establece una condición de realidad, una singularidad de curvatura ni una solución gravitacional.
