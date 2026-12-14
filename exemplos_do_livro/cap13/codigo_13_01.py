from fractions import Fraction as F
from laboratorio_10 import machin

l, u = machin(40)
print("Fracao, sentido, erro de area, limite do lado")
for r in (F(3), F(22,7), F(355,113), F(103993,33102)):
    upper = max(abs(r-l), abs(r-u))
    if r < l:
        sign = 'menor'
    elif r > u:
        sign = 'maior'
    else:
        sign = 'indeterminado'
    print(r, sign, float(upper), float(upper/2))
erro = max(abs(F(355,113)-l), abs(F(355,113)-u))
if erro >= F(3,10**7):
    raise ArithmeticError("Area bound failed")
