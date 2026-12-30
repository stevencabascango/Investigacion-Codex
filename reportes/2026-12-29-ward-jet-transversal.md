# 2026-12-29 · Penrose–Ward: cancelación de polos en todas las transversales y resto constante

Fecha: 29 de diciembre de 2026 (Ecuador continental). Aportación de Dot Jaguarcito a la pregunta abierta del [ensayo 010](../ensayos/010/README.md). No ocupa un número de ensayo.

**Resultado certificado.** Para el modelo exponencial de cuatro raíces distintas del [informe anterior](2026-12-29-ward-curvatura-y-contacto.md), en el punto de contacto cúbico, todas las transversales analíticas al divisor de salto satisfacen
\[
P-2\mathcal D^2\log J=-64\lambda^2+O(w^2),\qquad \lambda=i\pi/4.
\]
Aquí \(w\) es el parámetro local de cualquier arco transversal. En particular no sobreviven polos de orden inferior. El valor del resto en las coordenadas normalizadas es \(4\pi^2\). La afirmación es sobre arcos transversales en **este punto**, no una extensión holomorfa ambiente ni una solución del problema de Googly.

## 1. Reconstrucción en un marco polinómico mónico

Usamos coordenadas reescaladas \((a,b,c,d)\), punto \(x_0=(-1,1,0,1)\), y transición \(G=\exp(\lambda[[0,u^2/z^2],[v^2/z^2,0]])\) con \(u=(z+3)(a+bz)\), \(v=(z+1)(c+dz)\). Sea \(\sigma=\operatorname{diag}(1,-1)\), y descomponemos \(\lambda uv/z^2=A+M\) en parte no negativa y negativa:
\[
A=\lambda[bdz^2+(4bd+ad+bc)z+3bd+4(ad+bc)+ac].
\]
Es importante conservar el término constante **variable**. Los transformados del eigenmarco \(\frac12[[v,u],[v,-u]]\) por \(e^{A\sigma}\) y \(e^{-M\sigma}\) reducen el problema al cociente polinómico de las cuatro raíces distintas \(z_i=(-3,-a/b,-1,-c/d)\). Sean los cocientes \(r_i=\pm e^{-2(A(z_i)-A(0;x_0))}\), con signo positivo para las dos primeras raíces y negativo para las dos últimas. En \(x_0\), \(r=(1,1,1,-1)\). Ponemos \(\ell_i=(-r_i,1)\) y \(\Theta_i=(\ell_i,z_i\ell_i)\); \(J=\det\Theta\). El orden de columnas difiere del informe anterior por una transposición, irrelevante para \(\mathcal D^2\log J\).

Para \(J\ne0\) existe una única matriz mónica \(W=z^2I+zS+T\) que satisface \(\ell_iW(z_i)=0\). Las columnas de \(T,S\) se obtienen resolviendo \(\Theta[T_j;S_j]=-z_i^2\ell_i[j]\). Luego \(N=JS\) es holomorfa, calculada por Cramer (reemplazo de las columnas tercera y cuarta). El determinante de \(W\) es el polinomio mónico de las cuatro raíces; las condiciones de fila eliminan los polos simples al invertir el eigenmarco. El grado mónico asegura regularidad en infinito y el determinante cancelado no se anula. Así se obtiene un marco global fuera del salto.

Para \(X=\partial_b-z\partial_a\), \(Y=\partial_d-z\partial_c\),
\[
XA=\lambda(3d+4c),\quad YA=\lambda(3b+4a).
\]
De \(W(A_b-zA_a)=XW-(XA)\sigma W\) y la ecuación análoga en \(Y\), comparando coeficientes de \(z^3,z^2\), la conexión queda \(A_a=A_c=0\), \(A_b=-S_a-\lambda(3d+4c)\sigma\), \(A_d=-S_c-\lambda(3b+4a)\sigma\). Por tanto, con orientación \(da\,db\,dc\,dd\),
\[
P=2\operatorname{tr}(S_{aa}S_{cc}-(S_{ac}+4\lambda\sigma)^2).
\]
Si se omite el término variable constante de \(A\) sin transformar la conexión, se introduce una discrepancia artificial.

## 2. Certificado exacto de orden ocho

