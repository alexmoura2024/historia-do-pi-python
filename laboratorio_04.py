from fractions import Fraction as F
from math import isqrt, pi, sin


def pell_pairs(count):
    p, q = 1, 1
    for _ in range(count):
        yield p, q
        p, q = p + 2*q, p + q


def lune_coefficient_check(a):
    # Coefficients of pi in outer semicircle and inner sector.
    a = F(a)
    return a*a/2, 2*a*a/4


if __name__ == '__main__':
    for i, (p, q) in enumerate(pell_pairs(8)):
        delta = p*p - 2*q*q
        assert delta == (-1)**(i+1)
        assert isqrt(2*q*q)**2 != 2*q*q
        print(p, q, f'{p/q:.10f}', delta)
    for a in [1, 2, 5, F(3, 2)]:
        assert lune_coefficient_check(a)[0] == lune_coefficient_check(a)[1]
    last = 0
    for n in [4, 8, 16, 32, 64, 128]:
        area = n*sin(2*pi/n)/2
        assert last < area < pi
        print(n, f'{area:.10f}', f'{pi-area:.10f}')
        last = area
    print('All checks passed.')
