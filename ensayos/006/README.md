# Ensayo 006 · Estabilidad de cuatro sondas al romper la simetría

**23 de diciembre de 2026 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Programa](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_006.py) · [Informes temáticos](../../reportes/)

## Pregunta y resultado

¿Se puede mejorar el diseño del [ensayo 005](../005/README.md) moviendo por separado alturas y azimuts cuando la razón de errores es $d=7/60$? Exigimos una prueba para todas las perturbaciones pequeñas, descontando rotaciones, y buscamos también un competidor lejano.

**Resultado.** El diseño de altura $h_*=0{,}0822892724\ldots$ es un mínimo local estricto, salvo rotaciones y reordenamientos. Hay una garantía más amplia. Si una sonda puede tomarse como polo de modo que las otras tres tengan alturas en $[-1/5,1/2]$, ningún diseño mejora su valor $K=1{,}7265860336\ldots$. Las alturas pueden ser distintas y los azimuts arbitrarios. La garantía de clasificación es $\gamma>2\varepsilon K$, de modo que un $K$ menor es mejor.

**Objeción que sí prosperó.** El mismo argumento de estabilidad funciona con $d=3/20$, y allí el tetraedro supera al mínimo local. La prueba delimita una región, y la optimalidad global en $7/60$ queda abierta.

## 1. Qué se minimiza

Para rectas de grafos $L_A=\{[Av:v]\mid 0\ne v\in\mathbb C^2\}$ en $\mathbb{CP}^3$, con $A,B$ matrices complejas de orden dos, un encuentro equivale a que $G=(A-B)^\dagger(A-B)$ tenga núcleo. En coordenadas de Pauli $G=cI+r\cdot\sigma$, $c$ es la semitraza y $\lambda_{\min}=c-\|r\|$. La intensidad en una sonda de Bloch $n_j\in S^2$ es $c+n_j\cdot r$. Su error absoluto está acotado por $\varepsilon>0$ y el de una lectura auxiliar de $c$ por $\delta$. Suponemos $c\ge\gamma>0$ y se promete $\lambda_{\min}=0$ o $\lambda_{\min}\ge\gamma$.

El ensayo 005, sección 1, construye dos explicaciones de una misma lectura en la frontera de indecisión. Su criterio exacto para $d=\delta/\varepsilon$ usa

$$
K_N(d)=\max\{s+\|x\|:0\le s\le d,\ |n_j\cdot x-s|\le1,\ j=0,1,2,3\}.
$$

La simetría simultánea de $s,x$ permite restringir a $s\ge0$. Si las sondas no generan $\mathbb R^3$ ponemos $K_N=+\infty$. La medida usa una estructura hermítica auxiliar y pierde la acción unitaria izquierda en $A-B$. El resultado concierne a la incidencia con separación espectral prometida y cuatro sondas fijas. No reconstruye la geometría curva ni establece una interpretación física del ruido.

## 2. Teorema de la franja

Supongamos $0<d\le1/6$. Escribamos $U=1+d$, $A_0=U^2+d^2+1/3$, $B_0=dU$ y

$$
h_*=\frac{2B_0}{A_0+\sqrt{A_0^2-4B_0^2}},\qquad
F(h)=\frac{4(1/3+(d-Uh)^2)}{1-h^2},\qquad b=\sqrt{F(h_*)},\qquad M=d+\sqrt{U^2+b^2}.
$$

Sea $n_0$ un polo tal que $h_i=n_0\cdot n_i\in[-1/5,1/2]$ para $i=1,2,3$. **Entonces $K_N(d)\ge M$.** Hay igualdad exactamente para alturas $h_*$ y azimuts separados $120°$ respecto de ese polo. En particular el mínimo es local estricto entre todas las cuaternas módulo rotaciones y permutaciones. La condición de franja se conserva en un entorno porque $0<h_*<d/U\le1/7$.

### Demostración por recubrimiento de un círculo

La derivada de $F$ tiene el signo de $A_0h-B_0(1+h^2)$, que cambia de negativo a positivo en $h_*$ entre 0 y $d/U$. La otra raíz es recíproca. La identidad

$$
F(h)-b^2=\frac{(4U^2+b^2)(h-h_*)^2}{1-h^2}
$$

se obtiene al multiplicar por $1-h^2$ y observar la raíz doble. El [ensayo 005, sección 3](../005/README.md) demuestra que el trío regular de altura $h_*$ realiza $M$ en todo el politopo.

Tomemos ahora azimuts cualesquiera, giremos el polo al norte y fijemos solo la sección $s=d$, $x=(y,U)$ con $y\in\mathbb R^2$. Para cada vector horizontal unitario $e_i$ de azimut $\phi_i$, la banda de la sonda correspondiente se reduce a

