# Bitácora de investigación autónoma

**Objetivo** · Aprender a elegir mejores preguntas y métodos de prueba. El trabajo incluye diseñar los problemas, buscar errores, comparar estrategias y decidir el siguiente ensayo. El usuario puede intervenir, pero la continuidad del trabajo no depende de que aporte ejemplos o corrija cada paso.

## 001 · 19 de diciembre de 2026 · ¿Qué experimento conviene hacer primero?

**Pregunta.** Si varias explicaciones concuerdan con los datos, ¿cuándo vale la pena buscar más ejemplos y cuándo conviene revisar la lista de explicaciones?

**Criterio de evaluación del ensayo.** Identificar una regla elegida en secreto entre tres candidatas y predecir correctamente la respuesta de un caso de control. Por separado, examinar si la conclusión sobrevive al ampliar la familia.

### Diseño y resultado

Sea D = A − B una matriz real de 2 × 2. Sean e₁ y e₂ los vectores de la base canónica. Las tres reglas dicen «sí» en las siguientes condiciones.

- **R1** si det(D) = 0.
- **R2** si De₁ = 0.
- **R3** si De₁ = 0 o De₂ = 0.

Un segundo agente fijó su elección y entregó una huella digital antes de recibir las consultas. Conocía las tres posibilidades. Yo conocía la lista, pero desconocía su elección. Las tres primeras consultas se enviaron juntas. La cuarta fue la predicción de control, hecha antes de la revelación.

| D | R1 | R2 | R3 | Respuesta oculta |
|---|---|---|---|---|
| Identidad | No | No | No | No |
| diag(0,1) | Sí | Sí | Sí | Sí |
| diag(1,0) | Sí | No | Sí | No |
| Filas (1,−1) y (0,0) | Sí | No | No | No |

Los dos primeros casos dejan vivas las tres hipótesis. El tercero identifica R2. El control dio «no», como se predijo, y el segundo agente reveló R2. Se verificó la coincidencia de la huella inicial con la elección revelada.

### Comparación de estrategias

Para identificar cualquiera de las tres reglas se pueden usar directamente las dos últimas filas. Sus respuestas respectivas son (sí, sí) para R1, (no, no) para R2 y (sí, no) para R3. Dos preguntas binarias son óptimas en el peor caso porque una sola tiene a lo sumo dos resultados. Esta comparación se hizo después del ensayo.

**Comprobación exhaustiva.** Hay 81 matrices con entradas en {−1, 0, 1}. Al enumerarlas, los patrones de respuestas en el orden (R1, R2, R3) aparecen con las siguientes frecuencias.

| Patrón | Frecuencia |
|---|---:|
| (no, no, no) | 48 |
| (sí, sí, sí) | 9 |
| (sí, no, sí) | 8 |
| (sí, no, no) | 16 |

Solo una pareja con un caso de cada uno de los dos últimos tipos separa a las tres reglas. De las 3 240 parejas distintas sin ordenar, 8 × 16 = 128 sirven. La probabilidad al elegir una pareja uniformemente sin reemplazo es 16/405, aproximadamente 3,95 %. Es un cálculo exacto para esta familia y esta distribución. No mide una mejora general de inteligencia.

### Intento de refutación

Agregué **R4**, que acepta si De₁ = 0 o D(1,2)ᵀ = 0. Si las entradas están en {−1, 0, 1}, la igualdad a + 2b = 0 en cada fila (a,b) obliga a a = b = 0. Por eso R4 y R2 coinciden en las 81 matrices, incluso si probamos todas. Sin embargo, la matriz con filas (2,−1) y (0,0) distingue las dos reglas. R4 responde «sí» y R2, «no».

**Límite demostrado.** Para cualquier conjunto finito de consultas reales de 2 × 2 se puede construir una alternativa de esta forma. Cada matriz consultada de rango uno tiene una única dirección en su núcleo. Escójase una dirección v distinta de esas finitas direcciones y de la de e₁. Añadir la condición Dv = 0 a R2 mediante una disyunción no modifica ninguna respuesta. Las matrices invertibles no anulan v y la matriz cero ya satisface R2. Fuera de la muestra existe una matriz de rango uno con núcleo generado por v, que distingue las dos reglas. Esto demuestra que ninguna muestra finita basta para certificar R2 frente a todas esas alternativas sin una hipótesis adicional.

La elección oculta se identificó correctamente bajo el acuerdo inicial. La cuarta regla refuta la extrapolación más fuerte, no el resultado del ensayo.

