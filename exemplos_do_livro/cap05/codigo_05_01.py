from fractions import Fraction as F
from math import isqrt

S = 10**12

def sqrt_bounds(x):
    if type(x) not in (F, int):
        raise TypeError("Use exact rational input")
    x = F(x)
    if x < 0 or type(S) is not int or S < 1:
        raise ValueError("Invalid radicand or scale")
    m = isqrt(x.numerator*S*S//x.denominator)
    return F(m,S), F(m+1,S)

n = 6
lo, hi = F(265, 153), F(1351, 780)
if not lo*lo < 3 < hi*hi:
    raise ArithmeticError("Invalid initial bounds")
for _ in range(4):
    lo = lo + sqrt_bounds(1+lo*lo)[0]
    hi = hi + sqrt_bounds(1+hi*hi)[1]
    n *= 2

lower = n / sqrt_bounds(1+hi*hi)[1]
upper = n / lo
if not F(223,71) < lower < upper < F(22,7):
    raise ArithmeticError("Interval too wide")
print(n, float(lower), float(upper))
