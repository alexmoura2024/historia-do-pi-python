from fractions import Fraction
from math import pi


def sexagesimal(inteiro, *digitos):
    if type(inteiro) is not int or inteiro < 0:
        raise ValueError("Use inteiro nao negativo")
    if any(type(d) is not int or not 0 <= d < 60 for d in digitos):
        raise ValueError('Digitos invalidos')
    return Fraction(inteiro) + sum((Fraction(d, 60**k) for k, d in enumerate(digitos, 1)), Fraction(0))


def para_sexagesimal(q):
    if type(q) not in (Fraction, int):
        raise TypeError("Use fracao exata")
    q = Fraction(q)
    if q < 0:
        raise ValueError('Use uma fracao nao negativa')
    inteiro, resto = divmod(q.numerator, q.denominator)
    digitos, vistos = [], {}
    while resto and resto not in vistos:
        vistos[resto] = len(digitos)
        d, resto = divmod(60 * resto, q.denominator)
        digitos.append(d)
    i = vistos[resto] if resto else len(digitos)
    return inteiro, tuple(digitos[:i]), tuple(digitos[i:])


coef_area = sexagesimal(0, 5)
coef_susa = sexagesimal(0, 57, 36)
q1, q2 = 1 / (4 * coef_area), 3 / coef_susa
assert q1 == 3
assert q2 == Fraction(25, 8)
assert 9 * coef_area == Fraction(3, 4)
assert sexagesimal(1, 12, 30) == Fraction(29, 24)
assert sexagesimal(0, 4, 48) == Fraction(2, 25)
assert para_sexagesimal(Fraction(1, 7)) == (0, (), (8, 34, 17))
assert para_sexagesimal(Fraction(1, 12)) == (0, (5,), ())
assert para_sexagesimal(q2) == (3, (7, 30), ())
assert 900 / (4 * q1) == 75
assert 900 / (4 * q2) == 72
for q in (q1, q2):
    erro_pi = 100 * (float(q)/pi - 1)
    erro_area = 100 * (pi/float(q) - 1)
    print(q, f'pi: {erro_pi:+.6f}%', f'area: {erro_area:+.6f}%')
print('C=30:', 900/(4*pi))
print('C=18:', 81/pi)
print('C=3:', 9/(4*pi))
print('Todos os testes passaram.')
