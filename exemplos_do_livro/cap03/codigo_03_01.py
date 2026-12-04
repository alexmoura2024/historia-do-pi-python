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
