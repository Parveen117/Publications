#!/usr/bin/env python3
"""Exact rational replay of SDT. General theorems are in DIAGONAL_TANGENT.md.
Synthetic modes are not zeros of xi; T is the retained finite-height premise.
No floats or approximations in acceptance tests.
"""
from fractions import Fraction as F
from pathlib import Path
import json, hashlib, argparse

def Z(x=0,y=0): return (F(x),F(y))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,k): return (x[0]*k,x[1]*k)
def conj(x): return (x[0],-x[1])
def norm2(x): return x[0]**2+x[1]**2
def inv(x): return scale(conj(x),1/norm2(x))
def div(x,y): return mul(x,inv(y))
def real(x): return x[0]
def matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

def mode(d,gamma,b):
    w=Z(d,gamma); a=b*b; w2=mul(w,w)
    u=div(Z(a),sub(Z(a),w2))
    omega=div(add(Z(b),w),sub(Z(b),w))
    # Independently differentiate the original rational quotient.
    due=scale(div(neg(w2),mul(sub(Z(a),w2),sub(Z(a),w2))),a)
    assert due==mul(u,sub(Z(1),u))
    # (omega+omega^-1)/2 = 2u-1
    assert scale(add(omega,inv(omega)),F(1,2))==sub(scale(u,2),Z(1))
    # derivative of log omega from two causal factors.
    dg=scale(sub(inv(add(Z(b),w)),inv(sub(Z(b),w))),b/2)
    assert dg==scale(sub(omega,inv(omega)),F(-1,4))
    # tanh(log |omega|) using rational squared modulus.
    N=norm2(omega); r2=d*d+gamma*gamma
    assert (N-1)/(N+1)==2*b*d/(a+r2)
    hprime=b*d*(r2-a)/((a+r2)**2-4*a*d*d)
    assert real(dg)==hprime
    assert (N==1)==(d==0)
    return omega,hprime,u

def counterexample():
    J=lambda n:[[F(0),F(2)**n],[F(2)**(-n),F(0)]]
    swap=[[0,1],[1,0]]
    for n in range(12):
        x=J(n); xt=list(map(list,zip(*x)))
        assert matmul(x,x)==[[1,0],[0,1]]
        assert matmul(J(n+1),x)==[[2,0],[0,F(1,2)]]
        assert matmul(xt,swap)==matmul(swap,x)
        if n>0:assert x!=xt
    return 12

def envelope():
    # Strictly inside the strip; synthetic, NOT zeta zeros.
    modes=[(F(1,4),F(30)),(F(2,5),F(60)),(F(1,8),F(100))]
    lines=[(1/(2*d),(d*d+g*g)/(2*d)) for d,g in modes]
    m0,c0=lines[0];m1,c1=lines[1]
    switch=(c1-c0)/(m0-m1)
    assert F(3249,4)<switch
    assert m0>m1
    def G(a): return min(m*a+c for m,c in lines)
    def H(a): return max(2*d/(a+d*d+g*g) for d,g in modes)
    anchors=[F(3249,4),switch-1,switch,switch+1,2*switch,4*switch]
    for a in anchors:
        assert G(a)*H(a)==1
    for a,b in zip(anchors,anchors[1:]):
        assert H(a)>H(b)>0
        assert G(b)-G(a)>=b-a
    assert G(switch-1)==m0*(switch-1)+c0
    assert G(switch+1)==m1*(switch+1)+c1
    assert G(switch)==m0*switch+c0==m1*switch+c1
    # Reconstruct lines from two exact tangent samples on either side.
    recovered=[]
    for i, (a,b) in enumerate([(switch-2,switch-1),(switch+1,switch+2)]):
        m=(G(b)-G(a))/(b-a);c=G(a)-m*a
        d=1/(2*m);g2=c/m-d*d
        assert d==modes[i][0] and g2==modes[i][1]**2
        recovered.append({'slope':str(m),'intercept':str(c),'delta_abs':str(d),'gamma_squared':str(g2)})
    # Concavity: all finite successive secant slopes cannot increase.
    slopes=[(G(b)-G(a))/(b-a) for a,b in zip(anchors,anchors[1:])]
    assert all(x>=y for x,y in zip(slopes,slopes[1:]))
    return {'switch':str(switch),'recovered':recovered,'anchor_checks':len(anchors)}

