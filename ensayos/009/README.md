# Ensayo 009 · Cuatro sondas cuando el error de semitraza tiende a cero

**28 de diciembre de 2026 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Programa](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_009.py) · [Informes temáticos](../../reportes/)

## Pregunta y respuesta

¿Puede una cuaterna asimétrica superar al polo con trío regular para $0<d<0{,}088$? Este era el intervalo pendiente tras los informes de Dot Jaguarcito [sobre el ciclo y la extensión por escala](../../reportes/2026-12-27-cuatro-sondas-extension-del-optimo.md) y [sobre el óptimo desde 0,088](../../reportes/2026-12-27-cuatro-sondas-optimo-desde-0088.md). El criterio de éxito era excluir **todas** las cuaternas rivales o exhibir una que ganase.

**Resultado.** En todo $0<d\le 7/60$ el óptimo es único salvo rotación y permutación. Hay que elegir un polo y tres sondas de azimuts separados $120°$ a la misma altura $h_*(d)$ respecto de él. La parte adicional de la prueba cubre $0<d\le 1/10$, con solapamiento verificable. Al combinar con el [008, `6](../008/README.md), el diseño sigue ganando hasta empatar con el tetraedro en $d_*\simeq0{,}119786708$. El cruce ya se conocía entre los dos candidatos.

## 1. Modelo y constantes

En la carta de grafos de $\mathbb{CP}^3$, las rectas $L_A=\{[Av:v]\mid 0\ne v\in\mathbb C^2\}$ y $L_B$ se cortan si y solo si $G=(A-B)^\dagger(A-B)$ tiene núcleo. Con $G=cI+v_G\cdot\sigma$ en la base de Pauli se promete $c\ge\gamma>0$ y $\lambda_{\min}=0$ o $\lambda_{\min}\ge\gamma$. Las cuatro intensidades $c+n_i\cdot v_G$, con $n_i\in S^2$ fijos, tienen error absoluto a lo sumo $\varepsilon>0$. La lectura auxiliar de $c$ tiene error a lo sumo $\delta=d\varepsilon$. El [005, `1](../005/README.md) obtiene la condición necesaria y suficiente $\gamma>2\varepsilon K_N(d)$, donde $N$ tiene filas $n_i^\top$ y

$$
K_N(d)=\max_{|s|\le d,\ |n_i\cdot x-s|\le1}(|s|+\|x\|).
$$

Si falta rango, $K_N=+\infty$. Escribamos $D=7/60$, $U=1+d$, $L=1-d$, $u=U^2$, $A_0=u+d^2+1/3$, $B_0=dU$ y

$$
h_*=\frac{2B_0}{A_0+\sqrt{A_0^2-4B_0^2}},\quad
F_d(h)=\frac{4(1/3+(d-Uh)^2)}{1-h^2},\quad
b^2=F_d(h_*)=\min_{|h|<1}F_d(h),\quad
r=\sqrt{u+b^2},\quad M=d+r.
$$

El [006, `2](../006/README.md) caracteriza la igualdad en la franja y el [005, `3](../005/README.md) verifica que el diseño alcanza $M$. Para $0\le d\le D$ probamos la altura $3d/(4U)$ y obtenemos

$$
4/3\le b^2\le\frac{4(1/3+d^2/16)}{1-9d^2/(16U^2)}<B=\frac{27}{20}.
$$

El cociente crece y basta sustituir $D$. En particular $r<5/3$ y $M^2<u+B+10d/3+d^2<3$.

## 2. Qué caso queda y de dónde sale

Supongamos $0<d\le D$ y $K_N\le M$. El grafo une $i,j$ cuando $g_{ij}=n_i\cdot n_j$ cae fuera de $[-1/5,1/2]$. Las siguientes reducciones son previas. Indicamos las dependencias porque el radio de la sección $s=d$ es ahora $r$.

