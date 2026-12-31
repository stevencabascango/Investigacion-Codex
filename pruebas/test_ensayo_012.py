"""Ensayo 012. Pruebas de reconstrucción, transporte y degeneración."""
import io
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy
import unittest

BASE = Path(__file__).resolve().parents[1]/"ensayos"/"012"
m = runpy.run_path(str(BASE/"calculo.py"))
I,N,M = m["I"],m["N"],m["M"]
mul,lin,inv,tr = (m[k] for k in ("mul","lin","inv","tr"))
disc,closed,delta = (m[k] for k in ("discriminant","closed","delta"))
Z = lin((0,I))
holdout = ((3,-1,2,1),(Q(1,3),2,1,Q(-2,5)),(1,1,0,-1))
E = ((0,1,0),(0,0,0),(0,0,0))
L = ((0,0,0),(0,0,0),(1,0,0))


def conj(g,A):
    return mul(inv(g),mul(A,g))


class Ensayo012(unittest.TestCase):
    def test_gluing(self):
        for p in holdout:
            a,b,c,d = p
            for z in (Q(2,3),-2,1):
                G = ((z*z,a+b*z,c+d*z),(0,Q(1)/z,0),(0,0,Q(1)/z))
                h,k = m["frames"](p,z)
                self.assertEqual(mul(G,h),k)
                self.assertEqual(mul(inv(h),h),I)

    def test_two_charts(self):
        for p in holdout:
            a,b,c,d = p
            A,F = m["reconstruct"](p)
            self.assertEqual((A,F),m["reconstruct"](p,1,(Q(3,2),-3)))
            self.assertEqual(A,tuple(lin((Q(v)/delta(p)**2,H))
                                     for v,H in ((-c,M),(-d,N),(a,M),(b,N))))
            self.assertEqual(m["triple"](F),closed(p))
            self.assertEqual(F[0,2],Z)
            self.assertEqual(F[1,3],Z)
            self.assertEqual(F[1,2],lin((-1,F[0,3])))
            for U,V in product(F.values(),repeat=2):
                self.assertEqual(mul(U,V),Z)

    def test_polynomial_certificate(self):
        # Tras retirar 2/Delta^3 en cada columna, grado <=4 por coordenada.
        for a,b,c,d in product(range(-2,3),repeat=4):
            x,y,z = (d*d,c*c),(-b*d,-a*c),(b*b,a*a)
            def w(u,v):
                return u[0]*v[1]-u[1]*v[0]
            self.assertEqual(w(x,z)**2-4*w(x,y)*w(y,z),(a*d-b*c)**4)

    def test_rectangle_basis_and_words(self):
        R = m["rectangle"]
        U,V = R(Q(1,2)),R(Q(1,2),-Q(1,3),True)
        self.assertEqual(lin((1,U),(-1,I)),N)
        self.assertEqual(lin((1,V),(-1,I)),M)
        h = I
        for x in (U,V,U,inv(V),R(Q(1,7)),inv(U)):
            h = mul(h,x)
            self.assertEqual(tr(h),3)
            self.assertEqual(mul(lin((1,h),(-1,I)),lin((1,h),(-1,I))),Z)
        self.assertNotEqual(h,I)

    def test_moving_frame(self):
        g0 = mul(lin((1,I),(2,E)),lin((1,I),(-3,L)))
        basis = (conj(g0,N),conj(g0,M))
        for p in holdout:
            g = mul(lin((1,I),(p[0],L)),lin((1,I),(p[1],E)))
            U = lin((1,I),(3,N),(-2,M))
            Ug = mul(inv(g),mul(U,g0))
            moved = [conj(Ug,conj(g,V)) for V in closed(p)]
            self.assertEqual(moved,[conj(g0,V) for V in closed(p)])
            self.assertEqual(disc(moved,basis),Q(16)/delta(p)**8)
            other = (lin((2,basis[0]),(1,basis[1])),lin((3,basis[1])))
            self.assertEqual(disc(moved,other)*36,disc(moved,basis))

    def test_contact_order(self):
        for t in (Q(1,2),Q(1,3),Q(1,5)):
            for p,r in (((t,0,0,1),1),((t,0,0,t),2),((1,t,t,t*t+t**3),3)):
                self.assertEqual(disc(closed(p))*t**(8*r),16)

    def test_degenerate_and_false_negative(self):
        with self.assertRaises(ZeroDivisionError):
            m["reconstruct"]((1,2,2,4))
        with self.assertRaises(ValueError):
            disc(closed(holdout[0]),(N,N))
        for a in (Q(1,2),Q(1,10)):
            x = lin((2/a**3,N))
            self.assertEqual(disc((x,M,Z)),0)
            self.assertEqual(m["coordinates"](x,M,N),(a**3/2,0))

    def test_csv(self):
        f = io.StringIO()
        m["table"](f)
        self.assertEqual(f.getvalue(),(BASE/"datos.csv").read_text(encoding="utf-8"))
