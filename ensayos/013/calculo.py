"""Ensayo 013. Reconstrucción por jets y transporte con logaritmo formal."""
import csv
from fractions import Fraction as Q
from pathlib import Path
import runpy
import sys

prev = runpy.run_path(str(Path(__file__).resolve().parents[1]/"012"/"calculo.py"))
lin, mul, inv, diff, value = (prev[k] for k in ("lin", "mul", "inv", "diff", "value"))
I, pares, variables = prev["I"], prev["pares"], prev["jets"]["variables"]
Z = lin((0, I))
E11, E21, E23, E31 = (prev["mat"](lambda i,j: Q((i,j)==pos))
                      for pos in [(0,0), (1,0), (1,2), (2,0)])


def reconstruct(point, m, eps=1, nodes=(-1, 2)):
    """Diferenciar antes de restringir. Interpolar los dos operadores de Ward."""
    a, b, c, d = variables(point)
    h = eps*a**m*c**2

    def evaluate(z):
        H = ((1, z, 0), (h, 0, z), (a, 0, d*z))
        H = prev["mat"](lambda i,j: H[i][j]+0*a)
        G = inv(H)
        return [mul(G, lin((1,diff(H,i+1)), (-z,diff(H,i)))) for i in (0,2)]

    s, t = nodes
    if not s or not t or s == t:
        raise ValueError("Se requieren dos nodos no nulos distintos")
    r = Q(1)/(t-s)
    A = []
    for U, V in zip(evaluate(s), evaluate(t)):
        A += [lin((r,U), (-r,V)), lin((t*r,U), (-s*r,V))]
    F = {(i,j): value(lin((1,diff(A[j],i)), (-1,diff(A[i],j)),
                           (1,mul(A[i],A[j])), (-1,mul(A[j],A[i]))))
         for i,j in pares}
    return tuple(map(value,A)), F


def frame(w, slope, L):
    return lin((1,I), (Q(1)/w-1,E11), (slope*L,E23))


def parallel(F, w, slope, L):
    V = frame(w, slope, L)
    G = inv(V)
    return {ij: mul(G, mul(M,V)) for ij,M in F.items()}


def coefficients(F, w, slope):
    """Como E23^2=0, la conjugación es de grado a lo sumo dos en L."""
    c, p, n = (parallel(F,w,slope,L) for L in (0,1,-1))
    return {ij: (c[ij], lin((Q(1,2),p[ij]), (-Q(1,2),n[ij])),
                 lin((Q(1,2),p[ij]), (Q(1,2),n[ij]), (-1,c[ij]))) for ij in pares}


def generate(out):
    rows = csv.writer(out, lineterminator="\n")
    rows.writerow(["epsilon","m","lambda","w","w3_Fab_21","w2_Fad_23",
                   "Fcd_31","const_Fcd_21","coef_log_Fcd_21","hay_log2"])
    for eps, m, slope in [(0,1,1),(1,0,1),(1,1,1),(1,3,1),(1,9,-2),(1,3,0)]:
        for w in (Q(1,2), Q(1,3)):
            _, F = reconstruct((w,0,0,slope*w), m, eps)
            C = coefficients(F,w,slope)
            D, L, _ = C[2,3]
            rows.writerow([eps,m,slope,w,w**3*C[0,1][0][1][0],w**2*C[0,3][0][1][2],
                           D[2][0],D[1][0],L[1][0],int(any(x[2]!=Z for x in C.values()))])


if __name__ == "__main__":
    generate(sys.stdout)
