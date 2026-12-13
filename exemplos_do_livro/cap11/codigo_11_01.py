from fractions import Fraction as F
from laboratorio_10 import machin

def basel(n):
    if type(n) is not int or n < 1:
        raise ValueError("Numero de termos invalido")
    s = F(0)
    for k in range(1, n+1):
        s += F(1, k*k)
    inferior = s + F(1, n+1)
    superior = s + F(1, n)
    return inferior, superior

l,u = machin(40)
print("Termos   Inferior   Superior")
for n in (10,100,1000):
    a,b = basel(n)
    if not a < l*l/6 < u*u/6 < b:
        raise ValueError("Limites inconsistentes")
    print(n,float(a),float(b))
