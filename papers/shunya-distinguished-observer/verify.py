"""SHDO: actual-prime congruence and alias energies; exact logical controls."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from itertools import product
from math import gcd
from functools import lru_cache
import importlib.util
import json

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-angular-rotation"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if (blob(SRC/"THEOREM.md")!="257572506d8841569ec2e45d22e20b6b396b2c54"
    or blob(SRC/"verify.py")!="a805b9991c8496160a48a79c396fa6ce2b515ce0"):
    raise ArithmeticError("SHAR source pin mismatch")
spec=importlib.util.spec_from_file_location("shar",SRC/"verify.py")
R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R)
V=R.V;V.COUNT.clear();V.I.COUNTS.clear()
iv,add,sub,mul,scale,sqrt,div=V.iv,V.add,V.sub,V.mul,V.scale,V.sqrt,V.div
cexp,cadd,csub,cscale,cser,ser=V.cexp,V.cadd,V.csub,V.cscale,V.cser,V.ser
ck=V.ck;QGRID=V.Q;ZERO=(iv(0),iv(0))
def csum(xs):
    z=ZERO
    for w in xs:z=cadd(z,w)
    return z
def isum(xs):
    z=iv(0)
    for w in xs:z=add(z,w)
    return z
def norm2(w):
    l,u=add(mul(w[0],w[0]),mul(w[1],w[1]));return max(0,l),u
def widen(z,tail):return tuple(V.widen(q,tail) for q in z)
def over(a,b,cat):return R.overlap(a,b,cat)
def iover(a,b,cat):
    c=V.inter(a,b);ck(c[0]<=c[1],cat);return c

@lru_cache(maxsize=None)
def root(q,j):
    j=j%q
    if j==0:return iv(1),iv(0)
    return cexp(iv(0),scale(iv(*V.I.PI),F(2*j,q)))

def weights(t,y,N):
    a=t/(4*(t*t+y*y))
    ck(a*V.I.LOG2[0]>16,"actual_tail_exponent")
    W={};B={}
    for p in V.I.primes(N):
        lp=iv(*V.I.logq(F(p)))
        W[p]=R.coefficient(t,y,lp,p)
        B[p]=mul(div(lp,sqrt(iv(p))),V.expiv(scale(mul(lp,lp),-a)))
    return W,B,F(1,14*N**14)

def fourier(W,q,j,tail):
    return widen(csum(R.c_mul(w,root(q,j*p%q)) for p,w in W.items()),tail)
def residues(W,q,tail):
    return [widen(csum(w for p,w in W.items() if p%q==r),tail) for r in range(q)]
def energy(W,q,tail):
    grid=[fourier(W,q,j,tail) for j in range(q)]
    A=residues(W,q,tail)
    E=iover(scale(isum(norm2(w) for w in grid),F(1,q)),
             isum(norm2(w) for w in A),"actual_fourier_residue_energy")
    return grid,A,E
def diag(W,B,tail):
    d1=V.widen(isum(norm2(w) for w in W.values()),tail*tail)
    d2=V.widen(isum(mul(w,w) for w in B.values()),tail*tail)
    return iover(d1,d2,"phase_erased_same_diagonal")

def actual():
    records=[]
    for t,j in ((F(1,512),2),(F(1,1024),3)):
        y=j*t
        W1,B1,e1=weights(t,y,32);W2,B2,e2=weights(t,y,64)
        P0=over(fourier(W1,1,0,e1),fourier(W2,1,0,e2),"actual_P0_cutoff_overlap")
        D=iover(diag(W1,B1,e1),diag(W2,B2,e2),"actual_diagonal_cutoff_overlap")
        erased=iover(V.widen(isum(B1.values()),e1),V.widen(isum(B2.values()),e2),
                       "actual_phase_erased_cutoff_overlap")
        ck(mul(erased,erased)[0]>norm2(P0)[1],"actual_phase_erased_strict_sample")
        primes=[]
        for q in (2,3,5,7):
            row1=[fourier(W1,q,r,e1) for r in range(q)]
            row2=[fourier(W2,q,r,e2) for r in range(q)]
            grid=[over(u,v,"actual_prime_grid_cutoffs") for u,v in zip(row1,row2)]
            over(csum(grid),cscale(W2[q],q),"actual_prime_modulus_identity")
            primes.append({"q":q,"sum":cser(csum(grid)),
                           "q_weight":cser(cscale(W2[q],q))})
        composite=[]
        for q,fac in ((6,(2,3)),(10,(2,5)),(15,(3,5))):
            G1,A1,E1=energy(W1,q,e1);G2,A2,E2=energy(W2,q,e2)
            E=iover(E1,E2,"actual_alias_energy_cutoff_overlap")
            grid=[over(u,v,"actual_composite_grid_cutoffs") for u,v in zip(G1,G2)]
            A=[over(u,v,"actual_residue_cutoff_overlap") for u,v in zip(A1,A2)]
            over(csum(grid),ZERO,"actual_composite_rotation_sum")
            B=csum(cscale(W2[p],p) for p in fac)
            trace=csub(P0,B)
            over(csum(grid[r] for r in range(q) if gcd(r,q)==1),trace,
                 "actual_squarefree_unit_trace")
            unitA=[A[r] for r in range(q) if gcd(r,q)==1]
            phi=len(unitA);Ep=isum(norm2(w) for w in unitA)
            Pp=csub(P0,csum(W2[p] for p in fac))
            ck(norm2(P0)[1]<=scale(E,q)[0],"actual_point_evaluation_cost")
            gap=sub(scale(Ep,phi),norm2(Pp))
            pairs=isum(norm2(csub(u,v)) for j,u in enumerate(unitA) for v in unitA[j+1:])
            iover(gap,pairs,"actual_unit_evaluation_gap_identity")
            ck(pairs[0]>=0,"actual_unit_gap_nonnegative_by_squares")
            # Same actual magnitudes, deliberately erased phase; modular control.
            Wb={p:(v,iv(0)) for p,v in B2.items()}
            gb,ab,eb=energy(Wb,q,e2)
            over(csum(gb),ZERO,"phase_erased_composite_rotation_sum")
            composite.append({"Q":q,"phi":phi,"energy":ser(E),"unit_energy":ser(Ep),
                       "signed_alias_excess":ser(sub(E,D)),"erased_energy":ser(eb),
                       "unit_trace":cser(trace)})
        records.append({"z":[str(t),str(y)],"cutoffs":[32,64],
                        "tails":list(map(str,(e1,e2))),"P0":cser(P0),
                        "D":ser(D),"phase_erased_P0":ser(erased),
                        "prime_moduli":primes,"composite_moduli":composite})
    return records

def trim(a):
    while a and a[-1]==0:a.pop()
    return a
def divide(a,b):
    a=trim(list(a));b=trim(list(b));out=[0]*max(0,(len(a)-len(b)+1))
    while a and len(a)>=len(b):
        k=len(a)-len(b);v=a[-1]//b[-1]
        if v*b[-1]!=a[-1]:raise ArithmeticError("noninteger polynomial division")
        out[k]=v
        for i,w in enumerate(b):a[i+k]-=v*w
        trim(a)
    return trim(out),a
@lru_cache(maxsize=None)
def cyclo(q):
    a=[-1]+[0]*(q-1)+[1]
    for d in range(1,q):
        if q%d==0:
            a,rem=divide(a,cyclo(d));ck(not rem,"exact_cyclotomic_factor")
    return a

def controls():
    root_rows=[]
    for q,fac in ((2,(2,)),(3,(3,)),(6,(2,3)),(10,(2,5)),(15,(3,5)),(30,(2,3,5))):
        ph=cyclo(q);units=[j for j in range(q) if gcd(j,q)==1]
        for n in range(q):
            coeff=[0]*q
            for j in units:coeff[j*n%q]+=1
            v=1
            for p in fac:v*=p-1 if n%p==0 else -1
            coeff[0]-=v
            ck(not divide(coeff,ph)[1],"exact_integer_Ramanujan_trace")
        root_rows.append({"Q":q,"unit_residues":len(units),"verified_n":q})
    mods=(2,3,5,7)
    grid=list(product(*(range(q) for q in mods)))
    def v(a):return 0 if any(j>1 for j in a) else (-1)**sum(a)
    support=[a for a in grid if v(a)]
    ck(len(support)==2**len(mods),"sharp_tensor_support")
    for i,q in enumerate(mods):
        for rest in product(*(range(p) for j,p in enumerate(mods) if j!=i)):
            fiber=[v(rest[:i]+(j,)+rest[i:]) for j in range(q)]
            ck(sum(fiber)==0,"exact_tensor_fiber_sum")
            ck(sum(x!=0 for x in fiber) in (0,2),"tensor_zero_or_two")
    scales=[]
    for a in (F(1,16),F(1,128),F(1,4096)):
        for delta in (F(0),F(1,2),F(1),F(2)):
            U=(1+delta)/(8*a)
            ck(1/(16*a)-U/2==-delta/(16*a),"exact_mesh_exponent_balance")
            ck(a*U*U==(1+delta)**2/(64*a),"exact_mesh_tail_exponent")
            scales.append({"a":str(a),"delta":str(delta),"U":str(U)})
    return {"root_sum_controls":root_rows,"tensor_moduli":mods,
            "tensor_support":len(support),"mesh_scales":scales}

def main():
    data=actual();neg=controls()
    print(json.dumps({"title":"SHDO prime modular recognition and alias energy",
       "actual":data,"finite_controls":neg,
       "checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
       "categories":V.COUNT,"prime_interval_categories":V.I.COUNTS,
       "actual_distinguished_rate":"NOT EVALUATED",
       "subexponential_grid_bound":"OPEN","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
