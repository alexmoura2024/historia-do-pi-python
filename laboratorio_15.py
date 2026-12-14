import math
import random


def wilson(k,n,z=1.959963984540054):
    if type(k) is not int or type(n) is not int or not 0 <= k <= n or n < 1 or not math.isfinite(z) or z <= 0:
        raise ValueError("Invalid binomial inputs")
    p=k/n
    t=z/math.sqrt(n)
    t2=t*t
    if not math.isfinite(t2) or t2 == 0:
        raise ValueError("Unrepresentable Wilson scale")
    den=1+t2
    if k == 0:
        return 0.0,t2/den
    if k == n:
        return 1/den,1.0
    center=p+t2/2
    half=t*math.hypot(math.sqrt(p*(1-p)),t/2)
    # Product of roots avoids cancellation at the lower end.
    upper=center+half
    return max(0,p*(p/upper)),min(1,upper/den)


def disk(n,seed=2026):
    if type(n) is not int or n < 1:
        raise ValueError("Positive integer n required")
    rng=random.Random(seed)
    k=0
    for _ in range(n):
        x,y=rng.random(),rng.random()
        k+=x*x+y*y<=1
    a,b=wilson(k,n)
    return k,4*k/n,(4*a,4*b)


def buffon(n,seed=2026,length=1,spacing=1):
    if type(n) is not int or n < 1:
        raise ValueError("Positive integer n required")
    if not (math.isfinite(length) and math.isfinite(spacing) and 0 < length <= spacing):
        raise ValueError("Require 0 < length <= spacing")
    ratio=length/spacing
    if ratio == 0:
        raise ValueError("Unrepresentable length ratio")
    rng=random.Random(seed)
    k=0
    for _ in range(n):
        # Uniform orientation from a disk: no pi constant needed.
        for _attempt in range(1000):
            x,y=2*rng.random()-1,2*rng.random()-1
            r2=x*x+y*y
            if 0<r2<=1:
                break
        else:
            raise RuntimeError("Rejection sampling limit")
        k+=rng.random()<=ratio*abs(y)/math.sqrt(r2)
    a,b=wilson(k,n)
    c=2*ratio
    return k,c*n/k if k else math.inf,(c/b if b else math.inf,c/a if a else math.inf)


def gaussian_simpson(a=8,n=2000):
    if type(n) is not int or n < 2 or n % 2 or not math.isfinite(a) or a <= 0:
        raise ValueError("Invalid Simpson parameters")
    if not math.isfinite(2*a):
        raise ValueError("Unrepresentable integration interval")
    h=2*a/n
    if h == 0:
        raise ValueError("Unrepresentable integration step")
    f=lambda x: math.exp(-x*x)
    return h/3*(f(-a)+f(a)+sum((4 if i%2 else 2)*f(-a+i*h) for i in range(1,n)))

if __name__=='__main__':
    print("Metodo, N, (contagem, pi, intervalo)")
    for n in (1000,10000,100000):
        print('disk',n,disk(n))
        print('buffon',n,buffon(n))
    assert disk(1000)==disk(1000)
    assert buffon(1000)==buffon(1000)
    assert all(0<=disk(n)[0]<=n and 0<=buffon(n)[0]<=n for n in (100,1000))
    assert abs(gaussian_simpson()**2-math.pi)<1e-12
    print('Gaussian integral squared:',gaussian_simpson()**2)
