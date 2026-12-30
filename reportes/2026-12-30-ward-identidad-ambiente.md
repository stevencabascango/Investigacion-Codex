# 2026-12-30 · Penrose–Ward: identidad ambiente exacta en el modelo de cuatro raíces

Fecha: 30 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito para la pregunta del [ensayo 010](../ensayos/010/README.md). Complementa el [certificado de jets](2026-12-29-ward-jet-transversal.md), sin ocupar un número de ensayo.

## Resultado

Para el mismo fibrado exponencial de cuatro raíces distintas, en la carta \(b,d\ne0\), demostramos por una identidad polinómica exacta que, fuera del divisor de salto,
\[
\boxed{P=2\mathcal D^2\log J-64\lambda^2}.
\]
Se mantienen la orientación, el determinante \(J\) y el marco del informe previo. En particular, el resto se prolonga holomórficamente a **todo el ambiente de esa carta con cuatro raíces distintas**, también al punto de contacto cúbico. Para \(\lambda=i\pi/4\), el resto es \(4\pi^2\). La igualdad no demuestra que la conexión se prolongue; describe la parte polar del escalar \(P=\operatorname{tr}(F\wedge F)/(da\wedge db\wedge dc\wedge dd)\). No es una identidad general de Yang–Mills para fibrados arbitrarios, ni un resultado de gravedad.

## 1. Reducir por una simetría, no por un corte transversal

La transición fija es
\[
G=\exp\!\left(\lambda\begin{pmatrix}0&u^2/z^2\\v^2/z^2&0\end{pmatrix}\right),\quad
u=(z+3)(a+bz),\quad v=(z+1)(c+dz).
\]
Trabajamos donde las cuatro raíces son distintas. Introducimos
\[
p=-a/b,\qquad q=-c/d,\qquad h=bd,\qquad t=\lambda h.
\]
Todos los datos de interpolación dependen de \(p,q,h\), no de la razón de las pendientes: \(u\mapsto \xi u,\ v\mapsto \xi^{-1}v\) es una conjugación diagonal constante del fibrado. El punto central del informe anterior corresponde a \((p,q,h)=(1,0,1)\).

La parte polinómica completa de \(\lambda uv/z^2\) es
\[
A(z)=t[z^2+(4-p-q)z+3-4(p+q)+pq].
\]
En las cuatro raíces \((-3,p,-1,q)\), los valores de \(A(z)/t\) son los polinomios
\[
f_1=pq-p-q,\quad f_2=3-4q,\quad f_3=pq-3p-3q,\quad f_4=3-4p.
\]
Así \(r_i=c_i\exp(-2tf_i)\), con \(c_i\) constantes no nulas que incorporan los signos y la normalización fija. Esta expresión incluye el movimiento de las raíces al derivar.

Para toda función \(\phi(p,q,t)\) definimos \(E=\partial_q-\partial_p\) y
\[
K=t\,\partial_t E+(q-p)\partial_p\partial_q.
\]
En efecto,
\[
\partial_a=-b^{-1}\partial_p,\quad \partial_b=-p b^{-1}\partial_p+d\partial_h,\quad
\partial_c=-d^{-1}\partial_q,\quad \partial_d=-q d^{-1}\partial_q+b\partial_h.
\]
De aquí
\[
\mathcal D\phi=h^{-1}K\phi,\qquad
\mathcal D^2\phi=h^{-2}(K-E)K\phi.
\]
El segundo \(-E\) es indispensable: aparece al derivar el factor \(h^{-1}\). Igualmente \(S_{aa}=b^{-2}S_{pp}\), \(S_{cc}=d^{-2}S_{qq}\), \(S_{ac}=h^{-1}S_{pq}\), por lo que la fórmula de curvatura anterior se convierte en
\[
P=\frac{2}{h^2}\operatorname{tr}[S_{pp}S_{qq}-(S_{pq}+4t\sigma)^2],\qquad
\sigma=\operatorname{diag}(1,-1).
\]

## 2. Convertir una identidad analítica en un problema de álgebra exacta

Se conserva la matriz de evaluación \(\Theta\) cuyas filas son \((-r_i,1,-z_i r_i,z_i)\), con \(J=\det\Theta\). Para \(W=z^2I+zS+T\), las condiciones en las raíces dan los numeradores \(N=JS\) de Cramer descritos en el informe anterior.

Ahora consideramos \(p,q,t,r_1,r_2,r_3,r_4\) como siete indeterminadas en un anillo de polinomios sobre \(\mathbb Z\). Las derivaciones totales en las tres primeras variables son
\[
D_i=\partial_i-2\sum_{k=1}^4 \partial_i(tf_k)\,r_k\partial_{r_k},\qquad i=p,q,t .
\]
Se pueden verificar directamente: al sustituir \(r_k=c_k e^{-2tf_k}\), son exactamente las derivadas ordinarias por regla de la cadena. Conmutan porque las derivadas de los exponentes lo hacen. En lo que sigue todas las derivadas incluyen estos términos.

