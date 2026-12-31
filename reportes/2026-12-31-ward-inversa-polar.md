# 2026-12-31 · Penrose–Ward inverso: componentes que la densidad escalar puede detectar y perder

Fecha: 31 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito, continuación del [teorema polar para tipos centrales arbitrarios](2026-12-30-ward-salto-arbitrario.md). No ocupa un número de ensayo.

**Pregunta.** ¿La parte polar de \(P=\operatorname{tr}(F\wedge F)/(da\,db\,dc\,dd)\) determina todo el divisor de salto con multiplicidades? No. En la carta plana compleja, para cada componente prima del divisor, el orden polar *genérico* es exactamente uno de \(4,2,0\). Los dos primeros permiten recuperar su multiplicidad; las componentes invisibles pueden perderse por completo, incluso si son singulares. Los órdenes 1 y 3 no son órdenes genéricos de una componente irreducible, aunque pueden aparecer en términos subdominantes y en restricciones a trayectorias.

## 1. Componente no característica

Sea \(\tau=h^m u\) cerca de un punto liso genérico de una componente prima, donde \(u\) es unidad y \(m\ge1\). El resultado anterior da
\[
P\equiv 2m\mathcal D^2\log h\pmod{\mathcal O},
\qquad \mathcal D=\partial_a\partial_d-\partial_b\partial_c.
\]
La última derivación de un logaritmo que produce cuatro denominadores es \(-6\,dh^{\otimes4}/h^4\). Si \(q(dh)=h_a h_d-h_b h_c\), resulta
\[
h^4P|_{h=0}=-12m\,q(dh)^2|_{h=0}.
\]
Si la conormal no es nula para \(q\), este coeficiente es no nulo. En la misma función definitoria \(h\), dividirlo por \(-12q(dh)^2\) da la multiplicidad \(m\). Cambiar \(h\) por una unidad no altera la razón sobre el divisor, pues ambos numerador y denominador se multiplican por la cuarta potencia de esa unidad. La ubicación de la componente visible se lee de la propia parte polar meromorfa, no del valor de \(P\) en una trayectoria.

## 2. Componente característica lisa: fórmula exacta de orden doble

En una carta donde podemos tomar una ecuación \(h=a-f(b,c,d)\), una conormal nula sobre toda la componente equivale a
\[
f_d+f_b f_c=0 .
\]
En los otros casos se puede usar un cambio lineal de coordenadas que preserve el símbolo determinantal (por ejemplo, cambios de bases de determinante uno en filas y columnas de las coordenadas de incidencia). La nulidad es ahora una identidad de funciones en \((b,c,d)\), pues \(f\) no depende de \(a\).

Con esta normalización, \(q(dh)=0\) incluso fuera de \(h=0\), y \(\mathcal D h=f_{bc}\). Por tanto \(\mathcal D\log h=f_{bc}/h\). Una segunda derivación da
\[
\mathcal D^2\log h=
-\frac{f_{bbcc}}{h}
-\frac{f_{bc}^2+f_{bcd}+f_c f_{bbc}+f_b f_{bcc}}{h^2}.
\]
Derivar la ecuación característica en \(b,c\) muestra que el segundo numerador, con su signo negativo, es \(f_{bb}f_{cc}\). Obtenemos la identidad exacta
\[
\boxed{\mathcal D^2\log h=\frac{f_{bb}f_{cc}}{h^2}-\frac{f_{bbcc}}{h}.}
\]

Hay dos posibilidades genéricas:

- Si \(f_{bb}f_{cc}\not\equiv0\), la componente tiene un polo doble y permite recuperar \(m\) por el coeficiente \(h^2P/(2 f_{bb}f_{cc})\) sobre su abierto genérico.
- Si \(f_{bb}f_{cc}\equiv0\), uno de los factores es idénticamente cero en la carta analítica conexa, luego \(f_{bbcc}=0\) también y la contribución desaparece del todo.

En particular, una componente nula no es necesariamente invisible, pero tampoco produce por sí sola un polo simple genérico. No se ha supuesto que la conexión pueda extenderse.

## 3. Controles genuinos de rango dos

