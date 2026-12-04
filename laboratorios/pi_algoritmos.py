"""RC10-R08: intervalos racionais, sem aritmetica de ponto flutuante nos certificados."""
from fractions import Fraction as F
from math import isqrt
from collections import Counter
A, B, C = 13591409, 545140134, 640320


def chudnovsky_interval(n, scale):
    """n termos; sqrt delimitada em grade 1/scale. Retorna limites racionais."""
    if n < 1 or scale < 1: raise ValueError('n e scale positivos')
    term, s = F(A), F(0)
    for k in range(n):
        s += term
        num = 1
        for j in range(1, 7): num *= 6*k+j
        den = C**3*(k+1)**3
        for j in range(1, 4): den *= 3*k+j
        term *= -F(num, den)*F(A+B*(k+1), A+B*k)
    sl, su = sorted((s, s+term))
    assert sl > 0
    r = isqrt(10005*scale**2)
    return 426880*F(r, scale)/su, 426880*F(r+1, scale)/sl


def certified_digits(d, base=10):
    """Truncamento de pi a d casas; certifica piso(base**d*pi)."""
    if d < 0 or base < 2: raise ValueError('d >= 0 e base >= 2')
    D = base**d
    # Estimativa conservadora: n inicial via tamanho decimal de D.
    n = max(1, len(str(D))//13+2)
    guard = 10**12
    while True:
        lo, hi = chudnovsky_interval(n, D*guard)
        a, b = (lo*D).__floor__(), (hi*D).__floor__()
        if a == b: return a, lo, hi, n
        n += 2
        guard *= 100


def binary_split(a,b):
    """P,Q,T para soma Chudnovsky; T/Q = soma quando a=0."""
    if not 0 <= a < b: raise ValueError('intervalo nao vazio')
    if b-a == 1:
        if a == 0: return 1,1,A
        p=(6*a-5)*(2*a-1)*(6*a-1)
        q=a**3*(C**3//24)
        return p,q,(-1)**a*p*(A+B*a)
    m=(a+b)//2
    p1,q1,t1=binary_split(a,m)
    p2,q2,t2=binary_split(m,b)
    return p1*p2,q1*q2,t1*q2+p1*t2


def bbp_interval(n, bits=128, tail=32):
    """Intervalo para 16**n*pi modulo um INTEIRO desconhecido, antes de reduzir mod 1."""
    if n < 0 or bits < 4 or tail < 1: raise ValueError('parametros invalidos')
    M=1<<bits
    lower=upper=0
    for j,c in [(1,4),(4,-2),(5,-1),(6,-1)]:
        l=u=0
        for k in range(n+1):
            den=8*k+j
            v=pow(16,n-k,den)*M
            q,r=divmod(v,den)
            l+=q; u+=q+bool(r)
        for h in range(1,tail+1):
            den=16**h*(8*(n+h)+j)
            q,r=divmod(M,den)
            l+=q; u+=q+bool(r)
        # Resto <= sum_{h>tail} 16**(-h) = 1/(15*16**tail).
        den=15*16**tail
        u+=(M+den-1)//den
        if c>0: lower+=c*l; upper+=c*u
        else: lower+=c*u; upper+=c*l
    return F(lower,M),F(upper,M)


def bbp_digit(n):
    """Indice zero: primeiro algarismo hexadecimal apos o ponto."""
    bits,tail=64,16
    while True:
        lo,hi=bbp_interval(n,bits,tail)
        a,b=(16*lo).__floor__(),(16*hi).__floor__()
        if a==b: return a%16
        bits*=2; tail*=2


def gauss_legendre(steps, dps):
    """Aproximacao numerica; nao confundir com certificacao."""
    import mpmath as mp
    with mp.workdps(dps):
        a,b,t,p=mp.mpf(1),1/mp.sqrt(2),mp.mpf(1)/4,mp.mpf(1)
        out=[]
        for _ in range(steps):
            an=(a+b)/2
            b=mp.sqrt(a*b)
            t-=p*(a-an)**2
            a=an; p*=2
            out.append((a+b)**2/(4*t))
        return out


def frequency(s, k=1, alphabet='0123456789'):
    if k<1 or len(s)<k or any(x not in alphabet for x in s):
        raise ValueError('sequencia ou k invalidos')
    return Counter(s[i:i+k] for i in range(len(s)-k+1))


def decimal_text(d):
    a,lo,hi,n=certified_digits(d)
    s=str(a).zfill(d+1)
    return s[0]+('.'+s[1:] if d else ''),lo,hi,n
