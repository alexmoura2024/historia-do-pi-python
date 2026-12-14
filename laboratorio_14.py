from fractions import Fraction as F
from math import isqrt, factorial
from laboratorio_10 import machin, decimal_cell


def ratio(k):
    if type(k) is not int or k < 0:
        raise ValueError("Invalid term index")
    r=F(26390*(k+1)+1103,26390*k+1103)
    for j in range(1,5):
        r*=F(4*k+j,k+1)
    return r/396**4


def bounds(n, digits=150):
    if type(n) is not int or n < 1 or type(digits) is not int or digits < 1:
        raise ValueError("Invalid term count or precision")
    q=F(1,10**6)
    if not F(256*25,396**4) < q:
        raise ArithmeticError("Invalid tail bound")
    t,s=F(1103),F(0)
    for k in range(n):
        s+=t
        t*=ratio(k)
    scale=10**digits
    a=isqrt(2*scale**2)
    c0,c1=F(2*a,9801*scale),F(2*(a+1),9801*scale)
    return 1/(c1*(s+t/(1-q))),1/(c0*s)


def rounded(x,d):
    if type(x) not in (F, int):
        raise TypeError("Use exact rational input")
    if type(d) is not int or d < 0 or x < 0:
        raise ValueError("Invalid rounding input")
    return (x*10**d+F(1,2))//1

if __name__=='__main__':
    for n in (1,2,3,5,10,13):
        l,u=bounds(n)
        print(n, 'width',float(u-l))
        a,b=machin(120)
        if not max(l,a) < min(u,b):
            raise ArithmeticError("Disjoint certificates")
    l,u=bounds(13)
    a,b=machin(120)
    if decimal_cell(l,u,100) != decimal_cell(a,b,100):
        raise ArithmeticError("Incompatible rounded values")
    digitos = str(rounded(l,100))
    print("Pi, 100 casas:", digitos[0]+"."+digitos[1:])
    for k in range(20):
        t=F(factorial(4*k)*(1103+26390*k),factorial(k)**4*396**(4*k))
        nxt=F(factorial(4*(k+1))*(1103+26390*(k+1)),factorial(k+1)**4*396**(4*(k+1)))
        if t*ratio(k) != nxt:
            raise ArithmeticError("Term recurrence failed")