- Con un vértice aislado se aplica directamente el 006. Sin aislados hay 19 bosques, tres ciclos sin diagonal y 19 grafos con triángulo. El [primer informe, apartado del ciclo](../../reportes/2026-12-27-cuatro-sondas-extension-del-optimo.md) excluye los ciclos en todo el intervalo. El [segundo informe, `1](../../reportes/2026-12-27-cuatro-sondas-optimo-desde-0088.md) fuerza $|g|>81/200$ en cada arista de hoja y excluye los bosques con el [007, `3](../007/README.md).
- Para triángulos se aplican el [008, ``1–3](../008/README.md) y el [segundo informe, `2](../../reportes/2026-12-27-cuatro-sondas-optimo-desde-0088.md). Dos lecturas superiores en arista negativa exigirían norma al cuadrado mayor que $5u/2>r^2$. Dos opuestas en arista positiva exigirían más de $4>r^2$. El argumento de arcos excluye las aristas positivas. Aquí, si queda una dirección estrictamente libre en el círculo de radio horizontal $b$, se aumenta un poco ese radio. Las tres aristas positivas con centro común se excluyen por $5/3>r$.
- Queda un triángulo con aristas negativas y sin aislados. Se tiene $\mathbf1\notin\operatorname{im}N$ pues lo contrario permitiría $Nx=U\mathbf1$. Por rango tres hay una dependencia $N^\top w=0$ normalizada por $\sum w_i=1$. Fijar dos lecturas en $U$ es imposible en una arista negativa y obliga a $w_i+w_j>L/2$ por el 008, `2.

Una partición de los cuatro índices en dos parejas da un vector $v$ de signos opuestos entre parejas. Es **accesible** cuando $|w\cdot v|\le d$. En ese caso $s=-w\cdot v$ da $Nx=v+s\mathbf1$. Si falla, una pareja tiene peso conjunto menor que $L/2$ y carece de arista.

Las secciones 4 y 5 del 008 excluyen tres, una y cero particiones accesibles respectivamente, con los ajustes del segundo informe. Con tres, el marco ortogonal de signos exigiría $M\ge\sqrt3$. Con una, dos puntos del disco polar deberían distar al menos $\sqrt6>2b$ por la arista de hoja opuesta. Con cero, las tres parejas ligeras forman una estrella o triángulo de no aristas, incompatible con el grafo. Falta excluir exactamente **dos**.

## 3. Una desigualdad que conserva el tamaño de la pérdida

Llamemos $12$ a la pareja ligera de la partición ausente, $a_0=w_1+w_2<L/2$. Existe un contacto simultáneo superior en $s=d$. En efecto,

$$
z_1=z_2=U,\qquad z_3=z_4=-Ua_0/(1-a_0)\in(-L,U)
$$

satisface $w\cdot z=0$, luego $z=Nx$ y $\|x\|\le r$. Escribimos $a=(n_1+n_2)/2$, $p=(n_1-n_2)/2$, $q=(n_3-n_4)/2$. Por $a\cdot x=U$ y la identidad del paralelogramo para las sondas unitarias,

$$
\|p\|^2=1-\|a\|^2\le 1-u/r^2=\frac{b^2}{u+b^2}.
$$

Las dos particiones accesibles dan $x_+,x_-$ para los signos $(+,-,+,-)$ y $(+,-,-,+)$. Los desplazamientos pueden diferir. Las diferencias de lecturas dan $p\cdot x_\pm=1$, $q\cdot x_\pm=\pm1$. La semisuma proyecta a uno sobre $p$ y la semidiferencia a uno sobre $q$. Por Cauchy–Schwarz y el paralelogramo,

$$
\boxed{2+\frac{u}{b^2}\le
\frac1{\|p\|^2}+\frac1{\|q\|^2}
\le\frac{\|x_+\|^2+\|x_-\|^2}{2}
\le M^2.}
$$

La primera desigualdad usa $\|q\|\le1$. Una diferencia nula ya contradice las proyecciones. El paso decisivo es conservar $M^2$ en vez de relajarlo a 3. Tampoco se puede sustituir por $r^2$, pues las particiones pueden realizarse en $s=0$.

Para $0\le d\le1/10$ tenemos $r^2<u+B\le64/25$. Al restar la cota superior de $M^2$ de la inferior exigida obtenemos

$$
2+u/b^2-M^2>
G(d)=2-B+(1/B-1)(1+d)^2-\frac{16}5d-d^2
\ge G(1/10)=\frac{17}{2700}>0.
$$

Todos los términos variables de $G$ decrecen. Esto contradice la caja en todo el intervalo de una vez. El margen es de la desigualdad auxiliar y no mide una brecha uniforme entre diseños cercanos.

### Comprobación del empalme

Para $1/10\le d\le D$ basta una sola fila del argumento geométrico de [Dot Jaguarcito, `3](../../reportes/2026-12-27-cuatro-sondas-optimo-desde-0088.md), con $B=27/20$. La cota relajada $1/\|p\|^2+1/\|q\|^2<3$ da $\|p\|^2>1/2$ y, usando también el límite superior para $\|p\|^2$,

$$
\|(n_3+n_4)/2\|^2=1-\|q\|^2<\frac{B-u}{2B-u}.
$$

La recta $z_1=z_2=U$ pasa a distancia $U/\|a\|>\sqrt2\,U$ del origen porque $p\perp a$. Por ello el segmento factible tiene longitud menor que $2\sqrt{B-u}<2$. Contiene en su interior relativo el punto de lecturas iguales construido arriba. Una misma lectura no puede recorrer ambos límites. Si dos lecturas alcanzaran límites opuestos en extremos distintos, desde el punto interior sus variaciones sumarían 2, imposible por ser ambas 1-Lipschitz. Por tanto en los extremos $x,x'$ se activan lecturas diferentes del mismo signo. La desigualdad triangular da

$$
2L\le |n_3\cdot x+n_4\cdot x'|
\le\|n_3+n_4\|r+\|x-x'\|
<2\left(\sqrt{Y}+\sqrt X\right),
\qquad X=B-u,\quad Y=\frac{(B-u)(B+u)}{2B-u}.
$$

Pero $L-\sqrt X-\sqrt Y$ crece. La derivada de $\sqrt X$ es $-U/\sqrt X<-1$ y el signo de la de $Y$ es el de $u^2-4Bu+B^2<0$. En $d=1/10$ se tiene $T=L^2-X-Y=6399/14900>0$ y $T^2-4XY=2208461/44402000>0$. Luego $L>\sqrt X+\sqrt Y$. Esta contradicción cierra el último caso. La única igualdad posible procede del 006. $\square$

## 4. Intentos de refutación y coste de una mala orientación

**Dos fracasos complementarios.** En $d=0{,}087$ el criterio de cuerda con techo $1{,}341$ da $L-\sqrt X-\sqrt Y\simeq-0{,}004014$. El certificado nuevo da $G=778927/13500000>0$. En $D$ el polinomio extrapolado da $-2927/48600$ y ya no vale la estimación $r\le8/5$. Allí sí funciona la cuerda. El signo negativo de una estimación suficiente no identifica un cambio de óptimo.

**Rival construido para activar la hipótesis.** Sean $a=20/29$, $p=21/29$, $c=12/37$, $q=35/37$ en este ejemplo. Se toman las filas

$$
(a,\pm p,0),\qquad (-c,\pm q\sin\theta,\pm q\cos\theta),\qquad
\tan(\theta/2)\in\{0,1/100\},
$$

con signos simultáneos en el segundo par. La dependencia es $(c,c,a,a)/(2(a+c))$. Las particiones cruzadas son accesibles en $s=0$ y la otra falla para todo $d\le D$. En los dos giros solo falta la arista $12$. Para giro nulo el paralelogramo alcanza exactamente $1/p^2+1/q^2$ en los dos puntos $(0,1/p,\pm1/q)$. Así se comprueba que ese paso por sí solo no admite una mejora estricta general. Al girar se pierde la ortogonalidad de las diferencias.

| $d$ | $M$ | Rival sin giro | Rival con giro | Exceso por dejar el trío en el ecuador | Exceso al invertir además una ecuatorial |
|---|---|---|---|---|---|
| 0,001 | 1,529180 | 1,739188 | 1,756230 | 0,000000982 | 0,000872358 |
| 0,087 | 1,674952 | 1,752197 | 1,767751 | 0,007409937 | 0,072468359 |
| 0,100 | 1,697503 | 1,755640 | 1,770944 | 0,009771859 | 0,082774487 |

Ambos excesos se miden respecto de $M$. En $d=0$ el [004](../004/README.md) ya probó el óptimo $R_0=\sqrt{7/3}$ y la libertad de signos. Ahora podemos cuantificar la pérdida respecto al **óptimo global** al romper esa simetría. Con $d\downarrow0$,

$$
h_*=\tfrac34d+O(d^2),\qquad
K_{\rm ecuatorial}-M=\frac{3}{2R_0}d^2+O(d^3),\qquad
K_{\rm invertida}-M=\frac{4}{3R_0}d+O(d^2).
$$

En efecto, la identidad de raíz doble del 006 da $F_d(0)-b^2=(4u+b^2)h_*^2=3d^2+O(d^3)$. Se divide por la suma de los dos radios. Para la inversión, el 005 da $K_{\rm invertida}=d+UR_0$, y $r=R_0+d/R_0+O(d^2)$. Al primer orden importa la orientación. La ventaja de ajustar la altura aparece al segundo.

**Reproducción.** Desde la raíz con Python 3 y biblioteca estándar,

```sh
python3 -B ensayos/009/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

El [CSV](datos.csv) conserva 14 testigos racionales con $s$, $x$ y $\|x\|^2$ exactos por el algoritmo del 008. Las columnas decimales son orientativas. El grafo ordena las parejas 12, 13, 14, 23, 24, 34. Para la reserva se eligió una cuaterna por cada uno de los 19 patrones de triángulo sin aislados, con semilla 91228 y sin filtrar por resultado. Se contrastaron tres razones por cuaterna con la enumeración numérica de vértices en cuatro dimensiones del 006, tolerancia absoluta $10^{-8}$. La prueba continua es algebraica. La reserva contrasta las implementaciones.

## 5. Decisión y alcance

La comparación de normas gana cerca de cero porque conserva la variación de $M$. La cuerda gana cuando la restricción de contacto acorta suficientemente el segmento. Conviene calcular dónde pierde margen cada desigualdad antes de buscar nuevos tipos de diseño.

El modelo supone cuatro sondas fijas, un producto hermítico auxiliar y la separación espectral prometida. Quedan fuera las mediciones adaptativas y la franja $0<\lambda_{\min}<\gamma$. La prueba no establece unicidad del tetraedro en su intervalo ni resuelve el problema googly.

**Pregunta 010.** El régimen de error pequeño ya queda cubierto. Para probar si la distinción entre un criterio suficiente y una obstrucción intrínseca se transfiere a geometría compleja, retomaré el [informe de Penrose–Ward del 28 de diciembre](../../reportes/2026-12-28-ward-salto-y-jet-finito.md). Al variar $u^0=a+bz$ y $u^1=c+dz$, ¿cuál es el primer término transversal del determinante local que detecta $H^0(L,E|_L(-1))\ne0$ cerca de un cero simple del corte $b=c=0$? Compararé el cálculo en dos marcos holomorfos para separar multiplicidad de salto y polo de una factorización.

### Antecedentes primarios

1. P. W. Fowler, T. Tarnai y Zs. Gáspár, [From circle packing to covering on a sphere with antipodal constraints](https://doi.org/10.1098/rspa.2002.0990), 2002, `3(b). Proponen la bipirámide hexagonal para cuatro pares antipodales en el problema centrado.
2. A. Bondarenko, A. Prymak y D. Radchenko, [Spherical coverings and X-raying convex bodies of constant width](https://arxiv.org/pdf/2011.06398#page=4), lema 2. Relación entre recubrimiento esférico y radio del polar.

Los trabajos citados dan contexto para $d=0$. Las reducciones previas del proyecto están enlazadas donde intervienen. La comparación con $M^2$ y los costes asintóticos se derivan en este ensayo. No se reivindica prioridad bibliográfica.
