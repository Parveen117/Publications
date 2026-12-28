"""Exact outward integer-grid interval replay for RCS; no dependencies."""
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, argparse
from verify_relational_cut_dynamics import (mat, mul as mm, add as ma,
    sub as ms, inv as mi, tr as mt, norm, ip, scale, eye, check, counts)
S=10**110
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent/"layered-shunya"/"source_intervals.json"
PIN="efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
L=2048
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def floor(x): return x.numerator*S//x.denominator
def ceil(x): return -floor(-x)
def q(x):
    x=F(x)
    return floor(x),ceil(x)
Z=q(0); O=q(1)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    z=[x*y for x in a for y in b]
    return min(z)//S,-(-max(z)//S)
def div(a,b):
    if b[0]<=0: raise ArithmeticError("nonpositive divisor")
    return mul(a,(S*S//b[1],-(-S*S//b[0])))
def total(xs):
    out=Z
    for x in xs: out=add(out,x)
    return out
def dec(i,places=9,upper=False):
    d=10**(110-places)
    j=-(-i//d) if upper else i//d
    sign="-" if j<0 else ""
    j=abs(j)
    return f"{sign}{j//10**places}.{j%10**places:0{places}d}"
def enc(a): return [dec(a[0]),dec(a[1],upper=True)]
def ldl(H,label):
    n=len(H); D=[]; M=[[Z for _ in range(n)] for _ in range(n)]
    for i in range(n):
        p=sub(H[i][i],total(mul(mul(M[i][k],M[i][k]),D[k]) for k in range(i)))
        check(label,p[0]>0)
        D.append(p); M[i][i]=O
        for j in range(i+1,n):
            M[j][i]=div(sub(H[j][i],total(mul(mul(M[j][k],M[i][k]),D[k]) for k in range(i))),p)
    return M,D
def monic(M):
    n=len(M); P=[[Z for _ in range(n)] for _ in range(n)]
    for i in range(n):
        P[i][i]=O
        for j in range(i):
            P[i][j]=neg(total(mul(M[i][k],P[k][j]) for k in range(j,i)))
    return P
def form(p,H):
    return total(mul(mul(p[i],p[j]),H[i][j]) for i in range(len(p)) for j in range(len(p)))
def powers(diag,beta):
    n=len(diag)
    P=[[O if i==j else Z for j in range(n)] for i in range(n)]
    result=[tuple(P[i][i] for i in range(n))]
    for _ in range(L):
        # left multiply by monic Jacobi X (alternating sign conjugated)
        P=[[total([mul(diag[i],P[i][j])]+
              ([P[i-1][j]] if i else [])+
              ([mul(beta[i+1],P[i+1][j])] if i+1<n else []))
              for j in range(n)] for i in range(n)]
        result.append(tuple(P[i][i] for i in range(n)))
    return result
def source():
    check("source_pin",sha(SOURCE)==PIN)
    d=json.loads(SOURCE.read_text())
    check("source_pin",d["anchor"]=="3249/4" and len(d["moments"])==16 and d["status"]=="PASS_ILC1_INFINITE_LAYER_CUT")
    c=[(floor(F(a)),ceil(F(b))) for a,b in d["moments"]]
    check("source_pin",all(a<=b for a,b in c))
    H=[[c[i+j] for j in range(8)] for i in range(8)]
    A=[[c[i+j+1] for j in range(8)] for i in range(8)]
    for label,W in [("A",A),("B",[[sub(H[i][j],A[i][j]) for j in range(8)] for i in range(8)]),
            ("lo",[[sub(A[i][j],mul(q(F(1,10000)),H[i][j])) for j in range(8)] for i in range(8)]),
            ("hi",[[sub(mul(q(F(81,100)),H[i][j]),A[i][j]) for j in range(8)] for i in range(8)])]:
        ldl(W,"positive_source_"+label)
    M,h=ldl(H,"positive_source_H")
    pol=monic(M)
    alpha=[div(form(pol[i][:i+1],A),h[i]) for i in range(8)]
    diag=[sub(O,x) for x in alpha]
    beta=[Z]+[div(h[i],h[i-1]) for i in range(1,8)]
    for i in range(8):
        check("jacobi_diagonal",0<diag[i][0]<=diag[i][1]<S)
        if i: check("jacobi_beta",0<beta[i][0]<=beta[i][1]<S//4)
    ps=[powers(diag[:n],beta[:n]) for n in range(1,9)]
    # Coefficients exactly rational; convert to outward fixed grid for evaluation.
    coeff=[F(0),F(4)]
    for k in range(1,L):
        coeff.append(coeff[-1]*F(2*k*k,(k+1)*(2*k+1)))
    tail=q(F(484,49)-sum(coeff))
    check("series_tail",tail[0]>0)
    stiff=[]; rows=[]
    for n in range(1,8):
        old,new=ps[n-1],ps[n]
        def defect(k):
            x=sub(total(new[k][:n]),total(old[k]))
            check("nonnegative_walk_compatible",x[1]>=0)
            return max(0,x[0]),x[1]
        d2=defect(2)
        check("quadratic_beta",max(d2[0],beta[n][0])<=min(d2[1],beta[n][1]))
        partial=total(mul(q(coeff[k]),defect(k)) for k in range(1,L+1))
        lo=mul(q(F(4,3)),beta[n])[0]
        check("strict_trace_lower",partial[0]>lo)
        rem=mul(tail,total(new[L][:n]))
        trace=(partial[0],partial[1]+rem[1])
        a=div(trace,q(n)); stiff.append(a)
        check("universal_trace_bound",trace[1]<q(F(484,49))[0])
        rows.append({"depth":n,"beta":enc(beta[n]),"trace_innovation":enc(trace),"a":enc(a)})
    for x,y in zip(stiff,stiff[1:]):
        check("finite_source_stiffness_decrease",y[1]<x[0])
    adjacent=[]; pair_intervals=[]
    for n,(a,b) in enumerate(zip(stiff,stiff[1:]),1):
        # ab/(a+b) monotone, evaluate paired endpoints directly.
        low=F(a[0]*b[0],S*(a[0]+b[0]))
        hi=F(a[1]*b[1],S*(a[1]+b[1]))
        k=(floor(low),ceil(hi))
        check("positive_pair",0<k[0]<=k[1]<min(a[1],b[1]))
        check("universal_pair_bound",k[1]<q(F(484,49*(2*n+1)))[0])
        pair_intervals.append(k)
        adjacent.append({"depths":[n,n+1],"kappa":enc(k)})
    for x,y in zip(pair_intervals,pair_intervals[1:]):
        check("finite_source_coupling_decrease",y[1]<x[0])
    return rows,adjacent
def controls():
    A=mat([[3,1],[1,2]]); B=mat([[2,-1],[-1,4]])
    K=mi(ma(mi(A),mi(B)))
    check("noncommuting",mm(A,B)!=mm(B,A))
    check("parallel_sum",K==ms(A,mm(mm(A,mi(ma(A,B))),A)) and K==mt(K))
    check("parallel_sum",K==mm(mm(A,mi(ma(A,B))),B))
    for x,y,m in [(mat([[1],[2]]),mat([[3],[-1]]),mat([[0],[2]])),
                  (mat([[0],[0]]),mat([[1],[1]]),mat([[4],[-3]]))]:
        mstar=mm(mi(ma(A,B)),ma(mm(A,x),mm(B,y)))
        qf=lambda u,C:ip(u,mm(C,u))
        check("anisotropic_ledger",qf(ms(x,m),A)+qf(ms(y,m),B)==
              qf(ms(x,y),K)+qf(ms(m,mstar),ma(A,B)))
    # Both inputs share trace 4, but swapping anisotropy changes parallel sum.
    C=mat([[1,0],[0,3]]); D=mat([[3,0],[0,1]])
    avg=lambda X:sum(X[i][i] for i in range(2))/2
    check("scalarization_blindness",avg(C)==avg(D)==2)
    check("scalarization_blindness",avg(mi(ma(mi(C),mi(C))))==1)
    check("scalarization_blindness",avg(mi(ma(mi(C),mi(D))))==F(3,4))
    check("scale_nonidentifiability",mi(ma(mi(scale(3,A)),mi(scale(3,B))))==scale(3,K))
    avgA=avg(A)
    for t in [F(0),F(1),F(-1)]:
        check("isotropic_projection",norm(ms(A,scale(avgA+t,eye(2))))==
              norm(ms(A,scale(avgA,eye(2))))+2*t*t)
def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");args=p.parse_args()
    rows,pairs=source();controls()
    result={"source_sha256":sha(SOURCE),"series_order":L,"stiffness":rows,"adjacent_pair_kappa":pairs,
            "counts":counts,"total":sum(counts.values()),"scope":"archived actual source intervals; declared curvature cost, no physical calibration",
            "sha256":{x:sha(ROOT/x) for x in ("SOURCE_STIFFNESS.md",Path(__file__).name,"verify_relational_cut_dynamics.py")}}
    content=json.dumps(result,indent=2,sort_keys=True)+"\n"
    path=ROOT/"SOURCE_STIFFNESS_CERTIFICATE.json"
    if args.check:
        if path.read_text()!=content: raise SystemExit("certificate mismatch")
    else: path.write_text(content)
    print(content,end="")
if __name__=="__main__":main()
