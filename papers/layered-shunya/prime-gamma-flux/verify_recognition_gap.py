"""Exact rational and outward-rounded integer checks. No floats or external packages."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import argparse
import json

def ck(v):
    if not v:
        raise ArithmeticError("recognition gap certificate failed")

S=2**52
def fl(q):
    return (q.numerator*S)//q.denominator
def point(q):
    q=F(q)
    return fl(q),-fl(-q)
def imul(a,b):
    x=[i*j for i in a for j in b]
    return min(x)//S,-(-max(x)//S)
def scale(a,q):
    q=F(q)
    # endpoints are integer units of 1/S
    x,y=sorted((F(a[0])*q,F(a[1])*q))
    return x.numerator//x.denominator,-(-y.numerator//y.denominator)
def ia(a,b):
    return a[0]+b[0],a[1]+b[1]
def ine(a):
    return -a[1],-a[0]
def iz(x,y=0):
    return point(x),point(y)
def ca(a,b):
    return ia(a[0],b[0]),ia(a[1],b[1])
def cm(a,b):
    return ia(imul(a[0],b[0]),ine(imul(a[1],b[1]))),ia(imul(a[0],b[1]),imul(a[1],b[0]))
def cs(a,q):
    return scale(a[0],q),scale(a[1],q)
def expand(a,n):
    return tuple((x-n,y+n) for x,y in a)
def log_unit(a):
    t=(a-1)/(a+1)
    m=24
    l=2*sum((t**(2*j+1)/F(2*j+1) for j in range(m)),F(0))
    e=2*t**(2*m+1)/((2*m+1)*(1-t*t))
    return fl(l),-fl(-(l+e))
def logs(N):
    log2=log_unit(F(2))
    def direct(n):
        k=n.bit_length()-1
        return ia(log_unit(F(n,2**k)),scale(log2,k))
    out={1:point(0)}
    primes=[]
    for n in range(2,N+1):
        # Factor the winding step by the first divisor already recognized.
        p=next((p for p in primes if n%p==0),None)
        if p is None:
            primes.append(n)
            out[n]=direct(n)
        else:
            out[n]=ia(out[p],out[n//p])
        # Independent enclosure via binary-scale log must overlap.
        d=direct(n)
        ck(max(d[0],out[n][0])<=min(d[1],out[n][1]))
    return out

def complex_exp(a):
    # The L1 absolute bound of a/256 is <=1/2.
    a=cs(a,F(1,256))
    ck(sum(max(map(abs,x)) for x in a)<=S//2)
    t=iz(1); out=t
    for j in range(1,17):
        t=cs(cm(t,a),F(1,j))
        out=ca(out,t)
    # L1 tail <= 2 (1/2)^17/17! < 1/S.
    out=expand(out,1)
    for _ in range(8):
        out=cm(out,out)
    return out

def qmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def qadd(a,b):
    return a[0]+b[0],a[1]+b[1]
def qsub(a,b):
    return a[0]-b[0],a[1]-b[1]
def qneg(a):
    return -a[0],-a[1]
def qnorm(a):
    return a[0]**2+a[1]**2
def qinv(a):
    n=qnorm(a)
    return a[0]/n,-a[1]/n
def qscale(a,q):
    return a[0]*q,a[1]*q
def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]

def source_approx(s,ls,N=256):
    # F_N=(s-1)/s^2 sum_{n<N} n^-s + N^(1-s)/s^2
    #                      + (s-1)/(2s^2) N^-s.
    total=iz(0)
    for n in range(1,N+1):
        v=complex_exp((scale(ls[n],-s[0]),scale(ls[n],-s[1])))
        if n<N:
            total=ca(total,v)
    b=qmul(qinv(s),qinv(s))
    a=qmul(qsub(s,(F(1),F(0))),b)
    c=qadd(qscale(b,N),qscale(a,F(1,2)))
    return ca(cm(iz(*a),total),cm(iz(*c),v))

def polygon_winding(nodes,margin):
    # Points are exact rational complexes. Certify each segment stays away from 0.
    w=0
    dist=None
    for a,b in zip(nodes,nodes[1:]+nodes[:1]):
        v=qsub(b,a); vv=qnorm(v)
        p=F(0) if not vv else max(F(0),min(F(1),-dot(a,v)/vv))
        d=qnorm(qadd(a,qscale(v,p)))
        ck(d>margin*margin)
        dist=d if dist is None else min(dist,d)
        if a[1]<=0<b[1] or b[1]<=0<a[1]:
            crossing=a[0]+(b[0]-a[0])*(-a[1])/(b[1]-a[1])
            ck(crossing!=0)
            if crossing>0:
                w+=1 if b[1]>a[1] else -1
    return w,dist

def rectangle(x0,x1,y0,y1):
    corners=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    nodes=[]
    for a,b in zip(corners,corners[1:]+corners[:1]):
        d=qsub(b,a)
        L=max(map(abs,d))
        m=(100*L.numerator+L.denominator-1)//L.denominator
        ck(m>0 and L/m<=F(1,100))
        nodes.extend(qadd(a,qscale(d,F(i,m))) for i in range(m))
    return nodes

def actual_rectangles():
    # On [2/5, 1] x i[14, 57/4], |s|>=14 and |s+-1|<=16.
    ck(1+F(1,14)<=F(15,14))
    ck(4+F(57,4)**2<16**2 and F(14)**2<=F(14)**2+F(2,5)**2)
    sigma=F(2,5)
    M2=2/F(14)**3*(1+1/sigma)+2/F(14)**2/sigma**2+F(15,14)*2/sigma**3
    ck(M2<36)
    # 256^(-7/5)<1/2048 follows from 56>55.
    ck(8*7>11*5)
    tail=F(16**2,8*14)/(1+sigma)/2048
    ck(tail<F(1,1000))
    ck(F(2,2**17*factorial(17))<F(1,S))
    ls=logs(256)
    # Compare actual F along contour with piecewise-linear rational approximants.
    err=F(1,1000)+F(36,8*10000)+F(1,10**8)
    output=[]
    for name,box,expected in [
        ("first_zero_symmetric_head",(F(2,5),F(3,5),F(14),F(57,4)),1),
        ("right_of_first_zero",(F(3,4),F(4,5),F(141,10),F(283,20)),0),
    ]:
        nodes=rectangle(*box)
        center=[]
        width=0
        for s in nodes:
            enclosure=source_approx(s,ls)
            width=max(width,sum(y-x for x,y in enclosure))
            center.append(tuple(F(x+y,2*S) for x,y in enclosure))
        ck(F(width,S)<F(1,10**8))
        w,d=polygon_winding(center,err)
        ck(w==expected)
        output.append(dict(name=name,box=list(map(str,box)),sample_count=len(nodes),
                           winding=w,polyline_margin_squared=str(d),
                           uniform_error=str(err),max_width_units=width))
    return output

def radial_energy(rs,root_abs_squared):
    val=F(1); n=0
    for z2,k in root_abs_squared:
        if z2<rs**2:
            val*=(rs**2/z2)**k
            n+=k
    return val,n

def gap_checks():
    controls=0
    # Synthetic zero radii, with actual integer multiplicities. Ratio
    # between radii with no new hits is exactly (r2/r1)^(2N).
    roots=[(F(9,25),2),(F(81,100),3)]
    for r,s in [(F(1,2),F(11,20)),(F(7,10),F(4,5)),(F(19,20),F(99,100))]:
        A,n=radial_energy(r,roots);B,m=radial_energy(s,roots)
        ck(n==m and B/A==(s/r)**(2*n));controls+=1
    A,n=radial_energy(F(2,3),roots);B,m=radial_energy(F(19,20),roots)
    ck(m>n and B/A>(F(19,20)/F(2,3))**(2*n));controls+=1
    # A synthetic off-line mode at arbitrary height. Moving anchor
    # magnifies its Blaschke cost independently of both height and delta.
    q0=F(1,10);b0=F(57,2);a=b0*b0
    for Ht in [10**6,3*10**12+1,10**20,10**40]:
        for delta in [F(1,4),F(1,10**10),F(1,10**30)]:
            # Pointwise E2 upper bound for the reflected positive-height pair.
            H=a+Ht**2+delta**2
            t=2*b0*delta/H
            U=2/q0/Ht**2*64*a*delta**2/(H**2*(1-t*t)**2)
            ck(U>0 and U< F(1,10**25))
            for j in [2,3,11,101]:
                # b=(1+1/j)delta and t=gamma -> |z|=1/(2j+1).
                b=(1+F(1,j))*delta
                z2=((b-delta)/(b+delta))**2
                ck(z2==F(1,(2*j+1)**2))
                ck(1/z2-1>=8)
                controls+=1
    return controls

def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true')
    out=dict(status="PASS",integer_gap_controls=gap_checks(),
             actual_arithmetic_contour_certificates=actual_rectangles(),
             fixed_point_scale=S,source_cutoff=256,
             scope="Actual Euler-Maclaurin contour counts near height 14; synthetic moving-origin gap controls. No new high zero verification or proof of RH.",
             RH_proved=False)
    data=json.dumps(out,indent=2)+'\n'
    path=Path(__file__).with_name("RECOGNITION_GAP_CERTIFICATE.json")
    if p.parse_args().check:
        ck(path.read_text()==data)
    else:
        path.write_text(data)
    print("PASS: exact radial integer gap, moving origins, and actual Euler contour counts")

if __name__=='__main__': main()
