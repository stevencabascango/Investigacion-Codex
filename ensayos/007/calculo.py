"""Ensayo 007. Certificados racionales y contraste por enumeración en dimensión 4."""
import csv
import runpy
import sys
from fractions import Fraction as F
from itertools import combinations
from math import acos, degrees, pi, sqrt
from pathlib import Path
from random import Random

anterior = runpy.run_path(str(Path(__file__).resolve().parents[1]/"006"/"calculo.py"))
D = F(7,60)
U, L = 1+D, 1-D
C = F(81,200)
B2 = F(137,100)
T2 = U**2+B2
T = float(D)+sqrt(T2)
R = F(17,50)
PARES = tuple(combinations(range(4),2))


def certificados():
    """Todos los márgenes son racionales. Deben ser estrictamente positivos."""
    return {
        "arco_positivo": U**2/3-B2*F(3,10),
        "arco_negativo": (L-U/5)**2/(1-F(1,25))-B2*F(3,10),
        "concavidad": 1/B2-F(7,10),
        "arco_unico": (L-U*C)**2/(1-C*C)-B2*F(4,25),
        "limite_ausente": U**2*F(3,2)-B2,
        "contactos_opuestos": 2*L**2/(1-C)-T2,
        "dos_pares": 2/(1-R)-F(87,50)**2,
        "techo": (F(87,50)-D)**2-T2,
        "suelo": T2-(F(173,100)-D)**2,
        "tres_columnas": F(25,9)-T2,
        "interior_hojas": L-U*R,
        "dominancia": 1-2*R,
    }


def punto(a,b):
    return sum(x*y for x,y in zip(a,b))


def aristas(ns):
    return tuple((i,j) for i,j in PARES if not -0.2 <= punto(ns[i],ns[j]) <= 0.5)


def tipo(edges):
    grados = sorted(sum(i in e for e in edges) for i in range(4))
    return {(1,1,1,1): "dos_pares", (1,1,1,3): "estrella",
            (1,1,2,2): "cadena", (2,2,2,2): "ciclo4"}.get(tuple(grados),
                    "aislado" if grados[0] == 0 else "triangulo")


def contraejemplo():
    v = sqrt(1-.08**2)
    return [(0,0,1),(-sqrt(1-.35**2),0,-.35),(.8*v,.6*v,.08),(.8*v,-.6*v,.08)]


def longitud(h):
    m = sqrt((1-h*h)*float(B2))
    return sum(2*degrees(acos(max(-1,min(1,r/m))))
               for r in ((1+float(D))*(1-h),1-float(D)+(1+float(D))*h))


def muestras(cantidad=20, semilla=267):
    """Muestreo estratificado de control, sin usar K como filtro."""
    rng = Random(semilla)
    faltan = dict.fromkeys(("dos_pares","estrella","cadena","ciclo4"), cantidad)
    for _ in range(500000):
        ns = anterior["sondas"]([rng.uniform(-.99,.99) for _ in range(3)],
                                 [rng.uniform(0,2*pi) for _ in range(3)])
        g = tipo(aristas(ns))
        if faltan.get(g,0):
            faltan[g] -= 1
            yield g,ns
            if not any(faltan.values()):
                return
    raise RuntimeError("Muestra incompleta")


def casos():
    for h in (-.45,.45,-1/3):
        yield "regular", anterior["sondas"]([h]*3,[0,2*pi/3,4*pi/3])
    yield "solapamiento",contraejemplo()
    yield "referencia",anterior["perturbar"](0,(0,0,0),(0,0,0))
    yield from muestras()


def tabla(f):
    w = csv.writer(f,lineterminator="\n")
    w.writerow(["origen","grafo",*["g%d%d"%p for p in PARES],"K0","K","s_activo"])
    for nombre,ns in casos():
        k0 = anterior["extremo"](ns,0)[0]
        k,v = anterior["extremo"](ns,float(D))
        datos = [punto(ns[i],ns[j]) for i,j in PARES]+[k0,k,v[0]]
        w.writerow([nombre,tipo(aristas(ns)),*[f"{a:.10f}" for a in datos]])


if __name__ == "__main__":
    tabla(sys.stdout)
