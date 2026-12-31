#!/usr/bin/env python3
"""JCR-1--8 exact rational controls; no actual new zero evaluations."""
from collections import Counter
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import argparse
import json

HERE=Path(__file__).resolve().parent
counts=Counter()
stats=Counter()


def check(label,test):
    if not test:
        raise AssertionError(label)
    counts[label]+=1


def C(x=0,y=0):
    return F(x),F(y)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def neg(a):
    return -a[0],-a[1]


def sub(a,b):
    return add(a,neg(b))


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def scale(s,a):
    return s*a[0],s*a[1]


def conj(a):
    return a[0],-a[1]


def norm2(a):
    return a[0]**2+a[1]**2


def div(a,b):
    return scale(1/norm2(b),mul(a,conj(b)))


def power(a,n):
    out=C(1)
    for _ in range(n):
        out=mul(out,a)
    return out


def cut(mu,eta):
    return div(sub(C(eta),mu),add(C(eta),mu))


def inverse(z,eta):
    return scale(eta,div(sub(C(1),z),add(C(1),z)))


def coords(mu):
    return norm2(cut(mu,F(1))),norm2(cut(mu,F(2)))


def disc(x,y):
    return 256*x*y-(1-9*x-9*y+x*y)**2


def read_u(x,y,r):
    return (y*(1+r*r*x)-x-r*r)/(2*r*(1-y))


def mixed(points,weights,i,j):
    return sum(w*x**i*y**j for (x,y),w in zip(points,weights))


def poly_read(points,weights):
    m=lambda i,j:mixed(points,weights,i,j)
    return (-m(2,2)+18*m(2,1)+18*m(1,2)-81*m(2,0)-81*m(0,2)+92*m(1,1)
            +18*m(1,0)+18*m(0,1)-m(0,0))


def label_controls():
    mus=[C(1),C(2),C(3),C(F(75,29),F(-28,29)),C(4,3),C(4,-3),
         C(F(5,3),F(4,7)),C(F(7,100),F(-1,90)),C(1000,1)]
    for a,b in [(F(1),F(2)),(F(2),F(1)),(F(7,3),F(5,7)),(F(100),F(101)),(F(1,10),F(3))]:
        r=(b-a)/(b+a)
        for mu in mus:
            z,w=cut(mu,a),cut(mu,b)
            x,y=norm2(z),norm2(w)
            stats["rational_mode_label_pairs"]+=1
            check("JCR1.right_half_plane",mu[0]>0 and 0<=x<1 and 0<=y<1)
            check("JCR1.mobius",w==div(add(z,C(r)),add(C(1),scale(r,z))))
            u=read_u(x,y,r)
            check("JCR1.real_recovery",u==z[0])
            check("JCR1.orthogonal_square",x-u*u==z[1]*z[1])
            check("JCR1.mode_recovery",inverse(z,a)==mu and inverse(conj(z),a)==conj(mu))
            check("JCR1.conjugation_blind",norm2(cut(conj(mu),a))==x and norm2(cut(conj(mu),b))==y)
            L=y*(1+r*r*x)-x-r*r
            D=4*r*r*(1-y)**2*x-L*L
            check("JCR2.general_discriminant",D==4*r*r*(1-y)**2*z[1]**2 and D>=0)
            check("JCR2.real_mode_iff",(D==0)==(mu[1]==0))
            if (a,b)==(1,2):
                L9=9*y+x*y-9*x-1
                check("JCR2.nine_moment_polynomial",disc(x,y)==36*x*(1-y)**2-L9**2==81*D)
                check("JCR2.phase_residue",disc(x,y)==36*(1-y)**2*z[1]**2)
                check("JCR3.real_phase",6*(1-y)*u==L9)
    p,q=C(F(-1,2)),C(F(-24,50),F(7,50))
    mp,mq=inverse(p,F(1)),inverse(q,F(1))
    check("JCR1.one_cut_collision",norm2(p)==norm2(q)==F(1,4) and mp==C(3) and mq==C(F(75,29),F(-28,29)))
    for n in range(20):
        check("JCR1.one_cut_all_powers",norm2(power(p,n))==norm2(power(q,n)))
    check("JCR1.second_cut_separates",coords(mp)!=coords(mq) and disc(*coords(mp))==0 and disc(*coords(mq))>0)


