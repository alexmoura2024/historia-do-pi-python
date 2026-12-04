from fractions import Fraction as F
from math import isqrt

def partial(n,b):
    if type(n) is not int or n < 1:
        raise ValueError("Invalid term count")
    if type(b) is not int or b < 1:
        raise ValueError("Invalid base")
    return sum((F((-1)**k,(2*k+1)*b**k)
                for k in range(n)), F(0))

def pi_bounds(n):
    lo,hi = sorted((partial(n,3),partial(n+1,3)))
    s = 10**30
    r = isqrt(12*s*s)
    return F(r,s)*lo,F(r+1,s)*hi

L,U = pi_bounds(23)
target = F(314159265359,10**11)
half = F(1,2*10**11)
if not target-half < L < U < target+half:
    raise ValueError("Rounding not certified")
print(float(L),float(U))
