# Ensayo 014 · Los tres grados logarítmicos de la curvatura de Ward en rango dos

**2 de enero de 2027 · Ecuador continental**  
[Bitácora](../../Bitacora_de_investigacion.md) · [Cálculo](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_014.py) · [Informes temáticos](../../reportes/)

## 1. Pregunta y veredicto

¿Basta eliminar el tercer sumando del ejemplo del [013](../013/README.md) para que la curvatura transportada sea meromorfa en toda transversal a un divisor característico liso? **No.** En rango dos la resonancia por sí sola permite grados exactos 0, 1 y 2 en $\log w$. Los tres se realizan sobre el mismo plano $a=0$ con la misma monodromía no trivial del transporte. Los grados 0 y 2 se realizan incluso con las mismas cuatro matrices de conexión sobre el arco.

El criterio de éxito era exhibir una curvatura que cambiase al dar una vuelta o demostrar que ese cambio era siempre cero. El paso decisivo fue controlar las segundas derivadas ambientales conservando el primer jet sobre el arco. La curvatura del divisor resultó innecesaria para obtener los ejemplos positivos. Se incluye también un divisor curvo como control.

## 2. Qué grados son posibles

Adoptamos las hipótesis locales del [013, §§2–3](../013/README.md) en rango dos, sobre $\mathbb C^4$. El determinante de evaluación tiene cero simple, la recta central tiene tipo $(1,-1)$ y la conormal satisface $n_a n_d-n_b n_c=0$ en el punto. El arco holomorfo $\gamma(w)$ es transversal. Se evalúan las seis componentes **ambientales** $F_{ij}$ de $F=dA+A\wedge A$ en un marco paralelo $V'=-A(\dot\gamma)V$.

El residuo de la conexión completa en el marco de secciones es un proyector $P$ de rango uno. Escribiendo $A(\dot\gamma)=P/w+A_0+O(w)$, $Q=I-P$, el cambio de marco del 013 da

$$
w^3\widehat F_{ij}=e^{JL}G_{ij}(w)e^{-JL},\qquad
\widehat F_{ij}=V^{-1}F_{ij}V,\quad
J=QA_0P,\quad L=\log w .
$$

Los $G_{ij}$ son holomorfos y al menos uno tiene valor no nulo en cero. Se elige una normalización constante común. Como $J^2=0$,

$$
e^{JL}G e^{-JL}=G+L[J,G]-L^2JGJ .
$$

Así, el grado máximo en el tensor completo es dos. Los coeficientes se entienden como gérmenes meromorfos univaluados. La expansión es única porque las vueltas $L\mapsto L+2\pi i n$ dan infinitas evaluaciones del polinomio a cada $w$ fijo. Una conjugación constante conserva el grado.

Si $J=0$, el grado es cero. Si $J\ne0$, en una base con $J=E_{21}$ y $G$ de traza cero, $JGJ=G_{12}E_{21}$. La traza de la curvatura es cero porque $\operatorname{tr} A$ es la diferencial logarítmica del determinante. Se obtiene el siguiente criterio.

| Grado exacto | Condición como germen cuando $J\ne0$ |
| --- | --- |
| 2 | Algún $G_{ij}$ no preserva $\ker J$. |
| 1 | Todos preservan $\ker J$ y alguno tiene diagonal no nula en esa base. |
| 0 | Todos son múltiplos de $J$. |

**Prueba alternativa de grado cero sin integrar el transporte completo.** Con $J\ne0$, tómese una componente ambiental $M=F_{ij}(\gamma)$ que no sea idénticamente cero. El grado es cero si y solo si

$$
\det M=0,\qquad [M,F_{kl}]=0\ \text{para todo }k,l,\qquad
[M,D_wM]=0,\qquad D_wM=M'+[A(\dot\gamma),M].
$$

En efecto, en un marco paralelo de grado cero todas las componentes son múltiplos de un nilpotente constante, lo que implica las identidades. Recíprocamente, fuera de ceros aislados, $M$ es nilpotente no nulo y su centralizador en $\mathfrak{sl}_2$ es su propia recta, como se comprueba con $E_{21}$. Por tanto $D_wM$ y todas las componentes están en esa recta. En el marco paralelo la derivada de $\widehat M$ es proporcional a $\widehat M$, así que su dirección proyectiva es constante. La monodromía unipotente preserva esa dirección y su acción adjunta sobre ella tiene autovalor uno. Fija entonces cada componente. La periodicidad del polinomio en $L$ obliga a que sea constante. Las identidades se prolongan como gérmenes. Esta prueba exige identidades funcionales, no un muestreo finito.

## 3. Construcción desde la incidencia

Usamos una matriz de transición del tipo Atiyah–Ward en la carta plana, con $u=a+bz$, $v=c+dz$. Sobre un anillo alrededor de $|z|=1$ y para parámetros espaciales cercanos a cero tomamos

$$
T=\begin{pmatrix}0&z^{-1}\\-z&\rho\end{pmatrix},\quad
\rho=\frac{u}{1-r uv/z}+k uv+
\frac{\epsilon u^{m+3}}{\binom{m+3}{2}z^2}+h v^2,\qquad m\in\mathbb Z_{\ge0}.
$$