def marginal_controls():
    xs=(F(1,4),F(13,50)); ys=(F(1,20),F(3,50))
    for x in xs:
        for y in ys:
            u=read_u(x,y,F(1,3)); v2=x-u*u
            check("JCR5.admitted_grid",0<x<1 and 0<y<1 and v2>0 and disc(x,y)>0)
            check("JCR5.inverse_reconstruction",y*(1+F(2,3)*u+x/9)==x+F(2,3)*u+F(1,9))
            check("JCR5.cone",4*v2<=(1-x)**2)
    p=[(xs[0],ys[0]),(xs[1],ys[1])]
    q=[(xs[0],ys[1]),(xs[1],ys[0])]
    ws=[F(1,2),F(1,2)]
    for n in range(13):
        check("JCR5.same_marginals",mixed(p,ws,n,0)==mixed(q,ws,n,0) and mixed(p,ws,0,n)==mixed(q,ws,0,n))
    d=mixed(p,ws,1,1)-mixed(q,ws,1,1)
    check("JCR5.mixed_difference",d==(xs[1]-xs[0])*(ys[1]-ys[0])/2 and d!=0)
    v1=sum(w*disc(x,y) for (x,y),w in zip(p,ws))
    v2=sum(w*disc(x,y) for (x,y),w in zip(q,ws))
    check("JCR5.discriminant_difference",v1!=v2)
    check("JCR2.mixed_polynomial",poly_read(p,ws)==v1 and poly_read(q,ws)==v2)


def orbit_controls():
    # Synthetic canonical-shaped source with rational complex nodes and
    # chosen anchor giving rational absolute weights; not actual xi zeros.
    a=F(19,4)
    mus=[C(3),C(4,3),C(4,-3),C(7)]
    magnitudes=[F(3),F(5),F(5),F(7)]
    shifted=[a+3,F(37,4),F(37,4),a+7]
    nus=[1,2,2,3]
    ws=[]
    bs=[]
    for mu,mag,sh,nu in zip(mus,magnitudes,shifted,nus):
        check("JCR4.norm_exact",norm2(mu)==mag*mag and norm2(add(C(a),mu))==sh*sh)
        w=nu*a*mag/sh**3
        b=scale(nu*a,div(mu,power(add(C(a),mu),3)))
        check("JCR4.absolute_weight",norm2(b)==w*w)
        ws.append(w)
        bs.append(b)
    W=sum(ws); wn=[w/W for w in ws]
    points=[coords(mu) for mu in mus]
    check("JCR3.conjugate_same_pair",points[1]==points[2] and ws[1]==ws[2])
    # All orbit indicators can be represented by polynomials on finite
    # exact controls; no assumed ordering of coordinates.
    orbits=sorted(set(points))
    for o in orbits:
        def kernel(p):
            k=F(1)
            for q in orbits:
                if q!=o:
                    k*=((p[0]-q[0])**2+(p[1]-q[1])**2)/((o[0]-q[0])**2+(o[1]-q[1])**2)
            return k
        check("JCR3.orbit_indicator",all(kernel(p)==int(p==o) for p in points))
        check("JCR4.orbit_mass",sum(w*kernel(p) for p,w in zip(points,wn))==sum(w for p,w in zip(points,wn) if p==o))
    z=[cut(mu,F(1)) for mu in mus]
    # Even projection and odd phase component, normalized real pairing.
    z_even=[C(v[0]) for v in z]
    z_odd=[sub(v,u) for v,u in zip(z,z_even)]
    check("JCR3.nonzero_phase",z_odd[1][1]!=0 and z_odd[2]==neg(z_odd[1]))
    check("JCR3.even_odd_pairing",sum(w*mul(conj(e),o)[0] for w,e,o in zip(wn,z_even,z_odd))==0)
    weighted_odd=[scale(6*(1-y),o) for (x,y),o in zip(points,z_odd)]
    theta=sum(w*norm2(o) for w,o in zip(wn,weighted_odd))
    check("JCR3.weighted_leakage",theta==sum(w*disc(*p) for w,p in zip(wn,points))==poly_read(points,wn))
    check("JCR3.positive_phase",theta>0)
    # Any imaginary-odd component on the nonreal orbit is obtained
    # from a real-even input via E: divide by the nonzero phase.
    for b in (F(-2),F(1,7),F(3)):
        target=[C(),C(0,b),C(0,-b),C()]
        f=[F(0),b/z_odd[1][1],b/z_odd[1][1],F(0)]
        check("JCR3.odd_range",[scale(s,o) for s,o in zip(f,z_odd)]==target)
    # Recover signed pair-summed forms from joint atom support, absolute
    # mass and recovered representative. Use rational conjugacy observers.
    for p,q in [(0,0),(1,0),(1,2),(3,2),(4,3)]:
        f=[power(div(C(a),add(C(a),mu)),p) for mu in mus]
        g=[power(div(C(a),add(C(a),mu)),q) for mu in mus]
        original=C()
        for b,u,v in zip(bs,f,g):
            original=add(original,mul(b,mul(u,v)))
        reconstructed=F(0)
        for o in orbits:
            j=points.index(o)
            orbit_mass=sum(w for k,w in zip(points,ws) if k==o)
            chi=scale(1/ws[j],bs[j])
            reconstructed+=orbit_mass*mul(chi,mul(f[j],g[j]))[0]
        check("JCR4.signed_form",original==C(reconstructed))
    for o in orbits:
        j=points.index(o)
        orbit_mass=sum(w for p,w in zip(points,ws) if p==o)
        mult=orbit_mass*shifted[j]**3/(a*magnitudes[j])
        check("JCR4.multiplicity",mult==sum(nu for p,nu in zip(points,nus) if p==o))
    # All-real control of the witness.
    real_points=[coords(C(x)) for x in (1,2,7)]
    check("JCR3.no_odd_sector",poly_read(real_points,[F(1,3)]*3)==0)


