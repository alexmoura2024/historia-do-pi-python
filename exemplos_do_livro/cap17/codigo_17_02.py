def bbp(n,m=12):
    # n is zero-based; result is the next hexadecimal digit.
    if type(n) is not int or type(m) is not int or n<0 or m<1:
        raise ValueError("Invalid position or tail length")
    s=F(0)
    for j,a in ((1,4),(4,-2),(5,-1),(6,-1)):
        for k in range(n+1):
            d=8*k+j
            s+=a*F(pow(16,n-k,d),d)
        for k in range(n+1,n+m+1):
            s+=a*F(1,16**(k-n)*(8*k+j))
    e=F(8,15*16**m)
    lo,hi=(16*(s-e))//1,(16*(s+e))//1
    if lo!=hi:
        raise ValueError("Increase m")
    return lo%16
