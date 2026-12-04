"""Capítulo 3: regra de Rhind e duplicações."""
from fractions import Fraction
from math import pi

def area_rhind(d):
    d = Fraction(d)
    if d < 0:
        raise ValueError("diametro negativo")
    return (d - d / 9)**2

p_r = Fraction(256, 81)
print("pi aproximado:", p_r, float(p_r))
for d in [1, 9, 18, 90]:
    ar = float(area_rhind(d))
    ae = pi * d**2 / 4
    print(d, f"{ar:.6f}", f"{ae:.6f}",
          f"{100*(ar/ae - 1):.6f}%")

assert area_rhind(9) == 64
assert area_rhind(18) == 256
assert 4 * area_rhind(1) == p_r


def multiplicar(a, b):
    if not isinstance(a, int) or a < 0:
        raise ValueError("a deve ser inteiro >= 0")
    total = 0
    while a:
        if a % 2 == 1:
            total += b
        a //= 2
        b *= 2
    return total

assert multiplicar(13, 8) == 104
assert multiplicar(8, 8) == 64
assert multiplicar(0, 9) == 0

# Testes adicionais do laboratório
for a in range(101):
    for b in range(-20, 21):
        assert multiplicar(a, b) == a*b
for d in range(1, 101):
    assert area_rhind(d) == Fraction(64, 81)*d*d
    assert area_rhind(3*d) == 9*area_rhind(d)
assert area_rhind(0) == 0
try:
    area_rhind(-1)
except ValueError:
    pass
else:
    raise AssertionError("diametro negativo aceito")
print("Testes adicionais: OK")
