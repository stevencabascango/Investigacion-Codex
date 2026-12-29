# Ensayo 010 · Cuándo la curvatura delata una recta de salto

**29 de diciembre de 2026 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Programa](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_010.py) · [Informes](../../reportes/)

## Pregunta y respuesta

La ampliación del [informe de Dot Jaguarcito](../../reportes/2026-12-28-ward-salto-y-jet-finito.md) ya calculó el divisor $\cosh(t(ad-bc))=0$ y el término mixto que pedía el [009](../009/README.md). Quedaba una cuestión distinta. ¿El salto simple produce una singularidad de curvatura que sobreviva a un cambio de marco? ¿La detecta siempre la traza cuadrática?

**Resultado local.** En las hipótesis de la sección 1, la conexión no admite extensión holomorfa a través del salto. En el marco de secciones la curvatura tiene un polo doble. Para la forma invariante $\operatorname{tr}(F\wedge F)=P\,\mathrm{vol}$, el coeficiente de orden cuatro depende exclusivamente de la conormal. Si $\tau=0$ define el salto y $\mathrm{vol}=\mathrm da\wedge\mathrm db\wedge\mathrm dc\wedge\mathrm dd$, resulta

$$
\boxed{\left.\tau^4 P\right|_{\tau=0}
=-12\left(\tau_a\tau_d-\tau_b\tau_c\right)^2\big|_{\tau=0}.}
$$

En la exponencial el coeficiente nunca se anula en el salto. En un segundo modelo, con conormal nula para la forma cuadrática de arriba, $P$ es idénticamente cero aunque la conexión sea singular. El criterio de éxito era distinguir un defecto del marco de una obstrucción de extensión y someter el indicador escalar a un caso adverso.

## 1. Del núcleo de evaluación a la parte polar

Trabajamos sobre un abierto de $\mathbb C^4$. La recta $L\simeq\mathbb{CP}^1$ tiene coordenadas de incidencia $u=a+bz$, $v=c+dz$. Una transición holomorfa $G(u,v,z)\in SL_2(\mathbb C)$ en el solapamiento satisface $XG=YG=0$ para

$$
X=\partial_b-z\partial_a,\qquad Y=\partial_d-z\partial_c.
$$

Suponemos una base holomorfa en los parámetros de dos secciones globales por recta, con matrices de evaluación $H_-=G H_+$ en las dos cartas. En cada fibra $H_\pm$ tienen las secciones como columnas. Su determinante común $\tau$ es constante en la recta por compacidad. Se exige que $\mathrm d\tau\ne0$ en el salto y que allí el tipo sea $\mathcal O(1)\oplus\mathcal O(-1)$. Estas condiciones sobre la evaluación forman parte de la hipótesis. En particular no basta conocer el conjunto de ceros sin su multiplicidad. Los dos ejemplos exhiben las matrices.

Fuera del divisor, $H_\pm^{-1}XH_\pm$ coinciden. Son afines en $z$ porque en infinito $X$ tiene a lo sumo un polo simple. Lo mismo vale para $Y$. Definimos $A$ mediante

$$
A_b-zA_a=H_+^{-1}XH_+,\qquad A_d-zA_c=H_+^{-1}YH_+.
$$

El cambio de columnas $H_\pm\mapsto H_\pm g$ induce $A\mapsto g^{-1}Ag+g^{-1}\mathrm dg$. Tomamos $F=\mathrm dA+A\wedge A$. La compatibilidad da $F(X,Y)=0$ para todo $z$. La traza de $A$ es $\mathrm d\log\tau$ por Jacobi. Restar la mitad de esa forma por la identidad da la conexión de traza cero con la misma curvatura.

**Lema.** Escribamos $B=\tau A$, holomorfa por la adjunta, $R=B|_{\tau=0}$ como lista de sus cuatro coeficientes, y $n=(p,q,r,s)=(\tau_a,\tau_b,\tau_c,\tau_d)$ en el punto. Tras un cambio constante de base de secciones,

$$
R_a=\begin{pmatrix}0&0\\-q&p\end{pmatrix},\quad
R_b=\begin{pmatrix}q&-p\\0&0\end{pmatrix},\quad
R_c=\begin{pmatrix}0&0\\-s&r\end{pmatrix},\quad
R_d=\begin{pmatrix}s&-r\\0&0\end{pmatrix}.
$$

