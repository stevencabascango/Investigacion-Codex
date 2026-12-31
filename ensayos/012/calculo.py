"""Ensayo 012. Reconstrucción desde los marcos y comparación en una fibra."""
import csv
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import runpy
import sys

jets = runpy.run_path(str(Path(__file__).resolve().parents[1]/"011"/"calculo.py"))
Jet = jets["Jet"]
D = range(3)
I = tuple(tuple(Q(i==j) for j in D) for i in D)
N = ((0,0,0),(1,0,0),(0,0,0))
M = ((0,0,0),(0,0,1),(0,0,0))
pares = tuple(combinations(range(4),2))


def mat(f):
    return tuple(tuple(f(i,j) for j in D) for i in D)


def lin(*terms):
    return mat(lambda i,j: sum(c*A[i][j] for c,A in terms))


def mul(A,B):
    return mat(lambda i,j: sum(A[i][k]*B[k][j] for k in D))


def tr(A):
    return sum(A[i][i] for i in D)


def inv(A):
    def adj(i,j):
        s,t = [k for k in D if k!=j]
        v,w = [k for k in D if k!=i]
        return (-1)**(i+j)*(A[s][v]*A[t][w]-A[s][w]*A[t][v])
    B = mat(adj)
    d = mul(A,B)[0][0]
    return lin((d.inv() if isinstance(d,Jet) else Q(1)/d,B))


def delta(p):
    a,b,c,d = p
    return a*d-b*c


def frames(p,z):
    """Matrices H+, H- ya multiplicadas a la derecha por diag(1,Delta,1)."""
    a,b,c,d = p
    det = delta(p)
    t = det.inv() if isinstance(det,Jet) else Q(1)/det
    w = Q(1)/z
    plus = ((0,0,-1),(d*t,-c-d*z,-c*t*z),(-b*t,a+b*z,a*t*z))
    minus = ((1,0,0),(d*t*w,-c*w-d,-c*t),(-b*t*w,a*w+b,a*t))
    return tuple(mat(lambda i,j,H=H: H[i][j]+0*a) for H in (plus,minus))


def diff(A,i):
    def partial(x):
        out = {}
        for exp,v in x.c.items():
            if exp[i]:
                e = list(exp)
                e[i] -= 1
                out[tuple(e)] = v*exp[i]
        return Jet(out)
    return mat(lambda r,s: partial(A[r][s]))


def value(A):
    return mat(lambda i,j: A[i][j].deriv())


def reconstruct(p,chart=0,nodes=(-1,2)):
    """Diferencia el marco en dos puntos espectrales y reconstruye el polinomio afín."""
    X = jets["variables"](p)
    def projected(z):
        h = frames(X,z)[chart]
        j = inv(h)
        return [mul(j,lin((1,diff(h,i+1)),(-z,diff(h,i)))) for i in (0,2)]
    s,t = nodes
    den = Q(1)/(t-s)
    A = []
    for U,V in zip(projected(s),projected(t)):
        A.extend([lin((den,U),(-den,V)),lin((t*den,U),(-s*den,V))])
    F = {(i,j):value(lin((1,diff(A[j],i)),(-1,diff(A[i],j)),
                         (1,mul(A[i],A[j])),(-1,mul(A[j],A[i])))) for i,j in pares}
    return tuple(map(value,A)),F


def closed(p):
    a,b,c,d = p
    r = Q(2)/delta(p)**3
    def w(u,v):
        return lin((r*u,N),(r*v,M))
    return (w(d*d,c*c), w(-b*d,-a*c), w(b*b,a*a))


def triple(F):
    return (F[0,1],F[0,3],F[2,3])


def coordinates(A,B,C):
    """Coordenadas de C en el plano generado por A,B, en cualquier marco."""
    def flat(T):
        return sum(map(tuple,T),())
    u,v,w = map(flat,(A,B,C))
    for i,j in combinations(range(9),2):
        d = u[i]*v[j]-u[j]*v[i]
        if d:
            x,y = (w[i]*v[j]-w[j]*v[i])*Q(1)/d,(u[i]*w[j]-u[j]*w[i])*Q(1)/d
            if lin((x,A),(y,B))!=C:
                raise ValueError("Fuera del plano")
            return x,y
    raise ValueError("Referencia dependiente")


def discriminant(values,basis=(N,M)):
    x,y,z = [coordinates(*basis,C) for C in values]
    def wedge(a,b):
        return a[0]*b[1]-a[1]*b[0]
    return wedge(x,z)**2-4*wedge(x,y)*wedge(y,z)


def rectangle(s,length=Q(1,3),second=False):
    if s<=0:
        raise ValueError("El rectángulo debe evitar el salto")
    k = length*(Q(1)/s**2-1)
    return lin((1,I),(-k,M)) if second else lin((1,I),(k,N))


def table(file):
    out = csv.writer(file,lineterminator="\n")
    out.writerow(["a","b","c","d","Delta","F_ab_21","F_cd_23","discriminante","razon_base"])
    for p in [(1,0,0,1),(2,1,3,2),(1,2,3,4),(0,1,2,0),
              (Q(1,2),0,0,1),(Q(1,3),0,0,1),(Q(1,2),0,0,Q(1,2))]:
        _,F = reconstruct(p)
        disc = discriminant(triple(F))
        out.writerow([*p,delta(p),F[0,1][1][0],F[2,3][1][2],disc,disc/16])


if __name__=="__main__":
    table(sys.stdout)
