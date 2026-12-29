"""Ensayo 010. Identidad polinómica exacta y controles de reconstrucción."""
import csv
import io
import runpy
import unittest
from cmath import cosh,sinh
from fractions import Fraction as Q
from itertools import product
from math import pi
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]/"ensayos"/"010"
m = runpy.run_path(str(BASE/"calculo.py"))
mul,inv,lin = (m[k] for k in ("mul","inv","lin"))
casos = [((1,0,0,1),.7j), ((1,2,3,4),.2+.3j),
         ((1,.3j,-.6,.8-.4j),.5j), ((1,2,2,4),.13), ((0,0,.2,1),1)]


class Ensayo010(unittest.TestCase):
    def cerca(self,A,B,tol=2e-8):
        self.assertLess(max(abs(x-y) for x,y in zip(A,B)),tol)

    def test_certificado_polinomico(self):
        # Grado a lo sumo cuatro por variable, cinco nodos distintos bastan.
        for n in product(range(-2,3),repeat=4):
            R,K = m["principal"](n)
            self.assertEqual(m["densidad"](K),-12*m["det"](n)**2)
            self.assertEqual(tuple(A[0]+A[3] for A in R),n)
            self.assertEqual(K[0,2],(0,)*4)
            self.assertEqual(K[1,3],(0,)*4)
            self.assertEqual(K[0,3],tuple(-v for v in K[1,2]))
            self.assertEqual(any(any(A) for A in K.values()),any(n))

    def test_marcos_y_ceros(self):
        for M,t in casos:
            for z in (1j,.7+.1j,-.5,-.75):
                G,h,k = m["marcos"](M,t,z)
                self.cerca(mul(G,h),k)
                for H in (h,k):
                    self.assertLess(abs(m["det"](H)-cosh(t*m["det"](M))),1e-10)
        for z in (.5,1j,-1):
            _,h,_ = m["marcos"]((1,0,0,1),1j*pi/2,z)
            self.assertLess(abs(m["det"](h)),1e-12)
            self.assertEqual(h[3],1)

    def test_lax_en_dos_cartas(self):
        for M,t in casos:
            A = m["conexion"](M,t)
            for z in (.7+.1j,1j):
                for carta in (1,2):
                    def H(y):
                        return m["marcos"](y,t,z)[carta]
                    for i in (0,2):
                        D = lin((1,m["derivada"](H,M,i+1)),(-z,m["derivada"](H,M,i)))
                        self.cerca(mul(inv(H(M)),D),lin((1,A[i+1]),(-z,A[i])),1e-7)

    def test_curvatura_por_diferencias(self):
        for M,t in casos:
            F = m["curvatura"](M,t)
            for ij,V in m["contraste"](M,t).items():
                self.cerca(V,F[ij])

    def test_identidad_logaritmica(self):
        for M,t in casos:
            x = t*m["det"](M)
            T,S = sinh(x)/cosh(x),1/cosh(x)
            D2 = t*t*(x*x*(4*S*S*T*T-2*S**4)-12*x*S*S*T+6*S*S)
            self.assertLess(abs(m["densidad"](m["curvatura"](M,t))-2*D2+4*t*t),1e-9)
        self.assertEqual(m["densidad"](m["curvatura"]((0,0,0,0),1)),8)

    def test_reserva_polos_fuera_del_corte(self):
        for k in (-2,2):
            t,a,b,c = .75+.25j,2,1j,-.5
            x0 = (k+.5)*pi*1j
            h = .001*(1+1j)
            d = ((x0+h)/t+b*c)/a
            P = m["densidad"](m["curvatura"]((a,b,c,d),t))
            self.assertLess(abs(h**4*P+12*t*t*x0*x0),1e-7)

    def test_nulo_y_calibre_paralelo(self):
        E,H = (0,1,0,0),(1,0,0,-1)
        for a,b,z in product((Q(1,3),Q(-2)),(Q(0),Q(3,7)),(Q(1,2),Q(-3))):
            G = (0,1/z,-z,a+b*z)
            h = (1+b*z/a,b,z/a,1)
            self.assertEqual(mul(G,h),(1/a,1/z,0,a))
            Xh = (z/a+b*z*z/a**2,1,z*z/a**2,0)
            self.assertEqual(mul(inv(h),Xh),lin((1,E),(z/a,H)))
            A = lin((-1/a,H))
            F = m["corchete"](A,E)
            g = (a,0,0,1/a)
            self.assertEqual(mul(A,g),(-1,0,0,1/a**2))
            self.assertEqual(mul(inv(g),mul(F,g)),lin((-2/a**3,E)))
            self.assertEqual(mul(F,F),(0,)*4)

    def test_datos(self):
        buf = io.StringIO()
        m["tabla"](buf)
        ref = (BASE/"datos.csv").read_text(encoding="utf-8")
        a,b = [list(csv.reader(s.splitlines())) for s in (buf.getvalue(),ref)]
        self.assertEqual(len(a),len(b))
        self.assertEqual(len(a),16)
        self.assertEqual(a[0],b[0])
        for row,record in zip(a[1:],b[1:]):
            self.assertEqual(row[:3],record[:3])
            if row[0]=="exponencial":
                self.assertAlmostEqual(float(row[5]),float(record[5]),places=6)
                self.assertLess(float(row[8]),.001)
                self.assertLess(float(record[8]),.001)
            else:
                self.assertEqual(row,record)