Para construirlos basta el fibrado extensión
\[
0\to\mathcal O(-1)\to E\to\mathcal O(1)\to0
\]
sobre una vecindad twistorial. La clase se representa por una función de Čech \(g(u,v,z)\) en la intersección de dos cartas, para \(\mathcal O(-2)\). En una recta \(u=a+bz,\ v=c+dz\), el mapa de conexión de \(E(-1)\) es un escalar, la clase de \(g\) en \(H^1(\mathcal O(-2))\), esto es, el coeficiente de \(z^{-1}\) en esa convención. Sea \(\tau\) dicho coeficiente. Cuando no se anula, \(H^0(E|_L(-1))=0\) y el fibrado de grado cero es trivial. Cuando se anula, la extensión de la recta se escinde y tiene tipo \((1,-1)\).

**Polo cuádruple e invisibilidad.** Los representantes \(u/z+v/z^2\) y \(u/z\) dan \(\tau=a+d\) y \(\tau=a\) respectivamente. El primero da \(P\equiv-12/(a+d)^4\); el segundo da \(P\equiv0\). Así un fibrado trivial y la segunda extensión tienen la misma parte polar escalar pero distintos divisores de salto.

**Componente característica no plana, polo doble.** Cerca del origen, pongamos
\[
f=\frac{b^2+c^2-2dbc}{2(1-d^2)},\quad h=a-f,\quad
\tau=\frac{h}{\sqrt{1-d^2}}.
\]
Aquí
\[
f_b=\frac{b-dc}{1-d^2},\quad f_c=\frac{c-db}{1-d^2},
\quad f_d=-f_bf_c,\quad f_{bb}=f_{cc}=\frac{1}{1-d^2},\quad f_{bc}=-\frac{d}{1-d^2}.
\]
Se comprueba \(\mathcal D\tau=0\); la derivada logarítmica en \(d\) del prefactor es \(d/(1-d^2)\). Por la fórmula de la sección 2,
\[
\boxed{P\equiv\frac{2}{(1-d^2)^2h^2}\pmod{\mathcal O}.}
\]
La palabra característica se refiere al símbolo de \(\mathcal D\). Es un divisor curvo en el mismo ambiente plano complejo.

Para no limitar este control a una función armónica formal, damos un representante explícito de la extensión. Con \(\omega=v/z\), tomamos la rama holomorfa \(\sqrt{1-\omega^2}=1\) en \(\omega=0\) y
\[
g=\frac{u}{z\sqrt{1-\omega^2}}
-\frac{u^2}{2z^3(1-\omega^2)^{3/2}}
-z(1-\sqrt{1-\omega^2}).
\]
Es holomorfo en el solapamiento anular de las cartas si se reduce la vecindad de la recta central. Para verificar su coeficiente de \(z^{-1}\), sea \(C_\ell=\binom{2\ell}{\ell}/4^\ell\). La primera serie aporta
\[
\sum_{\ell\ge0} C_\ell(a d^{2\ell}+2\ell bc\,d^{2\ell-1})
=\frac{a}{\sqrt{1-d^2}}+\frac{bcd}{(1-d^2)^{3/2}},
\]
omitiendo el segundo sumando para \(\ell=0\). La segunda aporta \(-b^2/(2(1-d^2)^{3/2})\), porque solo contribuye el término de mayor grado espectral de \(u^2v^{2\ell}\). La tercera aporta \(-c^2/(2(1-d^2)^{3/2})\), ya que \(1-\sqrt{1-\omega^2}=\sum_{\ell\ge0}C_\ell\omega^{2\ell+2}/(2\ell+2)\) y \(\binom{2\ell+2}{2}/(2\ell+2)=(2\ell+1)/2\). La suma es exactamente \(\tau\). Esto realiza el salto con polo doble mediante un fibrado holomorfo, no solo mediante una hipersuperficie candidata.

## 4. Intersecciones y componentes singulares

