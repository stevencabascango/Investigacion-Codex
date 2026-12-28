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