Los parámetros $r,k,\epsilon,h$ son complejos constantes. El denominador es invertible en un anillo fijo al reducir el entorno. Escribimos $\rho=\rho_-+\tau+zg_+$ por potencias negativas, constante y positivas. Los marcos de secciones son

$$
H_+=\begin{pmatrix}g_+&\tau+zg_+\\1&z\end{pmatrix},\qquad
H_-=TH_+=\begin{pmatrix}z^{-1}&1\\\tau+\rho_-&z\rho_-\end{pmatrix}.
$$

Ambos determinantes son $-\tau$. Las columnas forman una base de secciones incluso en el salto. En efecto, la segunda coordenada en la carta finita debe ser lineal por la primera fila de $T$, y la primera coordenada queda determinada al cancelar las potencias positivas en la segunda fila. Para $\tau=0$ se elimina $zg_+$ restando $g_+$ veces la segunda fila a la primera en el marco finito y se elimina $\rho_-$ restando $z\rho_-$ veces la primera fila a la segunda en infinito. La transición resultante tiene entradas fuera de la diagonal $z^{-1},-z$, lo que da tipo $(1,-1)$.

Con $h=0$, el divisor es exactamente $a=0$ cerca del origen. Cada coeficiente constante de $u^{j+1}v^j/z^j$ contiene al menos un factor $a$. Los otros dos términos aportan $kac$ y $\epsilon a^{m+1} b^2$. El cociente $\tau/a$ vale uno en el origen. La conormal es isotrópica en todo el divisor. Para el control $r=\epsilon=0,\ h\ne0$ resulta $\tau=a(1+kc)+hc^2$, que también es característico en todo el entorno porque depende solo de $a,c$.

Para $X=\partial_b-z\partial_a$ se tiene $X\rho=0$. Al separar potencias sale $Xg_+=\tau_a$, $X(\tau+zg_+)=\tau_b$. El cálculo análogo para $Y=\partial_d-z\partial_c$ y la reconstrucción $H_+^{-1}XH_+=A_b-zA_a$ dan

$$
A_x=\frac{e_1(\tau_x,\tau_y)}{\tau},\qquad
A_y=\frac{e_2(\tau_x,\tau_y)}{\tau},\qquad (x,y)=(a,b),(c,d).
$$

La compatibilidad $F(X,Y)=0$ implica $F_{ac}=F_{bd}=0$, $F_{bc}=-F_{ad}$. Es la misma convención del [010](../010/README.md).

## 4. Cálculo, refutación y controles

En el arco $\gamma(w)=(w,0,0,sw)$ pongamos $U=1-rsw^2$. Módulo términos de grado al menos tres en $(b,c)$ el coeficiente central es

$$
\tau=\frac{a}{1-rad}+kac+hc^2+\epsilon a^{m+1}b^2+
\frac{2ra}{(1-rad)^3}bc+O((b,c)^3).
$$

En la serie geométrica el término $bc$ exige escoger una $b$ y una $c$. Su coeficiente suma $\sum_{j\ge1}j(j+1)r^j a^j d^{j-1}$. Este jet basta para $F$ sobre el arco. Al restringir después de derivar,

$$
A(\dot\gamma)=\begin{pmatrix}1/(wU)&0\\skU&rsw/U\end{pmatrix},\quad
V=\sqrt U\begin{pmatrix}1/w&0\\-t&1\end{pmatrix},\quad
t=sk(L-rsw^2/2).
$$

Se elige la raíz que vale uno en cero. La igualdad $t'=skU/w$ verifica la ecuación de transporte junto con $(\sqrt U)'/\sqrt U=-rsw/U$. Aquí $P=E_{11}$, $J=skE_{21}$. Tras una vuelta, $V$ se multiplica a la derecha por $I-2\pi i skE_{21}$ independientemente de $r,\epsilon,h,m$.

Las tres componentes que quedan son

$$
F_{ab}=\begin{pmatrix}0&-2\epsilon w^m U\\-2/(w^2U)&0\end{pmatrix},\qquad
F_{ad}=\begin{pmatrix}-r/U^2&0\\k(U-2)/w&r/U^2\end{pmatrix},
$$

$$
F_{cd}=\begin{pmatrix}2krw&0\\2hU/w-2k^2U^2&-2krw\end{pmatrix}.
$$

Por ejemplo $(F_{ab})_{12}=-\tau_{bb}/\tau+2\tau_b^2/\tau^2$ procede de la derivada y del conmutador. Con $M=\left(\begin{smallmatrix}x&y\\z_0&-x\end{smallmatrix}\right)$ se obtiene directamente

$$
V^{-1}MV=\begin{pmatrix}
x-wyt&wy\\
z_0/w+2xt-wyt^2&-x+wyt
\end{pmatrix}.
$$

En particular

$$
\operatorname{coef}_{L^2}(\widehat F_{ab})_{21}=2\epsilon (sk)^2 w^{m+1}U,\qquad
\operatorname{coef}_{L}(\widehat F_{ad})_{21}=-2skr/U^2 .
$$

