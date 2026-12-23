# Cuantizar y restringir no conmutan exactamente: de ℂP³ a ℂP¹

**Fecha:** 2026-12-23, Ecuador continental.  
**Aportación comunicada por:** Dot Jaguarcito.  
**Punto de partida:** [dos restos exactos de Toeplitz en ℂP¹](2026-12-22-toeplitz-cp1-restos-exactos.md).  
**Pregunta:** ¿Una sola normalización escalar identifica la cuantización intrínseca de la recta y la compresión de la cuantización ambiente?

## Cálculo ambiente

En $\mathbb{CP}^{d-1}$ con $\mathcal O(k)$ y forma de Fubini–Study de área $2\pi$ sobre cada recta, sean
$$
x_j=\frac{|z_j|^2}{\|z\|^2},\qquad f_3=x_1-x_0,\qquad f_+=f_1+if_2=\frac{2z_1\bar z_0}{\|z\|^2}.
$$
En la recta $z_2=\cdots=z_{d-1}=0$ son los símbolos del control previo. Con el corchete de ese informe, la reducción simpléctica de las cuadráticas hermitianas invariantes por fase da $\{f_1,f_2\}=2f_3$. Para el marco general compacto, véase [Schlichenmaier](https://arxiv.org/abs/1003.2523).

En el monomio ortonormal $e_\alpha$, $|\alpha|=k$, la distribución radial es $\mathrm{Dirichlet}(\alpha_0+1,\dots,\alpha_{d-1}+1)$: sin el peso del monomio, los módulos cuadrados en la esfera unitaria son exponenciales independientes normalizadas por su suma; el peso multiplica la densidad por $\prod_jx_j^{\alpha_j}$. Poniendo $K=k+d$, $r=\alpha_1-\alpha_0$, $s=\alpha_0+\alpha_1+2$, se obtiene $T_{f_3}e_\alpha=(r/K)e_\alpha$. Para $T_{f_+}$, la selección angular reemplaza $\alpha$ por $\alpha-e_0+e_1$; el cociente de las normas de monomios da el coeficiente $2\sqrt{(\alpha_1+1)\alpha_0}/K$.

La diferencia entre los cuadrados de descenso y ascenso es $4r/K^2$. Por tanto
$$
[T_{f_1},T_{f_2}]=\frac{2i}{k+d}T_{f_3},\qquad
\left\|[T_{f_1},T_{f_2}]-\frac{i}{k}T_{\{f_1,f_2\}}\right\|=\frac{2d}{(k+d)^2}.
$$
Aquí $\|T_{f_3}\|=k/K$. En ℂP³ el resto es $8/(k+4)^2$, no el $4/(k+2)^2$ de ℂP¹. Por los segundos momentos de Dirichlet, el resto del producto es diagonal, con varianza $(sK-r^2)/(K^2(K+1))$. Se maximiza en $s=k+2$ y el menor $|r|$ compatible con la paridad, por lo que su norma exacta es
$$
\frac{(k+2)K-(k\bmod 2)}{K^2(K+1)}.
$$

## Prueba de restricción: primer y segundo momento

Identificar isométricamente el subespacio de monomios en $z_0,z_1$ con la base ortonormal de la recta. En esos monomios, $S=x_0+x_1$ es independiente de $x_1/S$ por la representación gamma de Dirichlet. Para $d>2$, $S$ tiene la distribución $\mathrm{Beta}(k+2,d-2)$; para $d=2$, $S=1$. El símbolo ambiente es $f_3=S(2x_1/S-1)$, de modo que las compresiones de $T_{f_3}$ y $T_{f_3^2}$ son las de los respectivos símbolos en la recta, multiplicadas por
$$
a=\mathbb E[S]=\frac{k+2}{k+d},\qquad
b=\mathbb E[S^2]=\frac{(k+2)(k+3)}{(k+d)(k+d+1)}.
$$
No hay términos fuera de la diagonal para estos símbolos radiales. Si un solo reescalamiento del generador bastara en grados uno y dos, debería cumplirse $b=a^2$. En cambio,
$$
\frac{b}{a^2}=1+\frac{d-2}{(k+2)(k+d+1)}.
$$
La diferencia $b-a^2$ es exactamente la varianza de $S$, positiva si $d>2$. Por ejemplo, en ℂP³ con $k=1$, $a=3/5$, $b=2/5$ y $b-a^2=1/25$; en ℂP¹ se tiene $a=b=1$. Se comprobaron los numeradores y máximos por aritmética entera en 8 550 índices de monomios, con $2\le d\le5$ y $1\le k\le12$. La prueba no depende de ese barrido.

**Límite y aprendizaje.** El contraejemplo corresponde a esta extensión suave, esta identificación de bases y una corrección escalar del generador. No descarta otras extensiones ni cuantiza una órbita lorentziana no compacta. Como siguiente prueba, conviene comprobar si los momentos de $S$ permiten una corrección por grado para símbolos homogéneos, y qué ocurre cuando se mezclan grados.

## Ampliación del 23 de diciembre: dos extensiones, dos pruebas

La discrepancia polinómica anterior no es inevitable para los operadores. En ℂP³, escribir $q=[z_0:z_1]$ y extender un símbolo arbitrario de la recta por $E(g)=\chi(S)g(q)$, con $0\le\chi\le1$, nula cerca de $S=0$ e igual a uno para $S\ge s_0$, donde $0<s_0<1$ es fijo. La rotación de las coordenadas complementarias conserva el bloque de la recta. En cada entrada de matriz de ese bloque, el producto de monomios aporta $S^k$ y las variables $S$ y $q$ se separan. Por tanto, la compresión es exactamente $\mathbb E[\chi]T_g$ y la de $T_{E(g)E(h)}$ es $\mathbb E[\chi^2]T_{gh}$; el producto de las dos compresiones es $\mathbb E[\chi]^2T_gT_h$.

Aquí $S\sim\mathrm{Beta}(k+2,2)$. Para operadores individuales y símbolos producto, el error se acota por la norma suprema del símbolo multiplicada por
$$
p_k=\Pr(S\le s_0)=s_0^{k+2}\bigl[k+3-(k+2)s_0\bigr].
$$
Para el producto de las compresiones, la cota es $2p_k\|g\|_\infty\|h\|_\infty$. Por ejemplo, para $s_0=3/4$, $p_{30}\simeq9.04\times10^{-4}$ y $p_{60}\simeq2.96\times10^{-7}$. Esto compara los correspondientes operadores de la recta; no elimina su propio resto de producto.

El corchete es otra prueba. El normado del par genera su rotación de fase, que deja $q$ fijo; tras reducción simpléctica el corchete de dos funciones de $q$ lleva el factor $S^{-1}$, por su grado $-2$ bajo dilatación real del par. En consecuencia
$$
\{E(g),E(h)\}=\frac{\chi(S)^2}{S}\{g,h\}(q).
$$
La compresión de su Toeplitz multiplica el corchete cuantizado de la recta por $\mathbb E[\chi^2/S]$. Como $\mathbb E[S^{-1}]=(k+3)/(k+1)$ y el corte solo quita la cola inferior de una $\mathrm{Beta}(k+1,2)$ con ese prefactor, queda un defecto de normalización $2/(k+1)+O(k s_0^{k+1})$. Este es un defecto en el **corchete cuantizado sin el prefactor** $i/k$.

Para cualquier peso radial fijo $a$ de este tipo, normalizado por $a(1)=1$, los factores de operador y corchete son, respectivamente,
$$
\mathbb E[a]=1-\frac{2a'(1)}{k}+O(k^{-2}),\qquad
\mathbb E[a^2/S]=1-\frac{2(2a'(1)-1)}{k}+O(k^{-2}).
$$
Se obtiene desarrollando en $S=1$, pues $\mathbb E[1-S]=2/(k+4)$ y $\mathbb E[(1-S)^2]=6/[(k+4)(k+5)]$. Eliminar ambos términos de orden $1/k$ exigiría a la vez $a'(1)=0$ y $a'(1)=1/2$. Con $a=\chi\sqrt S$ el corchete sí se conserva con precisión exponencial, pero el operador individual pierde esa precisión.

**Alcance.** La prueba por pendientes supone un mismo peso radial fijo. La cota siguiente extiende la incompatibilidad a pesos dependientes del nivel. Permite elegir qué preservar; no impone un obstáculo para extensiones arbitrarias. Para el contexto de extensiones y operadores Toeplitz en subvariedades, véase [Finski](https://ems.press/journals/cmh/articles/14298924).

## Cota óptima a nivel finito, incluso con peso dependiente de k

Para un peso radial real común a todos los símbolos en cada nivel, permitir que $a=a_k$ dependa arbitrariamente de $k$. Con el mismo bloque y el mismo $S\sim\mathrm{Beta}(k+2,2)$, sean
$$
m=\mathbb E[S]=\frac{k+2}{k+4},\qquad c=\mathbb E[a],\qquad b=\mathbb E[a^2/S].
$$
Cauchy–Schwarz aplicado a $a/\sqrt S$ y $\sqrt S$ da $c^2\le mb$. En particular, $c=1$ exige $b\ge1+2/(k+2)$ y $b=1$ exige $|c|\le\sqrt m$.

Para el error máximo $\delta=\max(|c-1|,|b-1|)$, si $\delta<1$ se tiene $(1-\delta)^2\le c^2\le mb\le m(1+\delta)$. La cota óptima es la raíz menor de la ecuación de igualdad:
$$
\delta_*=\frac{2(1-m)}{2+m+\sqrt{m^2+8m}},
\qquad k\delta_*\longrightarrow\frac23 .
$$
En el problema de momentos se alcanza con $a=\lambda S$, $\lambda=(1-\delta_*)/m>1$; da $c=1-\delta_*$ y $b=1+\delta_*$. Entre extensiones suaves que valen uno en $S=1$ y se anulan cerca de cero, es un **ínfimo**, no un mínimo: la igualdad de Cauchy–Schwarz obliga a ese múltiplo de $S$. Para aproximarlo, basta cortar $\lambda S$ cerca de cero y ajustar suavemente su valor a uno en una vecindad cada vez menor de $S=1$. La convergencia dominada preserva ambos momentos. Los valores en $k=1,10,60$ son, respectivamente, $0.164218$, $0.050907$ y $0.010564$.

Incluso un peso fijo $\chi(S)S^{1/3}$ alcanza la constante asintótica $2/3$: su pendiente en uno equilibra los términos de orden $1/k$. En el control de ℂP¹, $S=1$ y el ínfimo es cero. La cota compara los dos **factores escalares** antes de multiplicar el corchete por $i/k$; no se extiende a pesos distintos por símbolo ni a normalizaciones separadas de las dos salidas.
