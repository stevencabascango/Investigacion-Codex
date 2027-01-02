"""Ensayo 014. Verificaciones con fracciones y cambio formal de rama."""
from fractions import Fraction as Q
import io
from pathlib import Path
import runpy
import unittest

BASE = Path(__file__).resolve().parents[1]/"ensayos"/"014"
g = runpy.run_path(str(BASE/"calculo.py"))
rho, fields, frame, transport, coefficients, degree, lin, mul = (
    g[n] for n in "rho fields frame transport coefficients degree lin mul".split())
w,s,k,r,e,m = Q(2,7),Q(-3,2),Q(4,3),Q(-2,5),Q(3,5),4
U = 1-r*s*w*w
Z = ((0,0),(0,0))


class Ensayo014(unittest.TestCase):
    def test_csv(self):
        out = io.StringIO()
        g["generate"](out)
        self.assertEqual(out.getvalue(),(BASE/"datos.csv").read_text())

    def test_incidencia(self):
        p = rho(w,s,k,r,e,m)
        zero = g["Jet"]()
        for j in range(min(p)-1,max(p)+2):
            for x in (0,2):
                for extra in [(),(0,),(2,3),(0,1,2)]:
                    self.assertEqual(p.get(j,zero).deriv(x+1,*extra),
                                     p.get(j-1,zero).deriv(x,*extra))

    def test_reserva_ambiental(self):
        t = rho(w,s,k,r,e,m)[0]
        self.assertEqual(t.deriv(),w/U)
        self.assertEqual(t.deriv(0,3),t.deriv(1,2))
        _,F = fields(t)
        ad = ((-r/U**2,0),(k*(U-2)/w,r/U**2))
        self.assertEqual(F,{
            (0,1):((0,-2*e*w**m*U),(-2/(w*w*U),0)),
            (0,2):Z,(0,3):ad,(1,2):lin((-1,ad)),(1,3):Z,
            (2,3):((2*k*r*w,0),(-2*k*k*U*U,-2*k*r*w))})

    def test_ecuacion_paralela(self):
        A,_ = fields(rho(w,s,k,r,e,m)[0])
        for L in (0,1,Q(4,7)):
            W = frame(w,s,k,r,L)
            D = ((-1/w**2,0),(-s*k*(1/w-r*s*w),0))
            # (sqrt(U))'/sqrt(U) multiplica al marco entero.
            self.assertEqual(lin((1,D),(-r*s*w/U,W),(1,mul(lin((1,A[0]),(s,A[3])),W))),Z)

    def test_grados_y_controles(self):
        for S,K,R,E,H,n in [(s,k,0,0,0,0),(s,k,0,0,2,0),(s,k,r,0,0,1),
                            (s,k,r,e,0,2),(0,k,r,e,0,0),(s,0,r,e,0,0)]:
            C = coefficients(w,S,K,R,E,m,H)
            self.assertEqual(degree(C),n)

    def test_mismo_transporte_y_retraso(self):
        ref,_ = fields(rho(w,s,k,0,0,0)[0])
        for j in (0,2,11,21):
            A,_ = fields(rho(w,s,k,0,e,j)[0])
            self.assertEqual(A,ref)
            C = coefficients(w,s,k,0,e,j)
            self.assertEqual(C[0,1][2][1][0],2*e*(s*k)**2*w**(j+1))
            self.assertEqual(C[0,1][1][0][0],2*e*s*k*w**(j+1))

    def test_monodromia(self):
        L,D = Q(-1,2),Q(5,3)
        for E in (0,e):
            _,F = fields(rho(w,s,k,r,E,m)[0])
            M = ((1,0),(-s*k*D,1))
            a,b,c = [transport(F,frame(w,s,k,r,L+i*D)) for i in range(3)]
            self.assertEqual(b,transport(a,M))
            self.assertNotEqual(a,b)
            second = {ij:lin((1,a[ij]),(-2,b[ij]),(1,c[ij])) for ij in a}
            self.assertEqual(second[0,1][1][0],4*D**2*E*s**2*k**2*w**(m+1)*U)
            self.assertEqual(b[0,3][1][0]-a[0,3][1][0],-2*D*s*k*r/U**2)

    def test_truncar_el_potencial_falla(self):
        a,b,c,d = g["jets"]["variables"]((w,0,0,s*w))
        f = a*(1+k*c+r*(a*d+2*b*c))
        _,F = fields(f)
        self.assertEqual(F[2,3][0][1],2*r**2*w**2/(1+r*s*w*w)**2)
        self.assertNotEqual(F[2,3][0][1],0)
