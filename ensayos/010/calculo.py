"""Ensayo 010. Matrices en orden de filas, coordenadas a,b,c,d. Python estándar."""
import csv
import sys
from cmath import cosh, sinh
from itertools import combinations
from math import pi

I = (1,0,0,1)
PARES = tuple(combinations(range(4), 2))


def lin(*terms):
    return tuple(sum(k*m[i] for k,m in terms) for i in range(4))


def mul(m,n):
    a,b,c,d = m
    e,f,g,h = n
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def det(m):
    a,b,c,d = m
    return a*d-b*c


def inv(m):
    a,b,c,d = m
    return tuple(k/det(m) for k in (d,-b,-c,a))


def corchete(m,n):
    return lin((1,mul(m,n)),(-1,mul(n,m)))


def densidad(F):
    m = lin((1,mul(F[0,1],F[2,3])),(-1,mul(F[0,2],F[1,3])),
            (1,mul(F[0,3],F[1,2])))
    return 2*(m[0]+m[3])


def principal(n):
    p,q,r,s = n
    R = ((0,0,-q,p),(q,-p,0,0),(0,0,-s,r),(s,-r,0,0))
    K = {(i,j):lin((1,corchete(R[i],R[j])),(-n[i],R[j]),(n[j],R[i]))
         for i,j in PARES}
    return R,K


def sc(z):
    return sinh(z)/z if z else 1


def marcos(m,t,z):
    a,b,c,d = m
    u,v = a+b*z,c+d*z
    k = t*u*v/z
    G = (cosh(k),t*u*u/z*sc(k),t*v*v/z*sc(k),cosh(k))
    hp = (cosh(t*d*u),-t*b*u*sc(t*b*v),-t*d*v*sc(t*d*u),cosh(t*b*v))
    hm = (cosh(t*c*u/z),t*a*u/z*sc(t*a*v/z),t*c*v/z*sc(t*c*u/z),cosh(t*a*v/z))
    return G,hp,hm


def conexion(m,t):
    a,b,c,d = m
    x = t*det(m)
    S,T = 1/cosh(x),sinh(x)/cosh(x)
    return ((0,t*b*S,0,t*d*T),(0,-t*a*S,0,-t*c*T),
            (-t*b*T,0,t*d*S,0),(t*a*T,0,-t*c*S,0))


def curvatura(m,t):
    x = t*det(m)
    S,T = 1/cosh(x),sinh(x)/cosh(x)
    f,g = t*(T+x*S*S),-2*t*S*(1-x*T)
    return {(0,1):(0,g,0,0),(0,2):(0,)*4,(0,3):(f,0,0,-f),
            (1,2):(-f,0,0,f),(1,3):(0,)*4,(2,3):(0,0,g,0)}


def derivada(fun,m,i,h=1e-5):
    def valor(k):
        return fun(tuple(v+k*h*(i==j) for j,v in enumerate(m)))
    return lin((1/(2*h),valor(1)),(-1/(2*h),valor(-1)))


def contraste(m,t):
    """Deriva las cuatro componentes de A sin usar la forma cerrada de F."""
    A = conexion(m,t)
    return {(i,j):lin((1,derivada(lambda y: conexion(y,t)[j],m,i)),
                      (-1,derivada(lambda y: conexion(y,t)[i],m,j)),
                      (1,corchete(A[i],A[j]))) for i,j in PARES}


def tabla(salida):
    writer = csv.writer(salida,lineterminator="\n")
    writer.writerow(["modelo","k","paso","P_real","P_imag","paso4_P_real",
                     "paso4_P_imag","limite","error_abs","F_ab_12_paralelo"])
    for k in (0,1):
        x0 = 1j*pi*(k+.5)
        limite = (-12*x0*x0).real
        for j in range(1,6):
            h = 10.0**(-j)
            P = densidad(curvatura((1,0,0,x0+h),1))
            y = h**4*P
            writer.writerow(["exponencial",k,h,*(format(v,".12g") for v in
                              (P.real,P.imag,y.real,y.imag,limite,abs(y-limite))),""])
    for j in range(1,6):
        writer.writerow(["nulo","",10.0**(-j),0,0,0,0,0,0,-2*10**(3*j)])


if __name__ == "__main__":
    tabla(sys.stdout)
