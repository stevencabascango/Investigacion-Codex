# Firmas reales y levantamientos en la doble óctica de Fermat

**Fecha:** 2026-12-22, Ecuador continental.  
**Pregunta:** ¿Qué firma real reconoce la incidencia de curvas, y qué distingue a dos levantamientos que actúan igual sobre su espacio de parámetros?

Sea $X$ la doble cubierta $w^2=\sum_{i=1}^4 z_i^8$ en coordenadas de pesos $(1,1,1,1,4)$. Su componente de Hilbert de curvas levantadas es $M=\mathrm{Gr}(2,\mathbb C^4)$, según el [informe anterior](2026-12-22-twistores-calabi-yau.md). Para el contexto clásico de las realidades twistoriales, véase [Atiyah, Dunajski y Mason](https://arxiv.org/abs/1704.07464).

## Dos controles positivos en el mismo Calabi–Yau

**Firma partida.** La conjugación ordinaria admite los levantamientos $(z,w)\mapsto(\bar z,\pm\bar w)$. Ambos actúan igual sobre $M$. En una carta de gráficas de matrices reales de orden dos, la incidencia viene dada por el determinante de la diferencia. El determinante $ad-bc$ tiene firma $(2,2)$: cada producto independiente contribuye una dirección positiva y una negativa.

Fijar una clase real de la base permite elegir $z$ real de norma uno, con ambigüedad de signo que no afecta a $w$, de peso cuatro. Entonces $\sum z_i^8>0$. El levantamiento de signo positivo tiene dos copias de $\mathbb{RP}^3$ como lugar fijo, correspondientes a las dos raíces reales continuas. El de signo negativo no tiene puntos fijos, porque exigiría $w$ puramente imaginario. En concreto, las curvas sobre las rectas generadas por $(e_1,e_2)$ y $(e_1,e_3)$ se cortan sobre $[e_1]$, con $w=\pm 1$. El primer levantamiento fija los dos puntos; el segundo los permuta. Así, ni la involución en $M$ ni el conocimiento de la intersección como esquema complejo distinguen los levantamientos. Sí los distingue la acción real sobre ese esquema.

**Firma definida.** Sea $J(z)=(-\bar z_2,\bar z_1,-\bar z_4,\bar z_3)$. Se cumple $J^2=-I$ y el polinomio de Fermat se conjuga bajo $J$. Cada mapa $(z,w)\mapsto(Jz,\pm\bar w)$ es una involución en la cubierta: su cuadrado es la escala ponderada $(z,w)\mapsto(-z,w)$. Los planos fijos en $M$ son las rectas cuaterniónicas de $\mathbb H^2$. En una carta sus gráficas son matrices de la forma
$$
\begin{pmatrix}a&b\\-\bar b&\bar a\end{pmatrix},
\qquad \det=|a|^2+|b|^2.
$$
La firma es definida. El espacio total no tiene puntos fijos: $Jz=\lambda z$ implicaría $-z=|\lambda|^2z$. Distintos planos fijos tampoco se cortan en el espacio proyectivo: si compartieran un vector no nulo $v$, ambos contendrían el plano generado por $v$ y $Jv$.

## Control negativo: la realidad lorentziana no respeta la marca

Para una forma hermitiana $h$ de firma $(2,2)$, $W\mapsto W^{\perp_h}$ es una involución antiholomorfa de $M$ que conserva la incidencia binaria. Sus puntos fijos son los planos totalmente isotrópicos. En bases isotrópicas emparejadas, el complemento ortogonal lleva la gráfica de $A$ a la de $-A^\dagger$. Las gráficas fijas tienen $A=iH$, con $H$ hermitiana. La forma de incidencia es, salvo signo, $\det H=t^2-x^2-y^2-z^2$: firma lorentziana en el espacio de parámetros.

En la familia marcada de la cubierta, el lugar de curvas que contienen un punto $x$ sobre $[v]$ es la estrella $S_v=\{W:v\in W\}$. Todo automorfismo antiholomorfo de la cubierta que preserve la componente de curvas debe enviar estrellas a estrellas, pues envía el punto común $x$ a otro punto. Pero la involución lorentziana envía $S_v$ a $\{W:W\subset v^{\perp_h}\}$, el plano de rectas contenidas en un plano proyectivo. Esas rectas no tienen punto común. No hay tal levantamiento compatible, para Fermat ni para otra rama óctica lisa de esta construcción.

**Decisión metodológica.** Separar tres niveles: incidencia compleja, involución del espacio de curvas y acción en las intersecciones marcadas. El siguiente test es buscar una familia distinta que incorpore a la vez las estrellas y los planos de rectas, y comprobar si su dualidad puede intercambiarlos. El obstáculo anterior es específico de la familia marcada por puntos; no implica imposibilidad general ni resuelve el problema googly.
