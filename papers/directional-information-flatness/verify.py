"""Exact outward rational controls for DIF-T1–7."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt, comb
import hashlib, json, argparse
counts={}
def check(group, condition):
    if not condition: raise ArithmeticError(group)
    counts[group]=counts.get(group,0)+1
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

def sqrt_iv(a):
    check("sqrt_input",a[0]>=0)
    lo=isqrt(a[0]*S); hi=isqrt(a[1]*S)
    if hi*hi<a[1]*S: hi+=1
    check("sqrt_outward",lo*lo<=a[0]*S and hi*hi>=a[1]*S)
    return lo,hi

def identity(n):
    return [[O if i==j else Z for j in range(n)] for i in range(n)]

def advance(P,diag,off):
    n=len(P)
    return [[total([mul(diag[i],P[i][j])]+
              ([mul(off[i],P[i-1][j])] if i else [])+
              ([mul(off[i+1],P[i+1][j])] if i+1<n else []))
              for j in range(n)] for i in range(n)]

def matrix_times(M,v,which):
    return [sum(M[i][j][which]*v[j] for j in range(len(v))) for i in range(len(v))]

def directional():
    check("source_pin",sha(SOURCE)==PIN)
    raw=json.loads(SOURCE.read_text())
    check("source_pin",raw["anchor"]=="3249/4" and len(raw["moments"])==16 and raw["status"]=="PASS_ILC1_INFINITE_LAYER_CUT")
    c=[(floor(F(a)),ceil(F(b))) for a,b in raw["moments"]]
    check("source_pin",all(a<=b for a,b in c))
    H=[[c[i+j] for j in range(8)] for i in range(8)]
    A=[[c[i+j+1] for j in range(8)] for i in range(8)]
    for name,W in [("A",A),("B",[[sub(H[i][j],A[i][j]) for j in range(8)] for i in range(8)]),
        ("lo",[[sub(A[i][j],mul(q(F(1,10000)),H[i][j])) for j in range(8)] for i in range(8)]),
        ("hi",[[sub(mul(q(F(81,100)),H[i][j]),A[i][j]) for j in range(8)] for i in range(8)])]:
        ldl(W,"positive_source_"+name)
    M,h=ldl(H,"positive_source_H")
    pol=monic(M)
    diag=[sub(O,div(form(pol[i][:i+1],A),h[i])) for i in range(8)]
    beta=[Z]+[div(h[i],h[i-1]) for i in range(1,8)]
    off=[Z]+[sqrt_iv(beta[i]) for i in range(1,8)]
    for i in range(8):
        check("jacobi_diagonal",0<diag[i][0]<=diag[i][1]<S)
        if i: check("jacobi_beta",0<beta[i][0]<=beta[i][1]<S//4)

    ps=[identity(n) for n in range(1,9)]
    accum=[[[Z for _ in range(n)] for _ in range(n)] for n in range(1,8)]
    fk=F(4); coeff_sum=F(0)
    for k in range(1,L+1):
        coeff_sum+=fk
        coeff=q(fk)
        ps=[advance(P,diag[:n],off[:n]) for n,P in enumerate(ps,1)]
        for n in range(1,8):
            old,new=ps[n-1],ps[n]
            for i in range(n):
                for j in range(n):
                    d=sub(new[i][j],old[i][j])
                    check("nonnegative_walk_compatible",d[1]>=0)
                    d=max(0,d[0]),d[1]
                    if k==2:
                        target=beta[n] if i==j==n-1 else Z
                        check("rank_one_square",max(d[0],target[0])<=min(d[1],target[1]))
                    accum[n-1][i][j]=add(accum[n-1][i][j],mul(coeff,d))
        fk*=F(2*k*k,(k+1)*(2*k+1))
    tau=q(F(484,49)-coeff_sum)
    check("series_tail",tau[0]>0)
    rows=[]; norm_intervals=[]; mean_diagnostic=[]
    for n in range(1,8):
        M=accum[n-1]; big=ps[n]
        v=[10**20]*n
        # Deterministic positive scaling, not an averaged direction.
        for _ in range(40):
            z=matrix_times(M,v,1)
            v=[max(1,10**20*x//max(z)) for x in z]
        ray=F(sum(x*y for x,y in zip(v,matrix_times(M,v,0))),S*sum(x*x for x in v))
        rowbound=max(F(x,S*y) for x,y in zip(matrix_times(M,v,1),v))
        tail=mul(tau,(0,max(sum(big[i][j][1] for j in range(n)) for i in range(n))))[1]
        normlo=max(floor(ray),M[n-1][n-1][0])
        normhi=ceil(rowbound)+tail
        check("directional_beta_lower",normlo>mul(q(F(4,3)),beta[n])[0])
        check("directional_interval",0<normlo<=normhi<q(F(484,49))[0])
        check("universal_norm_bound",F(normhi,S)**4<=14**4*F(beta[n][0],S))
        norm_intervals.append((normlo,normhi))
        trace=total(M[i][i] for i in range(n))
        trace_tail=mul(tau,total(big[i][i] for i in range(n)))[1]
        mean=div((trace[0],trace[1]+trace_tail),q(n))
        mean_diagnostic.append(mean)
        rows.append({"mean_trace_diagnostic_only":enc(mean),"transition":[n,n+1],"beta":enc(beta[n]),"operator_norm":enc((normlo,normhi)),
                     "last_direction_lower":dec(M[n-1][n-1][0])})
    check("actual_directional_rebound",norm_intervals[6][0]>norm_intervals[5][1])
    check("actual_mean_contrast",mean_diagnostic[6][1]<mean_diagnostic[5][0])
    return rows,c

def mode(g,d,b):
    a=b*b; m=g*g+d*d; h=a+m; den=h*h-4*a*d*d
    r2=(h+2*b*d)/(h-2*b*d)
    strain=r2-1/r2
    curv2=16*a*m/den
    check("mode_strain",strain==8*b*h*d/den)
    check("curvature_strain_identity",abs(strain)==abs(d)*h/(2*b*m)*curv2)
    return strain,curv2

def source_tail(c):
    b=F(57,2); a=b*b; T=3*10**12
    check("actual_nonzero_curvature",sub(c[1],c[2])[0]>q(F(115,1000))[1])
    check("actual_nonzero_curvature",8*F(sub(c[1],c[2])[0],S)>F(92,100))
    out=[]
    for R in [T,T*10,T*100,T*1000]:
        r=F(R); f=1-a/r**4
        cb=4*b/r; db=4*b/(r*r*f)
        log_upper=R.bit_length()
        hs=64*a*(log_upper+1)/r
        trb=16*b*(log_upper+1)/(r*f)
        check("positive_tail_bounds",f>0 and cb>0 and db>0 and hs>0 and trb>0)
        if R==T: check("actual_height_strain_bound",db<F(127,10**25))
        out.append({"R":str(R),"curvature_norm_upper":str(cb),"strain_norm_upper":str(db),
                    "curvature_HS_squared_upper":str(hs),"strain_trace_norm_upper":str(trb)})
        for d in [F(-1,2),F(-1,4),F(0),F(1,4),F(1,2)]:
            for g in [r,r+1,2*r]:
                strain,curv2=mode(g,d,b)
                check("tail_norm_mode",abs(strain)<=db and curv2<=cb*cb)
    return out

def controls():
    for k in range(1,65):
        check("central_binomial_bound",4*k*comb(2*k,k)**2>=16**k)
    check("upper_constant",32<36) # (2*2^(3/2))² < 6²
    # Exact fixed Jacobi boundary: diagonal 1/2, off diagonal 1/8.
    for n in range(1,8):
        X=[[q(F(1,2)) if i==j else q(F(1,8)) if abs(i-j)==1 else Z
             for j in range(n+1)] for i in range(n+1)]
        check("positive_synthetic_jacobi",all(sum(abs(x[0]) for j,x in enumerate(row) if i!=j)<=S//4
                                               for i,row in enumerate(X)))
        y=F(1,8)**2
        check("constant_boundary_nonflat",F(4,3)*y==F(1,48))
        # Explicit second-power defect at the new edge.
        for i in range(n):
            for j in range(n):
                d=mul(X[i][n],X[n][j])
                check("constant_boundary_rank_one",d==q(y if i==j==n-1 else 0))
    flat,c2=mode(F(1),F(0),F(1))
    bad,c3=mode(F(3),F(1,4),F(1))
    check("flat_curved_mode",flat==0 and c2>0)
    check("off_line_head_obstruction",bad>0 and c3>0)
    # Direct sum of a single off-line mode and any number of line modes:
    # unresolved tail zero exactly, retained norm unchanged.
    for k in range(1,6):
        tail=[mode(F(j+4),F(0),F(1))[0] for j in range(k)]
        check("tail_vs_global",max(map(abs,tail))==0 and max([abs(bad)]+list(map(abs,tail)))==bad)
    # Positive 2x2 boundary Cauchy--Schwarz/AM-GM finite fixture.
    for d,e,x in [(F(1,3),F(1,2),F(1,4)),(F(3,4),F(1,4),F(1,5))]:
        check("trace_summability_control",x*x<=d*e and x<=(d+e)/2)

def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");args=p.parse_args()
    rows,c=directional(); tail=source_tail(c); controls()
    result={"scope":"actual archived finite source; unconditional comparison tail; conditional actual positive infinite tower",
            "order":L,"source_sha256":sha(SOURCE),"directional_innovation":rows,"tail_bounds":tail,
            "counts":counts,"total":sum(counts.values()),
            "sha256":{n:sha(ROOT/n) for n in ("THEOREM.md","verify.py")}}
    out=json.dumps(result,sort_keys=True,indent=2)+"\n"; dest=ROOT/"CERTIFICATE.json"
    if args.check:
        if dest.read_text()!=out: raise SystemExit("certificate mismatch")
    else: dest.write_text(out)
    print(out,end="")
if __name__=="__main__":main()
