from fractions import Fraction as F

def wallis(N):
    if type(N) is not int or N < 1:
        raise ValueError("Numero de termos invalido")
    p = F(1)
    for k in range(1,N+1):
        fator = F(4*k*k, 4*k*k-1)
        p *= fator
    inferior = 2*p
    superior = inferior * F(2*N+1, 2*N)
    return inferior, superior

print("Fatores   Inferior   Superior   Largura")
for N in (1,5,10,100,1000):
    L, U = wallis(N)
    print(N, float(L), float(U), float(U-L))
