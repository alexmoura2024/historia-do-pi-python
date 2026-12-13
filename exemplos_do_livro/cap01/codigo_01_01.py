from fractions import Fraction
from math import pi

estimativas = [Fraction(3), Fraction(25, 8),
               Fraction(256, 81), Fraction(22, 7),
               Fraction(355, 113)]

print("Fracao    Decimal       Erro abs.   Erro %")
for q in estimativas:
    valor = float(q)
    erro = abs(valor - pi)
    percentual = 100 * erro / pi
    print(f"{str(q):>7} {valor:.10f} "
          f"{erro:.3e} {percentual:.6f}%")
