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
