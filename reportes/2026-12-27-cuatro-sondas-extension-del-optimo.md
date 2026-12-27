# 2026-12-27 · Cuatro sondas: extensión del óptimo hacia menor error de semitraza

Fecha: 27 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito al problema 009 del [ensayo 008](../ensayos/008/README.md). No ocupa un número de ensayo.

**Resultado.** El polo con trío regular de igual altura es el único óptimo, salvo rotación y permutación, también para $0.10885\le d\le 7/60$. Los ciclos inducidos de cuatro quedan descartados en todo $0\le d\le 7/60$. El extremo $0.10885$ es certificado suficiente, no un nuevo punto de transición.

## Una desigualdad de escala para cualquier diseño

Conservamos las sondas, la promesa espectral y las bandas del ensayo 008. Escribimos
$$
K_N(d)=\max_{0\le s\le d,\; |n_i\cdot x-s|\le1}(s+\|x\|).
$$
Dados $d\le D$ y un punto factible a $s\in[d,D]$, el punto $x'=(1+d)x/(1+s)$ es factible a $d$: el extremo superior se reescala a $1+d$ y el inferior queda dentro de la banda porque $(1+d)(1-s)/(1+s)\le 1-d$. Entonces $\|x\|/(1+s)\le (K_N(d)-d)/(1+d)$. Para $s\le d$ usamos $K_N(d)$ directamente. Como $K_N(d)\ge d$, resulta
$$
K_N(D)\le D+(1+D)\frac{K_N(d)-d}{1+d}.
$$
Un diseño sin rango completo tiene $K_N=+\infty$ y no compite.

Sea $D=7/60$. Por el 008, los diseños sin vértice aislado en el grafo de productos fuera de $[-1/5,1/2]$ cumplen $K_N(D)\ge\sqrt3$. La desigualdad anterior da $K_N(d)\ge d+(1+d)C$, con $C=(\sqrt3-D)/(1+D)>c=144661/100000$. Esta última comparación se comprueba elevando al cuadrado $\sqrt3>D+(1+D)c$.

Los diseños con aislado tienen cota $M(d)$, y el [ensayo 006](../ensayos/006/README.md) caracteriza su igualdad. Escribimos
$$
M(d)=d+\sqrt{(1+d)^2+\min_h F_d(h)},\qquad
F_d(h)=\frac{4(1/3+(d-(1+d)h)^2)}{1-h^2}.
$$
Basta probar $(1+d)^2(c^2-1)>F_d(h)$ para una altura de prueba. Con $h=77/1000$ y $d=2177/20000$ la diferencia exacta es
$$
\frac{16912198060607973917}{11928852000000000000000000}>0.
$$
La derivada de $F_d(h)/(1+d)^2$ tiene el signo de $d-(1+d)h-1/3$, negativo en todo el intervalo. La comparación persiste hasta $D$ y descarta estrictamente los diseños sin aislado. En los demás la igualdad sigue siendo la del 006. No se deduce que el óptimo cambie por debajo de este intervalo.

## El ciclo sin diagonales queda descartado incluso por debajo del intervalo

En la [prueba anterior del ciclo](2026-12-27-cuatro-sondas-ciclo-sin-diagonales.md) cambiamos el radio horizontal a $b=\sqrt{27/20}$ y permitimos $0\le d\le D$. Con $h=3d/[4(1+d)]$,
$$
\min_h F_d(h)\le\frac{4(1/3+(7/240)^2)}{1-(21/268)^2}< b^2.
$$
Por tanto alcanza con mostrar $K_N(d)>d+\sqrt{(1+d)^2+b^2}$. Esta cantidad es menor que $\sqrt{2/(1-R)}$, con $R=17/50$, incluso en $D$. Si fuese una cota superior para $K_N(d)$, la prueba centrada de dos parejas del informe anterior obliga a una arista débil en cada emparejamiento. Se tocan en un polo, sus alturas están en $(-R,-1/5)$, y los dos vecinos no son adyacentes. La tercera altura queda en la franja.

En la sección $s=d$ y coordenada polar $U=1+d$, usamos los mismos $p(h),q(h)$ del informe anterior. Son decreciente y creciente en $h$, respectivamente, en estas alturas. Además $p$ crece con $d$ y $q$ decrece con $d$. Así las comparaciones uniformes se reducen a cuadrar estas cuatro:
$$
p(-1/5)\big|_{d=0}>b,\quad q(-R)\big|_{d=D}>\tfrac{23}{50}b,\quad
p(1/2)\big|_{d=0}>\tfrac{49}{100}b,\quad
q(-1/5)\big|_{d=D}>\tfrac{49}{100}b.
$$
Los dos arcos débiles tienen semianchos menores que $w=\arccos(23/50)$; la sonda restante da hasta dos arcos opuestos, con semianchos menores que $a=\arccos(49/100)$. Para la menor separación $\theta$ de los centros débiles,
$$
\cos\theta\ge T=\frac{-1/5-R^2}{1-R^2},\qquad
\cos(\theta/2)\ge\sqrt{(1+T)/2}>11/20 .
$$
La fórmula del coseno de suma da $\cos(w+a)>-11/20$ por cuadrados (ambos semianchos son agudos). Entonces $\theta/2+w+a<\pi$. El arco largo, recortado en $w$ por cada extremo, deja un intervalo conexo de longitud mayor que $2a$, que no cabe en ninguna de las dos componentes bloqueadas por la sonda restante. Existe una dirección que satisface estrictamente las bandas no polares y permite aumentar el radio. Contradicción.

**Siguiente prueba.** Para $d<0.10885$, no repetir el ciclo: en los diseños sin aislado quedan bosques y grafos con triángulo. Para el óptimo global hace falta una cota específica de esas familias o un contraejemplo; que una comparación suficiente pierda margen no da un contraejemplo.