def tail_controls():
    T=3*10**12; a=F(121,2)**2
    r=F(1,2**13)
    check("JCR7.deficit_bound",8/F(99,100)<9)
    check("JCR7.phase_bound",2/F(99,100)**2<3)
    check("JCR7.coefficient",36*9**2*3**2==26244)
    check("JCR7.dyadic_factor",2*(2-r)/(1-r)**2<5)
    check("JCR7.log_bound",sum(F(3**k,factorial(k)) for k in range(9))>20 and 20**10>T)
    upper=F(131220)*a*30/T**13
    check("JCR7.actual_upper",0<upper<F(1,10**152))
    for g in (T,T+1,2*T,10*T):
        for delta in (F(0),F(1,4),F(-1,2)):
            mu=C(g*g-delta*delta,-2*g*delta)
            z=cut(mu,F(1)); y=norm2(cut(mu,F(2))); x=norm2(z)
            check("JCR7.synthetic_high_clearance",mu[0]>=F(99,100)*g*g)
            check("JCR7.synthetic_high_deficit",0<1-y<F(9,g*g))
            check("JCR7.synthetic_high_phase",abs(z[1])<F(3,g**3))
            check("JCR7.synthetic_high_witness",0<=disc(x,y)<=F(26244,g**10))
    return {"T":T,"anchor":str(a),"absolute_unnormalized_strict_upper_bound":str(upper),
            "simple_upper_bound":"10^-152","scope":"derived from pinned SII analytic count, verified-height and high-mode estimates; not a new zero evaluation or zero certificate"}


def run():
    label_controls()
    marginal_controls()
    orbit_controls()
    tail=tail_controls()
    return {"theorems":"JCR-1--8",
            "base":"51ee7f2a8872bec6b13e78c0d500b3acd4a878bf",
            "frozen_sii":"fe7fd904a964be308641d2752cb1bcdb9eb5469c",
            "arithmetic":"exact fractions.Fraction, rational complex pairs; no floats, asserts or external libraries",
            "actual_tail_bound":tail,
            "scope":"synthetic rational algebra, joint nonidentifiability controls, exact inherited actual tail-bound constants; does not evaluate the nine actual moments or settle RH",
            "statistics":dict(sorted(stats.items())),
            "checks":dict(sorted(counts.items())),"total_checks":sum(counts.values())}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    if args.write and args.check:
        parser.error("choose --write or --check")
    out=json.dumps(run(),sort_keys=True,indent=2)+"\n"
    path=HERE/"CERTIFICATE.json"
    if args.write: path.write_text(out,encoding="utf-8")
    if args.check and path.read_text(encoding="utf-8")!=out:
        raise SystemExit("frozen certificate mismatch")
    print(out,end="")