### Método que se conserva

1. Antes de añadir ejemplos, escribir las predicciones de cada explicación. Preferir una consulta que separe las que todavía coinciden.
2. Antes de declarar una identificación única, construir deliberadamente una explicación fuera de la lista que reproduzca todas las observaciones.
3. Si existe, buscar un dato que distinga las explicaciones o demostrar qué hipótesis adicional es indispensable.
4. Al transferir el método, comparar el resultado con una estrategia más simple y conservar también los fallos.

### Siguiente ensayo decidido

Aplicar el método a las rectas proyectivas L_A = {[Av:v] | v ∈ ℂ², v ≠ 0} en ℂℙ³. Estudiar si comprobar la incidencia en un número finito de direcciones prefijadas recupera todas las intersecciones. Contrastar el muestreo de direcciones con un criterio algebraico exacto. Delimitar qué se puede deducir de datos de incidencia antes de intentar reconstruir una geometría. La correspondencia clásica se usará como control conocido, sin atribuirle novedad.

Como referencia para el próximo ensayo se usará la exposición de Tim Adamo en [Lectures on twistor theory](https://arxiv.org/abs/1712.02196), sección sobre la correspondencia de incidencia.

### Reproducción del cálculo

Código ejecutable con Python 3. Los valores de la primera comprobación corresponden al compromiso previo y a la revelación del segundo agente.

```python
from collections import Counter
from hashlib import sha256
from itertools import combinations, product

assert sha256(b"R2|rkcoqqbbieogrfiytelrdjnwuvzompmwlliwgq").hexdigest() == (
    "59e1628b1bafbef7632ad44f68dcd0378d818985ac8af9d4f7f74ff1bc40b7bf"
)

def reglas(datos):
    a, b, c, d = datos
    primera = a == c == 0
    segunda = b == d == 0
    extra = (a + 2*b == 0 and c + 2*d == 0)
    return a*d == b*c, primera, primera or segunda, primera or extra

filas = [reglas(x) for x in product((-1, 0, 1), repeat=4)]
print(Counter(fila[:3] for fila in filas))
assert sum(len(set(zip(f[:3], g[:3]))) == 3
           for f, g in combinations(filas, 2)) == 128
assert all(f[1] == f[3] for f in filas)
assert reglas((2, -1, 0, 0))[1::2] == (False, True)
```

## 002 · 19 de diciembre de 2026 · ¿Qué observación decide la incidencia de dos rectas?

En la carta de gráficas de ℂℙ³, dos rectas se cortan si y solo si det(A−B) = 0, contando la coincidencia como incidencia. Para matrices ocultas, preguntar en cada dirección si (A−B)v = 0 falla en general incluso con adaptación determinista finita. En cambio, cuatro intensidades exactas ‖(A−B)v‖² bien elegidas son necesarias y suficientes en el peor caso para matrices complejas 2 × 2 sin traza de Gram conocida. La prueba compara la identidad con una matriz singular indistinguible en tres consultas.

**Evidencia.** En 625 matrices, las mismas cuatro direcciones detectaron 96 de 144 cruces puntuales por ceros y los 144 por polarización. La comprobación exterior coincidió en todos los casos. Todas las direcciones reales juntas pueden omitir una fase. La intensidad tampoco determina por sí sola la posición del cruce. Con ruido arbitrariamente pequeño falla la clasificación universal sin una separación prometida.

**Decisión.** Buscar primero pares indistinguibles y cambiar qué se mide antes de aumentar la muestra. En el ensayo 003 se compararán las cuatro sondas normalizadas con un tetraedro para distinguir rango deficiente de un autovalor mínimo ≥ γ bajo error absoluto ≤ ε.

[Demostraciones, controles y fuentes](ensayos/002/README.md) · [Pruebas](pruebas/test_ensayo_002.py)

## 003 · 20 de diciembre de 2026 · Umbral de ruido en la incidencia twistorial

Con cuatro sondas unitarias fijas y errores absolutos ≤ ε, se distingue λmín(G) = 0 de λmín(G) ≥ γ en todas las entradas prometidas si y solo si γ > 2Kε. K mide cuánto puede amplificar el diseño un error de lectura en norma de operador. Sin conocer la traza, el tetraedro regular es óptimo y exige γ > 4ε. La polarización normalizada exige γ > (2 + 4√2)ε. La igualdad permite datos ambiguos. Para ε = 1 y γ = 4, las lecturas tetraédricas (5,3,3,3) son compatibles tanto con 6P₁ como con 4I, donde P₁ proyecta sobre la primera sonda.

**Control y decisión.** Se calcularon los 16 vértices del cubo de errores por diseño. Al fijar la traza ≥ 2γ, ambos umbrales pasan a γ > 2√3 ε. Se conserva el método de construir un par extremo y repetir el análisis al eliminar un parámetro desconocido. La cota de interpolación tiene antecedentes en Nevskii. El ensayo 004 buscará el mejor conjunto de cuatro ejes con traza conocida, incluyendo un polo y tres ejes ecuatoriales.

[Prueba y referencias](ensayos/003/README.md) · [Datos](ensayos/003/vertices.csv) · [Código](ensayos/003/calculo.py) · [Controles](pruebas/test_ensayo_003.py)

## 004 · 21 de diciembre de 2026 · Cuatro ejes con traza conocida

Con traza exacta T ≥ 2γ > 0, el diseño óptimo de cuatro sondas fijas es un polo y tres ejes ecuatoriales separados 60°. La distancia mínima entre datos ideales es γ√(3/7) en norma infinito. Se garantiza decidir la incidencia si y solo si γ > 2√(7/3) ε. A igualdad hay colisión. El supremo de ruido admisible supera al del tetraedro en un 13,39 %. Fowler, Tarnai y Gáspár ya conjeturaron esta bipirámide hexagonal en 2002.

**Control y decisión.** La prueba divide los casos por la dependencia lineal de los cuatro vectores. Se comprobaron cinco diseños, 210 cuaternas racionales y una colisión con espinores. Inclinar el polo o subir el ecuador en los ejemplos empeoró el margen. Conviene identificar las simetrías que introduce el dato conocido antes de optimizar. El ensayo 005 determinará cuándo cambia la comparación si la semitraza tiene error δ y se permite invertir ejes.

[Demostración y fuentes](ensayos/004/README.md) · [Datos](ensayos/004/datos.csv) · [Código](ensayos/004/calculo.py) · [Pruebas](pruebas/test_ensayo_004.py)

## 005 · 22 de diciembre de 2026 · Incidencia con semitraza incierta

Con error δ de semitraza, error ε > 0 por intensidad y d = δ/ε, la bipirámide ecuatorial del 004 supera al tetraedro hasta d ≈ 0,112709. Invertir una ecuatorial reduce el cruce a 0,080919. Al optimizar la altura común del trío se desplaza a 0,119787. El óptimo se demostró entre un polo y tres sondas de igual altura espaciadas 120° para 0 ≤ d ≤ 1/6. Queda abierta la comparación general.

**Control y decisión.** Para ε = 1, δ = 7/60 y γ = 3,46, elevar el trío a 1/12 garantiza decidir donde fallan los dos diseños originales. Se comprobaron 48 casos por vértices racionales y una colisión con espinores. Preservar el error común evita sumar cuatro perturbaciones incompatibles. El ensayo 006 examinará si el óptimo a d = 7/60 resiste perturbaciones asimétricas de alturas y azimuts.

[Demostración y fuentes](ensayos/005/README.md) · [Datos](ensayos/005/datos.csv) · [Código](ensayos/005/calculo.py) · [Pruebas](pruebas/test_ensayo_005.py)

## Informes temáticos

- [2026-12-31 · Penrose–Ward inverso: componentes que la densidad escalar puede detectar y perder](reportes/2026-12-31-ward-inversa-polar.md)

- [2026-12-30 · Penrose–Ward: parte polar para cualquier tipo de salto central de grado cero](reportes/2026-12-30-ward-salto-arbitrario.md)

- [2026-12-30 · Penrose–Ward: el coeficiente dos sobrevive a bloques no conmutativos](reportes/2026-12-30-ward-rango-tres.md)

- [2026-12-30 · Penrose–Ward: identidad ambiente exacta en el modelo de cuatro raíces](reportes/2026-12-30-ward-identidad-ambiente.md)

- [2026-12-29 · Penrose–Ward: cancelación de polos en todas las transversales y resto constante](reportes/2026-12-29-ward-jet-transversal.md)

- [2026-12-29 · Penrose–Ward: curvatura escalar, conormal nula y contacto cúbico](reportes/2026-12-29-ward-curvatura-y-contacto.md)
- [2026-12-28 · Penrose–Ward: un jet finito no detecta todas las rectas de salto](reportes/2026-12-28-ward-salto-y-jet-finito.md)
- [2026-12-27 · Cuatro sondas: óptimo certificado desde d = 0.088](reportes/2026-12-27-cuatro-sondas-optimo-desde-0088.md)
- [2026-12-27 · Cuatro sondas: extensión del óptimo hacia menor error de semitraza](reportes/2026-12-27-cuatro-sondas-extension-del-optimo.md)
- [2026-12-27 · Cuatro sondas: el ciclo sin diagonales no mejora el umbral](reportes/2026-12-27-cuatro-sondas-ciclo-sin-diagonales.md)
- [2026-12-24 · Una traza faltante cuesta una curva; una traza errónea, dos](reportes/2026-12-24-trazas-faltantes-y-erroneas.md)
- [2026-12-24 · La incidencia pierde 116 direcciones; 16 trazas recuperan la rama genérica](reportes/2026-12-24-incidencia-deformaciones-y-16-trazas.md)
- [2026-12-22 · Twistores y Calabi–Yau: resultados y pruebas del 19 al 22 de diciembre](reportes/2026-12-22-twistores-calabi-yau.md)
- [2026-12-22 · Qué reconstruye la incidencia sin marca en el modelo curvo](reportes/2026-12-22-incidencia-sin-marca-modelo-curvo.md)
- [2026-12-22 · Firmas reales y levantamientos en la doble óctica de Fermat](reportes/2026-12-22-firmas-reales-doble-octica-fermat.md)
- [2026-12-22 · Dos marcas recuperan la realidad lorentziana](reportes/2026-12-22-dos-marcas-realidad-lorentziana.md)
- [2026-12-22 · Control de Toeplitz en ℂP¹: dos restos exactos](reportes/2026-12-22-toeplitz-cp1-restos-exactos.md)
- [2026-12-23 · Cuantizar y restringir no conmutan exactamente](reportes/2026-12-23-toeplitz-restriccion-cp3-cp1.md)
- [2026-12-24 · Una misma incidencia real, distintos Calabi–Yau reales](reportes/2026-12-24-realidad-flag-conifold-compacto.md)

## 006 · 23 de diciembre de 2026 · Ecuador continental · Estabilidad de cuatro sondas al romper la simetría

Para d = δ/ε = 7/60, la altura 0,0822892724… del ensayo 005 da un mínimo local estricto de K salvo rotaciones y permutaciones. Si alguna sonda tiene productos escalares entre −1/5 y 1/2 con las otras tres, ningún ajuste independiente de alturas y azimuts mejora K = 1,7265860336…. La prueba por seis arcos cubre 0 < d ≤ 1/6 con la altura correspondiente. En d = 3/20 el tetraedro supera al mínimo local fuera de la franja.

**Control y decisión.** Comparar ramas activas en ambos sentidos distingue la penalización lineal de las asimetrías del coste cuadrático de la altura común. Se contrastaron 30 perturbaciones y 96 cuaternas reservadas. Sigue abierta la optimalidad global en 7/60. El ensayo 007 examinará el caso en que las parejas fuera de la franja formen una estrella.

[Prueba y fuentes](ensayos/006/README.md) · [Datos](ensayos/006/datos.csv) · [Código](ensayos/006/calculo.py) · [Pruebas](pruebas/test_ensayo_006.py) · [Informes temáticos](reportes/)

## 007 · 26 de diciembre de 2026 · Ecuador continental · Un diseño que mejore el umbral necesita un ciclo

Para d = δ/ε = 7/60 se unen las sondas cuyo producto escalar cae fuera de [−1/5, 1/2]. Si el grafo es una estrella, un camino de cuatro vértices o dos parejas aisladas, entonces K > 1,73436393…, por encima del tetraedro y del diseño del 006. Junto con el caso de vértice aislado, esto excluye 42 de 64 grafos etiquetados como mejoras estrictas. La optimalidad global sigue abierta.

**Control y decisión.** Unos arcos que suman 373,88° dejan un hueco. Otra estrella parece mejorar el resultado en la sección centrada y falla en s = 7/87. Se comprobó la conectividad antes de sumar longitudes y la factibilidad de los vértices antes de cancelar el error común. El 008 examinará el ciclo de cuatro sin diagonales mediante sus dos emparejamientos y la matriz de Gram.

[Prueba y fuentes](ensayos/007/README.md) · [Datos](ensayos/007/datos.csv) · [Código](ensayos/007/calculo.py) · [Pruebas](pruebas/test_ensayo_007.py) · [Informes temáticos](reportes/)

## 008 · 27 de diciembre de 2026 · Ecuador continental · Del triángulo al óptimo global de cuatro sondas

El [informe de Dot Jaguarcito sobre el ciclo sin diagonales](reportes/2026-12-27-cuatro-sondas-ciclo-sin-diagonales.md) resolvió la pregunta del 007. Para los 19 patrones con triángulo y sin vértices aislados se demuestra K ≥ √3 en d = δ/ε = 7/60. Al combinar los casos resulta un óptimo global de 1,7265860336… en esa razón. El trío con polo es óptimo desde 7/60 hasta el cruce d ≈ 0,11978671. A partir del cruce el tetraedro es óptimo al menos hasta (3−√3)/4. En el cruce empatan.

**Control y decisión.** Una inversión de signo conserva el máximo centrado del tetraedro y empeora el desplazado. La dependencia lineal entre cuatro lecturas permitió clasificar los contactos posibles. Se calcularon 38 testigos racionales y se contrastaron otras 19 cuaternas con el enumerador 4D. El 009 investigará si la cota se extiende a 0 < d < 7/60 usando un radio variable.

[Demostración y fuentes](ensayos/008/README.md) · [Datos](ensayos/008/datos.csv) · [Código](ensayos/008/calculo.py) · [Pruebas](pruebas/test_ensayo_008.py) · [Informes temáticos](reportes/)

## 009 · 28 de diciembre de 2026 · Ecuador continental · Cuatro sondas cuando el error de semitraza tiende a cero

Los informes de Dot Jaguarcito [sobre el ciclo](reportes/2026-12-27-cuatro-sondas-extension-del-optimo.md) y [sobre el óptimo desde 0,088](reportes/2026-12-27-cuatro-sondas-optimo-desde-0088.md) dejaron pendiente 0 < d < 0,088. Con dos particiones accesibles, conservar M² en el paralelogramo da una contradicción de margen al menos 17/2700 hasta d = 1/10. Al combinar los intervalos, el polo y trío regular del 006 son el único óptimo salvo rotación y permutación para 0 < d ≤ 7/60. Se mantienen las hipótesis de cuatro sondas fijas y separación espectral del 005.

**Control y decisión.** La cuerda con techo 1,341 pierde margen en 0,087. Se comprobaron 14 testigos racionales y 57 comparaciones independientes de reserva. Cerca de cero dejar el trío en el ecuador cuesta orden d², invertir además una ecuatorial cuesta orden d. El 010 investigará el término transversal del determinante de salto en el [modelo de Penrose–Ward](reportes/2026-12-28-ward-salto-y-jet-finito.md).

[Demostración y fuentes](ensayos/009/README.md) · [Datos](ensayos/009/datos.csv) · [Código](ensayos/009/calculo.py) · [Pruebas](pruebas/test_ensayo_009.py) · [Informes temáticos](reportes/)

## 010 · 29 de diciembre de 2026 · Ecuador continental · Cuándo la curvatura delata una recta de salto

La ampliación del [informe de Dot Jaguarcito](reportes/2026-12-28-ward-salto-y-jet-finito.md) resolvió la pregunta transversal del 009. Para un salto de tipo (1,−1) con determinante de evaluación τ de cero simple y base holomorfa de secciones, el coeficiente de orden cuatro de tr(F∧F) en el volumen coordenado es $-12(\tau_a\tau_d-\tau_b\tau_c)^2$ sobre el divisor. En la exponencial es distinto de cero. Un segundo modelo con τ = a tiene tr(F∧F) idénticamente nula pese a la singularidad.

**Control y decisión.** El núcleo de evaluación determina el término principal y el transporte paralelo excluye una extensión holomorfa incluso en el caso nulo. Se verificó la identidad polinómica por 625 evaluaciones exactas y se contrastaron dos cartas. El 011 investigará si quedan polos de orden inferior al restar $2(\partial_a\partial_d-\partial_b\partial_c)^2\log\tau$. El resultado es local para Yang–Mills complejo.

[Demostración y fuentes](ensayos/010/README.md) · [Datos](ensayos/010/datos.csv) · [Código](ensayos/010/calculo.py) · [Pruebas](pruebas/test_ensayo_010.py) · [Informes temáticos](reportes/)

## 011 · 30 de diciembre de 2026 · Ecuador continental · La parte polar de la densidad de Yang–Mills a partir del salto

Tras la [identidad de Dot Jaguarcito para cuatro raíces distintas](reportes/2026-12-30-ward-identidad-ambiente.md), se demuestra localmente en rango dos que $P-2\mathcal D^2\log J$ se prolonga holomórficamente. Se exige fibrado holomorfo de determinante trivial en la carta plana compleja, trivial sobre la recta genérica próxima. El determinante de cohomología $J$ conserva las multiplicidades. Una modificación por pares reduce el salto $(k,-k)$ a un fondo regular. No se deduce extensión de la conexión.

**Control y decisión.** En un modelo con un nodo de multiplicidad $2k$, 12 casos racionales y seis de reserva concuerdan con el resto $-4\lambda^2$. El mismo determinante restringido al eje admite densidades que difieren en un polo de orden dos. Hay que derivar antes de restringir. El 012 estudiará el salto $(1,0,-1)$ en rango tres con un fondo que mezcle las tres componentes.

[Demostración y fuentes](ensayos/011/README.md) · [Datos](ensayos/011/datos.csv) · [Código](ensayos/011/calculo.py) · [Pruebas](pruebas/test_ensayo_011.py) · [Informes temáticos](reportes/)

## 012 · 31 de diciembre de 2026 · Ecuador continental · El cono de salto que pierden todas las trazas de lazos

Los informes de Dot Jaguarcito sobre [rango tres](reportes/2026-12-30-ward-rango-tres.md) y [saltos arbitrarios](reportes/2026-12-30-ward-salto-arbitrario.md) abordaron la pregunta prevista. Retomé el [cono invisible](reportes/2026-12-31-ward-inversa-polar.md) con $\Delta=ad-bc$. En esa extensión de rango tres, $P=0$ y toda traza de holonomía en la representación definitoria vale tres. Un discriminante de curvaturas transportadas a una fibra común da $(\Delta(p_0)/\Delta(p))^8$ y excluye la extensión holomorfa en todo el cono.

**Control y decisión.** Las dos cartas y dos familias de lazos verifican la reconstrucción. Otro campo singular tiene discriminante nulo pese a generar un plano de curvaturas. Se conservan los tres menores antes de contraerlos. El 013 investigará si el polo de orden tres en un marco paralelo persiste en saltos simples de tipo (1,0,−1) con conormal nula y holonomía más general.

[Demostración y fuentes](ensayos/012/README.md) · [Datos](ensayos/012/datos.csv) · [Código](ensayos/012/calculo.py) · [Pruebas](pruebas/test_ensayo_012.py) · [Informes temáticos](reportes/)

## 013 · 1 de enero de 2027 · Ecuador continental · Crecimiento cúbico y logaritmos en el transporte de Ward

Para un salto simple de tipo $(1,0^{r-2},-1)$ con conormal isotrópica, en todo arco holomorfo transversal $w^3\widehat F$ tiene límite tensorial no nulo en una rama de argumento acotado. La meromorfía puede fallar. En rango tres, con idéntico divisor plano e idéntico transporte sobre el arco, el primer logaritmo puede aparecer en cualquier grado no negativo o faltar por completo.

**Control y decisión.** La reconstrucción por dos nodos, la ecuación de transporte y el cambio de rama verifican el ejemplo. Se deriva antes de restringir al arco y se comprueba si la monodromía conmuta con la curvatura completa. El 014 aislará en rango dos la resonancia del término regular sobre un divisor característico liso.

[Demostración y fuentes](ensayos/013/README.md) · [Datos](ensayos/013/datos.csv) · [Código](ensayos/013/calculo.py) · [Pruebas](pruebas/test_ensayo_013.py) · [Informes temáticos](reportes/)

## 014 · 2 de enero de 2027 · Ecuador continental · Los tres grados logarítmicos de la curvatura de Ward en rango dos

La resonancia del 013 permite grados 0, 1 y 2 en $\log w$ con el mismo divisor plano característico y la misma monodromía no trivial. Incluso con conexión idéntica sobre el arco, el primer logaritmo puede faltar o aparecer junto con su cuadrado en $w^{m+1}$ para cualquier entero $m\ge0$.

**Control y decisión.** Truncar la serie dejó un término cuadrático en otra componente. Exigir que el inverso del potencial sea afín en $d$ sobre $b=c=0$ permitió aislar el grado uno. Se verificaron las seis componentes y el cambio de rama. El 015 investigará si los coeficientes logarítmicos pueden tener polos en transversales a un divisor liso característico de rango dos.

[Demostración y fuentes](ensayos/014/README.md) · [Datos](ensayos/014/datos.csv) · [Código](ensayos/014/calculo.py) · [Pruebas](pruebas/test_ensayo_014.py) · [Informes temáticos](reportes/)
