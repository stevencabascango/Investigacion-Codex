"""Ensayo 009 · Comparaciones continuas, contraensayos y contraste por vértices."""
import io
from fractions import Fraction as F
from math import pi, sqrt
from pathlib import Path
import runpy
import unittest

BASE = Path(__file__).resolve().parents[1]/"ensayos"
m = runpy.run_path(str(BASE/"009"/"calculo.py"))
sec = m["sec"]
control = runpy.run_path(str(BASE/"006"/"calculo.py"))
D,B,E = m["D"],m["B"],m["CORTE"]


class Ensayo009(unittest.TestCase):
    def test_cotas_uniformes(self):
        self.assertLess(m["prueba_altura"](D),B)
        self.assertLess((1+D)**2+B,(F(5,3))**2)
        self.assertEqual((1+E)**2+B,F(64,25))
        self.assertEqual(m["margen"](E),F(17,2700))
        self.assertGreater(m["margen"](F(87,1000)),0)
        self.assertLess(m["margen"](D),0)
        self.assertLess(1/B-1,0)  # coeficiente de U² en el margen
        self.assertLess((1+D)**2+B+F(10,3)*D+D*D,3)

    def test_contactos_y_hoja(self):
        u,l,c = 1+D,1-D,F(81,200)
        self.assertLess(B,F(3,2))
        self.assertGreater(2*l*l/(1-c),u*u+B)
        self.assertGreater(3*l*l/4,D*D)
        self.assertGreater((l-u/5)**2*F(25,24),u*u/3)
        self.assertLess(1-c*c,F(11,12)**2)
        self.assertLess(B,F(7,6)**2)
        self.assertGreater(F(72,77)*(l-u*c)+F(40,81)*u*u,1)
        self.assertLess(80*u/81-F(72,77)*(1+c),0)

    def test_cuerda_y_fallo(self):
        t,z = m["cuerda"](F(87,1000),F(1341,1000))
        self.assertGreater(t,0)
        self.assertLess(z,0)
        self.assertTrue(all(x>0 for x in m["cuerda"](E)))
        self.assertLess(B-(1+E)**2,1)
        self.assertLess((1+D)**2,B)
        self.assertLess((1+E)**4-4*B*(1+E)**2+B*B,0)

    def test_dos_particiones_y_testigos(self):
        dot = sec["punto"]
        for t in (F(0),F(1,100)):
            ns,w = m["rival"](t)
            self.assertEqual(sum(w),1)
            self.assertTrue(all(dot(w,col)==0 for col in zip(*ns)))
            self.assertEqual(sec["grafo"](ns),"011111")
            for d in m["RAZONES"]:
                self.assertLess(2*(w[0]+w[1]),1-d)
                self.assertEqual(sum(abs(2*(w[0]+w[j])-1)<=d for j in (1,2,3)),2)
                s,r,x = sec["extremo"](ns,d)
                self.assertTrue(0<=s<=d and all(abs(dot(x,n)-s)<=1 for n in ns))
                self.assertEqual(dot(x,x),r)
                self.assertTrue(sec["mayor"]((s,r),(d,(1+d)**2+B)))

    def test_reserva_independiente(self):
        casos = list(sec["casos"](semilla=91228,cantidad=1))
        self.assertEqual(len({g for g,_ in casos}),19)
        for g,ns in casos:
            for d in (F(1,50),F(87,1000),E):
                s,r,_ = sec["extremo"](ns,d)
                val = control["extremo"]([tuple(map(float,n)) for n in ns],float(d))[0]
                self.assertAlmostEqual(val,float(s)+sqrt(r),delta=1e-8)
                self.assertGreater(val,m["perfil"](float(d))[2])

    def test_altura_signo_y_costes(self):
        ang = [0,2*pi/3,4*pi/3]
        for f in m["RAZONES"]:
            d = float(f)
            h,_,k = m["perfil"](d)
            eq = control["sondas"]([0]*3,ang)
            inv = eq[:]
            inv[1] = tuple(-x for x in inv[1])
            for ns,v in ((control["sondas"]([h]*3,ang),k),
                         (eq,d+sqrt((1+d)**2+4/3+4*d*d)),
                         (inv,d+(1+d)*sqrt(7/3))):
                self.assertAlmostEqual(control["extremo"](ns,d)[0],v,places=10)
        for ns in (eq,inv):
            self.assertAlmostEqual(control["extremo"](ns,0)[0],sqrt(7/3))
        d = 1e-5
        k = m["perfil"](d)[2]
        self.assertAlmostEqual((d+sqrt((1+d)**2+4/3+4*d*d)-k)/d**2,3/(2*sqrt(7/3)),delta=.0001)
        self.assertAlmostEqual((d+(1+d)*sqrt(7/3)-k)/d,4/(3*sqrt(7/3)),delta=.0001)

    def test_csv(self):
        buf = io.StringIO()
        m["tabla"](buf)
        self.assertEqual(buf.getvalue(),(BASE/"009"/"datos.csv").read_text(encoding="utf-8"))
