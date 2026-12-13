from fractions import Fraction
from math import pi

def area_rhind(d):
    d = Fraction(d)
    if d < 0:
        raise ValueError("diametro negativo")
    lado = d - d / 9
    return lado**2

p_r = 4 * area_rhind(1)
assert p_r == Fraction(256, 81)
print("Pi aproximado:", p_r)
print("d      Rhind      Euclides     Erro %")
for d in (1, 9, 18, 90):
    area_exata = area_rhind(d)
    ar = float(area_exata)
    ae = pi * d**2 / 4
    erro = 100 * (ar / ae - 1)
    print(d, f"{ar:.6f}", f"{ae:.6f}",
          f"{erro:.6f}%")

assert area_rhind(9) == 64
assert area_rhind(18) == 256
