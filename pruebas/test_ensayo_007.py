"""Controles del argumento de hojas, parejas y secciones desplazadas."""
import csv
import io
import runpy
import unittest
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import pi,sqrt
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]/"ensayos"
m = runpy.run_path(str(BASE/"007"/"calculo.py"))
prev = runpy.run_path(str(BASE/"005"/"calculo.py"))
extremo = m["anterior"]["extremo"]
d = m["D"]


class Ensayo007(unittest.TestCase):
    def test_margenes_con_fracciones(self):
        for nombre, valor in m["certificados"]().items():
            with self.subTest(nombre=nombre):
                self.assertIsInstance(valor,F)
                self.assertGreater(valor,0)
        self.assertGreater(m["T"],sqrt(3))

    def test_grafos_etiquetados(self):
        conteo = Counter()
        for j in range(7):
            for aristas in combinations(m["PARES"],j):
                nombre = m["tipo"](aristas)
                conteo[nombre] += 1
                if nombre in ("dos_pares","cadena"):
                    hojas = [e for e in aristas if any(
                        sum(i in f for f in aristas)==1 for i in e)]
                    self.assertTrue(any(set(a).isdisjoint(b) for a,b in combinations(hojas,2)))
        self.assertEqual(conteo,dict(aislado=23,dos_pares=3,estrella=4,
                                     cadena=12,ciclo4=3,triangulo=19))

    def test_arcos_no_basta_la_longitud(self):
        ns = m["contraejemplo"]()
        self.assertEqual(m["tipo"](m["aristas"](ns)),"estrella")
        total = sum(m["longitud"](m["punto"](n,ns[0])) for n in ns[1:])
        self.assertGreater(total,373)
        # Escogemos un radio incluso mayor que el del círculo para exhibir el hueco.
        x = (0,1.18,float(m["U"]))
        self.assertGreater(x[1]**2,m["B2"])
        for n in ns[1:]:
            self.assertLess(abs(m["punto"](n,x)-float(d)),1)

    def test_control_racional_desplazado(self):
        h = F(-9,20)
        ns = m["anterior"]["sondas"]([float(h)]*3,[0,2*pi/3,4*pi/3])
        self.assertEqual(m["tipo"](m["aristas"](ns)),"estrella")
        for s in (0,d):
            v,r = prev["extremo"](s,h)
            self.assertAlmostEqual(extremo(ns,float(s))[0],v[0]+sqrt(r))
            if s == d:
                self.assertEqual(v[0], F(7,87))
                self.assertGreater(r,(F(183,100)-v[0])**2)
            else:
                self.assertLess(r,F(17,10)**2)
        _,r0 = prev["extremo"](F(0),h)
        self.assertEqual(r0, F(1,9)/(h*h)+F(16,9)/(1-h*h))

    def test_reserva_y_testigos(self):
        for grafo,ns in m["muestras"](15,semilla=673):
            valor,(s,*x) = extremo(ns,float(d))
            if grafo != "ciclo4":
                self.assertGreater(valor,m["T"])
            self.assertTrue(-1e-9 <= s <= d+1e-9)
            for n in ns:
                self.assertLessEqual(abs(m["punto"](n,x)-s),1+1e-9)

    def test_tetraedro_fuera_del_teorema(self):
        ns = m["anterior"]["sondas"]([-1/3]*3,[0,2*pi/3,4*pi/3])
        self.assertEqual(len(m["aristas"](ns)),6)
        k = extremo(ns,float(d))[0]
        self.assertAlmostEqual(k,sqrt(3))
        self.assertLess(k,m["T"])

    def test_datos(self):
        f = io.StringIO()
        m["tabla"](f)
        filas = list(csv.reader(io.StringIO(f.getvalue())))
        with (BASE/"007"/"datos.csv").open(encoding="utf-8") as archivo:
            guardadas = list(csv.reader(archivo))
        self.assertEqual(len(filas),86)
        self.assertEqual(len(filas),len(guardadas))
        self.assertEqual(filas[0],guardadas[0])
        for a,b in zip(filas[1:],guardadas[1:]):
            self.assertEqual(a[:2],b[:2])
            for x,y in zip(a[2:],b[2:]):
                self.assertAlmostEqual(float(x),float(y),delta=1e-8)
