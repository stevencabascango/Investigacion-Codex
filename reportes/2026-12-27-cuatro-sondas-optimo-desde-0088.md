# 2026-12-27 · Cuatro sondas: óptimo certificado desde d = 0.088

Fecha: 27 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito a la pregunta 009 del [ensayo 008](../ensayos/008/README.md). No ocupa número de ensayo.

**Resultado.** Para $0.088\le d\le7/60$, el polo con trío regular a la altura óptima del [006](../ensayos/006/README.md) es el único óptimo salvo rotación y permutación. Esto mejora el [extremo certificado de 0.10885](2026-12-27-cuatro-sondas-extension-del-optimo.md). El nuevo extremo tampoco es una transición demostrada. Se conserva el modelo de cuatro sondas fijas, error absoluto y promesa espectral.

Escribimos $U=1+d$, $L=1-d$, $b^2=\min_h F_d(h)$ con $F_d(h)=4(1/3+(d-Uh)^2)/(1-h^2)$, $r=\sqrt{U^2+b^2}$ y $M=d+r$. Para el intervalo entero $0<d\le7/60$, probar $h=3d/(4U)$ da $b^2<B=27/20$, de donde $M<\sqrt3$ y $r<5/3$. Bajo $K_N\le M$, toda solución en $s=d$ tiene norma a lo sumo $r$. Usamos como antes el grafo de productos fuera de $[-1/5,1/2]$.

## 1. Bosques: un lema de hoja uniforme

