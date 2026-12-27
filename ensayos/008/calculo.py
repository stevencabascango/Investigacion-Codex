"""Ensayo 008. Certificados racionales por intersección de bandas, sin librerías externas."""
import csv
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt
from random import Random
import sys

D = F(7, 60)
U, L = 1+D, 1-D
R = F(202, 125)
PARES = tuple(combinations(range(4), 2))


def margenes():
    return {
        "radio": (R+D)**2-3,
        "dos_superiores": 2*U**2/F(4,5)-R**2,
        "opuestos": 4-R**2,
        "pesos": 3*L**2/4-D**2,
        "proyeccion": F(523,1000)-(1-U**2/R**2),
        "segunda_proyeccion": 1/(3-1/F(523,1000))-(1-F(29,100)**2),
        "semicuerda": F(35,100)**2-(R**2-2*U**2),
        "extremos": L-R*F(29,100)-F(35,100),
        "dos_puntos": 6-4*(R**2-U**2),
        "tres_fuertes": 4*L**2-R**2,
        "frobenius": F(25,9)-R**2,
        "rango": 1-2*F(1,3),
        "holgura": L-U/3,
    }


def punto(x,y):
    return sum(a*b for a,b in zip(x,y))


def cruz(a,b):
    return tuple(a[i]*b[j]-a[j]*b[i] for i,j in ((1,2),(2,0),(0,1)))


def tramo(ns, d=D):
    """Tres planos activos dan x(s) = x0 + s*x1. Se recorta con la banda restante."""
    for k in range(4):
        a,b,c = [n for i,n in enumerate(ns) if i != k]
        cofs = (cruz(b,c),cruz(c,a),cruz(a,b))
        det = punto(a,cofs[0])
        if not det:
            continue
        v = tuple(F(sum(col))/det for col in zip(*cofs))
        m = punto(ns[k],v)-1
        for signos in product((-1,1), repeat=3):
            p = tuple(F(punto(signos,col))/det for col in zip(*cofs))
            q = punto(ns[k],p)
            lo,hi = F(0), F(d)
            if m:
                t,u = sorted(((-1-q)/m,(1-q)/m))
                lo,hi = max(lo,t), min(hi,u)
            elif abs(q)>1:
                continue
            if lo <= hi:
                for s in (lo,hi):
                    x = tuple(y+s*z for y,z in zip(p,v))
                    yield s,punto(x,x),x


def mayor(a,b):
    """Comparación exacta entre s+raíz(r) y t+raíz(q)."""
    s,r = a[:2]
    t,q = b[:2]
    if s == t:
        return r > q
    if s < t:
        u = t-s
        z = r-q-u*u
        return z > 0 and z*z > 4*u*u*q
    u = s-t
    z = q-r-u*u
    return z < 0 or z*z < 4*u*u*r


def extremo(ns, d=D):
    if len(ns)!=4 or d<0 or any(len(n)!=3 or punto(n,n)!=1 for n in ns):
        raise ValueError("Se requieren cuatro unitarios racionales y d no negativo")
    mejor = None
    for fila in tramo(ns,d):
        if mejor is None or mayor(fila,mejor):
            mejor = fila
    if mejor is None:
        raise ValueError("Las sondas no generan el espacio")
    return mejor


def grafo(ns):
    return ''.join('0' if -F(1,5)<=punto(ns[i],ns[j])<=F(1,2) else '1'
                   for i,j in PARES)


def con_triangulo(g):
    aristas = {p for p,t in zip(PARES,g) if t=='1'}
    return (len(set().union(*aristas))==4 and
            any(set(combinations(t,2))<=aristas for t in combinations(range(4),3)))


def casos(semilla=81227, cantidad=2):
    # Coordenadas estereográficas exactas. Solo el grafo interviene en la selección.
    rng = Random(semilla)
    faltan = {g:cantidad for g in map(''.join,product('01',repeat=6)) if con_triangulo(g)}
    for _ in range(30000):
        ns = [(F(0),F(0),F(1))]
        for _ in range(3):
            a,b = rng.randint(-24,24),rng.randint(-24,24)
            t = rng.randint(3,26)
            r = a*a+b*b
            ns.append(tuple(F(v,r+t*t) for v in (2*a*t,2*b*t,r-t*t)))
        g = grafo(ns)
        if faltan.get(g,0):
            faltan[g]-=1
            yield g,ns
            if not any(faltan.values()):
                return
    raise RuntimeError("Faltan patrones")


def tabla(f):
    w = csv.writer(f,lineterminator="\n")
    w.writerow(["grafo_12_13_14_23_24_34"]+[f"n{i}{a}" for i in range(1,5) for a in "xyz"]
               +["s","norma2","x","y","z","K_aprox"])
    for g,ns in casos():
        s,r,x = extremo(ns)
        w.writerow(["g"+g,*[t for n in ns for t in n],s,r,*x,f"{float(s)+sqrt(r):.10f}"])


if __name__ == "__main__":
    tabla(sys.stdout)