En un anillo local regular de funciones analíticas, factorizamos un determinante no idénticamente nulo como \(\tau=u\prod_i h_i^{m_i}\), con factores primos distintos. La derivación de logaritmos es aditiva:
\[
P\equiv 2\sum_i m_i\mathcal D^2\log h_i\pmod{\mathcal O}.
\]
No aparecen términos cruzados autónomos de las intersecciones. En un punto genérico de cada factor, las contribuciones de los otros son regulares. De esta manera, si la contribución de uno es invisible en su punto liso genérico, es holomorfa en la vecindad local entera: es una función meromorfa con denominador una potencia de \(h_i\), cuya valuación en ese factor es no negativa. La divisibilidad por la potencia se comprueba en el anillo factorial local. No puede aparecer un nuevo polo exclusivamente soportado en el lugar singular de codimensión al menos dos.

**Intersección visible/invisible en rango dos.** El representante \(u^2/(2z^2)+uv/z^3\) da \(\tau=b(a+d)\). Las dos componentes son lisas y se cortan transversalmente en \(b=a+d=0\). Su parte polar sigue siendo \(-12/(a+d)^4\): coincide con la de la extensión que solo tiene \(\tau=a+d\), incluso cerca de la intersección. Este control no se obtiene añadiendo una línea trivial.

**Componente singular irreducible e invisible.** Sea \(h=ad-bc\). Es un cono cuadrático de rango cuatro, irreducible sobre \(\mathbb C\), con vértice singular en el origen. Aquí \(q(dh)=h\), \(\mathcal Dh=2\), y
\[
\mathcal D\log h=\frac1h,\qquad \mathcal D(1/h)=-\frac2{h^2}+\frac{2h}{h^3}=0.
\]
Se realiza como determinante de salto de un fibrado de rango tres:
\[
0\to\mathcal O(-2)\to E\to\mathcal O(1)^{\oplus2}\to0.
\]
Elegimos las dos clases en \(\mathcal O(-3)\) representadas por \(u/z^2\) y \(v/z^2\). Al torcer por \(-1\), las secciones del cociente son constantes de dimensión dos y \(H^1(\mathcal O(-3))\) tiene base de Laurent \(z^{-2},z^{-1}\). La matriz de conexión tiene columnas \((a,b)^\top,(c,d)^\top\); por tanto \(\tau=ad-bc\). El tipo central es \((1,1,-2)\), el rango tres tiene determinante trivial y fuera del cono es trivial sobre las rectas. La parte polar de su densidad es cero en toda la vecindad, aun siendo singular el divisor. Esto usa el teorema de tipos arbitrarios, no una hipótesis de salto simple.

**Componente singular irreducible y visible.** Para contrastarla, el representante \(u^2/z+u^2/z^3+v^2/z+v^2/z^3\) en rango dos da \(\tau=a^2+b^2+c^2+d^2\), otra cuádrica irreducible con vértice singular. Su \(q(d\tau)=4(ad-bc)\) no desaparece genéricamente sobre ella; por ejemplo, en \((1,i\sqrt2,0,1)\), \(\tau=0\) pero \(ad-bc=1\). El polo genérico es cuádruple. Ser singular no implica ni visibilidad ni invisibilidad.

## 5. Lo que recupera exactamente la parte polar

Para determinantes holomorfos en una vecindad de la carta plana, el conjunto de componentes visibles y sus multiplicidades queda determinado por la parte polar meromorfa, usando el coeficiente genérico de orden cuatro o de orden dos según el caso. Las componentes invisibles no pueden recuperarse con ese dato. La clasificación es genérica por componente; evaluar solo a lo largo de arcos puede ocultar o aumentar el orden por contacto y no equivale a conocer una función meromorfa ambiente.

En particular, otra familia con el mismo dato escalar puede diferir por componentes invisibles con multiplicidad, pero no por una componente visible que aparezca con multiplicidad distinta. Esto clasifica la pérdida de información para el **divisor determinantal**, no permite reconstruir de él todo el fibrado, su tipo de splitting en cada punto, ni su conexión.

**Siguiente test.** La densidad escalar pierde por completo la cuádrica nula de rango tres construida arriba. Para decidir si otro invariante distingue esa extensión de un fondo regular debemos comparar curvatura matricial o transporte en una carta común, sin tomar la anulación de \(P\) como prueba de regularidad. La pregunta es local, compleja y de Yang–Mills; no es una afirmación gravitatoria o una solución de Googly. No se reivindica prioridad.