En efecto, en la fibra de salto solo $\mathcal O(1)$ aporta secciones. La evaluación de una base se reduce a dos formas lineales independientes, luego su núcleo es una recta que podemos escribir como $\mathbb C(1,z)^\top$ mediante una base de determinante uno. La imagen de $R_b-zR_a=\operatorname{adj}(H_+)XH_+$ está en ese núcleo. Una columna afín proporcional a $(1,z)^\top$ tiene multiplicador constante, pues el término lineal del multiplicador produciría un término cuadrático. La traza $q-zp$ fija entonces la fila de multiplicadores $(q,-p)$. Para $Y$ se obtiene $(s,-r)$. Esto demuestra el lema, sin elegir una factorización meromorfa en el divisor.

**Curvatura.** Al derivar $B/\tau$ se obtiene

$$
K_{ij}=(\tau^2 F_{ij})|_{\tau=0}=[R_i,R_j]-n_i R_j+n_j R_i.
$$

Poniendo $U(p,q)=2\left(\begin{smallmatrix}-pq&p^2\\-q^2&pq\end{smallmatrix}\right)$, resultan $K_{ab}=U(p,q)$, $K_{cd}=U(r,s)$, $K_{ac}=K_{bd}=0$ y

$$
K_{ad}=-K_{bc}=
\begin{pmatrix}-ps-qr&2pr\\-2qs&ps+qr\end{pmatrix}.
$$

Como $n\ne0$, al menos uno de los dos bloques $U$ es no nulo. La traza ordinaria de matrices de orden dos da
$2\operatorname{tr}(K_{ab}K_{cd}-K_{ac}K_{bd}+K_{ad}K_{bc})=-12(ps-qr)^2$.
Esto prueba la fórmula inicial. Al reemplazar $\tau$ por $h\tau$ con $h$ invertible, los dos lados se multiplican por $h^4$ sobre el divisor. El orden cuatro se detecta transversalmente donde $ps-qr\ne0$. En un punto característico solo se concluye la anulación de ese coeficiente.

## 2. Un cambio singular de marco tampoco elimina la obstrucción

Que $K\ne0$ en un marco especial aún deja una objeción. Podría existir un marco que fuera singular respecto al anterior y regularizara la conexión. Para descartarlo elegimos un índice $i$ con $n_i\ne0$ y una recta de parámetros transversal por el punto, variando solo esa coordenada en $w$. Tomamos $w>0$ real tendiendo a cero dentro de esa recta compleja. La conexión completa de la sección 1 tiene componente

$$
A_w=\frac{R_i/n_i}{w}+O(1).
$$

El residuo es de rango uno y traza uno. En base constante es el proyector ortogonal $D=\operatorname{diag}(1,0)$. Para el transporte $V'=-A_w V$ desde $w_0>0$, el cambio $\ell=\log(w_0/w)$ da $\partial_\ell V=(D+O(e^{-\ell}))V$. La desigualdad de norma da $\|V\|=O(w^{-1})$. Para $(V^{-1})^\dagger$ el término constante es $-D$, semidefinido negativo, por lo que $\|V^{-1}\|=O(1)$ al integrar el error integrable. El producto de normas se conserva al pasar a la conexión sin traza, ya que el transporte cambia por un escalar.

Si existiera una extensión holomorfa, en un marco paralelo a lo largo de esa recta las componentes de curvatura en las coordenadas originales quedarían acotadas. Dos marcos paralelos difieren por una matriz constante. Entonces $V^{-1}F_{jk}V$ sería acotada, lo que implicaría $F_{jk}=O(w^{-1})$ para todo $j,k$. Pero algún $K_{jk}\ne0$ exige crecimiento de orden $w^{-2}$. Contradicción. Se transportan los valores del tensor en direcciones fijas del espacio ambiente, pues el pullback de una 2-forma a una curva sería cero.

## 3. Reconstrucción independiente en la familia exponencial

Tomamos la transición del informe anterior y escribimos $\Delta=ad-bc$, $x=t\Delta$, $C=\cosh x$, $S=1/C$, $T=\tanh x$. Sea $t\ne0$. A partir de las dos direcciones propias del exponente y cancelando los ceros de $u,v$ se obtienen los marcos

$$
G=\exp\left(\frac t z\begin{pmatrix}0&u^2\\v^2&0\end{pmatrix}\right),\quad
H_+=\begin{pmatrix}
\cosh(tdu)&-u\sinh(tbv)/v\\
-v\sinh(tdu)/u&\cosh(tbv)
\end{pmatrix},
$$

$$
H_-=\begin{pmatrix}
\cosh(tcu/z)&u\sinh(tav/z)/v\\
v\sinh(tcu/z)/u&\cosh(tav/z)
\end{pmatrix}.
$$

