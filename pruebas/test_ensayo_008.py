"""Verificación de las cotas, las ramas de contacto y los controles reservados."""
import io
import runpy
import unittest
from fractions import Fraction as F
from itertools import product
from math import pi,sqrt,hypot
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "ensayos"
m = runpy.run_path(str(BASE/"008"/"calculo.py"))
ant = runpy.run_path(str(BASE/"006"/"calculo.py"))
d = m["D"]


class Ensayo008(unittest.TestCase):
    def test_margenes(self):
        for clave, margen in m["margenes"]().items():
            with self.subTest(clave=clave):
                self.assertIsInstance(margen,F)
                self.assertGreater(margen,0)

    def test_patrones_y_testigos(self):
        patrones = {g for g in map(''.join,product('01',repeat=6)) if m["con_triangulo"](g)}
        self.assertEqual(len(patrones),19)
        muestra = list(m["casos"]())
        self.assertEqual({g for g,_ in muestra},patrones)
        for _,ns in muestra:
            s,r,x = m["extremo"](ns)
            self.assertEqual(r,m["punto"](x,x))
            self.assertTrue(0<=s<=d)
            self.assertTrue(all(abs(m["punto"](x,n)-s)<=1 for n in ns))
            self.assertFalse(m["mayor"]((F(0),F(3)),(s,r)))

    def test_reserva_con_enumerador_4d(self):
        for _,ns in m["casos"](semilla=87361,cantidad=1):
            s,r,_ = m["extremo"](ns)
            valor = ant["extremo"]([tuple(map(float,n)) for n in ns])[0]
            self.assertAlmostEqual(valor,float(s)+sqrt(r),delta=1e-8)
            self.assertGreaterEqual(valor,sqrt(3)-1e-10)

    def test_tetraedro_y_signos(self):
        ns = ant["sondas"]([-1/3]*3,[0,2*pi/3,4*pi/3])
        self.assertAlmostEqual(ant["extremo"](ns)[0],sqrt(3))
        ns[0] = (0,0,-1)
        self.assertAlmostEqual(ant["extremo"](ns,0)[0],sqrt(3))
        self.assertGreater(ant["extremo"](ns)[0],1.86)

    def test_controles_cercanos(self):
        for h in (-1/3-1e-5,-1/3+1e-5,-1/3):
            ns = ant["sondas"]([h]*3,[0,2*pi/3,4*pi/3])
            self.assertGreaterEqual(ant["extremo"](ns)[0],sqrt(3)-1e-10)
        for razon in (float(d),.11978670,.11978671,.15):
            h,_,k = ant["perfil"](razon)
            ns = ant["sondas"]([h]*3,[0,2*pi/3,4*pi/3])
            self.assertAlmostEqual(ant["extremo"](ns,razon)[0],k)
            self.assertEqual(k<sqrt(3), razon<=.11978670)

    def test_ciclo_del_informe_tematico(self):
        filas = [(22,-12,-97),(-43,90,4),(45,89,-2),(90,21,39)]
        ns = [tuple(t/hypot(*n) for t in n) for n in filas]
        self.assertEqual(m["grafo"](ns),"101101")
        self.assertAlmostEqual(ant["extremo"](ns,0)[0],1.7038551454)
        self.assertAlmostEqual(ant["extremo"](ns)[0],1.9597432767)
        u,l = m["U"],m["L"]
        b2,r = F(137,100),F(17,50)
        self.assertGreater(u*u*F(3,2),b2)
        self.assertGreater((l-u*r)**2/(1-r*r),b2*F(9,20)**2)
        self.assertGreater(min(u*u/3,(l-u/5)**2*F(25,24)),b2*F(11,20)**2)
        self.assertGreater((-F(1,5)-r*r)/(1-r*r),-F(1,2))
        self.assertLess(319*279,299**2)

    def test_rango_y_empate(self):
        ns = [(1,0,0),(0,1,0),(0,0,1),(1,0,0)]
        s,r,_ = m["extremo"](ns,0)
        self.assertEqual((s,r),(0,3))
        with self.assertRaises(ValueError):
            m["extremo"]([ns[0]]*4)
        self.assertFalse(m["mayor"]((F(1),F(1)), (F(0),F(4))))
        self.assertFalse(m["mayor"]((F(0),F(4)), (F(1),F(1))))

    def test_csv(self):
        f = io.StringIO()
        m["tabla"](f)
        self.assertEqual(f.getvalue(),(BASE/"008"/"datos.csv").read_text(encoding="utf-8"))
