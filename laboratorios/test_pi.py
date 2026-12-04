from pi_algoritmos import *
import json, hashlib, platform, sys
from pathlib import Path
import mpmath as mp
checks=[]
def check(name, condition):
    assert condition,name
    checks.append(name)

check('bound ratio < 1', F(6**6,C**3)*F(A+B,A)<1)
s,lo,hi,n=decimal_text(1000)
check('1000 casas certificadas', (lo*10**1000).__floor__()==(hi*10**1000).__floor__())
with mp.workdps(1100):
    check('comparacao independente mpmath', str(mp.pi)[:1002]==s)
for d in [0,1,2,5,10,50,100,500,1000]:
    x,l,h,_=certified_digits(d)
    check(f'intervalo decimal {d}', l<h and (l*10**d).__floor__()==(h*10**d).__floor__()==x)
for count in [1,2,3,5,10,30,75]:
    t=F(0); term=F(A)
    from math import factorial
    for k in range(count):
        t+=F((-1)**k*factorial(6*k)*(A+B*k),factorial(3*k)*factorial(k)**3*C**(3*k))
    p,q,v=binary_split(0,count)
    check(f'divisao binaria {count}', F(v,q)==t)
hexstr=hex(certified_digits(1025,16)[0])[2:]
for i in list(range(64))+[99,255,511,999,1023]:
    check(f'BBP indice {i}', bbp_digit(i)==int(hexstr[i+1],16))
with mp.workdps(120):
    vals=gauss_legendre(7,120)
    errors=[abs(v-mp.pi) for v in vals]
    check('Gauss Legendre erro decrescente ate iteracao 6',all(errors[i]>errors[i+1] for i in range(5)))
    check('Gauss Legendre erro iteracao 5 < 1e-80',errors[4]<mp.mpf('1e-80'))
    agm_errors=[mp.nstr(e,8) for e in errors]
counts=frequency(s[2:]); pairs=frequency(s[2:],2)
check('1000 digitos sem parte inteira',sum(counts.values())==1000)
check('999 pares sobrepostos',sum(pairs.values())==999)
check('frequencias exemplo',frequency('00101',2)==Counter({'01':2,'00':1,'10':1}))
check('truncamento x arredondamento',certified_digits(3)[0]==3141)
for f,args in [(certified_digits,(-1,)),(bbp_digit,(-1,)),(frequency,('1',2)),(chudnovsky_interval,(0,1)),(binary_split,(1,1))]:
    try: f(*args)
    except ValueError: check(f'entrada invalida {f.__name__}',True)
    else: raise AssertionError(f.__name__)
result={'testes_passaram':len(checks),'testes':checks,'python':platform.python_version(),'mpmath':mp.__version__,'casas_decimais':1000,'termos_chudnovsky':n,'sha256_decimal':hashlib.sha256(s.encode()).hexdigest(),'largura_intervalo_aprox':float(hi-lo),'frequencias':dict(sorted(counts.items())),'pares_distintos':len(pairs),'qui_quadrado_descritivo':sum((counts.get(str(i),0)-100)**2/100 for i in range(10)),'erros_agm':agm_errors,'bbp_posicao_1000':format(bbp_digit(999),'X')}
# float underflows at ~1000 digits; record exact interval width as rational scientific order instead.
w=hi-lo; result.pop('largura_intervalo_aprox'); result['ordem_largura_intervalo_aprox']=len(str(w.numerator))-len(str(w.denominator))
root=Path(__file__).resolve().parents[1]/'resultados';root.mkdir(exist_ok=True)
(root/'testes.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
(root/'pi_1000.txt').write_text(s+'\n')
(root/'certificado_1000.json').write_text(json.dumps({'lo_num':str(lo.numerator),'lo_den':str(lo.denominator),'hi_num':str(hi.numerator),'hi_den':str(hi.denominator),'n':n,'d':1000},indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='testes'},indent=2,ensure_ascii=False))