def two_return():
    # One synthetic conjugate pair in the bilinear CWR weights.
    # b=29, delta=2/5, gamma=30. Omega and conjugate are dominant.
    b,d,gamma=F(29),F(2,5),F(30)
    lam,_,u=mode(d,gamma,b)
    assert norm2(lam)>1 and lam[1]!=0
    # w_mu=u/(u+conj(u)), as for the equally weighted two-atom source.
    w=scale(u,1/(2*u[0])); c=scale(w,F(1,2))
    R2=norm2(lam); alpha,eta=lam
    # For lead n, n+1, solve exactly for Re/Im of c*lambda^n.
    # max(lead^2) >= C2*|lambda|^(2n).
    C2=4*norm2(c)/(1+((1+abs(alpha))/abs(eta))**2)
    # Tail magnitude at both steps <= 2|c|*R^(-n).
    # Test squared threshold to ensure tail <= half the leading lower bound.
    N=0
    while 4*norm2(c)/R2**N>C2*R2**N/4:N+=1
    I=inv(lam); z=c; v=c
    lead=[]; full=[]
    for n in range(N+21):
        lead.append(2*real(z))
        full.append(2*real(add(z,v)))
        z=mul(z,lam);v=mul(v,I)
    for n in range(len(lead)-1):
        assert max(lead[n]**2,lead[n+1]**2)>=C2*R2**n
        if n>=N:
            assert max(full[n]**2,full[n+1]**2)>=C2*R2**n/4
    # Compare source recurrence with exact exponential sequence.
    x=sub(scale(u,2),Z(1));T0,T1=Z(1),x
    for n in range(21):
        assert 2*real(mul(w,T0))==full[n]
        T0,T1=T1,sub(scale(mul(x,T1),2),T0)
    return {'synthetic_threshold':N,'leading_window_checks':len(lead)-1,
            'full_window_checks':len(lead)-1-N,'R_squared':str(R2),'C_squared':str(C2)}

def reciprocal_reading():
    """Integer t and exact |omega|^2, no logarithm approximation."""
    checks=0
    for d in [F(0),F(1,4),F(-1,4)]:
        z,_,_=mode(d,F(30),F(29))
        ratio=norm2(z)
        for t in range(12):
            A,B=ratio**t,ratio**(-t)
            assert A*B==1
            f=A/(A+B);fr=B/(A+B)
            assert f+fr==1
            K=(A+B)/2
            assert K>=1 and ((K==1)==(d==0 or t==0))
            assert (f==F(1,2))==(d==0 or t==0)
            checks+=1
    return checks

def actual_bounds():
    T=3*10**12
    out=[]
    for s in [29,31]:
        b=F(2*s-1,2);a=b*b
        H=1/(a+T*T+F(1,4));x=b*H
        assert 0<x<1
        # atanh(x) <= x/(1-x^2) for 0<=x<1, by integral comparison.
        lambda_upper=x/(1-x*x)
        assert lambda_upper<F(35,10**25)
        assert H<F(12,10**26)
        out.append({'s':s,'H_upper':str(H),'lambda_upper':str(lambda_upper)})
    return out

def archived_returns(path):
    data=path.read_bytes()
    digest=hashlib.sha256(data).hexdigest()
    assert digest=="baf11b6ff424c54a35258dd6988e0c4f484874b4177468f5d6292edc70c97d71"
    out=[]
    for rec in json.loads(data)["records"]:
        qlo,qhi=map(F,rec["Q0"])
        assert qlo>0 and qhi>=qlo and rec["raw_wave"][0]==rec["Q0"]
        upper=max(max(abs(F(l)),abs(F(h)))/qlo for l,h in rec["raw_wave"][1:])
        bound={29:F(537,1000),31:F(523,1000)}[rec["s"]]
        assert len(rec["raw_wave"])==64 and upper<bound
        assert all(max(abs(F(l)),abs(F(h)))<bound*qlo for l,h in rec["raw_wave"][1:])
        out.append({"s":rec["s"],"nonzero_return_indices_checked":63,"strict_uniform_abs_upper":str(bound)})
    return {"extract_sha256":digest,"records":out}

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--source",type=Path,default=Path(__file__).with_name("PGF_SOURCE_EXTRACT.json"));args=ap.parse_args()
    checks=0
    for d in [F(0),F(1,4),F(-1,4),F(2,5)]:
        for gamma in [F(3),F(30),F(100)]:
            for b in [F(57,2),F(61,2),F(80)]:
                mode(d,gamma,b);checks+=1
    # Rational Pythagorean off-line mode: d=3/10, gamma=2/5,
    # b=1/2 => b^2=d^2+gamma^2. A horizontal tangent is not a diagonal.
    omega,hp,_=mode(F(3,10),F(2,5),F(1,2))
    assert hp==0 and norm2(omega)!=1
    assert mode(F(3,10),F(2,5),F(3,4))[1]!=0
    # The small synthetic anchor above just tests the local algebra.
    out={'status':'PASS_SDT_REDUCTIONS_NOT_RH','exact_mode_identity_checks':checks,
         'off_diagonal_stationary_tangent_control':True,
         'indefinite_constant_generator_checks':counterexample(),
         'reciprocal_tangent_reading_checks':reciprocal_reading(),
         'synthetic_envelope':envelope(),'synthetic_fixed_window':two_return(),
         'actual_finite_height_input':3*10**12,'actual_upper_bounds':actual_bounds(),
         'archived_actual_returns':archived_returns(args.source),
         'fresh_prime_gamma_evaluation':False,'RH_proved':False}
    outfile=Path(__file__).with_name('DIAGONAL_TANGENT_CERTIFICATE.json')
    outfile.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