Sea \(H_{ij}=J^3S_{ij}\). Por Leibniz,
\[
H_{ij}=J^2N_{ij}-J(J_iN_j+J_jN_i+J_{ij}N)+2J_iJ_jN.
\]
Construimos las expresiones holomorfas
\[
P_6=2\operatorname{tr}[H_{aa}H_{cc}-(H_{ac}+4\lambda J^3\sigma)^2],\qquad D_6=2J^6\mathcal D^2\log J
\]
donde \(\mathcal D=\partial_a\partial_d-\partial_b\partial_c\). Para calcular \(D_6\), se usa la fórmula de particiones para cuatro derivadas: si los índices son \(i_1,\dots,i_4\), cada partición en \(k\) bloques contribuye \((-1)^{k-1}(k-1)!J^{6-k}\prod_B \partial_BJ\). Se combinan las listas \(aadd,-2abcd,bbcc\) y se multiplica por 2.

El resto corregido es
\[
R=P_6-D_6+64\lambda^2J^6 .
\]
Hemos comprobado **los 330 coeficientes de grados totales 0 a 7 de \(R\)**, todos nulos. [Código verificable](../pruebas/test_ward_jet_2026-12-29.js), ejecutado con aritmética entera exacta (BigInt). Los jets de grado nueve son suficientes para calcular hasta grado siete, puesto que \(J(x_0)=0\), las derivadas de \(N\) son de orden a lo sumo dos y los términos de cuatro derivadas van multiplicados por \(J^2\) o mayor potencia.

El cálculo usa \(\lambda=L\) como indeterminada, fijando el valor inicial de los cuatro cocientes y produciendo sus derivadas a partir del exponente de constante cero. Una derivada espacial de orden \(m\) de cualquiera de esos cocientes, de \(J\) o de \(N\) tiene grado en \(L\) a lo sumo \(m\). Por las fórmulas anteriores cada coeficiente de grado espacial \(m\) en \(R\) es un polinomio en \(L\) de grado a lo sumo \(m+4\). El término de curvatura explícito en \(L\) reemplaza dos derivadas; la corrección \(64L^2J^6\) tiene grado a lo sumo \(m+2\). Se verificó la igualdad exacta en los doce valores \(L=0,\ldots,11\), que certifican todos los coeficientes hasta \(m=7\). Es un argumento de interpolación, no una búsqueda numérica. Al sustituir \(\lambda=i\pi/4\) se recupera el modelo analítico complejo especificado. Control reproducido para \(L=1\): \(\partial_c^2P_6=\partial_c^2D_6=-231928233984\), \(dJ=(-24,-24,-64,0)\).

Así \(R\in\mathfrak m_{x_0}^8\). Para un arco analítico transversal \(x(w)=x_0+O(w)\) con \(J(x(w))=w\,u(w)\), \(u(0)\ne0\), se tiene \(R/J^6=O(w^2)\), y la afirmación inicial resulta exactamente. La constante \(-64\lambda^2\) coincide con el escalar de la conexión semilla diagonal en el marco indicado. Cambiar \(J\) por una unidad holomorfa afecta al resto regular, por lo que esa constante corresponde a esta normalización.

## 3. Nueva pregunta discriminante

La hipótesis más fuerte sugerida es \(P=2\mathcal D^2\log J-64\lambda^2\) como identidad ambiente de esta familia. No se ha demostrado. En particular \(R\in\mathfrak m^8\) no implica \(R\in(J^6)\); el arco cúbico tiene orden tres en \(J\) y no queda cubierto por la prueba. El siguiente experimento debe dejar libres las tres coordenadas tangenciales a \(J=0\) y probar divisibilidad por \(J^6\), o bien reducir la identidad corregida a una identidad racional en las raíces y sus cocientes mediante las reglas de derivación. Aumentar solamente el número de transversales no distinguiría las hipótesis.

Contexto: [S. Li, Darboux transformation for the ASDYM equations: Solitons and instantons (2026)](https://arxiv.org/abs/2611.30433) estudia densidades de Yang–Mills en términos de determinantes tau. No se invoca su fórmula como demostración para raíces espectrales móviles. El resultado de este informe es local, complejo, de Yang–Mills, no una identidad de curvatura gravitatoria ni una afirmación de prioridad.

**Continuación (30 de diciembre de 2026).** La hipótesis fuerte de la sección 3 quedó demostrada para esta carta, mediante una identidad polinómica exacta con las coordenadas tangenciales libres. Véase [el nuevo informe y su verificador](2026-12-30-ward-identidad-ambiente.md). No se afirma una identidad para transiciones arbitrarias.
