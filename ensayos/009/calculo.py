"""Ensayo 009 · Comparaciones racionales y control de particiones accesibles."""
import csv
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import runpy
import sys

BASE = Path(__file__).resolve().parents[1]
sec = runpy.run_path(str(BASE/"008"/"calculo.py"))
perfil = runpy.run_path(str(BASE/"006"/"calculo.py"))["perfil"]
B = F(27, 20)
D = F(7, 60)
CORTE = F(1, 10)
RAZONES = (F(1,1000), F(1,40), F(1,20), F(87,1000), F(11,125), CORTE, D)


def margen(d):
    """Solo certificado para 0 <= d <= 1/10. Fuera se evalúa como control."""
    u = (1+d)**2
    return 2 + u/B - (u+B+F(16,5)*d+d*d)


def prueba_altura(d):
    h = 3*d/(4*(1+d))
    return 4*(F(1,3)+(d/4)**2)/(1-h*h)


def cuerda(d, techo=B):
    """Signo de L - sqrt(X) - sqrt(Y) por dos cuadrados, sin redondear."""
    u = (1+d)**2
    if not (0 <= d < 1 and techo >= u):
        raise ValueError("Se necesita 0 <= d < 1 y techo >= U²")
    x = techo-u
    y = x*(techo+u)/(2*techo-u)
    t = (1-d)**2-x-y
    return t, t*t-4*x*y


def rival(t):
    """Dos pares simétricos con giro racional de la segunda diferencia."""
    a,p,c,q = F(20,29),F(21,29),F(12,37),F(35,37)
    co,si = (1-t*t)/(1+t*t),2*t/(1+t*t)
    ns = ((a,p,0),(a,-p,0),(-c,q*si,q*co),(-c,-q*si,-q*co))
    w = tuple(v/(2*(a+c)) for v in (c,c,a,a))
    return ns,w


def tabla(f):
    out = csv.writer(f,lineterminator="\n")
    out.writerow(["d","giro_t","grafo","s","norma2","x1","x2","x3","K_aprox",
                  "h_opt","M_aprox","coste_ecuador","coste_inversion","margen_si_d_hasta_0.1"])
    for d in RAZONES:
        h,_,m = perfil(float(d))
        regular = d+sqrt((1+d)**2+F(4,3)+4*d*d)
        invertida = d+(1+d)*sqrt(7/3)
        for t in (F(0), F(1,100)):
            ns,_ = rival(t)
            s,r,x = sec["extremo"](ns,d)
            out.writerow([d,t,sec["grafo"](ns),s,r,*x,
                          *(format(v,".12f") for v in (s+sqrt(r),h,m,regular-m,invertida-m)),
                          margen(d) if d<=CORTE else ""])


if __name__ == "__main__":
    tabla(sys.stdout)
