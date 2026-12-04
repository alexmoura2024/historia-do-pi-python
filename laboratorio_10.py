from fractions import Fraction as F
from math import comb


def atan_interval(x, n):
    if type(x) not in (F, int):
        raise TypeError("Use exact rational input")
    x = F(x)
    if not 0 < x <= 1 or type(n) is not int or n < 1:
        raise ValueError("Invalid argument or term count")
    s = sum(((-1)**k*x**(2*k+1)/ (2*k+1)
             for k in range(n)), F(0))
    t = (-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,s+t), max(s,s+t)


def machin(n, m=None):
    if m is None:
        m = n
    a,b = atan_interval(F(1,5), n)
    c,d = atan_interval(F(1,239), m)
    return 16*a-4*d,16*b-4*c


def newton(n):
    if type(n) is not int or n < 1:
        raise ValueError("Invalid term count")
    def t(k):
        return F(comb(2*k,k), (2*k+1)*2**(4*k+1))
    s = 6*sum((t(k) for k in range(n)), F(0))
    return s,s+8*t(n)


def decimal_cell(l,u,d):
    if type(l) not in (F, int) or type(u) not in (F, int):
        raise TypeError("Use exact rational endpoints")
    l, u = F(l), F(u)
    if type(d) is not int or d<0:
        raise ValueError("Invalid decimal precision")
    scale=10**d
    k=(l*scale+F(1,2))//1
    if not F(2*k-1,2*scale)<l<u<F(2*k+1,2*scale):
        raise ValueError("Interval crosses rounding boundary")
    return k

if __name__=='__main__':
    l,u=machin(80)
    k=decimal_cell(l,u,100)
    if decimal_cell(*machin(71,21),100) != k:
        raise ValueError("Inconsistent rounded value")
    digits=str(k)
    print('Pi rounded, 100 places:',digits[0]+'.'+digits[1:])
    for n in (1,2,5,10,20,40,80):
        a,b=machin(n)
        c,d=newton(n)
        if not (a<u and l<b and c<u and l<d):
            raise ValueError("Inconsistent intervals")
        print(n, float(b-a),float(d-c))
    if decimal_cell(*newton(40),16) != 31415926535897932:
        raise ValueError("Unexpected rounded value")
    print('All checks passed.')
