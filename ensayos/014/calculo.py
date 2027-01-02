"""Ensayo 014. Serie de Laurent con jets racionales, curvatura y monodromía."""
import csv
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import runpy
import sys

jets = runpy.run_path(str(Path(__file__).resolve().parents[1]/"011"/"calculo.py"))
Jet = jets["Jet"]
pairs = tuple(combinations(range(4), 2))


def plus(*args):
    out = {}
    for p in args:
        for i,x in p.items():
            out[i] = out.get(i,Jet()) + x
    return {i:x for i,x in out.items() if x.c}


def times(p,q):
    return plus(*({i+j:x*y} for i,x in p.items() for j,y in q.items()))


def rho(w,s,k,r,e,m,h=0):
    """Diccionarios exponente -> jet en (w,0,0,s*w)."""
    a,b,c,d = jets["variables"]((w,0,0,s*w))
    u, v = {0:a,1:b}, {0:c,1:d}
    uv = times(u,v)
    U = 1-r*s*w*w
    # Resto de r*u*v/z tras quitar el valor central. Orden al menos uno.
    rem = plus(times({-1:Jet(r)},uv), {0:Jet(U-1)})
    term = {0:Jet(1/U)}
    total = term
    for _ in range(jets["ORDER"]):
        term = times(term,times(rem,{0:Jet(1/U)}))
        total = plus(total,term)
    tail = {-2:Jet(Q(e)/comb(m+3,2))}
    for _ in range(m+3):
        tail = times(tail,u)
    return plus(times(u,total),times({0:Jet(k)},uv),tail,times({0:Jet(h)},times(v,v)))


def mat(f):
    return tuple(tuple(f(i,j) for j in range(2)) for i in range(2))


def lin(*terms):
    return mat(lambda i,j: sum(c*M[i][j] for c,M in terms))


def mul(A,B):
    return mat(lambda i,j: A[i][0]*B[0][j]+A[i][1]*B[1][j])


def inv(A):
    a,b = A[0]
    c,d = A[1]
    return lin((Q(1)/(a*d-b*c),((d,-b),(-c,a))))


def fields(t):
    """Derivadas ambientales del coeficiente central antes de restringir."""
    def block(i,j):
        return mat(lambda x,y: Q(x==i%2)*j[2*(i//2)+y])
    f = t.deriv()
    grad = [t.deriv(i)/f for i in range(4)]
    A = [block(i,grad) for i in range(4)]

    def diff(i,j):
        return block(j,[t.deriv(i,l)/f-grad[i]*grad[l] for l in range(4)])
    F = {(i,j):lin((1,diff(i,j)),(-1,diff(j,i)),(1,mul(A[i],A[j])),
                   (-1,mul(A[j],A[i]))) for i,j in pairs}
    return A,F


def frame(w,s,k,r,L):
    # Suprimimos el factor escalar sqrt(U) en la conjugación.
    return ((Q(1)/w,0),(-s*k*(L-r*s*w*w/2),1))


def transport(F,W):
    G = inv(W)
    return {ij:mul(G,mul(M,W)) for ij,M in F.items()}


def coefficients(w,s,k,r,e,m,h=0):
    _,F = fields(rho(w,s,k,r,e,m,h)[0])
    a,b,c = (transport(F,frame(w,s,k,r,L)) for L in (0,1,-1))
    return {ij:(a[ij],lin((Q(1,2),b[ij]),(-Q(1,2),c[ij])),
                lin((Q(1,2),b[ij]),(Q(1,2),c[ij]),(-1,a[ij]))) for ij in pairs}


def degree(C):
    return max(i for row in C.values() for i,A in enumerate(row) if A!=((0,0),(0,0)))


def generate(out):
    writer = csv.writer(out,lineterminator="\n")
    writer.writerow("w s k r epsilon m h grado coef_L_ad21 coef_L2_ab21".split())
    for case in [(1,1,0,0,0,0),(1,1,0,0,0,1),(1,1,1,0,0,0),
                 (1,1,0,1,0,0),(1,1,0,1,7,0),(0,1,0,1,0,0),(1,0,1,1,2,0)]:
        for w in (Q(1,2),Q(1,3)):
            C = coefficients(w,*case)
            writer.writerow([w,*case,degree(C),C[0,3][1][1][0],C[0,1][2][1][0]])


if __name__ == "__main__":
    generate(sys.stdout)
