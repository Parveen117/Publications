"""Exact replay for RHS, including robust finite-jet controls."""
from fractions import Fraction as F
from pathlib import Path
import json, hashlib, argparse
counts={}
def check(name, condition):
    if not condition: raise ArithmeticError(name)
    counts[name]=counts.get(name,0)+1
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


# Complex rational arithmetic; each value is (real, imaginary).
def cx(x,y=0): return F(x),F(y)
def ca(x,y): return x[0]+y[0],x[1]+y[1]
def cn(x): return -x[0],-x[1]
def cs(x,y): return ca(x,cn(y))
def cm(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def cc(x): return x[0],-x[1]
def abs2(x): return x[0]**2+x[1]**2
def ci(x):
    n=abs2(x)
    if not n: raise ZeroDivisionError
    return x[0]/n,-x[1]/n
def cd(x,y): return cm(x,ci(y))
def cp(x,n):
    r=cx(1)
    for _ in range(n): r=cm(r,x)
    return r

B=F(57,2); A=B*B; T=3*10**12; G=2*T; DELTA=F(1,4)
ZATOM=cd(cx(A),ca(cx(A),cp(cx(G,-DELTA),2)))

def mode(g,d,b):
    a=b*b; h=a+g*g+d*d; den=h*h-4*a*d*d
    mu=cp(cx(g,-d),2); y=cd(cx(a),ca(cx(a),mu))
    v=cm(y,cs(cx(1),y)); c=cs(cm(cx(2),y),cx(1))
    check("signed_rotation",ca(cp(c,2),cm(cx(4),v))==cx(1))
    # W^2 e in native (p,q) coordinates; exact signed bilinear norm.
    p=cs(cp(c,2),cm(cx(4),v)); qnative=cm(cx(2),c)
    check("signed_two_path_conservation",ca(cp(p,2),cm(cm(cx(4),v),cp(qnative,2)))==cx(1))
    r2=(h+2*b*d)/(h-2*b*d)
    dval=r2-1/r2
    check("mode_strain",dval==8*b*h*d/den)
    budget=(r2*r2+1/(r2*r2)-2)/2
    check("two_path_budget",2*budget==dval*dval)
    check("budget_sign",budget>=0 and (budget==0)==(d==0))
    check("reciprocal_source_coordinates",abs2(y)<1 and abs2(cs(cx(1),y))<1)
    return y,dval,budget

def signed_div(a,b):
    if b[0]>0: return div(a,b)
    if b[1]<0: return div(neg(a),neg(b))
    raise ArithmeticError("zero-containing signed pivot")

def signed_ldl(H,label):
    n=len(H); D=[]; M=[[Z for _ in range(n)] for _ in range(n)]
    for i in range(n):
        pivot=sub(H[i][i],total(mul(mul(M[i][k],M[i][k]),D[k]) for k in range(i)))
        check(label,pivot[0]>0 or pivot[1]<0)
        D.append(pivot); M[i][i]=O
        for j in range(i+1,n):
            M[j][i]=signed_div(sub(H[j][i],total(mul(mul(M[j][k],M[i][k]),D[k]) for k in range(i))),pivot)
    return sum(d[1]<0 for d in D)

def residuals():
    check("source_pin",sha(SOURCE)==PIN)
    data=json.loads(SOURCE.read_text())
    check("source_pin",data["anchor"]=="3249/4" and len(data["moments"])==16 and data["status"]=="PASS_ILC1_INFINITE_LAYER_CUT")
    c=[(floor(F(x)),ceil(F(y))) for x,y in data["moments"]]
    check("source_pin",all(x<=y for x,y in c) and c[0]==O)
    tailmass=F(100,48*T*T)
    ymax=A/(A+(8*T)**2)
    tail=[(0,ceil(tailmass*ymax**j)) for j in range(16)]
    # sigma_j=2 Re(z^(j+1))/(a*q0): q0 in (1/100,1/2).
    inv_q0=(2*S,100*S)
    packet=[mul(q(2*cp(ZATOM,j+1)[0]/A),inv_q0) for j in range(16)]
    check("off_line_packet",ZATOM[1]!=0 and G>T)
    check("off_line_packet",abs2(ZATOM)<1 and abs2(cs(cx(1),ZATOM))<1)
    # |z|<=a/g² because Re(mu)>0 and |a+mu|>=g².
    check("positive_model_total_variation",4*F(100,G*G)<1)
    check("positive_model_total_variation",abs2(ZATOM)<= (A/(G*G))**2)
    cases={}
    for name,cpair in [("flat_candidate",[Z]*16),("off_line_candidate",packet)]:
        x=[sub(sub(cj,tj),pj) for cj,tj,pj in zip(c,tail,cpair)]
        check("residual_positive_mass",x[0][0]>0)
        a=[[x[i+j+1] for j in range(8)] for i in range(8)]
        b=[[sub(x[i+j],x[i+j+1]) for j in range(8)] for i in range(8)]
        ha,pa=ldl(a,name+"_A")
        hb,pb=ldl(b,name+"_B")
        # Preserve the SSFT strict contraction regime even in synthetic banks:
        # equal generalized inertia at both sides excludes y in the interval.
        h=[[add(a[i][j],b[i][j]) for j in range(8)] for i in range(8)]
        neg_counts=[]
        for u in [F(2499,5000),F(2501,5000)]:
            C=[[sub(a[i][j],mul(q(u),h[i][j])) for j in range(8)] for i in range(8)]
            neg_counts.append(signed_ldl(C,name+"_midpoint_gap"))
        check("strict_complementary_gap",neg_counts[0]==neg_counts[1])
        cases[name]={"midpoint_gap_negative_inertia":neg_counts,"A_min_pivot_lower_exact":str(F(min(d[0] for d in pa),S)),
                     "B_min_pivot_lower_exact":str(F(min(d[0] for d in pb),S)),
                     "mass_interval":enc(x[0]),
                     "positive_pivots":len(pa)+len(pb)}
    return {"q0_bounds":["1/100","1/2"],"tail_mass_upper":str(tailmass),
            "packet_y":[str(x) for x in ZATOM],"cases":cases}

def hermite(atoms):
    m=sum(n for _,n in atoms)
    powers=[]
    for j in range(2*m-1):
        s=cx(0)
        for z,w in atoms:s=ca(s,cm(cx(w),cp(z,j)))
        check("hermite_real_power_sum",s[1]==0)
        powers.append(s[0])
    return [[powers[i+j] for j in range(m)] for i in range(m)]

def inertia(A):
    # Exact symmetric congruence; pivot zero diagonals by e_i+e_j.
    A=[r[:] for r in A]; pos=neg=zero=0
    while A:
        n=len(A)
        k=next((i for i in range(n) if A[i][i]),None)
        if k is None:
            pair=next(((i,j) for i in range(n) for j in range(i+1,n) if A[i][j]),None)
            if pair is None:
                zero+=n;break
            i,j=pair
            for r in range(n): A[r][i]+=A[r][j]
            for t in range(n): A[i][t]+=A[j][t]
            k=i
        order=[k]+[i for i in range(n) if i!=k]
        A=[[A[i][j] for j in order] for i in order]
        p=A[0][0]
        if p>0:pos+=1
        else:neg+=1
        A=[[A[i][j]-A[i][0]*A[0][j]/p for j in range(1,n)] for i in range(1,n)]
    return pos,neg,zero

def algebra():
    results=[]
    for label,atoms,expected in [
        ("line_repeated",[(cx(F(1,3)),2),(cx(F(2,3)),3)],(2,0,3)),
        ("one_pair_mixed",[(cx(F(1,3)),1),(cx(F(2,3)),2),
                           (cx(F(1,5),F(1,7)),3),(cx(F(1,5),-F(1,7)),3)],(3,1,5)),
        ("two_pairs",[(cx(F(1,6),F(1,7)),1),(cx(F(1,6),-F(1,7)),1),
                      (cx(F(1,3),F(1,8)),1),(cx(F(1,3),-F(1,8)),1)],(2,2,0)),
        ("high_packet",[(ZATOM,1),(cc(ZATOM),1)],(1,1,0))]:
        h=hermite(atoms); got=inertia(h)
        check("hermite_inertia",got==expected)
        results.append({"fixture":label,"inertia":got})
    # Verify integer multiplicity residue rule w=nu*y/(a*q0).
    q0=F(1,10)
    for y,nu in [(cx(F(1,3)),2),(ZATOM,1),(cc(ZATOM),1)]:
        w=cm(cx(F(nu)/(A*q0)),y)
        for j in range(9):
            lhs=cm(cx(A*q0),cm(w,ci(y) if j==0 else cp(y,j-1)))
            check("contour_residue_deweight",lhs==cm(cx(nu),cp(y,j)))
    # T1-T3 identities with real and off-line modes.
    for g in [F(3),F(11),F(T),F(G)]:
        for d in [F(-1,4),F(0),F(1,4)]:
            y,dv,s=mode(g,d,B)
            check("finite_head_budget",2*s==dv**2)
    # Exact T2 tail upper bound with imported log(T)<30 and q0>1/100.
    ub=48*A*100*(F(30,5)+F(1,25))/(F(T)**5*(1-A/F(T)**4)**2)
    check("actual_tail_budget",ub<F(1,10**55))
    tails=[]
    for r in [T,10*T,100*T]:
        R=F(r); log_upper=r.bit_length()
        u=48*A*100*(F(log_upper,5)+F(1,25))/(R**5*(1-A/R**4)**2)
        check("tail_bound_positive",u>0)
        for g in [R,2*R]:
            for d in [F(-1,2),F(0),F(1,2)]:
                yy,dv,sv=mode(g,d,B)
                # normalized per atom |w|<=100/g² for unit multiplicity.
                check("tail_pointwise_strain",abs(dv)<=4*B/(g*g*(1-A/R**4)))
                check("tail_pointwise_budget",sv*100/(g*g)<=8*A*100/(g**6*(1-A/R**4)**2))
        tails.append({"height":str(r),"budget_upper":str(u)})
    _,ds,ss=mode(F(G),DELTA,B)
    check("synthetic_conservation_not_flat",ds!=0 and ss>0)
    return {"hermite":results,"actual_T_budget_upper":str(ub),"tail_bounds":tails,
            "synthetic_positive_budget_per_abs_weight":str(ss)}

def integer_deformation():
    # Exactly 16 unit-multiplicity positive nodes. All above T.
    m=16; den=10**26
    nodes=[F(j,den) for j in range(1,m+1)]
    check("integer_deformation_height",max(nodes)<A/(A+T*T))
    # Arbitrarily remote pair: enough separation for rigorous brackets.
    g=F(T*10**40); z=cd(cx(A),ca(cx(A),cp(cx(g,-DELTA),2)))
    check("integer_deformation_offline",z[1]!=0 and abs2(z)<nodes[0]**2)
    power=[F(0)]+[sum(x**j for x in nodes)-2*cp(z,j)[0] for j in range(1,m+1)]
    es=[F(1)]
    for k in range(1,m+1):
        es.append(sum((-1)**(j-1)*es[k-j]*power[j] for j in range(1,k+1))/k)
    coef=[(-1)**k*es[k] for k in range(m+1)]
    def evaluate(x):
        v=F(0)
        for c in coef:v=v*x+c
        return v
    brackets=[]
    for j in range(1,m+1):
        lo=F(4*j-1,4*den);hi=F(4*j+1,4*den)
        a,b=evaluate(lo),evaluate(hi)
        check("integer_deformation_real_bracket",a*b<0)
        check("integer_deformation_height",0<lo<hi<A/(A+T*T))
        brackets.append([str(lo),str(hi)])
    # Reverse Newton identities as an independent check of power sums.
    ps=[F(0)]
    for k in range(1,m+1):
        reconstructed=(-1)**(k-1)*k*es[k]-sum(coef[j]*ps[k-j] for j in range(1,k))
        ps.append(reconstructed)
        check("integer_deformation_moment_match",reconstructed+2*cp(z,k)[0]==sum(x**k for x in nodes))
    serial="|".join(str(c) for c in coef)
    return {"nodes":m,"inserted_nonreal_pair":2,"root_brackets":brackets,
            "polynomial_coefficients_sha256":hashlib.sha256(serial.encode()).hexdigest()}

def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");args=p.parse_args()
    r=residuals(); a=algebra(); idef=integer_deformation()
    result={"scope":"archived actual finite jet robust residual positivity; synthetic completions and head tests; no actual new contours",
            "source_sha256":sha(SOURCE),"finite_jet_residuals":r,"algebra":a,"integer_deformation":idef,
            "counts":counts,"total":sum(counts.values()),
            "sha256":{x:sha(ROOT/x) for x in ("THEOREM.md","verify.py")}}
    out=json.dumps(result,indent=2,sort_keys=True)+"\n"
    p=ROOT/"CERTIFICATE.json"
    if args.check:
        if p.read_text()!=out: raise SystemExit("certificate mismatch")
    else:p.write_text(out)
    print(out,end="")
if __name__=="__main__":main()
