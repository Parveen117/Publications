"""SAAI: independent prime–Gamma Taylor intervals and exact finite controls.
No zero-location computation, certificate replay, or RH closure.
"""
from fractions import Fraction as F
from math import isqrt, factorial, comb, prod
from hashlib import sha1
from pathlib import Path
import json
G=2**224
COUNTS={}
def ck(test,label):
    if not test: raise ArithmeticError(label)
    COUNTS[label]=COUNTS.get(label,0)+1
def down(x):
    x=F(x);return F((x.numerator*G)//x.denominator,G)
def up(x):return -down(-x)
def iv(x,y=None):return down(x),up(x if y is None else y)
def add(a,b):return iv(a[0]+b[0],a[1]+b[1])
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    z=[x*y for x in a for y in b];return iv(min(z),max(z))
def scale(a,c):return mul(a,iv(c))
def div(a,b):
    if b[0]<=0<=b[1]:raise ArithmeticError("zero denominator")
    return mul(a,iv(1/b[1],1/b[0]))
def sumiv(seq):
    a=iv(0)
    for b in seq:a=add(a,b)
    return a
def power(a,k):
    z=iv(1)
    for _ in range(k):z=mul(z,a)
    return z
def logunit(x):
    ck(1<=x<=2,"log_unit")
    t=(x-1)/(x+1);p=t;v=F(0);N=80
    for j in range(N):
        v+=2*p/(2*j+1);p*=t*t
    return iv(v,v+2*p/((2*N+1)*(1-t*t)))
LOG2=logunit(F(2))
def logq(x):
    x=F(x);k=0
    if x<=0:raise ArithmeticError("log")
    while x>2:x/=2;k+=1
    while x<1:x*=2;k-=1
    return add(logunit(x),scale(LOG2,k))
def atan(x,N):
    p=x;v=F(0)
    for j in range(N):v+=(-1)**j*p/(2*j+1);p*=x*x
    e=(-1)**N*p/(2*N+1)
    return iv(min(v,v+e),max(v,v+e))
PI=sub(scale(atan(F(1,5),55),16),scale(atan(F(1,239),28),4))
LOGPI=(logq(PI[0])[0],logq(PI[1])[1])
def bernoulli(N):
    b=[F(1)]
    for n in range(1,N+1):b.append(-sum(F(comb(n+1,j))*b[j] for j in range(n))/(n+1))
    return b
P=6
B=bernoulli(2*P)
BBOUND=sum(abs(F(comb(2*P,j))*B[j]) for j in range(2*P+1))
def rising(k,n):return prod(range(k,k+n))
def gamma_terms(s,N,K):
    x=F(s,2);y=x+N
    partial=sumiv(iv(1/(x+j)) for j in range(N))
    err=BBOUND/F(2*P)/y**(2*P)
    psi=sub(sub(logq(y),iv(F(1,2)/y)),partial)
    for j in range(1,P+1):psi=sub(psi,iv(B[2*j]/(2*j)/y**(2*j)))
    psi=add(psi,iv(-err,err))
    coeff=[None,scale(psi,F(1,2))]
    for k in range(2,K+1):
        z=sumiv(iv((x+j)**(-k)) for j in range(N))
        tail=y**(1-k)/(k-1)+y**(-k)/2
        for j in range(1,P+1):
            tail+=B[2*j]*rising(k,2*j-1)/factorial(2*j)*y**(-k-2*j+1)
        err=BBOUND*rising(k,2*P-1)/factorial(2*P)*y**(-k-2*P+1)
        coeff.append(scale(add(z,iv(tail-err,tail+err)),F((-1)**k,k*2**k)))
    return coeff
def primes(M):
    return [p for p in range(2,M+1) if all(p%d for d in range(2,isqrt(p)+1))]
def logxi_coeff(s,M,N,K):
    gamma=gamma_terms(s,N,K)
    ps=primes(M);out=[None]
    terms=[]
    for p in ps:
        lp=logq(p);n=p;ell=1
        while n<=M:
            terms.append((n,lp,scale(lp,ell)))
            n*=p;ell+=1
    for k in range(1,K+1):
        # log zeta Taylor coefficient: signed prime-power terms.
        sm=sumiv(scale(mul(lp,power(ln,k-1)),F(1,n**s)) for n,lp,ln in terms)
        tail=F(1,(s-k-1)*M**(s-k-1))
        zeta=scale(add(sm,iv(0,tail)),F((-1)**k,factorial(k)))
        rat=F((-1)**(k-1),k)*(F(1,s**k)+F(1,(s-1)**k))
        c=add(add(iv(rat),gamma[k]),zeta)
        if k==1:c=sub(c,scale(LOGPI,F(1,2)))
        out.append(c)
    return out,len(ps),len(terms)
def conv(a,b,K):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(K+1)]
def moments(s,M,N,K):
    g,np,nt=logxi_coeff(s,M,N,K)
    v=[F(0)]*(K+1);coef=F(1)
    for j in range(1,K+1):
        coef*=F(j-1, j)-F(1,2*j)
        v[j]=(F(s)-F(1,2))*coef
    q=[F(1)]+[F(0)]*K
    h=[iv(0) for _ in range(K+1)]
    for k in range(1,K+1):
        q=conv(q,v,K)
        for n in range(k,K+1):h[n]=add(h[n],scale(g[k],-n*q[n]))
    ck(all(h[n][0]>0 for n in range(1,K+1)),"actual_positive_moments")
    return h,np,nt
