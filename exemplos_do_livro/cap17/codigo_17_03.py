if __name__=='__main__':
    l,u=chudnovsky(75,1000)
    a,b=machin(750)
    p=prefix(l,u,1000)
    assert p==prefix(a,b,1000)
    print("1000 casas certificadas:")
    print(p[0]+"."+p[1:51]+"..."+p[-20:])
    for n in (0,1,2,3,10,100,500):
        d=bbp(n)
        v,w=(l*16**(n+1))//1,(u*16**(n+1))//1
        assert v==w and d==v%16
        print('hex position',n+1,format(d,'X'))