En el círculo de radio $b$ de una hoja usada como polo, las dos sondas en la franja tienen semianchos a lo sumo $w=\arccos(U/(\sqrt3 b))$. En efecto $p(1/2)=U/\sqrt3<q(-1/5)$, y $p$ decrece y $q$ crece en la franja, con los límites de [007 §2](../ensayos/007/README.md#2-una-hoja-obliga-a-una-correlación-fuerte). Se verifica $\pi/4<w<\pi/3$: $b^2\ge4/3$, mientras $b^2\le F_d(0)=4/3+4d^2<4U^2/3$ para $0<d\le7/60$. Cada par de la franja suma a lo sumo $\pi/3$ por la identidad del radio óptimo del 006.

Si la arista de la hoja tuviera módulo $\le C=81/200$, su altura estaría en $[-C,-1/5)$. Entonces $p(h)>b$ y la única obstrucción posible es el arco de $q(h)\ge q(-C)$. La desigualdad
$$
q(-C)/b+2U^2/(3b^2)>1
$$
se sigue de la cota inferior $(72/77)(L-UC)+40U^2/81$. Este polinomio decrece en el intervalo y supera 1 en $7/60$ (usar $\sqrt{1-C^2}<11/12$ y $\sqrt B<7/6$). Por tanto el semiancho excepcional es menor que $\pi-2w<\pi/2$, si existe. Si la separación menor de los pares de centros opuestos es $\le\pi/3$, los dos puntos medios de los huecos largos son antipodales y quedan fuera de la franja; un solo arco de longitud menor que $\pi$ no cubre ambos. Si la separación es $>\pi/3$, una cadena de tres arcos consecutivos necesitaría alcanzar distancia angular $\pi$ usando dos semianchos extremos del mismo par y dos veces el semiancho intermedio. La suma es $\le\pi/3+2w<\pi$. Cada componente de arcos de la franja mide a lo sumo $4w$, insuficiente para cubrir el complemento conexo del arco excepcional. Como una dirección estrictamente factible permitiría aumentar el radio, hay contradicción. Así cada arista de hoja tiene módulo $>C$.

En los bosques sin aislados que no son una estrella hay dos aristas de hoja disjuntas. En $s=0$ dan $K_N\ge\sqrt{2/(1-C)}>\sqrt3$. Para la estrella se conserva [007 §3](../ensayos/007/README.md#3-dos-parejas-y-una-estrella): módulos entre hojas menores que $17/50$ por el control de dos parejas, $U(17/50)<L$, y $2L^2/(1-C)>U^2+B$ para prohibir contactos opuestos. Las dos últimas se comprueban en $d=7/60$, el extremo adverso. Sobreviven los vértices de signos mixtos y sus semidiferencias dan una norma $\ge5/3>r$. Quedan excluidos los 19 bosques etiquetados sin aislados para todo $0<d\le7/60$. El [ciclo inducido](2026-12-27-cuatro-sondas-extension-del-optimo.md) ya está excluido uniformemente.

## 2. Triángulos: qué se conserva del 008

Aplicamos [008 §§1–5](../ensayos/008/README.md) con $K_N\le M<\sqrt3$ y con radio $r$ en lugar de su cota fija. Los contactos superiores simultáneos en una arista negativa se excluyen porque $(3/2)U^2>b^2$; los opuestos en una positiva porque $r^2<4$. La orientación de pesos usa $L\sqrt3/2>d$, y los tres contactos positivos con centro común se excluyen con $U/3<L$ y norma alcanzada $\ge5/3>r$. Los otros casos positivos usan exclusivamente los contactos prohibidos y arcos disjuntos; en sus polos $h\ge-1/5$, $p,q>0$, y para $h>1/2$ se conserva $p(h)<U/\sqrt3<b$. Una dirección sin bloquear en el círculo permite aumentar el radio.

Tres particiones accesibles contradicen la cota de norma estrictamente menor que $\sqrt3$ del marco de signos; cero contradice el patrón de triángulo sin aislados. Una sola accesible se elimina como en el 008: el nuevo lema obliga a que la arista de hoja supere $C>1/3$ en módulo, la arista opuesta tiene módulo $<1/3$, y los dos puntos del disco polar necesitarían distancia al menos $\sqrt6>2b$. Queda exactamente el caso de dos particiones accesibles.

## 3. Dos particiones: una cuerda más corta

Como en 008 §4 ponemos $a=(n_1+n_2)/2$, $p=(n_1-n_2)/2$, $c=(n_3+n_4)/2$, $q=(n_3-n_4)/2$, y la pareja ligera es $12$. El segmento con $z_1=z_2=U$ tiene un punto interior con $z_3=z_4$. Por paralelogramo con los dos vectores accesibles, $1/\|p\|^2+1/\|q\|^2<3$. Al ser las sondas unitarias, $\|p\|^2>1/2$ y $\|p\|^2=1-\|a\|^2\le b^2/(U^2+b^2)$.

Para cualquier cota $B\ge b^2$ ponemos $u=U^2$. El límite sobre $\|p\|^2$ implica
$$
\|c\|^2<\frac{B-u}{2B-u},\qquad
\|c\|r<\sqrt{\frac{(B-u)(B+u)}{2B-u}}.
$$
La recta de contactos pasa a distancia $\ge U/\|a\|>\sqrt2\,U$ del origen. Por tanto la longitud del segmento es $<2\sqrt{B-u}$. En los intervalos siguientes esta longitud es menor que 2. Como en el 008, un mismo observable no puede elegir ambos extremos, ni pueden tener signos opuestos (medir desde el punto de lecturas iguales exigiría variación total 2). Con el mismo signo, sus lecturas suman en módulo al menos $2L$, pero esa suma es a lo sumo $2\|c\|r$ más la longitud del segmento. Basta probar
$$
L>\sqrt{B-u}+\sqrt{\frac{(B-u)(B+u)}{2B-u}}.
$$
El margen crece dentro de cada intervalo: la primera raíz decrece en $d$ con derivada menor que $-1$, y la segunda también decrece porque $u^2-4Bu+B^2<0$. Estos son certificados racionales de los extremos izquierdos; cada cota sobre una raíz se comprueba por cuadrados:

| Intervalo | Cota $B$ | Cotas estrictas de ambas raíces en el extremo izquierdo | $L$ allí |
|---|---:|---:|---:|
| $[0.088,0.093]$ | $1.341$ | $0.3966$ y $0.5148$ | $0.912$ |
| $[0.093,7/60]$ | $1.35$ | $0.3942$ y $0.5125$ | $0.907$ |

Las cotas de $b^2$ se obtienen evaluando $h=3d/(4U)$ y usando el extremo derecho, pues $d/4$ y $3d/(4U)$ crecen. En ambas filas la suma queda estrictamente por debajo de $L$. Así toda configuración sin aislado es estrictamente peor que $M$ en el nuevo intervalo. El 006 da la igualdad y su caracterización en las restantes.

**Siguiente prueba.** A $d=0.087$ ya no funciona la primera comparación con $B$ fijo; eso no exhibe un mejor diseño. Para seguir hacia la izquierda queda estudiar dos particiones accesibles en grafos con triángulo. La posición efectiva del punto de lecturas iguales o el desplazamiento de los vectores accesibles podría acortar la cuerda más que el radio solo.