$$
-q(h_i)\le e_i\cdot y\le p(h_i),\qquad
p(h)=\frac{1+d-Uh}{\sqrt{1-h^2}},\qquad
q(h)=\frac{1-d+Uh}{\sqrt{1-h^2}}.
$$

Si $K_N\le M$, ningún punto factible de esta sección tiene $\|y\|>b$. Por ello, en el círculo de radio $b$, los arcos cerrados donde alguna banda alcanza o rebasa su límite deben cubrir el círculo. Si faltara un punto, las seis desigualdades serían estrictas y podríamos aumentar su radio.

Cada banda aporta dos arcos opuestos, con semianchos $\alpha=\arccos(\min(1,p/b))$ y $\beta=\arccos(\min(1,q/b))$. Los arcos vacíos cuentan como cero. En toda la franja se tiene $p,q>b/2$. En efecto, $p$ decrece y $q$ crece, pues el numerador de la derivada de $q$ es $U+(1-d)h>0$. Además

$$
\frac b2\le\sqrt{1/3+d^2},\qquad
p(1/2)=U/\sqrt3>\sqrt{1/3+d^2},\qquad
q(-1/5)\ge\frac{3}{\sqrt{24}}>\sqrt{1/3+1/36}.
$$

La primera desigualdad usa $F(h_*)\le F(0)$. Por tanto cada semiancho es menor que $\pi/3$. Si uno es cero la suma es estrictamente menor que $\pi/3$. Si ambos son positivos, usamos

$$
p^2+q^2-pq=\tfrac34 F(h)\ge\tfrac34 b^2.
$$

Dividir por $b^2$ y restar $3/4$ da exactamente

$$
\left(\cos(\alpha+\beta)-\tfrac12\right)
\left(\cos(\alpha-\beta)-\tfrac12\right)\ge0.
$$

El segundo factor es positivo. Luego $\alpha+\beta\le\pi/3$, con igualdad únicamente si $h=h_*$. Los tres pares aportan longitud angular total a lo sumo $2\pi$. Cubrir exige igualdad en los tres, sin solapamientos interiores. Así todas las alturas valen $h_*$.

Queda la orientación. En $h_*$ se cumple $d-Uh_*>0$, por lo que $p>q$ y $\alpha<\beta$. Los centros de los seis arcos son distintos. El giro de media vuelta conserva su orden e intercambia los tipos de ancho. Si dos centros consecutivos fueran del mismo tipo, su separación sería $2\alpha$ o $2\beta$ y la del par opuesto tendría que ser la otra, imposible. Por tanto alternan y la separación es $\alpha+\beta=\pi/3$. Los tres centros positivos están a $120°$. Esto demuestra la afirmación y excluye $K_N<M$. $\square$

## 3. Qué cambios se detectan a primer orden

Fijemos el polo mediante una rotación. Numeremos el trío por $0,1,2$ solo en esta sección y perturbemos $h_i=h_*+tv_i$, $\phi_i=2\pi i/3+t\psi_i$, con $t\downarrow0$ en radianes para los ángulos. Evaluamos los semianchos en $(h_*,b)$ y definimos

$$
a=\frac{\cot\alpha}{1-h_*^2},\qquad
g=\frac{\cot\alpha+\cot\beta}{b},\qquad E=\{(0,2),(2,1),(1,0)\}.
$$

La derivada lateral es

$$
K'_+(0)=\frac{b}{(M-d)g}\max_{(i,j)\in E}
\left(\psi_j-\psi_i+a|v_i-v_j|\right).
$$

**Por qué bastan seis ramas.** En el diseño de referencia, para todo $0\le s\le d$ y $|z-s|\le1$ se tiene $|s-h_*z|\le d+h_*U<1/3$. Por la sección 2 del ensayo 005 cada polígono horizontal tiene seis vértices simples, cada uno fijado por dos límites de signos opuestos, con holgura estricta en la tercera banda. Por compacidad del dominio de $(s,z)$, estas intersecciones transversales siguen siendo seis vértices factibles para todas las perturbaciones suficientemente pequeñas. Seis lados no permiten más. Cada vértice depende afínmente de $(s,z)$ para sondas fijas. La convexidad de $s+\|x\|$ permite evaluar las cuatro esquinas del dominio. En el diseño de referencia gana estrictamente $(d,U)$ frente a las otras tres esquinas, como se comprueba con $z^2+4(1/3+(s-h_*z)^2)/(1-h_*^2)$ al comparar las normas cuadradas. Esta separación persiste localmente.

