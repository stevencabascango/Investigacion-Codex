# Control de Toeplitz en ℂP¹: el desplazamiento k+2 y dos restos exactos

**Fecha:** 2026-12-22, Ecuador continental.  
**Pregunta:** ¿Son óptimos los órdenes de error del producto y del conmutador en un ejemplo compacto calculable?

## Normalización y matrices

En $\mathbb{CP}^1$ se toma $\omega_0=i\,du\wedge d\bar u/(1+|u|^2)^2$, de área $2\pi$. En la carta $x=|u|^2/(1+|u|^2)$, $\theta=\arg u$, se tiene $\omega_0=dx\wedge d\theta$. Usamos $\{f,g\}=f_\theta g_x-f_xg_\theta$ y los símbolos
$$
n_3=2x-1,\qquad n_+=n_1+in_2=2\sqrt{x(1-x)}e^{i\theta}.
$$
Así $\{n_1,n_2\}=2n_3$. Escribimos $T_f$ para la multiplicación por $f$ comprimida ortogonalmente a $H^0(\mathcal O(k))$ con la métrica estándar. Como referencia para las matrices de coordenadas de la esfera, véase [Le Floch, ejemplo 5.2.4](https://irma.math.unistra.fr/~lefloch/Enseignement/BTO_lecture_notes.pdf#page=66); la convención de signo se fija aquí por el corchete anterior.

En la base de monomios ortonormales $e_j\propto u^j$, el peso radial de $|e_j|^2$ es la densidad $\mathrm{Beta}(j+1,k-j+1)$. Su media es $(j+1)/(k+2)$, así que, escribiendo $T_i=T_{n_i}$,
$$
T_3e_j=\frac{2j-k}{k+2}e_j,\qquad
T_+e_j=\frac{2\sqrt{(j+1)(k-j)}}{k+2}e_{j+1}.
$$
En la segunda fórmula el factor angular selecciona $e_{j+1}$; el coeficiente es el cociente de $2B(j+2,k-j+1)$ por $\sqrt{B(j+1,k-j+1)B(j+2,k-j)}$ para $j<k$, y es cero para $j=k$. Aquí $B$ es la integral beta.

## Dos restos y su optimalidad

Como $T_-=T_+^*$, la diferencia entre los cuadrados de los coeficientes de descenso y ascenso en $e_j$ es $4(2j-k)/(k+2)^2$. De $[T_1,T_2]=(i/2)[T_+,T_-]$ resulta
$$
[T_1,T_2]=\frac{2i}{k+2}T_3,\qquad
\left\|[T_1,T_2]-\frac{i}{k}T_{\{n_1,n_2\}}\right\|=\frac{4}{(k+2)^2}
\quad(k\ge1).
$$
La norma usa $\|T_3\|=k/(k+2)$. Por tanto $k+2$ es el denominador exacto, mientras que $k$ da la aproximación de primer orden. El error no es $o(k^{-2})$ para este par.

Para el producto, el elemento diagonal de $T_{n_3^2}-T_3^2$ es la varianza de $2x-1$:
$$
\frac{4(j+1)(k-j+1)}{(k+2)^2(k+3)}.
$$
Los restantes elementos son cero por simetría angular. Maximizar el numerador en el índice entero central da norma $1/(k+3)$ si $k$ es par y $(1-1/(k+2)^2)/(k+3)$ si $k$ es impar. Este error no es $o(k^{-1})$. Como control exacto, en $k=1$ el resto del conmutador es $4/9$ y el del producto $2/9$. Una comprobación aritmética adicional de 8 384 entradas en los niveles de 1 a 128 verificó las identidades de numeradores; la demostración no depende del barrido.

**Decisión metodológica.** Comprobar por separado el conmutador y el producto: el primero detecta el desplazamiento del nivel, el segundo una varianza que no depende de dicho desplazamiento. Si el área es $2\pi t$ y $k=t/\hbar$, la normalización del corchete debe escalar en $1/t$. El ejemplo solo controla el caso compacto positivo; no justifica proyección, dominio ni estimaciones de Toeplitz para una órbita lorentziana no compacta.
