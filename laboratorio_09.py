from fractions import Fraction as F
from laboratorio_08 import bounds, rounded_interval

# Rational Wallis bounds: 2P_N < pi < 2P_N*(2N+1)/(2N)
def wallis(N):
    if type(N) is not int or N < 1:
        raise ValueError("Invalid term count")
    p=F(1)
    for k in range(1,N+1):
        p*=F(4*k*k,4*k*k-1)
    return 2*p,2*p*F(2*N+1,2*N)

if __name__=='__main__':
    n,l,u=bounds(2,61)
    if n != 2**62:
        raise ValueError("Unexpected polygon")
    k=rounded_interval(l,u,35)
    if k != 314159265358979323846264338327950288:
        raise ValueError("Unexpected rounded value")
    print('Van Ceulen, rounded 35:', k)
    print('width',float(u-l))
    for N in (1,5,10,100,1000):
        a,b=wallis(N)
        if not a<l<u<b:
            raise ValueError("Inconsistent bounds")
        print(N,float(a),float(b),float(b-a))
    # Viete reciprocal partial product = inscribed lower bound
    for N in (1,4,8,16,32):
        _,a,b=bounds(2,N)
        if not a<l<u<b:
            raise ValueError("Inconsistent bounds")
        print('Viete',N,float(b-a))
    print('All checks passed.')