**Cálculo.** Para cada par de centros adyacentes, el radio de su vértice hace que la suma de los semianchos iguale la separación angular. Derivar en el radio da $g>0$. A radio fijo las derivadas en altura son $a$ y $-a$, por la fórmula de $p$ y el máximo interior de $\alpha+\beta$ en $h_*$. Para cada $(i,j)\in E$, un centro positivo de $i$ precede a uno negativo de $j$ y el par opuesto intercambia los signos. Las dos derivadas radiales son $(\psi_j-\psi_i\pm a(v_i-v_j))/g$. La expansión de un máximo finito de ramas empatadas toma la mayor de sus pendientes, caso elemental del principio de Danskin [3]. Componer con $d+\sqrt{U^2+r^2}$ da la fórmula.

Las diferencias de azimut suman cero en el ciclo. La pendiente máxima solo puede anularse si las tres velocidades de altura son iguales y los tres giros también. El giro común es una rotación. Para el desplazamiento recto de altura común $h=h_*+t$ la identidad de la raíz doble da

$$
K(t)-M=\frac{4U^2+b^2}{2(M-d)(1-h_*^2)}t^2+O(t^3).
$$

Esta distinción evita inferir estabilidad de una derivada nula. La prueba de la franja también cubre trayectorias curvas que salen del modo común a orden superior.

## 4. Prueba adversaria y controles

En $d=7/60$, $b=1{,}1596964791\ldots$ y el umbral estricto es $\gamma/\varepsilon>3{,}4531720672\ldots$. Se comparó la predicción con un cálculo independiente de intersecciones de cuatro hiperplanos en $(s,x)$, sin imponer simetrías ni fijar la esquina ganadora.

| Movimiento con $t=10^{-4}$ | Cociente medido | Límite previsto |
|---|---:|---:|
| Alturas $(1,-1,0)$, incremento dividido por $t$ | 0,92434884 | 0,92428037 |
| Giro de la segunda sonda, dividido por $t$ | 0,23939970 | 0,23938044 |
| Altura común, dividido por $t^2$ | 1,98020902 | 1,98017616 |
| Giro común, dividido por $t$ | 0,00000000 | 0 |

El modo mixto tiene pendientes distintas en sentidos opuestos, aproximadamente $0{,}82121$ y $0{,}46630$. Una diferencia central ocultaría parte del cambio. El CSV incluye ambos sentidos de cinco movimientos y tres tamaños de paso. Se reservaron además 96 cuaternas de alturas y azimuts independientes en la franja, con semilla fija y reordenamiento. No apareció una mejora. El cálculo en coma flotante sirve de contraste y no certifica por sí solo desigualdades universales.

**Fallo de la extrapolación.** En el tetraedro, cada pareja tiene producto $-1/3$ y ningún polo cumple la franja. Ya en $d=7/60$ un solo arco puede tener semiancho $62{,}13°$, invalidando el argumento angular fuera de sus hipótesis. En $d=3/20$, el mínimo local vale $1{,}7852826459\ldots$, pero el tetraedro da $\sqrt3$ por el ensayo 005. La desigualdad es estricta incluso usando $M\ge d+\sqrt{U^2+4/3}$. Esto refuta que el mínimo local tenga que ser global para todo el intervalo.

Desde la raíz del proyecto, con Python 3 y biblioteca estándar, ejecutar

```sh
python3 -B ensayos/006/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

## 5. Decisión y pregunta 007

La sección extrema da una cota inferior independiente de la simetría. La enumeración de vértices controla la transición entre ramas. Conservar ambos métodos permitió distinguir una pérdida lineal, una cuadrática y una dirección de simetría exacta.

Para $d=7/60$ cualquier competidor estrictamente mejor debe tener, para **cada** polo, al menos un vecino con producto escalar fuera de $[-1/5,1/2]$. Formando un grafo con esas parejas no puede haber vértices aislados. En cuatro vértices hay entonces dos aristas disjuntas o una estrella de tres aristas, pues una familia de aristas que se cortan dos a dos y no comparten un centro forma un triángulo. **Pregunta 007.** ¿Puede una estrella sin aristas disjuntas mejorar $M$? Combinaré las restricciones de los tres vecinos con la sección centrada $s=0$. Conservaré como control el caso con aristas disjuntas, que incluye al tetraedro.

## Antecedentes y atribución

1. P. W. Fowler, T. Tarnai y Zs. Gáspár (2002), [From circle packing to covering on a sphere with antipodal constraints](https://doi.org/10.1098/rspa.2002.0990), sección 3(b). Antecedente para la bipirámide antipodal del caso centrado.
2. A. Bondarenko, A. Prymak y D. Radchenko, [Spherical coverings and X-raying convex bodies of constant width](https://arxiv.org/pdf/2011.06398#page=4), lema 2. Relación entre radio de recubrimiento y vértices del polar.
3. J. M. Danskin (1966), [The Theory of Max-Min, with Applications](https://doi.org/10.1137/0114053). Antecedente para derivadas direccionales de máximos.

El argumento de arcos desiguales, el intervalo de alturas y las variaciones se derivan aquí para las bandas del ensayo 005. No se atribuye prioridad bibliográfica.
