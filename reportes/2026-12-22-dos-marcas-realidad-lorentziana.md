# Dos marcas recuperan la realidad lorentziana, pero la cubierta pierde el contacto

**Fecha:** 2026-12-22, Ecuador continental.  
**Pregunta:** ¿Falla el levantamiento lorentziano por la construcción Calabi–Yau o por haber conservado solo la marca de punto?

## 1. Un control positivo con dos marcas

Sea $V=\mathbb C^4$, $M=\mathrm{Gr}(2,V)$ y
$$
A=\{(p,H)\in\mathbb P(V)\times\mathbb P(V^*):p\in H\}.
$$
Se usa el modelo compacto de incidencia del espacio ambitwistorial proyectivo plano; véase [Geyer, Lipstein y Mason, ecuaciones (1)–(2)](https://arxiv.org/pdf/1404.6219#page=1). A cada $W\in M$ se asocia la superficie $S_W=\mathbb P(W)\times\mathbb P(\operatorname{ann}W)\subset A$. Los hiperplanos del segundo factor contienen $W$. Para una forma hermitiana $h$ de firma $(2,2)$, la involución antiholomorfa
$$
\rho(p,H)=(H^{\perp_h},p^{\perp_h})
$$
intercambia las marcas y lleva $S_W$ a $S_{W^{\perp_h}}$. En el [modelo óctico marcado solo por puntos](2026-12-22-firmas-reales-doble-octica-fermat.md) ese intercambio era precisamente la obstrucción.

Por adjunción, $K_A=\mathcal O_A(-3,-3)$. Tomar $L=K_A^{-1}$ y la doble cubierta $Y\to A$ dada por $w^2=s$, con $s$ una sección real de $L^2=\mathcal O_A(6,6)$ de divisor liso. La involución en el fibrado canónico, inducida por el diferencial de $\rho$, induce en $L$ una conjugación que cuadra a uno. Sus secciones invariantes en $L^2$ forman una forma real, Zariski densa, que corta el abierto de Bertini de divisores lisos. La conjugación en $L$ levanta $\rho$ a $Y$. Si se desea un punto fijo en $Y$, se puede escoger además $s$ no nulo en una bandera fija y su signo para que tenga raíz real allí. La fórmula de la cubierta da $K_Y\simeq\mathcal O_Y$; de $\pi_*\mathcal O_Y=\mathcal O_A\oplus K_A$, Kodaira y dualidad de Serre se obtiene conectividad y $H^i(Y,\mathcal O_Y)=0$ para $0<i<5$.

## 2. Componente de Hilbert e incidencia

Las superficies $T_W=\pi^{-1}(S_W)$ forman una familia plana sobre $M$: la familia universal de $S_W$ es un producto de fibrados de rectas proyectivas y el levantamiento es finito plano sobre ella. Para $S=S_W$, el normal se calcula por la sucesión
$$
0\longrightarrow N_{S/A}\longrightarrow
\mathcal O(1,0)^{\oplus2}\oplus\mathcal O(0,1)^{\oplus2}
\longrightarrow\mathcal O(1,1)\longrightarrow0.
$$
La primera pareja de sumandos ya se aplica isomórficamente en secciones al último término: se usa el emparejamiento perfecto de $V/W$ con $\operatorname{ann}W$. Por tanto $h^0(N_{S/A})=4$. Al torcer la inyección por $\mathcal O(-3,-3)$ no quedan secciones. Por cambio de base plano y fórmula de proyección, $h^0(N_{T_W/Y})=4$, aun si el levantamiento es singular.

El mapa al esquema de Hilbert es propio e inyectivo sobre puntos geométricos: la imagen de $T_W$ en el primer espacio proyectivo recupera $\mathbb P(W)$. Su imagen de dimensión cuatro y la dimensión tangente cuatro fuerzan lisura del Hilbert en ella. La imagen coincide con una componente conexa: alrededor de cada punto el anillo regular tiene una sola componente irreducible y la imagen cerrada tiene toda su dimensión. El mapa es finito birracional y esa componente es normal, luego es un isomorfismo.

Para $W\ne W'$ hay intersección si y solo si $\dim(W\cap W')=1$. La bandera común es entonces $(\mathbb P(W\cap W'),\mathbb P(W+W'))$, un único punto incluso como esquema, forzado por las ecuaciones lineales en ambos factores. En la cubierta aparecen dos puntos reducidos o un punto de longitud dos según esté fuera o dentro de la rama. La involución que actúa sobre esta componente es la lorentziana: en gráficas fijas $A=iH$ con $H$ hermitiana, el determinante de diferencias da la forma nula de firma $(1,3)$ salvo signo.

## 3. Límite: preservar incidencia no preserva el contacto

La forma de contacto de $A$ se conserva por pullback fuera de la rama. Sobre la ramificación, la forma de volumen de contacto $\theta\wedge(d\theta)^2$ adquiere el factor jacobiano $2t$ en una coordenada de cubierta $x_1=t^2$, y se anula. No hay otra estructura holomorfa de contacto global en $Y$: su línea de contacto $C$ tendría $C^3\simeq K_Y^{-1}\simeq\mathcal O_Y$. En una cubierta étale finita que trivializa esa línea, la forma de contacto sería una 1-forma holomorfa ordinaria y por compacidad Kähler sería cerrada, contradicción.

Para una rama general, el levantamiento general de $S_W$ es una superficie lisa doble cubierta de $\mathbb P^1\times\mathbb P^1$ con rama de bidegrado $(6,6)$, y $K_{T_W}$ es el pullback de $\mathcal O(1,1)$; es de tipo general, con $K^2=4$. No es una fibra racional de Penrose.

**Decisión metodológica.** Retener ambas marcas si el objetivo es realizar la incidencia nula lorentziana. Usar la bandera no ramificada para estudiar el contacto plano. El ejemplo no suministra una transformada de Penrose sobre $Y$ ni resuelve Googly.
