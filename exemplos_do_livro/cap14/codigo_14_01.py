from fractions import Fraction as F
from math import isqrt

def bounds(n, digits=150):
    if type(n) is not int or n < 1:
        raise ValueError("Invalid term count")
    if type(digits) is not int or digits < 1:
        raise ValueError("Invalid precision")
    t, s = F(1103), F(0)
    for k in range(n):
        s += t
        r = F(1103+26390*(k+1), 1103+26390*k)
        for j in range(1, 5):
            r *= F(4*k+j, k+1)
        t *= r/396**4
    q = F(1, 10**6)
    d = 10**digits
    a = isqrt(2*d*d)
    cl = F(2*a, 9801*d)
    cu = F(2*(a+1), 9801*d)
    return 1/(cu*(s+t/(1-q))), 1/(cl*s)

l, u = bounds(13)
from laboratorio_10 import decimal_cell
digitos = str(decimal_cell(l, u, 100))
print(digitos[0] + "." + digitos[1:])
