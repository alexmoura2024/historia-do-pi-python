from random import Random
from math import sqrt

def disk(n, seed=2026):
    if type(n) is not int or n < 1:
        raise ValueError("Positive integer n required")
    rng = Random(seed)
    k = 0
    for _ in range(n):
        x, y = rng.random(), rng.random()
        k += x*x + y*y <= 1
    return k, 4*k/n

def needle(n, seed=2026):
    if type(n) is not int or n < 1:
        raise ValueError("Positive integer n required")
    rng = Random(seed)
    k = 0
    for _ in range(n):
        for _attempt in range(1000):
            x = 2*rng.random()-1
            y = 2*rng.random()-1
            r2 = x*x + y*y
            if 0 < r2 <= 1:
                break
        else:
            raise RuntimeError("Rejection sampling limit")
        k += rng.random() <= abs(y)/sqrt(r2)
    return k, 2*n/k if k else None

print("N, (disco: contagem, pi), (agulha: contagem, pi)")
for n in (1000, 10000, 100000):
    print(n, disk(n), needle(n))
