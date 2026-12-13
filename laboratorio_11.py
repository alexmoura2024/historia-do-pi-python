from fractions import Fraction as F
from laboratorio_10 import machin
from math import factorial


def basel(n):
    if type(n) is not int or n < 1:
        raise ValueError("Numero de termos invalido")
    s = F(0)
    for k in range(1, n+1):
        s += F(1, k*k)
    inferior = s + F(1, n+1)
    superior = s + F(1, n)
    return inferior, superior


def exp_i(n,x):
    if type(n) is not int or n < 1 or type(x) not in (F, int):
        raise ValueError("Use x exato e n positivo")
    x = F(x)
    if not 0 <= x < n+1:
        raise ValueError("Dominio da cota da cauda invalido")
    # partial exponential series at i*x, exact real/imaginary parts
    a=b=F(0)
    for k in range(n):
        t=x**k/factorial(k)
        if k%2==0:
            a+=(-1)**(k//2)*t
        else:
            b+=(-1)**(k//2)*t
    err=x**n/factorial(n)/(1-x/F(n+1))
    return a,b,err

if __name__=='__main__':
    l,u=machin(40)
    print('Termos   Inferior   Superior   Largura')
    for n in (10,100,1000):
        a,b=basel(n)
        if not a < l*l/6 < u*u/6 < b:
            raise ValueError("Limites inconsistentes")
        print(n, float(a),float(b),float(b-a))
    x=(l+u)/2
    a,b,e=exp_i(60,x)
    # Lipschitz bound |exp(ix)-exp(i*pi)| <= |x-pi|
    err=e+(u-l)/2
    if (a+1)**2+b*b >= err**2:
        raise ValueError("Certificacao complexa falhou")
    print('Raio certificado de erro:', float(err))
    if err >= F(1,10**50):
        raise ValueError("Precisao insuficiente")
    print('Todos os testes passaram.')
