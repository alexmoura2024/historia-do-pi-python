from math import pi
from fractions import Fraction

estimativas = [Fraction(3), Fraction(25, 8),
               Fraction(256, 81), Fraction(22, 7),
               Fraction(355, 113)]
for q in estimativas:
    erro = abs(float(q) - pi)
    print(f"{str(q):>7} {float(q):.10f} "
          f"{erro:.3e} {100*erro/pi:.6f}%")
