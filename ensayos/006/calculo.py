"""Incidencia con semitraza incierta. Geometría de arcos y control 4D independiente."""
import csv
from itertools import combinations, product
from math import acos, cos, pi, sin, sqrt
import sys

D = 7/60
TOL = 2e-10


def perfil(d=D):
    if not 0 < d <= 1/6:
        raise ValueError("El resultado requiere 0 < d <= 1/6")
    z = 1+d
    a, c = z*z + d*d + 1/3, d*z
    h = 2*c/(a+sqrt(a*a-4*c*c))
    b = 2*sqrt((1/3+(d-z*h)**2)/(1-h*h))
    return h, b, d+sqrt(z*z+b*b)


def anchos(h, d=D):
    _, b, _ = perfil(d)
    m = sqrt(1-h*h)
    p = (1+d)*(1-h)/m
    q = (1-d+(1+d)*h)/m
    return tuple(acos(max(-1, min(1, r/b))) for r in (p, q))


def pendientes(v, psi, d=D):
    """Derivada unilateral de K y coeficiente cuadrático en altura común."""
    h, b, k = perfil(d)
    alfa, beta = anchos(h, d)
    a = cos(alfa)/sin(alfa)/(1-h*h)
    g = (cos(alfa)/sin(alfa)+cos(beta)/sin(beta))/b
    salto = max(psi[j]-psi[i]+a*abs(v[i]-v[j])
                for i,j in ((0,2),(2,1),(1,0)))
    lineal = b*salto/((k-d)*g)
    cuadratico = 2*((1+d)**2 + b*b/4)/((k-d)*(1-h*h))
    return lineal, cuadratico


def sondas(h, phi):
    return [(0., 0., 1.)]+[(sqrt(1-u*u)*cos(p), sqrt(1-u*u)*sin(p), u)
                             for u,p in zip(h,phi)]


def resolver(filas, rhs):
    m = [[*f,b] for f,b in zip(filas,rhs)]
    for i in range(4):
        j = max(range(i,4), key=lambda k: abs(m[k][i]))
        if abs(m[j][i]) < 1e-12:
            return None
        m[i],m[j] = m[j],m[i]
        m[i] = [x/m[i][i] for x in m[i]]
        for j in range(4):
            if j != i:
                m[j] = [x-m[j][i]*y for x,y in zip(m[j],m[i])]
    return tuple(f[-1] for f in m)


def extremo(ns, d=D):
    """Control numérico para cuatro sondas de rango tres, sin usar el círculo."""
    if len(ns) != 4 or d < 0:
        raise ValueError("Se requieren cuatro sondas y d no negativo")
    filas = [(1.,0.,0.,0.)]+[(-1.,*n) for n in ns]
    limites = [d,1.,1.,1.,1.]
    puntos = []
    for ids in combinations(range(5),4):
        for signos in product((-1,1), repeat=4):
            y = resolver([filas[i] for i in ids],
                         [limites[i]*s for i,s in zip(ids,signos)])
            if y is None or y[0] < -TOL:
                continue
            if all(abs(sum(t*u for t,u in zip(f,y))) <= c+TOL
                   for f,c in zip(filas,limites)):
                puntos.append((y[0]+sqrt(sum(t*t for t in y[1:])),y))
    if not puntos:
        raise ValueError("No se encontraron vértices. Revisar el rango")
    return max(puntos)


CERO = (0,0,0)
MODOS = {
    "altura_comun": ((1,1,1),CERO),
    "altura_opuesta": ((1,-1,0),CERO),
    "azimut": (CERO,(0,1,0)),
    "mixto": ((0.5,-0.25,0.75),(0,0.5,-1)),
    "rotacion": (CERO,(1,1,1))
}


def perturbar(t, v, psi, d=D):
    h, _, _ = perfil(d)
    return sondas([h+t*x for x in v], [2*pi*i/3+t*p for i,p in enumerate(psi)])


def tabla(f):
    w = csv.writer(f, lineterminator="\n")
    w.writerow(("modo","t","K","incremento","orden","cociente","limite"))
    base = perfil()[2]
    for nombre,(v,psi) in MODOS.items():
        orden = 2 if nombre == "altura_comun" else 1
        for signo in (1,-1):
            lim = pendientes(tuple(signo*x for x in v),
                             tuple(signo*p for p in psi))[orden-1]
            for paso in (1e-2,1e-3,1e-4):
                t = signo*paso
                k,_ = extremo(perturbar(t,v,psi))
                delta = k-base
                w.writerow((nombre,t,f"{k:.12f}",f"{delta:.12f}",orden,
                            f"{delta/paso**orden:.8f}",f"{lim:.8f}"))


if __name__ == "__main__":
    tabla(sys.stdout)