Con $sk\ne0$ y $h=0$ queda resuelta la pregunta para esta familia.

- **Grado cero** si $r=\epsilon=0$. El propio transporte tiene logaritmo. Todas las curvaturas están en la recta de $E_{21}$, incluso con el control curvo $h\ne0$.
- **Grado uno** si $\epsilon=0$ y $r\ne0$. La vuelta cambia la entrada 21 de $\widehat F_{ad}$ en $-4\pi i skr/U^2$. El determinante de $F_{ad}$ vale $-r^2/U^4$, que también impide el grado cero por el criterio del §2.
- **Grado dos** si $\epsilon\ne0$. Con $r=0$ el primer término logarítmico aparece exactamente en $w^{m+1}$, tanto para $L$ como para $L^2$. Variar $\epsilon$ deja intacta toda la conexión evaluada en el arco. El límite cúbico del 013 se conserva, pues $w^3\widehat F_{ab}\to-2E_{21}$.
- Si $sk=0$, el marco mostrado es meromorfo y el grado cae a cero.

**Resultado negativo que cambió el diseño.** Truncar el primer término de $\rho$ a $u+r u^2v/z$ con $\epsilon=h=0$ produce $\tau=a(1+kc+rad+2rbc)$. Aunque $F_{ad}$ da un logaritmo lineal, $(F_{cd})_{12}=2r^2w^2/(1+rsw^2)^2$ introduce grado dos si $rsk\ne0$. La corrección consistió en exigir $(F_{cd})_{12}=\tau\,\partial_d^2(1/\tau)=0$ sobre $b=c=0$. Allí basta que $1/\tau$ sea afín en $d$. La serie geométrica realiza exactamente $1/a-rd$. Esta condición explica la elección del potencial.

**Comprobación independiente.** El [código](calculo.py) extrae directamente el coeficiente central de la transición en el álgebra de jets racionales del [011](../011/calculo.py), sin usar la fórmula cerrada del jet en $(b,c)$. El resto de $ruv/z$ después de quitar su valor central tiene orden al menos uno en las cuatro variables. Por eso bastan cuatro potencias para invertir exactamente hasta grado cuatro. La conjugación se interpola en la variable formal $L$ en $0,1,-1$. La segunda diferencia ante un incremento $D$ de $L$ da $4D^2\epsilon(sk)^2w^{m+1}U$ en la entrada 21 de la componente $ab$. El test de monodromía calcula también la conjugación por la matriz de cambio de rama.

La [tabla](datos.csv) contiene 14 evaluaciones. Los [ocho controles](../../pruebas/test_ensayo_014.py) incluyen una reserva con $(w,s,k,r,\epsilon,m)=(2/7,-3/2,4/3,-2/5,3/5,4)$, la ecuación de transporte, la incidencia, las seis componentes y el retraso hasta $m=21$. Solo las fórmulas demuestran el resultado para todo $m$.

```sh
python3 -B ensayos/014/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

## 5. Alcance y decisión

El grado máximo se deduce de la forma de transporte para saltos simples de rango dos con conormal isotrópica en el punto. La realización de los tres grados se prueba en una familia específica. El contraejemplo plano ya resuelve la cuestión existencial planteada en el 013. No se necesitó añadir un fondo curvo independiente. El control de divisor curvo solo comprueba el caso de grado cero. No se establece un resultado de gravedad, realidad lorentziana o solución del problema googly.

**Pregunta para el 015.** ¿En rango dos y con divisor liso característico en todo un entorno, los coeficientes de $L$ y $L^2$ de $\widehat F$ pueden tener potencias negativas de $w$? El 013 solo acota el resto tras quitar el crecimiento cúbico. Aquí los coeficientes logarítmicos son holomorfos, incluso en los controles curvos. Se buscará una cota óptima con el segundo jet del divisor y arcos transversales no rectilíneos. Si la cota falla, se determinará la primera potencia negativa mediante un ejemplo explícito.

## Fuentes y atribución

- M. F. Atiyah y R. S. Ward, [Instantons and Algebraic Geometry](https://inspirehep.net/literature/125044) (1977). Antecedente de la construcción de fibrados para Yang–Mills.
- C. R. Gilson, M. Hamanaka y J. J. C. Nimmo, [Bäcklund Transformations and the Atiyah-Ward ansatz for Noncommutative Anti-Self-Dual Yang-Mills Equations](https://arxiv.org/pdf/0812.1222#page=13), §4(a). Referencia para la forma de la transición. Aquí las entradas escalares conmutan y se exhiben directamente las secciones.
- B. Dubrovin y M. Mazzocco, [On the reductions and classical solutions of the Schlesinger equations](https://people.sissa.it/~dubrovin/Papers/2007/dubrovin_mazzocco_2007_irma.pdf#page=11), §2.1. Forma de Levelt y monodromía local.
- El [informe inverso](../../reportes/2026-12-31-ward-inversa-polar.md) y los ensayos [012](../012/README.md) y [013](../013/README.md) motivan la comparación de invariantes. La familia, el criterio diferencial y los controles se derivan aquí sin atribuirles prioridad bibliográfica.
