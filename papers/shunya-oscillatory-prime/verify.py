"""SHOC: exact actual-prime square renormalization and angular controls.
No infinite-frequency extrapolation, unknown zero fitting or RH claim.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from math import factorial, comb
import importlib.util
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/"shunya-prime-cancellation"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if (blob(SOURCE/"THEOREM.md")!="5ac9830cb9778c2f68dff69b2bba3b50542b19f8"
    or blob(SOURCE/"verify.py")!="bf96be16fc86e3b449e691a2423a00ad7fd507ec"):
    raise ArithmeticError("SHPC pin mismatch")
spec=importlib.util.spec_from_file_location("shpc",SOURCE/"verify.py")
V=importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)
V.COUNT.clear()
V.I.COUNTS.clear()
iv,add,sub,mul,scale,div,sqrt,cexp=V.iv,V.add,V.sub,V.mul,V.scale,V.div,V.sqrt,V.cexp
cadd,csub,cser,inter,widen=V.cadd,V.csub,V.cser,V.inter,V.widen
ck=V.ck
Q=V.Q
ZERO=(iv(0),iv(0))
T=V.T

def integer_arithmetic():
    rows=[]
    for n in (16,32,64,128,256,512,1024,2048):
        A=iv(0);lam=iv(0);prod=1;dyadic=1
        for p in V.I.primes(n):
            lp=iv(*V.I.logq(F(p)))
            A=add(A,scale(lp,F(1,p)))
            k=p
            while k<=n:
                prod*=p**(n//k)
                lam=add(lam,scale(lp,F(1,k)))
                if k>n//2:dyadic*=p
                k*=p
        ck(prod==factorial(n),"factorial_prime_power_identity")
        ck(comb(n,n//2)%dyadic==0,"dyadic_prime_power_product_divides_binomial")
        L=iv(*V.I.logq(F(n)))
        err=sub(A,L);err_lam=sub(lam,L)
        ck(err[0]>=-5*Q and err[1]<=3*Q,"actual_Mertens_interval")
        ck(err_lam[0]>=-Q and err_lam[1]<=3*Q,"actual_von_Mangoldt_interval")
        rows.append({"N":n,"A_minus_log_N":V.ser(err),
            "sum_Lambda_over_n_minus_log_N":V.ser(err_lam)})
    return rows

def split_sum(a,b,N):
    sums=[ZERO,ZERO,ZERO];counts=[0,0,0]
    ck(a*V.I.LOG2[0]>16,"split_actual_tail_exponent")
    for p in V.I.primes(N):
        n=p;k=1;lp=iv(*V.I.logq(F(p)))
        while n<=N:
            l=iv(*V.I.logq(F(n)));l2=mul(l,l)
            z=cexp(scale(l2,-a),scale(l2,b))
            w=div(lp,sqrt(iv(n)))
            i=min(k,3)-1
            sums[i]=cadd(sums[i],(mul(w,z[0]),mul(w,z[1])))
            counts[i]+=1;n*=p;k+=1
    tail=F(1,14*N**14)
    return [tuple(widen(q,tail) for q in item) for item in sums],counts,tail

def overlap(a,b,category):
    x=tuple(inter(i,j) for i,j in zip(a,b))
    ck(all(l<=u for l,u in x),category)
    return x

def sqrt_counterterm(x,y):
    radius=sqrt(iv(x*x+y*y))
    root_pi=sqrt(iv(*V.I.PI))
    return (scale(mul(root_pi,sqrt(scale(add(radius,iv(x)),F(1,2)))),F(1,2)),
            scale(mul(root_pi,sqrt(scale(sub(radius,iv(x)),F(1,2)))),F(1,2)))

def actual():
    rows=[]
    for j in (2,3):
        x=F(1,1024);y=j*x
        a=x/(4*(x*x+y*y));b=y/(4*(x*x+y*y))
        s1,n1,tail1=split_sum(a,b,48);s2,n2,tail2=split_sum(a,b,96)
        P1,P2,P3=[overlap(u,v,"actual_split_cutoff_overlap") for u,v in zip(s1,s2)]
        full,count,tail=V.prime_sum(a,b,80)
        ck(count>0,"actual_independent_full_sum")
        Eprime=overlap(full,cadd(cadd(P1,P2),P3),"independent_full_vs_split_sum")
        C1,e1,t1=V.continuum(a,b,256);C2,e2,t2=V.continuum(a,b,512)
        C=overlap(C1,C2,"actual_continuum_partition_overlap")
        ct=sqrt_counterterm(x,y)
        R= csub(P2,ct)
        # Bound each complex magnitude by the L1 norm of its coordinate maxima.
        def norm1(z):return F(sum(max(abs(l),abs(u)) for l,u in z),Q)
        # Since |z|/x=sqrt(1+j²)>=1, the tested stronger constant bound suffices.
        ck(norm1(R)<5,"actual_square_renormalization_bound")
        ck(norm1(P3)<20,"actual_higher_power_bound")
        E=csub(Eprime,C)
        ren=cadd(csub(P1,C),ct)
        overlap(E,cadd(cadd(ren,R),P3),"actual_renormalization_identity_overlap")
        rows.append({"z":[str(x),str(y)],"a":str(a),"b":str(b),
            "split_cutoffs":[48,96],"split_counts":[n1,n2],
            "split_tails":list(map(str,(tail1,tail2))),
            "independent_full_cutoff":80,"full_count":count,"full_tail":str(tail),
            "continuum_panels":[256,512],"continuum_errors":list(map(str,(e1,e2))),
            "continuum_tails":list(map(str,(t1,t2))),"P1":cser(P1),"P2":cser(P2),
            "P_ge3":cser(P3),"C":cser(C),"half_sqrt_pi_z":cser(ct),
            "E":cser(E),"F":cser(ren),"square_residue":cser(R)})
    return rows

def controls():
    c=T*T+1;d=F(1,2);edge=F(c,d);cone=F(T)-F(1,4*T)
    # Real mark c=1 plus one artificial pair; add a dominated second pair.
    deck=[(F(1),F(0)),(F(c),d),(F(c),-d)]
    more=deck+[(F(c+1),d),(F(c+1),-d)]
    def G(k,marks):return max([F(0)]+[k*v-u for u,v in marks])
    def m(k,marks):return min(u-k*v for u,v in marks)
    ck(c>T*T and d*d<c,"synthetic_fold_admissible")
    ck(edge>cone and m(cone,deck)>0,"synthetic_same_verified_cone")
    ck(m(edge-1,deck)>0 and m(edge,deck)==0 and m(edge+1,deck)<0,
       "synthetic_exact_angular_transition")
    ck([u for u,v in deck if u-edge*v==0]==[c],"synthetic_unique_threshold_mark")
    ck(G(edge,deck)==0 and G(edge+1,deck)==d,"synthetic_threshold_vs_positive_growth")
    ck(all(u-c==1 for u,v in more[len(deck):]),"synthetic_dominated_parallel_lines")
    slopes=[F(0),cone,edge-1,edge,edge+1,2*edge]
    for k in slopes:
        ck(G(k,deck)==G(k,more),"synthetic_equal_envelopes_different_pair_counts")
    ck(edge==2*c and G(2*edge,deck)/(2*edge)==d/2,"synthetic_rational_indicator")
    return {"synthetic_only":True,"pair_c":c,"pair_d":str(d),
            "inherited_cone_slope":str(cone),"critical_slope":str(edge),
            "slopes":[str(k) for k in slopes],"G":[str(G(k,deck)) for k in slopes],
            "pair_counts":[1,2],"at_threshold":"zero exponential rate; nondecaying trace"}

def main():
    ints=integer_arithmetic();data=actual();neg=controls()
    print(json.dumps({"title":"SHOC actual prime split and angular threshold",
        "actual_integer_arithmetic":ints,"actual_complex_arithmetic":data,
        "negative_controls":neg,
        "checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
        "categories":V.COUNT,"prime_interval_categories":V.I.COUNTS,
        "actual_critical_slope":"NOT EVALUATED",
        "inherited_height_reverified":False,"RH":"OPEN"},indent=2))

if __name__=="__main__":main()
