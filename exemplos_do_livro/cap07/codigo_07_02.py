from fractions import Fraction as F
L,U = pi_bounds(30)
print("Termos   Estimativa   Cota (aprox.)")
for n in [5,10,20,50]:
    p = partial(n,1)
    c = [F(0), F(1,4*n), F(n,4*n*n+1),
         F(n*n+1,4*n**3+5*n)]
    for a in c:
        v = 4*(p+(-1)**n*a)
        error = max(abs(v-L),abs(v-U))
        print(n, float(v), float(error))
