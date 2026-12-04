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

def apothem(lo, hi):
    if any(type(v) not in (F, int) for v in (lo,hi)):
        raise TypeError("Use exact rational input")
    if not 0 < lo <= hi <= 2:
        raise ValueError("Invalid side interval")
    return root(1-hi*hi/4)[0], root(1-lo*lo/4)[1]

def area(n, lo, hi):
    if type(n) is not int or n < 3:
        raise ValueError("Invalid polygon size")
    a,b = apothem(lo,hi)
    return n*lo*a/2, n*hi*b/2

def polygons(steps):
    if type(steps) is not int or steps < 0:
        raise ValueError("Invalid step count")
    n,lo,hi = 6,F(1),F(1)
    for _ in range(steps+1):
        yield n, *area(n,lo,hi)
        a,b = apothem(lo,hi)
        lo,hi = lo/root(2+2*b)[1], hi/root(2+2*a)[0]
        n *= 2

if __name__ == '__main__':
    rows=list(polygons(13))
    for (n,al,ah),(m,bl,bh) in zip(rows,rows[1:]):
        upper=2*bh-al
        assert n*2==m and bl<upper
        if n in (6,48,96,192,768,3072,24576):
            print(n, f'{float(bl):.12f}', f'{float(upper):.12f}')
    (n,al,ah),(m,bl,bh)=rows[-2:]
    upper=2*bh-al
    if not F(31415926,10**7)<bl<upper<F(31415927,10**7):
        raise ArithmeticError("Interval too wide")
    z=F(355,113)
    assert z>F(31415927,10**7)
    err=max(abs(z-bl),abs(z-upper))
    for q in range(1,113):
        p=(bl*q).numerator//(bl*q).denominator
        for k in (p,p+1):
            r=F(k,q)
            assert min(abs(r-bl),abs(r-upper))>err and not bl<=r<=upper
    print('Certified:',m,float(bl),float(upper))
    print('All checks passed.')
