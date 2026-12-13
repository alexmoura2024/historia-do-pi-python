from fractions import Fraction as F
from math import isqrt

def partial(n,b):
    if type(n) is not int or n < 1:
        raise ValueError("Numero de termos invalido")
    if type(b) is not int or b < 1:
        raise ValueError("Base invalida")
    total = F(0)
    for k in range(n):
        termo = F((-1)**k, (2*k+1)*b**k)
        total += termo
    return total

def pi_bounds(n):
    lo,hi = sorted((partial(n,3),partial(n+1,3)))
    s = 10**30
    r = isqrt(12*s*s)
    return F(r,s)*lo,F(r+1,s)*hi

L,U = pi_bounds(23)
target = F(314159265359,10**11)
half = F(1,2*10**11)
if not target-half < L < U < target+half:
    raise ValueError("Arredondamento nao certificado")
print(float(L),float(U))
