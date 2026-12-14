from fractions import Fraction as F
from laboratorio_10 import machin


def sqrt_bounds(x, steps=100):
    if type(x) not in (F, int):
        raise TypeError("Use exact rational input")
    x = F(x)
    if x <= 0 or type(steps) is not int or steps < 1:
        raise ValueError("Invalid radicand or step count")
    l,u=F(0),max(F(1),x)
    for _ in range(steps):
        m=(l+u)/2
        if m*m <= x:
            l=m
        else:
            u=m
    if not l*l <= x <= u*u:
        raise ArithmeticError("Invalid square root bracket")
    return l,u


def area_error(r,l,u):
    if any(type(x) not in (F, int) for x in (r,l,u)):
        raise TypeError("Use exact rational input")
    r,l,u = map(F,(r,l,u))
    if r <= 0 or not 0 < l <= u:
        raise ValueError("Invalid area or interval")
    return max(F(0),l-r,r-u),max(abs(r-l),abs(r-u))

if __name__=='__main__':
    l,u=machin(40)
    print("Fracao, sentido, erro de area, erro do lado")
    pl,pu=sqrt_bounds(l)[0],sqrt_bounds(u)[1]
    for r in (F(3),F(22,7),F(355,113),F(103993,33102),F(333,106)):
        el,eu=area_error(r,l,u)
        rl,ru=sqrt_bounds(r)
        side=max(abs(rl-pu),abs(ru-pl))
        if not (el > 0 and side < eu/2):
            raise ArithmeticError("Quadrature bound failed")
        print(r,'menor' if r<l else 'maior',float(eu),float(side))
        if r==F(355,113):
            if not (eu < F(3,10**7) and side < F(8,10**8)):
                raise ArithmeticError("Quadrature precision failed")
    if not (F(333,106)<l and u-F(333,106)<F(9,100000)):
        raise ArithmeticError("Unexpected area error")
    print('All checks passed.')