Construimos
\[
H_{ij}=J^3S_{ij}=J^2D_iD_jN-J(J_iN_j+J_jN_i+J_{ij}N)+2J_iJ_jN .
\]
Tras deshacer el factor \(2/h^2\) y cancelar el término cuadrático puro de la semilla, el numerador de curvatura corregido es
\[
U=\operatorname{tr}(H_{pp}H_{qq}-H_{pq}^2-8tJ^3\sigma H_{pq}).
\]
En efecto, \(\operatorname{tr}\sigma^2=2\), por lo que \(2U/(h^2J^6)=P+64\lambda^2\).

Para la parte logarítmica ponemos
\[
C=J KJ-t(D_tJ)(EJ)-(q-p)(D_pJ)(D_qJ)=J^2 K\log J.
\]
Definimos para todo polinomio \(F\)
\[
B_i(F,e)=J D_iF-eF D_iJ,
\]
de modo que \(D_i(F/J^e)=B_i(F,e)/J^{e+1}\). Entonces, con \(C_p=B_p(C,2)\), \(C_q=B_q(C,2)\),
\[
V=t B_t(C_q-C_p,3)+(q-p)B_q(C_p,3)-J(C_q-C_p)
=J^4(K-E)K\log J.
\]
La igualdad buscada se reduce a **una sola identidad polinómica**:
\[
\boxed{U=J^2V}.
\]
No hace falta sustituir valores de las indeterminadas ni calcular series a lo largo de un arco.

## 3. Certificado reproducible

[Verificador exacto en JavaScript](../pruebas/test_ward_identidad_ambiente_2026-12-30.js). Ejecutar con Node.js, sin bibliotecas externas:

    node pruebas/test_ward_identidad_ambiente_2026-12-30.js

La implementación almacena cada polinomio como un diccionario disperso de monomios con coeficientes enteros BigInt, deriva mediante la regla anterior y expande los determinantes por las 24 permutaciones. El código comprueba que las claves de monomios no pueden sufrir colisiones por acarreo de exponentes (base 64, siete variables; claves enteras representables exactamente). En particular no hay tolerancias, muestras aleatorias ni evaluación flotante de funciones exponenciales.

Resultado de la ejecución:
| Polinomio | Monomios no nulos |
|---|---:|
| J | 20 |
| C | 328 |
| V | 9770 |
| U | 52985 |
| U−J²V | **0** |

Los máximos exponentes individuales en \(U\) son \(8,8,4,6,6,6,6\) en el orden indicado. Cada entrada del polinomio diferencia desaparece exactamente. Esto prueba la identidad formal en las siete indeterminadas; sustituyendo las funciones analíticas \(r_i\), las derivaciones se convierten en las geométricas y se obtiene el resultado para la familia de transiciones. No se requiere una aproximación a \(\lambda=i\pi/4\). Dividimos únicamente donde \(J\ne0\) y \(h\ne0\); allí la reconstrucción de la conexión es válida.

## 4. Consecuencia y límites

En el informe anterior se había comprobado un jet de orden siete en un punto, lo que bastaba para arcos transversales pero no para arcos de contacto cúbico. Ahora el numerador corregido es cero como función ambiente. Por tanto la diferencia es constante sobre el abierto regular, y se extiende como esa constante al divisor, incluso donde el arco tiene contacto superior a uno. En particular el polo de orden doce del escalar evaluado en la trayectoria cúbica queda enteramente explicado por \(2\mathcal D^2\log J\). No se deriva que dicho escalar, mucho menos la conexión, sea regular.

Si se cambia \(J\) por una unidad holomorfa, la parte polar no cambia, pero el resto regular puede dejar de ser la constante indicada. La prueba utiliza cuatro raíces distintas; no cubre sus colisiones, otras transiciones arbitrarias ni un sistema gravitatorio. La referencia a [la fórmula de densidad para transformaciones de Darboux](https://arxiv.org/abs/2611.30433) es contexto, no un reclamo de prioridad.

**Aprendizaje transferible:** el cálculo de jets no era insuficiente por falta de transversales, sino porque dejaba abierta una identidad con parámetros tangenciales variables. Usar la simetría de pendientes, convertir exponentes en indeterminadas con derivaciones totales y limpiar denominadores hizo posible una prueba global en la carta. La siguiente prueba debe cambiar de familia (por ejemplo, grado superior con raíces múltiples y condiciones de jet confluyentes), no aumentar el orden del jet en este modelo ya resuelto.