def ldl_intervals(h,D,m=1,L=1):
    H=[[h[m*(i+j+2*L)] for j in range(D)] for i in range(D)]
    pivots=[]
    for i in range(D):
        p=H[i][i];pivots.append(p)
        if p[0]<=0:break
        for j in range(i+1,D):
            for k in range(j,D):
                H[j][k]=sub(H[j][k],div(mul(H[j][i],H[i][k]),p))
                H[k][j]=H[j][k]
    return pivots
def ser(x):return [str(a) for a in x]
def actual():
    K=20;D=10;data=[]
    for s in (39,41):
        h1,np1,nt1=moments(s,128,96,K)
        h2,np2,nt2=moments(s,256,128,K)
        h=[iv(0)]+[(max(a[0],b[0]),min(a[1],b[1])) for a,b in zip(h1[1:],h2[1:])]
        ck(all(a<=b for a,b in h),"actual_cutoff_overlap")
        piv=ldl_intervals(h,D)
        ck(len(piv)==D and all(a>0 for a,b in piv),"actual_strict_positive_hankel")
        sparse=[]
        for m in range(1,D+1):
            for L in range(1,D//m+1):
                for d in range(1,D//m-L+2):
                    pp=ldl_intervals(h,d,m,L)
                    ck(len(pp)==d and all(a>0 for a,b in pp),"actual_sparse_Lambda_positive")
                    sparse.append([m,L,d])
        a=(F(s)-F(1,2))**2
        data.append({"s":s,"a":str(a),"cutoffs":[128,256],"gamma_recurrence_terms":[96,128],
            "prime_counts":[np1,np2],"prime_power_counts":[nt1,nt2],"prime_Gamma_moments_h1_to_h20":[ser(v) for v in h[1:]],
            "positive_LDL_pivots": [ser(v) for v in piv], "certified_degree":D,"positive_sparse_Lambda_banks_m_L_D":sparse,
            "q_interval":ser(scale(h[1],1/a))})
    return data
# exact complex pairs as rational tuples
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cpow(a,k):
    v=(F(1),F(0))
    for _ in range(k):v=cmul(v,a)
    return v
def moment(bank,k):
    a=sum(n*cpow(u,k)[0] for u,n in bank)
    ck(sum(n*cpow(u,k)[1] for u,n in bank)==0,"conjugate_moments_real")
    return a
def inertia(A):
    # exact symmetric congruence, including zero diagonal 2x2 pivot.
    A=[list(r) for r in A];pos=negc=zero=0
    while A:
        n=len(A);i=next((i for i in range(n) if A[i][i]),None)
        if i is None:
            pair=next(((i,j) for i in range(n) for j in range(i+1,n) if A[i][j]),None)
            if pair is None:zero+=n;break
            i,j=pair
            # replace basis e_i by e_i+e_j, congruence produces nonzero diagonal
            for k in range(n):A[k][i]+=A[k][j]
            for k in range(n):A[i][k]+=A[j][k]
        p=A[i][i];pos+=p>0;negc+=p<0
        inds=[j for j in range(n) if j!=i]
        A=[[A[j][k]-A[j][i]*A[i][k]/p for k in inds] for j in inds]
    return pos,negc,zero
def bank_inertia(bank,D):
    h={k:moment(bank,k) for k in range(2,2*D+1)}
    return inertia([[h[i+j+2] for j in range(D)] for i in range(D)])
def controls():
    R=lambda x:((F(x),F(0)),1)
    r=F(1,10**26);g=F(1,6);mid=F(5,12);t=F(1,10**65)
    gp=g*(1+t*t)/(1-t*t);eps=g*t/(1-t*t)
    real=[R(mid-g/2),R(mid+g/2),((r,F(0)),2)]
    pair=[R(mid-gp/2),R(mid+gp/2),((r,eps),1),((r,-eps),1)]
    for k in (1,2):ck(moment(real,k)==moment(pair,k),"exact_matched_moments")
    ck(sum(n for u,n in real)==sum(n for u,n in pair),"matched_winding")
    # geometric control in folded chart, above inherited T
    a=F(5929,4);c=a*r/(r*r+eps*eps)-a;d=-a*eps/(r*r+eps*eps)
    ck(c>(3*10**12)**2 and d*d<c,"admissible_high_displacement")
    ck(bank_inertia(real,4)==(3,0,1),"real_bank_inertia")
    ck(bank_inertia(pair,4)==(3,1,0),"nonreal_bank_inertia")
    ck(bank_inertia(real,1)==bank_inertia(pair,1)==(1,0,0),"finite_positivity_blind")
    # multiplicity changes weights, not negative index (one distinct pair).
    repeated=[(u,n*3) for u,n in pair]
    ck(bank_inertia(repeated,5)==(3,1,1),"multiplicity_not_index")
    ck(bank_inertia([((r,eps),2),((r,-eps),2)],3)==(1,1,1),"pair_only_inertia")
    for D in range(1,7):
        base=[R(F(j+1,2*D+3)) for j in range(D)]
        ck(bank_inertia(base,D)==(D,0,0),"real_vandermonde")
        mixed=base+[((r,eps),1),((r,-eps),1)]
        ck(bank_inertia(mixed,D)==(D,0,0),"finite_psd_false_positive")
        ck(bank_inertia(mixed,D+2)==(D+1,1,0),"full_degree_detects_pair")
    return {"exact_same_h1_h2":True,"same_total_multiplicity":True,
            "real_inertia_D4":[3,0,1],"pair_inertia_D4":[3,1,0],
            "matched_pair_r":str(r),"matched_pair_imag":str(eps),
            "finite_PSD_controls_degrees":[1,2,3,4,5,6],
            "synthetic_only":True}
def main():
    parent=Path(__file__).resolve().parent.parent/"shunya-rank-correction-arithmetic"/"THEOREM.md"
    if parent.exists():
        b=parent.read_bytes();ck(sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()=="c8a090807bd218666aae4bcacfd1626a22604dab","parent_proof_pin")
    else:raise ArithmeticError("missing pinned parent proof")
    ck(B[2]==F(1,6) and B[12]==F(-691,2730),"bernoulli_values")
    ck(3<PI[0]<=PI[1]<4,"pi_bounds")
    data=actual();negatives=controls()
    print(json.dumps({"title":"SAAI exact rational certificate","actual":data,"negative_controls":negatives,
      "bernoulli_order":2*P,"bernoulli_polynomial_bound":str(BBOUND),"checks":sum(COUNTS.values()),"check_categories":COUNTS,
      "unknown_Z_H_negative_index":"NOT EVALUATED","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
