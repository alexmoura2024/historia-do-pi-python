from fractions import Fraction as F
from math import isqrt

def partial(n, b):
    if type(n) is not int or n < 1 or type(b) is not int or b < 1:
        raise ValueError("Numero de termos ou base invalida")
    total = F(0)
    for k in range(n):
        termo = F((-1)**k, (2*k+1)*b**k)
        total += termo
    return total

def interval(n,b):
    return sorted((partial(n,b),partial(n+1,b)))

def pi_bounds(n):
    s=10**30
    r=isqrt(12*s*s)
    lo,hi=interval(n,3)
    return F(r,s)*lo,F(r+1,s)*hi

def correction(n):
    if type(n) is not int or n < 1:
        raise ValueError("Numero de termos invalido")
    return (F(1,4*n),F(n,4*n*n+1),F(n*n+1,4*n**3+5*n))

if __name__=='__main__':
    L,U=pi_bounds(30)
    assert F(314159265358979,10**14)<L<U<F(314159265358980,10**14)
    l23,u23=pi_bounds(23)
    target=F(314159265359,10**11)
    half=F(1,2*10**11)
    assert target-half<l23<u23<target+half
    print("Termos   Cotas de erro (aprox.)")
    for n in [1,2,5,10,20,50]:
        p=partial(n,1)
        estimates=[4*p]+[4*(p+(-1)**n*c) for c in correction(n)]
        errors=[max(abs(x-L),abs(x-U)) for x in estimates]
        assert all(a>b for a,b in zip(errors,errors[1:]))
        print(n,*(f'{float(e):.3e}' for e in errors))
    print("Termos   Ponto medio   Largura")
    for n in [5,10,15,21,30]:
        lo,hi=pi_bounds(n)
        print(n,f'{float((lo+hi)/2):.15f}',f'{float(hi-lo):.3e}')
    print('Todos os testes passaram.')
