from collections import Counter
from laboratorio_17 import chudnovsky, prefix

def blocks(s,k):
    if (not isinstance(s, str) or type(k) is not int
            or not 1 <= k <= len(s)):
        raise ValueError("Invalid block length")
    return Counter(s[i:i+k] for i in range(len(s)-k+1))

if __name__=='__main__':
    s=prefix(*chudnovsky(75,1000),1000)[1:]
    assert len(s)==1000
    counts=Counter(s)
    print("Contagens de 0 a 9:", [counts[str(i)] for i in range(10)])
    print("N, qui-quadrado, pares distintos")
    for n in (100,500,1000):
        c=Counter(s[:n]); expected=n/10
        chi=sum((c[str(i)]-expected)**2/expected for i in range(10))
        print(n,'chi-square',chi,'distinct pairs',len(blocks(s[:n],2)))
    assert sum(counts.values())==1000
    assert sum(blocks(s,2).values())==999
    # Uniform digits, but not normal: missing many two-digit words.
    periodic='0123456789'*100
    assert len(set(Counter(periodic).values()))==1
    assert len(blocks(periodic,2))==10
    print('Periodic control: uniform digits, only 10 distinct pairs')
