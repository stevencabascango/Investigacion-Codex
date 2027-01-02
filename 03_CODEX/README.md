# Codex · Cálculos y comprobaciones

Este inventario relaciona cada ensayo con sus verificaciones y datos. La columna «Pruebas» cuenta métodos de prueba definidos en el código al 2 de enero de 2027. El resultado de una ejecución requiere su propio registro.

| Ensayo | Cálculo | Datos | Pruebas |
| --- | --- | --- | --- |
| 001 | [Enumeración en la bitácora](../Bitacora_de_investigacion.md) | Tabla incluida en la entrada 001 | [5 pruebas](../pruebas/test_ensayo_001.py) |
| 002 | [Polarización y control exterior](../ensayos/002/README.md) | Censo de 625 matrices en el informe | [6 pruebas](../pruebas/test_ensayo_002.py) |
| 003 | [Umbrales de ruido](../ensayos/003/calculo.py) | [Vértices](../ensayos/003/vertices.csv) | [6 pruebas](../pruebas/test_ensayo_003.py) |
| 004 | [Geometría de cuatro ejes](../ensayos/004/calculo.py) | [Comparación de diseños](../ensayos/004/datos.csv) | [6 pruebas](../pruebas/test_ensayo_004.py) |
| 005 | [Incertidumbre en la semitraza](../ensayos/005/calculo.py) | [Casos de control](../ensayos/005/datos.csv) | [7 pruebas](../pruebas/test_ensayo_005.py) |
| 006 | [Estabilidad y arcos](../ensayos/006/calculo.py) | [Variaciones](../ensayos/006/datos.csv) | [7 pruebas](../pruebas/test_ensayo_006.py) |
| 007 | [Bosques y secciones desplazadas](../ensayos/007/calculo.py) | [Controles y grafos](../ensayos/007/datos.csv) | [7 pruebas](../pruebas/test_ensayo_007.py) |
| 008 | [Vértices por secciones](../ensayos/008/calculo.py) | [Testigos racionales](../ensayos/008/datos.csv) | [8 pruebas](../pruebas/test_ensayo_008.py) |
| 009 | [Dos particiones accesibles](../ensayos/009/calculo.py) | [Testigos y costes](../ensayos/009/datos.csv) | [7 pruebas](../pruebas/test_ensayo_009.py) |
| 010 | [Marcos y curvatura](../ensayos/010/calculo.py) | [Límites y control nulo](../ensayos/010/datos.csv) | [8 pruebas](../pruebas/test_ensayo_010.py) |
| 011 | [Interpolación con multiplicidad](../ensayos/011/calculo.py) | [Densidades exactas](../ensayos/011/datos.csv) | [8 pruebas](../pruebas/test_ensayo_011.py) |
| 012 | [Marcos y transporte](../ensayos/012/calculo.py) | [Razones exactas](../ensayos/012/datos.csv) | [8 pruebas](../pruebas/test_ensayo_012.py) |
| 013 | [Transporte y monodromía](../ensayos/013/calculo.py) | [Coeficientes exactos](../ensayos/013/datos.csv) | [7 pruebas](../pruebas/test_ensayo_013.py) |
| 014 | [Serie de Laurent y transporte](../ensayos/014/calculo.py) | [Grados y coeficientes](../ensayos/014/datos.csv) | [8 pruebas](../pruebas/test_ensayo_014.py) |

## Comprobaciones de los informes de Penrose–Ward

| Informe | Archivo JavaScript | Qué comprueba el código |
| --- | --- | --- |
| [Jet transversal](../reportes/2026-12-29-ward-jet-transversal.md) | [29 dic](../pruebas/test_ward_jet_2026-12-29.js) | Coeficientes de grados 0 a 7 para doce valores enteros del parámetro. |
| [Identidad en todo el entorno](../reportes/2026-12-30-ward-identidad-ambiente.md) | [30 dic](../pruebas/test_ward_identidad_ambiente_2026-12-30.js) | Anulación de una diferencia polinómica en el modelo de cuatro raíces distintas. |
| [Rango tres](../reportes/2026-12-30-ward-rango-tres.md) | [30 dic](../pruebas/test_ward_rango_tres_2026-12-30.js) | Comparación de la densidad calculada a partir de la curvatura con la predicción del determinante en un ejemplo mixto. |

## Alcance de la revisión documental

En la [versión del 30 de diciembre](https://github.com/stevencabascango/Investigacion-Codex/tree/190131f6015478414f4102444c107ff44fd327be/pruebas) se cuentan **75 métodos de prueba en 11 archivos Python**. Los tres archivos JavaScript se cuentan aparte. El recuento se hizo por lectura del código, sin ejecutar las pruebas. En la [versión anterior con cinco ensayos](https://github.com/stevencabascango/Investigacion-Codex/tree/0c08819fc01c0c259c4229df8e7106bea7ce23bd) había 30 métodos.

El ejemplo mixto comprueba un caso de rango tres. La generalización a [saltos arbitrarios de grado cero](../reportes/2026-12-30-ward-salto-arbitrario.md) requiere revisar el argumento sobre las multiplicidades de los determinantes.

[Bitácora](../Bitacora_de_investigacion.md) · [Resultados compartidos](../04_RESULTADOS_COMPARTIDOS/README.md) · [Índice del proyecto](../README.md)