Los cocientes se prolongan por $\sinh y/y$. Las sumas hiperbólicas y $tuv/z-tdu=tcu/z$, $tuv/z-tbv=tav/z$ dan $GH_+=H_-$. Ambos determinantes valen $C$. En un cero de $C$ se tiene $\Delta\ne0$ y el tipo de salto lo da el informe. Para ver la independencia de las secciones allí, $tdu-tbv=x$ y $\sinh x=\pm i$. La segunda columna de $H_+$ es $\sinh(x)\,u/v$ veces la primera donde se puede dividir. El cociente no es constante. Así hay dos secciones independientes aunque sus valores sean dependientes en cada punto.

Evaluando las derivadas de la sección 1 se obtiene, con $\alpha=a\,\mathrm db-b\,\mathrm da$, $\beta=c\,\mathrm dd-d\,\mathrm dc$, $\xi=a\,\mathrm dd-b\,\mathrm dc$ y $\eta=c\,\mathrm db-d\,\mathrm da$,

$$
A=t\begin{pmatrix} T\xi&-S\alpha\\-S\beta&-T\eta\end{pmatrix}.
$$

Para comprobar la curvatura se usan $\mathrm dx=t(\xi-\eta)$, $\mathrm dT=S^2\mathrm dx$, $\mathrm dS=-ST\mathrm dx$ y $\xi\wedge\eta+\alpha\wedge\beta=\Delta(\mathrm da\wedge\mathrm dd-\mathrm db\wedge\mathrm dc)$. Con $H=\operatorname{diag}(1,-1)$ y unidades matriciales $E_{ij}$,

$$
F_{ad}=-F_{bc}=fH,\quad F_{ab}=gE_{12},\quad F_{cd}=gE_{21},\quad
F_{ac}=F_{bd}=0,
$$

$$
f=t(T+xS^2),\qquad g=-2tS(1-xT),\qquad P=-4f^2+2g^2.
$$

Para $x_k=i\pi(k+1/2)$, $w=x-x_k$, se tiene $T=\coth w$, $S^2=-1/\sinh^2 w$. Por tanto

$$
\lim_{w\to0} w^4P=-12t^2 x_k^2\ne0.
$$

Coincide con la sección 1 usando $\tau=w$ porque $\tau_a\tau_d-\tau_b\tau_c=t^2\Delta=t x_k$ en el salto. Para $t=0$ la transición es la identidad.

**Una extrapolación que falla.** Inspirados por las fórmulas de densidad para instantones ADHM [4], comprobamos si $2\mathcal D^2\log C$ recupera $P$, con $\mathcal D=\partial_a\partial_d-\partial_b\partial_c$. Para una función $h(x)$ se cumple $\mathcal D h=t(xh''+2h')$, luego $\mathcal D^2 h=t^2(x^2h^{(4)}+6xh'''+6h'')$. Al sustituir,

$$
P=2\mathcal D^2\log C-4t^2.
$$

En $x=0$ se obtienen $8t^2$ frente a $12t^2$. Multiplicar $C$ por la unidad $\exp(-x^2/6)$ absorbe la diferencia sin cambiar el divisor. La parte regular de esta receta exige una normalización. Esto no refuta una identidad ADHM bajo sus propias hipótesis.

## 4. Contraejemplo a usar solo la traza

Para intentar refutar el diagnóstico elegimos una transición con dependencia de una sola coordenada de incidencia,

$$
G_0=\begin{pmatrix}0&z^{-1}\\-z&u\end{pmatrix},\qquad
H_+=\begin{pmatrix}a+bz&b\\z&1\end{pmatrix},\qquad
H_-=G_0H_+=\begin{pmatrix}1&z^{-1}\\0&a\end{pmatrix}.
$$

Las columnas son secciones independientes incluso para $a=0$, donde la primera es $z$ veces la segunda en la carta finita. Allí, sumar $b$ veces la primera columna de $G_0$ a la segunda y permutar columnas reduce la transición a potencias $z^{-1},-z$. El salto tiene tipo $(1,-1)$ y $\tau=a$ es simple. Su conormal es no nula como covector, pero tiene norma cuadrática cero.

Fuera de $a=0$ dividimos la primera columna de ambos marcos por $a$. La reconstrucción da

$$
A_a=-H/a,\qquad A_b=E_{12},\qquad A_c=A_d=0,\qquad
F_{ab}=-2E_{12}/a .
$$

