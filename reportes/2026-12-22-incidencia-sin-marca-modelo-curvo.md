# Qué reconstruye la incidencia sin marca en el modelo curvo

**Fecha:** 2026-12-22, Ecuador continental.  
**Continuación:** [componentes de Hilbert twistoriales](2026-12-22-twistores-calabi-yau.md).

**Resultado.** Sobre ℂ, si se conserva la variedad algebraica de parámetros y solo se pregunta si cada par de curvas levantadas se corta, se recupera la bandera de incidencia y su familia universal downstairs. No se recupera el divisor de ramificación. Para recuperarlo basta distinguir entre una intersección de dos puntos reducidos y una de un punto no reducido de longitud dos.

## 1. Datos y relación binaria

Sea $V=\mathbb C^3$ y $M=\mathbb P(V)\times\mathbb P(V^*)$, la componente de Hilbert identificada en el informe anterior. Un parámetro $x=(q,m)$ da la curva de banderas $(p,\ell)$ con $p\in m$, $q\in\ell$ y $p\in\ell$. Se incluye el borde $q\in m$, donde la curva tiene dos componentes. Se conserva la estructura algebraica de $M$; no se afirma que baste un grafo abstracto. Los dos factores son reconocibles, salvo intercambio, por las dos contracciones de rayos extremales de $M$.

Para $x=(q,m)$ y $x'=(q',m')$, la relación es
$$
D(x,x')=m(q)m'(q')-m(q')m'(q)=0 .
$$
Si las dos coordenadas son distintas, el único candidato a bandera común es $(m\cap m',\overline{qq'})$. La condición de que el punto esté en esa recta es exactamente el determinante. Si solo una coordenada coincide, el determinante se anula y también hay una bandera común: si $q=q'$, se toma una recta por $q$ y $m\cap m'$; si $m=m'$, se toma un punto de la intersección de $m$ con $\overline{qq'}$. En los casos en que la recta o el punto no es único, cualquier elección compatible basta. La relación es la misma después del levantamiento por la cubierta, por sobreyectividad. Para el caso de curvas lisas en la bandera, véanse [Altavilla et al., lema 3.5 y corolario 3.6](https://arxiv.org/pdf/2112.11100#page=7).

## 2. Reconstrucción por productos de rectas

Se parametrizan productos de una recta en cada factor. Escribir un producto como $\ell\times p^\vee$, con $p^\vee$ el lápiz de rectas por $p$. Se retienen exactamente los productos en los que todos los pares están relacionados.

- Si $p\in\ell$, todas las curvas de ese producto contienen la bandera $(p,\ell)$.
- Si $p\notin\ell$, se eligen $q\ne q'$ en $\ell$ y $m\ne m'$ en $p^\vee$. El único candidato común es $(p,\ell)$, que no es bandera. El producto queda descartado.

Por tanto, el lugar reducido de productos retenidos es $F=\{(p,\ell):p\in\ell\}$. La condición $x\in\ell\times p^\vee$ recupera la familia universal sobre $M$, incluso en el borde. El tipo de producto importa: no se está clasificando toda subvariedad de parámetros mutuamente incidentes.

**Prueba local independiente.** Si $m(q)\ne0$, normalizar $m(q)=1$ y escribir $q'=q+a$, $m'=m+b$ con $m(a)=b(q)=0$. Entonces $D=b(a)$, un cono cuadrático de rango cuatro. Si $m(q)=0$, la ecuación es $-m(q')m'(q)=0$, dos divisores transversales en un entorno de $x$. La caída de rango a dos reconoce el borde sin identificar curvas individuales en la cubierta. En el abierto liso se recuperan los conos conformes complejos; no se fija una realidad ni una escala métrica.

## 3. Lo que el dato binario no ve

Cambiar la rama lisa deja exactamente la misma relación en $M$, así que el dato binario no determina la rama. Para dos parámetros con ambas coordenadas distintas que sí inciden, las ecuaciones lineales en los dos factores fuerzan una única bandera reducida. La intersección esquemática de los levantamientos es la fibra de la cubierta sobre ella: dos puntos reducidos fuera de la rama, o $\operatorname{Spec}\mathbb C[\epsilon]/(\epsilon^2)$ en la rama. Toda bandera se realiza con dos puntos distintos de su recta y dos rectas distintas de su lápiz. Así, ese dato adicional reconstruye el soporte reducido de la rama, que es el divisor de ramificación en la base por lisura.

**Decisión metodológica.** Separar el dato binario del esquema de intersección da un control negativo y uno positivo sobre la misma familia. Una extensión concreta es preguntar qué hipótesis permiten reconstruir la estructura algebraica del espacio de parámetros a partir de la relación, en lugar de darla de entrada.
