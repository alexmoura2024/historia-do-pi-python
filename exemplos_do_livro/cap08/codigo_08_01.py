from fractions import Fraction as F
from math import isqrt
S = 10**100

def root(x):
    if type(x) not in (F, int):
        raise TypeError("Use exact rational input")
    x = F(x)
    if x < 0 or type(S) is not int or S < 1:
        raise ValueError("Invalid radicand or scale")
    m = isqrt(x.numerator*S*S//x.denominator)
    return F(m,S), F(m+1,S)

def bounds(n, steps):
    if type(n) is not int or n not in (2,3):
        raise ValueError("Invalid polygon")
    if type(steps) is not int or steps < 1:
        raise ValueError("Invalid step count")
    a = b = F(1,2) if n==3 else F(0)
    for _ in range(steps):
        a,b = root((1+a)/2)[0], root((1+b)/2)[1]
        n *= 2
    if not 0 < a <= b < 1:
        raise ValueError("Insufficient scale")
    s,t = root(1-b*b)[0], root(1-a*a)[1]
    if not 0 < s <= t:
        raise ValueError("Insufficient scale")
    return n, n*s, n*t/a

n,L,U = bounds(3,28)
k = 62831853071795865
if not F(2*k-1,2*10**16)<2*L<2*U<F(2*k+1,2*10**16):
    raise ValueError("Rounding not certified")
