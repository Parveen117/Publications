"""Exact kernel, adaptive arithmetic and H201 selector controls; no gravity ODE replay."""
import argparse
import json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter

counts=Counter()
def ck(v,k):
    if not v: raise ArithmeticError(k)
    counts[k]+=1

def K(h,x):
    if x>h: return F(0)
    if x<=h/2: return x/2-3*x*x/(4*h)
    return (h-x)**2/(4*h)

def integral(poly,a,b):
    return sum(c*(b**(i+1)-a**(i+1))/F(i+1) for i,c in enumerate(poly))
def pmul(a,b):
    o=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): o[i+j]+=x*y
    return o
def kint(h,g):
    return (integral(pmul([F(0),F(1,2),-F(3,4)/h],g),F(0),h/2)
          + integral(pmul([h/4,-F(1,2),F(1,4)/h],g),h/2,h))

def replay():
    m,M=F(19,10),F(153,16)
    A,B=F(21),M/24
    ck(B==F(51,128) and m/24==F(19,240),"source_constants")
    ck(F(144,7)+F(8,49)<21,"noise_constant")
    for j in range(10):
        h=F(1,16*2**j)
        ck(kint(h,[F(1)])==h*h/24,"kernel_mass")
        ck(kint(h,[F(1)])-kint(h/2,[F(1)])==h*h/32,"kernel_increment_mass")
        for i in range(65):
            x=h*F(i,64)
            ck(K(h,x)>=0 and K(h,x)>=K(h/2,x)>=0,"kernel_positivity")
        for p in (F(7,8),F(1),F(5,4)):
            for f0 in (F(1,2),F(1),F(19,10)):
                for g0 in (F(2),F(3),F(5)):
                    for g1 in (F(-1),F(0),F(1)):
                        # Exact manufactured polynomials with p'=-F/2,
                        # F'(B-x)=g0+g1*x; not additional gravity solutions.
                        def shape(x):
                            return -p*x-f0*x*x/4+g0*x**3/12+g1*x**4/48
                        def d(x): return -shape(x)/x
                        def a(x): return shape(x/2)-shape(x)/2
                        def e(x): return 2*d(x/2)-d(x)
                        ck(d(h)-d(h/2)==2*a(h)/h,"first_dyadic_return")
                        ck(e(h)-p==kint(h,[g0,g1]),"exact_tidal_kernel")
                        ck(e(h)-e(h/2)==kint(h,[g0,g1])-kint(h/2,[g0,g1]),"exact_curvature_increment")
                        ck(m*h*h/32<=e(h)-e(h/2)<=M*h*h/32,"increment_bounds")
                        ck(e(h)-M*h*h/24<=p<=e(h)-m*h*h/24,"endpoint_enclosure")
        # Choose eps with exact continuous optimizer h or 3h/2.
        for hstar in (h, h*F(3,2)):
            eps=B*hstar**4/A
            pick=h
            ck(hstar/2<pick<=hstar,"dyadic_choice")
            bound=A*eps/pick**2+B*pick**2
            ck(bound**2<=25*A*B*eps,"adaptive_noise_bound")

    for t in [F(i,j) for i in range(1,12) for j in range(1,8)]:
        x=t*t; y=1/(4*x); J=x+y; d=(x-y)/J
        ck(x*y==F(1,4) and J>=1,"actual_H201_focus_product")
        ck(J*J*(1-d*d)==1,"balanced_mark_identity")
        ck(x==J*(1+d)/2 and y==J*(1-d)/2,"marked_inverse")
        ts=1/(2*t); xs=ts*ts; ys=1/(4*xs)
        ck(xs==y and ys==x and (xs-ys)/(xs+ys)==-d,"swap_blindness")
        eps=J-1
        ck(d*d==1-1/(1+eps)**2,"minimality_defect_relation")
    # H201 sharp family: same incoming data, same pq and corner cut norm,
    # differing focusing and third Gram jet. Marked frame a=b=1/4.
    a=b=F(1,4)
    records=[]
    for t in (F(1),F(1,2)):
        q=-1/(2*t); x=t*t; y=q*q
        corner=a*a*b*b/2*(1+(F(1,2)+t*q)**2)
        jet=a*a*b/2*(x-3)
        records.append((x,y,corner,jet,(x-y)/(x+y)))
        ck(t*q==-F(1,2) and corner==a*a*b*b/2,"H201_same_cut_minimum")
    r,s=records
    ck(r[0]+r[1]==s[0]+s[1]==F(5,4),"unsigned_cost_collision")
    ck(r[4]==F(3,5) and s[4]==-F(3,5) and r[3]!=s[3],"marked_third_jet_distinguishes")
    ck(r[4]+s[4]==0 and (r[4]**2+s[4]**2)/2==F(9,25),"AEG_one_missing_direction")
    # Strict lower bound shows a declared positive kernel cannot have
    # zero curvature tail for a nonzero subinterval.
    ck(kint(F(1,16),[m])>0,"positive_unseen_tail")
    return {"status":"PASS","total":sum(counts.values()),"counts":dict(sorted(counts.items())),
            "H201_marks":[str(r[4]),str(s[4])],"H201_same_total_focus":"5/4",
            "H201_third_gram_jets":[str(r[3]),str(s[3])],
            "scope":"Exact rational identities and manufactured polynomial tests; no new H271 physical histories, ODE replay or native gravity-law proof."}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    result=json.dumps(replay(),sort_keys=True,indent=2)+"\n"
    path=Path(__file__).with_name("SHUNYA_DYADIC_TIDAL_CERTIFICATE.json")
    if args.check:
        if result!=path.read_text(): raise ArithmeticError("certificate mismatch")
    else: path.write_text(result)
    print(result,end="")
