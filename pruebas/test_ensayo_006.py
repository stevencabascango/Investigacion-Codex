"""Controles para las variaciones independientes y el alcance del ensayo 006."""
import io
import runpy
import unittest
from math import pi, sqrt
from pathlib import Path
from random import Random

BASE = Path(__file__).resolve().parents[1] / "ensayos"
m = runpy.run_path(str(BASE / "006" / "calculo.py"))
anterior = runpy.run_path(str(BASE / "005" / "calculo.py"))
D = m["D"]
C = m["CERO"]


class Ensayo006(unittest.TestCase):
    def test_referencia_y_extremo(self):
        for d in (1/30, D, 3/20, 1/6):
            h, b, k = m["perfil"](d)
            self.assertAlmostEqual(k, anterior["umbral_franja"](d))
            ns = m["perturbar"](0, C, C, d)
            valor, (s, x, y, z) = m["extremo"](ns, d)
            self.assertAlmostEqual(valor, k)
            self.assertAlmostEqual(s, d)
            self.assertAlmostEqual(z, 1+d)
            self.assertAlmostEqual(x*x+y*y, b*b)
            self.assertAlmostEqual(sum(m["anchos"](h, d)), pi/3)

    def test_arcos_y_fallo_exterior(self):
        for d in (D, 1/6):
            for i in range(-200,501):
                self.assertLessEqual(sum(m["anchos"](i/1000,d)), pi/3+1e-12)
        self.assertGreater(sum(m["anchos"](-1/3, D)), pi/3)

    def test_direcciones_independientes(self):
        k = m["perfil"]()[2]
        for nombre in ("altura_opuesta","azimut","mixto"):
            v, p = m["MODOS"][nombre]
            for signo in (1,-1):
                t = 1e-5
                pred, _ = m["pendientes"]([signo*x for x in v],[signo*x for x in p])
                val, _ = m["extremo"](m["perturbar"](signo*t,v,p))
                self.assertGreater(pred, 0)
                self.assertAlmostEqual((val-k)/t, pred, delta=2e-5)

    def test_rotacion_y_modo_cuadratico(self):
        k = m["perfil"]()[2]
        u = (1,1,1)
        cero, c = m["pendientes"](u,C)
        self.assertEqual(cero, 0)
        for t in (-1e-4,1e-4):
            val = m["extremo"](m["perturbar"](t,u,C))[0]
            self.assertAlmostEqual((val-k)/t**2, c, delta=5e-5)
        self.assertAlmostEqual(m["extremo"](m["perturbar"](1.23,C,u))[0], k)

    def test_franja_reservada(self):
        azar = Random(6723)
        for d in (1/24, D, 1/6):
            for _ in range(32):
                ns = m["sondas"]([azar.uniform(-.2,.5) for _ in range(3)],
                                 [azar.uniform(0,2*pi) for _ in range(3)])
                azar.shuffle(ns)
                self.assertGreaterEqual(m["extremo"](ns,d)[0]+1e-9, m["perfil"](d)[2])

    def test_minimo_local_superado_a_distancia(self):
        ns = [tuple(a/sqrt(3) for a in n) for n in
              [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
        for d in (D, 3/20):
            self.assertAlmostEqual(m["extremo"](ns,d)[0], sqrt(3))
        self.assertLess(m["perfil"](D)[2], sqrt(3))
        self.assertGreater(m["perfil"](3/20)[2], sqrt(3))

    def test_datos_y_dominio(self):
        f = io.StringIO()
        m["tabla"](f)
        self.assertEqual(f.getvalue(),(BASE/"006"/"datos.csv").read_text(encoding="utf-8"))
        for d in (0, .17):
            with self.assertRaises(ValueError):
                m["perfil"](d)
