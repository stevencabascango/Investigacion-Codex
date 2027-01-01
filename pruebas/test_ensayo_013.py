"""Ensayo 013. Cálculo independiente, controles de monodromía y residuo."""
import io
from fractions import Fraction as Q
from pathlib import Path
import runpy
import unittest

BASE = Path(__file__).resolve().parents[1]/"ensayos"/"013"
g = runpy.run_path(str(BASE/"calculo.py"))
lin, mul, inv, frame, parallel, reconstruct = (
    g[k] for k in ("lin","mul","inv","frame","parallel","reconstruct"))
I, Z, E11, E21, E23, E31 = (g[k] for k in ("I","Z","E11","E21","E23","E31"))
w, slope, eps, m = Q(2,5), Q(-3,7), Q(-5,2), 6
arc = (w,0,0,slope*w)


class Ensayo013(unittest.TestCase):
    def test_csv(self):
        out = io.StringIO()
        g["generate"](out)
        self.assertEqual(out.getvalue(), (BASE/"datos.csv").read_text())

    def test_nodos_fuera_del_arco(self):
        p = (Q(-3,2),2,Q(1,3),-4)
        A,F = reconstruct(p,3)
        self.assertEqual((A,F), reconstruct(p,3,nodes=(Q(2,3),-5)))
        self.assertEqual((F[0,2], F[1,3], lin((1,F[0,3]),(1,F[1,2]))), (Z,Z,Z))
        self.assertTrue(all(g["prev"]["tr"](M)==0 for M in F.values()))

    def test_mismo_transporte(self):
        A,_ = reconstruct(arc,m,eps)
        self.assertEqual(A,reconstruct(arc,1,0)[0])
        for L in (-2,0,Q(7,5)):
            V = frame(w,slope,L)
            dV = lin((-1/w**2,E11),(slope/w,E23))
            self.assertEqual(lin((1,dV),(1,mul(lin((1,A[0]),(slope,A[3])),V))), Z)

    def test_reserva_seis_componentes(self):
        _,F = reconstruct(arc,m,eps,nodes=(4,-3))
        for L in (-1,0,Q(5,4)):
            ad = lin((1/w**2,E23))
            cd = lin((-2*eps*w**(m-1),E31),(2*eps*slope*(L-1)*w**(m-1),E21))
            self.assertEqual(parallel(F,w,slope,L), {
                (0,1):lin((-2/w**3,E21)),(0,2):Z,(0,3):ad,
                (1,2):lin((-1,ad)),(1,3):Z,(2,3):cd})

    def test_cambio_de_rama(self):
        # El incremento formal D sustituye a 2 pi i. La identidad es polinómica.
        D = Q(8,3)
        for k in (0,1,2,13):
            _,F = reconstruct(arc,k,eps)
            x,y = [parallel(F,w,slope,L)[2,3] for L in (1,1+D)]
            M = lin((1,I),(slope*D,E23))
            self.assertEqual(y,mul(inv(M),mul(x,M)))
            self.assertEqual(lin((1,y),(-1,x)),lin((2*eps*slope*D*w**(k-1),E21)))

    def test_controles_negativos(self):
        for e,s in ((0,1),(1,0)):
            _,F = reconstruct((w,0,0,s*w),3,e)
            self.assertTrue(all(b==c==Z for a,b,c in g["coefficients"](F,w,s).values()))

    def test_residuo_oblicuo(self):
        # Datos algebraicos abstractos. Las filas adicionales son independientes.
        for p,q,r,s in [(2,3,-4,-6),(0,0,4,-1),(1,0,0,0),(0,2,0,3)]:
            n = (p,q,r,s)
            u,v = (q,-p,5),(s,-r,-7)
            def pair(row):
                return (((0,0,0),tuple(-x for x in row),(0,0,0)),
                        (row,(0,0,0),(0,0,0)))
            R = pair(u)+pair(v)
            T = (2,-1,3,5)
            kappa = sum(x*y for x,y in zip(n,T))
            self.assertNotEqual(kappa,0)
            B = lin(*[(Q(t,kappa),M) for t,M in zip(T,R)])
            P = mul(B,B)
            N = lin((1,B),(-1,P))
            self.assertEqual(mul(P,P),P)
            self.assertEqual(mul(N,N),Z)
            Q0 = lin((1,I),(-1,P))
            J = lin((1,N),(1,mul(Q0,mul(((1,3,1),(-3,1,5),(2,2,0)),P))))
            self.assertEqual(mul(J,mul(J,J)),Z)
            leading = []
            for i,j in g["pares"]:
                K = lin((1,mul(R[i],R[j])),(-1,mul(R[j],R[i])),
                        (-n[i],R[j]),(n[j],R[i]))
                H = mul(Q0,mul(K,P))
                self.assertEqual((mul(J,H),mul(H,J)),(Z,Z))
                leading.append(H)
            self.assertTrue(any(H!=Z for H in leading))
