from fractions import Fraction as F
from math import isqrt
S = 10**24

def root(x):
    if type(x) not in (F, int):
        raise TypeError("Use exact rational input")
    x = F(x)
    if x < 0 or type(S) is not int or S < 1:
        raise ValueError("Invalid radicand or scale")
    m = isqrt(x.numerator*S*S//x.denominator)
    return F(m,S), F(m+1,S)

def apothem(lo,hi):
    if any(type(v) not in (F, int) for v in (lo,hi)):
        raise TypeError("Use exact rational input")
    if not 0 < lo <= hi <= 2:
        raise ValueError("Invalid side interval")
    return root(1-hi*hi/4)[0], root(1-lo*lo/4)[1]

def area(n,lo,hi):
    if type(n) is not int or n < 3:
        raise ValueError("Invalid polygon size")
    a,b = apothem(lo,hi)
    return n*lo*a/2, n*hi*b/2

n,lo,hi = 6,F(1),F(1)
for _ in range(13):
    al,ah = area(n,lo,hi)
    a,b = apothem(lo,hi)
    lo,hi = (lo/root(2+2*b)[1],
             hi/root(2+2*a)[0])
    n *= 2
    bl,bh = area(n,lo,hi)
L,U = bl,2*bh-al
if not F(31415926,10**7)<L<U<F(31415927,10**7):
    raise ArithmeticError("Interval too wide")
print(n,float(L),float(U))
