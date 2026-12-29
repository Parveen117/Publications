"""Python 3, standard library. Run with python prime_recognition.py."""
from fractions import Fraction as F
import json, hashlib
from pathlib import Path

def require(ok):
    if not ok:
        raise ArithmeticError("certificate failed")

def inverse(A):
    n=len(A)
    rows=[r+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        pivot=rows[i][i]
        require(pivot>0) # Schur pivots of symmetric input
        v=rows[i]=[x/pivot for x in rows[i]]
        for j in range(n):
            if i!=j:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],v)]
    return [r[n:] for r in rows]

def lower(A):
    # Exact lower bound using inverse infinity norm
    return 1/max(sum(map(abs,r)) for r in inverse(A))

def floor2(x):
    require(x>0)
    k=x.numerator.bit_length()-x.denominator.bit_length()
    return k-int(F(2)**k>x)

def verify():
    raw=(Path(__file__).resolve().parents[1] / "layered-shunya" / "source_intervals.json").read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    require(digest=='efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d')
    obj=json.loads(raw)
    require(F(obj['anchor'])==F(3249,4))
    iv=[tuple(map(F,p)) for p in obj['moments']]
    require(len(iv)==16 and all(l<=u for l,u in iv))
    c=[(l+u)/2 for l,u in iv]
    rad=max((u-l)/2 for l,u in iv)
    banks=[]
    for m in range(1,9):
        X=9
        # q0-normalized cut uses the full q0 for analysis, same signs without normalization
        eps=F(2**(2*m-1),7*X**18)
        for label,seq,factor in [('y',c[1:],1),('1-y',[x-y for x,y in zip(c,c[1:])],2)]:
            A=[[seq[i+j] for j in range(m)] for i in range(m)]
            base=lower(A)-m*factor*rad
            margin=base-m*factor*eps
            require(margin>0)
            banks.append([m,label,floor2(base),floor2(margin)])
    # Divisibility coverage with the smaller equivalent prime-power window
    M=1
    from math import gcd
    for x in range(1,257):
        M=M*x//gcd(M,x)
        require(all(M%j==0 for j in range(1,x+1)))
    require(M%257!=0)
    # Synthetic separation: nonreal conjugate pair has negative centered-square reading
    a,b=F(1,2),F(1,8)
    moments=[F(1),a,a*a-b*b]
    require(moments[2]-2*a*moments[1]+a*a*moments[0]==-F(1,64))
    # Exact reciprocal energy and a retained direction despite series softening
    for j in range(1,101):
        require(F(1,j+2)-2*F(1,j+1)+F(1,j)==F(2,j*(j+1)*(j+2)))
        require(sum((F(1,j)**2 for _ in range(j)),F(0))==F(1,j))
    T=3*10**12
    a=F(3249,4)
    op=F(114,T*T)/(1-a/T**4)
    require(op<F(127,10**25))
    return dict(status='PASS_FINITE_ONLY',source_sha256=digest,source_ref=obj['ref'],
        inputs='Imported full-source intervals, q0>1/100, inherited verified height. No independent zero or interval computation.',
        columns=['dimension','weight','full_lower_power_of_two','X9_lower_power_of_two'],
        banks=banks,cut='all prime powers <=9 or larger covered downsets; full q0 normalization',
        strain_norm_upper=str(op),RH_proved=False)

def innovation():
    b=F(57,2)
    a=b*b
    R=F(4,3)
    T=3*10**12
    require(F(1,2)+b/2==F(59,4))
    require(100/(13*b)<F(1,3))
    require((1+R)/(3*(R*R-1))==1 and R**12<32)
    require(F(13)-F(16*5,12)==F(19,3))
    require(F(8,3)**30>T and 6<T and 2*a<T*T)
    require((1+F(1,4))/(1-F(1,4))**3==F(80,27)<4)
    bound=12800*a*a*(F(30,7)+F(1,49))/T**7
    require(bound<F(17,10**78))
    # log n >= 1/2. Determinant polynomial coefficients, ascending.
    det=[F(3,8)-F(1,4),F(3,8)-F(1,2),F(1,8)-F(1,4)]
    require(det==[F(1,8),-F(1,8),-F(1,8)])
    require(sum(v*(b/2)**i for i,v in enumerate(det))<0)
    count=0
    for A in [F(1,2),F(1),F(5,3)]:
        for B in [F(-1,3),F(0),F(1,3)]:
            for r in range(-3,4):
                for s in range(-3,4):
                    q=A*(r*r-s*s)-2*B*r*s
                    require(q==A*(r-B*s/A)**2-(A*A+B*B)*s*s/A)
                    count+=1
    # Unique prime-power activations in the first cut
    from math import gcd
    M=1
    events=[]
    for n in range(2,10):
        ratio=n//gcd(M,n)
        if ratio>1:
            events.append([n,ratio])
        M*=ratio
    require(events==[[2,2],[3,3],[4,2],[5,5],[7,7],[8,2],[9,3]] and M==2520)
    return dict(activation=events,square_controls=count,tail_upper=str(bound),
                exponent='-19/3',zero_limit_established=False)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    payload=json.dumps(dict(verify(),innovation=innovation()),indent=2)+'\n'
    path=Path(__file__).with_name('certificate.json')
    if args.check:
        require(path.read_text()==payload)
    else:
        path.write_text(payload)
    print('PASS finite banks, prime cuts and arithmetic constants. RH remains open.')
