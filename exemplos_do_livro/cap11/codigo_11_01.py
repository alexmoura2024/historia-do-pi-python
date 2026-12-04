from fractions import Fraction as F
from laboratorio_10 import machin

def basel(n):
    if type(n) is not int or n < 1:
        raise ValueError("Invalid term count")
    s = sum((F(1,k*k) for k in range(1,n+1)),F(0))
    return s+F(1,n+1),s+F(1,n)

l,u = machin(40)
for n in (10,100,1000):
    a,b = basel(n)
    if not a < l*l/6 < u*u/6 < b:
        raise ValueError("Inconsistent bounds")
    print(n,float(a),float(b))
