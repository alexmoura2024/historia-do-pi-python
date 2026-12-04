from fractions import Fraction
from math import pi

estimativas = [Fraction(3), Fraction(25, 8), Fraction(256, 81), Fraction(22, 7), Fraction(355, 113)]
for q in estimativas:
    erro = abs(float(q)-pi)
    print(f'{str(q):>7} {float(q):.10f} {erro:.3e} {100*erro/pi:.6f}%')
melhor = min((Fraction(round(b*pi),b) for b in range(1,101)), key=lambda q: abs(float(q)-pi))
print('Melhor ate denominador 100:', melhor, abs(float(melhor)-pi))
assert melhor == Fraction(311,99)
assert Fraction(223,71) < pi < Fraction(22,7)
print('Intervalo de medida:', 31.35/10.05, 31.45/9.95)
