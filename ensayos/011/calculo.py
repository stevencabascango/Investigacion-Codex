"""Penrose–Ward, ensayo 011. Jets racionales en cuatro variables y un nodo múltiple."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial
import csv
import sys

ZERO = (0,0,0,0)
ORDER = 4


class Jet:
    """Coeficientes de Taylor ordinarios, hasta grado total cuatro."""
    def __init__(self, value=0):
        self.c = value if isinstance(value,dict) else ({ZERO:Q(value)} if value else {})

    def __add__(self, other):
        if not isinstance(other,Jet):
            other = Jet(other)
        d = self.c.copy()
        for k,v in other.c.items():
            d[k] = d.get(k,0)+v
        return Jet({k:v for k,v in d.items() if v})

    __radd__ = __add__

    def __neg__(self):
        return Jet({k:-v for k,v in self.c.items()})

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return other+(-self)

    def __mul__(self, other):
        if not isinstance(other,Jet):
            return Jet({k:v*other for k,v in self.c.items() if v*other})
        d = {}
        for i,x in self.c.items():
            for j,y in other.c.items():
                if sum(i)+sum(j) <= ORDER:
                    e = tuple(a+b for a,b in zip(i,j))
                    d[e] = d.get(e,0)+x*y
        return Jet({k:v for k,v in d.items() if v})

    __rmul__ = __mul__

    def __pow__(self, n):
        if n<0:
            raise ValueError("Potencia negativa")
        v = Jet(1)
        for _ in range(n):
            v = v*self
        return v

    def deriv(self,*indices):
        e = tuple(indices.count(i) for i in range(4))
        v = self.c.get(e,Q(0))
        for j in e:
            v *= factorial(j)
        return v

    def inv(self):
        h = 1/self.deriv()
        t = 1-h*self
        return h*sum(t**i for i in range(ORDER+1))

    def log_variable(self):
        t = self*(1/self.deriv())-1
        return sum(Q((-1)**(i+1),i)*t**i for i in range(1,ORDER+1))

    def exp_zero(self):
        if self.deriv():
            raise ValueError("Se requiere término constante cero")
        return sum(Q(1,factorial(i))*self**i for i in range(ORDER+1))


def variables(point):
    return [Jet(x)+Jet({tuple(int(i==j) for j in range(4)):Q(1)})
            for i,x in enumerate(point)]


def det(M):
    n = len(M)
    res = Jet()
    for p in permutations(range(n)):
        f = Jet((-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:]))
        for i,j in enumerate(p):
            f = f*M[i][j]
        res += f
    return res


def d2(jet):
    return jet.deriv(0,0,3,3)-2*jet.deriv(0,1,2,3)+jet.deriv(1,1,2,2)


def datos(k,point,lam=1):
    """Devuelve el determinante reducido y S, con W=z^k I+z^(k-1) S+..."""
    if k<1:
        raise ValueError("Se requiere k positivo")
    a,b,c,d = variables(point)
    e = 2*lam*(b*c+a*d)
    pref = (e-e.deriv()).exp_zero()
    w = 2*lam*b*d
    coef = [w**i*Q(1,factorial(i)) for i in range(k+1)]
    def r(i):
        j = i-k+1
        return pref*sum(v*coef[j-m] for m,v in enumerate((c,a+d,b)) if j>=m)
    R = [r(i) for i in range(2*k)]
    M = [[R[k+i-j] for j in range(k)] for i in range(k)]
    J = det(M)
    # J difiere del reducido por una unidad de logaritmo cuadrático.
    Jr = J*((-k)*(e-e.deriv())).exp_zero()
    invJ = J.inv()
    S = []
    for col in (0,1):
        rhs = [-R[i] if col==0 else Jet(int(i==0)) for i in range(k)]
        def solve(j):
            return det([row[:j]+[rhs[i]]+row[j+1:] for i,row in enumerate(M)])*invJ
        S.append((solve(k-1),R[k-1]*solve(0)))
    return Jr,(S[0][0],S[1][0],S[0][1],S[1][1])


def trprod(m,n):
    return m[0]*n[0]+m[1]*n[2]+m[2]*n[1]+m[3]*n[3]


def evaluar(k,point,lam=1):
    j,S = datos(k,point,lam)
    def f(i,l):
        return tuple((lam*h if i!=l else 0)-v.deriv(i,l)
                     for h,v in zip((1,0,0,-1),S))
    P = 2*(trprod(f(0,0),f(2,2))-trprod(f(0,2),f(0,2)))
    pred = 2*d2(j.log_variable())
    return j.deriv(),P,pred,P-pred


def tabla(salida):
    writer = csv.writer(salida,lineterminator="\n")
    writer.writerow(["k","a","b","c","d","lambda","J_reducido","P","2D2logJ","resto"])
    for k in (1,2,3):
        for p in ((1,0,0,0),(2,1,-1,1),(1,2,1,-2),(Q(1,3),0,0,0)):
            writer.writerow([k,*p,1,*evaluar(k,p)])


if __name__=="__main__":
    tabla(sys.stdout)