Es la única componente independiente no nula. Por tanto $P=0$ en todo el complemento. En el calibre paralelo en $a$ obtenido con $g=\operatorname{diag}(a,1/a)$ se tiene $A'_a=0$ y $F'_{ab}=-2E_{12}/a^3$. Ese polo no puede eliminarse en un marco paralelo por conjugación constante a lo largo de la transversal. Los órdenes uno y tres en estos dos calibres son compatibles con el orden dos en la base de secciones holomorfa inicial. El orden de una entrada aislada no es invariante.

## 5. Evidencia, límites y decisión

Desde la raíz del proyecto, con Python 3 y biblioteca estándar,

```sh
python3 -B ensayos/010/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

- **Identidad exacta.** Se evalúa la diferencia de los dos lados de la fórmula principal sobre $\{-2,-1,0,1,2\}^4$ con enteros. Cada entrada de $K$ es cuadrática, luego la diferencia tiene grado a lo sumo cuatro en cada variable. La interpolación univariada sucesiva convierte estas 625 evaluaciones en una comprobación polinómica. La reducción geométrica requiere la demostración de la sección 1.
- **Control independiente.** Se diferencian numéricamente los dos marcos sobre cinco configuraciones, incluidas formas proporcionales y una forma idénticamente nula. Se compara la derivada de $A$ más su conmutador con las seis componentes cerradas de $F$. Los casos reservados $k=-2,2$ usan $bc\ne0$, $t$ complejo y una aproximación oblicua al salto. El ejemplo nulo se comprueba con fracciones.
- **Datos.** En el [CSV](datos.csv), $t=1$, $a=1$, $b=c=0$ y $d=x_k+w$ para la exponencial. Con $w=10^{-3}$, la parte real de $w^4P$ vale $29{,}6088132033$ en $k=0$ y $266{,}479318829$ en $k=1$, frente a $3\pi^2$ y $27\pi^2$. El error vuelve a crecer al acercarse más por la precisión finita de la posición del cero. En el control nulo, el paso representa $a$ y se registra la entrada superior derecha de $F'_{ab}$.

**Decisión metodológica.** La factorización explícita calcula toda la curvatura para un ejemplo. El núcleo de evaluación da la parte principal para toda la clase indicada. Cuando el invariante escalar pierde información, el transporte paralelo distingue una singularidad real del problema de extensión de un artefacto de coordenadas en la fibra.

El resultado es local y complejo. No se impone realidad lorentziana o euclídea, acción finita ni extensión algebraica a todo $\mathbb{CP}^3$. Se estudia curvatura de Yang–Mills. No se deduce una singularidad gravitacional ni una solución del problema googly.

**Pregunta 011.** Para saltos simples del mismo tipo, ¿se prolonga holomórficamente $P-2\mathcal D^2\log\tau$? Su término de orden cuatro se cancela por la fórmula inicial. Falta controlar los órdenes tres, dos y uno. Un cambio de $\tau$ por una unidad solo añade un término holomorfo local. Buscaré primero un contraejemplo con divisor curvo y conormal característica, donde el coeficiente de orden cuatro no da información.

## Antecedentes y atribución

1. R. S. Ward (1977), [On self-dual gauge fields](https://doi.org/10.1016/0375-9601(77)90842-8). Correspondencia entre campos y fibrados complejos.
2. A. D. Popov, [Self-Dual Yang-Mills: Symmetries and Moduli Space](https://arxiv.org/pdf/hep-th/9803183), §§4 y 6. Factorización con parámetros, libertad de calibre y rectas de salto.
3. M. Mulase (1979), [Poles of Instantons and Jumping Lines of Algebraic Vector Bundles on P³](https://doi.org/10.3792/pjaa.55.185). Antecedente para el divisor de salto de instantones algebraicos. Sus hipótesis globales no se presuponen aquí.
4. H. Osborn (1979), [Calculation of multi-instanton determinants](https://doi.org/10.1016/0550-3213(79)90347-X). Para la expresión de densidad ADHM, véase también [Kaplunovsky, Melnikov y Sonnenschein, ec. (72)](https://arxiv.org/pdf/1501.04655#page=30). La comparación diferencial de la sección 3 se verifica directamente en nuestras convenciones.

El divisor de la exponencial y su tipo de salto proceden del [informe del 28 de diciembre](../../reportes/2026-12-28-ward-salto-y-jet-finito.md). El lema local, el argumento de transporte y los cálculos de curvatura se derivan aquí. No se establece prioridad bibliográfica.
