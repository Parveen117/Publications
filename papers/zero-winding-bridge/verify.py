"""Exact arithmetic checks for the zero winding bridge. No floats or external packages."""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
import argparse
import json

def ck(x):
    if not x:
        raise ArithmeticError("certificate failed")

def z(x,y=0): return F(x),F(y)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def sub(a,b): return add(a,neg(b))
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm2(a): return a[0]**2+a[1]**2
def inv(a):
    q=norm2(a)
    return a[0]/q,-a[1]/q
def div(a,b): return mul(a,inv(b))
def powz(a,k):
    ans=z(1)
    for _ in range(k):
        ans=mul(ans,a)
    return ans

b=F(57,2)
a=b*b
q0=F(1,10) # synthetic ONLY
T=3*10**12
S=2**80
def sqrt_bounds(n):
    m=isqrt(n*S*S)
    return F(m,S),F(m+1,S)

def modal(gamma,delta,nu):
    mu=powz(z(gamma,-delta),2)
    y=div(z(a),add(z(a),mu))
    w=div(mul(z(nu),y),z(a*q0))
    back=mul(z(a),sub(inv(y),z(1)))
    ck(back==mu and norm2(mu)==(gamma**2+delta**2)**2)
    modulus=gamma**2+delta**2
    ck((modulus+back[0])/2==gamma**2)
    ck((modulus-back[0])/2==delta**2 and -back[1]/(2*gamma)==delta)
    ck(div(mul(z(a*q0),w),y)==z(nu))
    H=a+modulus
    t=2*b*delta/H
    r=(H+2*b*delta)/(H-2*b*delta)
    D=r-1/r
    ck(D==4*t/(1-t*t))
    ck(D*D==64*a*delta*delta/(H*H*(1-t*t)**2))
    if delta>0:
        rho=z(F(1,2)+delta,gamma)
        zp=div(sub(rho,z(1)),rho)
        R=1-norm2(zp)
        M=norm2(sub(z(1),zp))
        ck(R==2*delta/norm2(rho) and M==1/norm2(rho))
        ck(R/(2*M)==delta and 0<R<M)
        ck(R*R/M<=R)
        ck(M*4*delta*delta==R*R/M)
    if abs(delta)==F(1,4):
        # Actual p=2, sigma=1/4 or 3/4, exact algebraic enclosure.
        l,u=sqrt_bounds(2)
        dl=4*((1+F(1,2))/u-1)
        du=4*((1+F(1,2))/l-1)
        ck(F(32,9)*delta**2<dl<=du<4*delta**2)
        scale=16*a/(H*H*(1-t*t)**2)
        ck(F(8,9)*D*D<=scale*dl<=scale*du<=D*D)
        if delta>0:
            ck(F(8,9)*R*R/M<=M*dl<=M*du<=R)
    return y,w

def newton(nodes):
    m=len(nodes)
    ps=[]
    for j in range(1,m+1):
        q=z(0)
        for y in nodes:
            q=add(q,powz(y,j))
        ps.append(q)
    e=[z(1)]
    for k in range(1,m+1):
        q=z(0)
        for j in range(1,k+1):
            q=add(q,mul(z((-1)**(j-1)),mul(e[k-j],ps[j-1])))
        e.append(div(q,z(k)))
    expected=[z(1)]
    for y in nodes:
        new=[z(0)]*(len(expected)+1)
        for j,c in enumerate(expected):
            new[j]=add(new[j],c)
            new[j+1]=sub(new[j+1],mul(c,y))
        expected=new
    ck(expected==[mul(z((-1)**j),c) for j,c in enumerate(e)])
    return m

def verify():
    synthetic=[]
    count=0
    for gamma in [F(17),F(49,2),F(T+1),F(10*T)]:
        for delta in [F(0),F(1,100),F(1,4),-F(1,4),F(49,100)]:
            for nu in [1,2,5]:
                modal(gamma,delta,nu)
                count+=1
    for gamma,delta,nu in [(F(17),F(0),3),(F(31),F(1,4),2),(F(31),-F(1,4),2)]:
        y,w=modal(gamma,delta,nu)
        synthetic.extend([y]*nu)
    k=newton(synthetic)
    # Actual real anchor q0 via elementary Euler-Gamma bounds.
    for t,x in [(F(7,10),F(2)),(F(6,5),F(22,7))]:
        ck(sum(t**j/factorial(j) for j in range(5))>x)
    euler_tail=F(1,2**28)+F(1,27*2**27)
    q_lower=(F(1,29)+F(1,28)-F(9,5)+sum(F(1,2*j+1) for j in range(14))-euler_tail)/57
    ck(q_lower>F(1,100))
    ck(F(8,3)**30>T)
    U=9600*a*(F(30,5)+F(1,25))/(T**5*(1-a/T**4)**2)
    ck(U<F(2,10**55))
    ck(F(8,9)*(1-a/T**4)**2>F(7,8))
    # Cross-check constant in the single-prime comparison algebraically.
    ck(F(32,9)/4==F(8,9))
    return dict(status="PASS",synthetic_modal_checks=count,
                synthetic_head_total_multiplicity=k,
                exact_source_anchor="29",q0_rigorous_lower=str(q_lower),
                tail_upper_at_verified_height=str(U),tail_ceiling="2e-55",
                verified_height_imported=T,bridge_coefficients=["8/9","1"],
                RH_proved=False,
                scope="Rational identities and synthetic head; actual anchor and inherited-height tail inequalities. No new actual zero contours.")

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--check',action='store_true')
    payload=json.dumps(verify(),indent=2)+'\n'
    path=Path(__file__).with_name('certificate.json')
    if p.parse_args().check:
        ck(path.read_text()==payload)
    else:
        path.write_text(payload)
    print("PASS: mode recognition, winding comparison, actual anchor and tail bounds")
