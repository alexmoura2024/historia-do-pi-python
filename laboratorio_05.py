from fractions import Fraction as F
from math import isqrt, pi, sin, tan

S = 10**12

def sqrt_bounds(x):
    if type(x) not in (F, int):
        raise TypeError("Use fracao exata")
    x = F(x)
    if x < 0 or type(S) is not int or S < 1:
        raise ValueError("Radicando ou escala invalida")
    inteiro = x.numerator * S**2 // x.denominator
    m = isqrt(inteiro)
    return F(m,S), F(m+1,S)


def archimedes_bounds():
    n = 6
    lo, hi = F(265, 153), F(1351, 780)
    if not lo*lo < 3 < hi*hi:
        raise ArithmeticError("Limites iniciais invalidos")
    for _ in range(4):
        lo = lo + sqrt_bounds(1+lo*lo)[0]
        hi = hi + sqrt_bounds(1+hi*hi)[1]
        n *= 2
    lower = n / sqrt_bounds(1+hi*hi)[1]
    upper = n / lo
    return lower, upper


def polygon_bounds(n):
    if type(n) is not int or n < 3:
        raise ValueError("n must be an integer >= 3")
    return n*sin(pi/n), n*tan(pi/n)


if __name__ == '__main__':
    low, high = archimedes_bounds()
    if not F(223, 71) < low < high < F(22, 7):
        raise ArithmeticError("Intervalo largo demais")
    print('Certificado:', float(low), float(high))
    print('Lados   Inferior     Superior     Largura')
    previous = (0, 10)
    for n in [6, 12, 24, 48, 96, 192, 384]:
        a, b = polygon_bounds(n)
        assert previous[0] < a < pi < b < previous[1]
        print(n, f'{a:.10f}', f'{b:.10f}', f'{b-a:.10f}')
        previous = a, b
    print('Todos os testes passaram.')
