"""Ensayo 011. Verificaciones exactas, sin bibliotecas externas."""
import io
import runpy
import unittest
from fractions import Fraction as Q
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]/"ensayos"/"011"
m = runpy.run_path(str(BASE/"calculo.py"))
datos,evaluar,variables = (m[k] for k in ("datos","evaluar","variables"))


def generadora(k,p,lam):
    a,b,c,d = variables(p)
    pol = [m["Jet"](1),a+d]
    for _ in range(2,k+1):
        pol.append((a+d)*pol[-1]-b*c*pol[-2])
    return sum(pol[k-j]*(2*lam*b*c*d)**j * Q(1,m["factorial"](j))
               for j in range(k+1))


class Ensayo011(unittest.TestCase):
    def test_jet(self):
        a,b,c,d = variables((2,1,3,5))
        j = a*d-b*c
        self.assertEqual((j*j.inv()).c,m["Jet"](1).c)
        self.assertEqual(m["d2"]((a*d-b*c)**2),12)
        self.assertEqual(m["d2"](j.log_variable()),0)
        self.assertEqual((a-2).exp_zero().log_variable().c,(a-2).c)

    def test_generadora_independiente(self):
        for k in (1,2,3):
            p = (2,-1,3,1)
            j,_ = datos(k,p,Q(2,3))
            self.assertEqual(j.c,generadora(k,p,Q(2,3)).c)

    def test_fondo_no_plano(self):
        for k in (1,2,3):
            for point in ((2,1,-1,1),(1,2,1,-2)):
                _,p,q,r = evaluar(k,point)
                self.assertEqual(r,-4)
                self.assertNotEqual(p,q)

    def test_reserva(self):
        for k in (2,3,4):
            for lam in (Q(-1,2),0):
                j,p,q,r = evaluar(k,(1,2,-1,3),lam)
                self.assertNotEqual(j,0)
                self.assertEqual(r,-4*lam**2)

    def test_eje(self):
        for k in range(1,5):
            a,lam = Q(2,3),Q(3,5)
            j,p,q,r = evaluar(k,(a,0,0,0),lam)
            self.assertEqual(j,a**k)
            self.assertEqual(p,(-12 if k==1 else -4)/a**4+8*lam/a**2-4*lam**2)
            self.assertEqual(r,-4*lam**2)

    def test_corte_engana(self):
        vac = evaluar(2,(Q(1,2),0,0,0),0)
        fondo = evaluar(2,(Q(1,2),0,0,0),1)
        self.assertEqual(vac[0],fondo[0])
        self.assertEqual((vac[1],fondo[1]),(-64,-36))

    def test_salto(self):
        for k in (1,2,3):
            with self.assertRaises(ZeroDivisionError):
                datos(k,(0,0,0,0))

    def test_csv(self):
        b = io.StringIO()
        m["tabla"](b)
        self.assertEqual(b.getvalue(),(BASE/"datos.csv").read_text(encoding="utf-8"))
