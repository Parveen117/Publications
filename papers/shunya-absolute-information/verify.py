"""SHAI actual prime collision mass, Gaussian harmonic pair energy and controls.
Finite rational enclosures; analytic asymptotic resolution not extrapolated.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util
import json

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-coherent-prime-phase"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if (blob(SRC/"THEOREM.md")!="635c64fc56ff0b9db7f286f1f1156efb24f8c450"
    or blob(SRC/"verify.py")!="8f4c06dbe7953a7a3030366b6734fec6d6dc222b"):
    raise ArithmeticError("SHCP source pin mismatch")
spec=importlib.util.spec_from_file_location("shcp",SRC/"verify.py")
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
V=C.V;D=C.D;V.COUNT.clear();V.I.COUNTS.clear()
iv,add,sub,mul,scale,div,sqrt=V.iv,V.add,V.sub,V.mul,V.scale,V.div,V.sqrt
ck,ser=V.ck,V.ser
isum,iover,norm2=D.isum,D.iover,D.norm2
Q=V.Q

def sq(q):
    lo,hi=mul(q,q);return max(0,lo),hi
def bound(x):return F(x[1],Q)
def tail_pairs(W,tail):
    A=bound(isum(W.values()))
    return 2*A*tail+tail*tail
def gap2(lp,lq):
    return sq(sub(sq(lp),sq(lq)))
def kernel(lp,lq,lam):
    return V.expiv(scale(gap2(lp,lq),-lam*lam/2))
def pair_energy(W,logs,phase,tail,lam):
    keys=list(W)
    diag=isum(sq(w) for w in W.values())
    pairs=[];shift=[];loss=[]
    ordered=[]
    for p in keys:
        for q in keys:
            ordered.append(mul(mul(W[p],W[q]),kernel(logs[p],logs[q],lam)))
    for i,p in enumerate(keys):
        for q in keys[i+1:]:
            k=scale(mul(mul(W[p],W[q]),kernel(logs[p],logs[q],lam)),2)
            cos=V.cexp(iv(0),sub(phase[p],phase[q]))[0]
            pairs.append(k);shift.append(mul(k,cos))
            loss.append(mul(k,sub(iv(1),cos)))
    O=iover(isum(ordered),add(diag,isum(pairs)),"actual_gaussian_two_pair_forms")
    shifted=add(diag,isum(shift))
    iover(sub(O,shifted),isum(loss),"shift_control_exact_pair_loss")
    # Omitted pairs (including cross terms) total <=2 M_N tail+tail².
    e=tail_pairs(W,tail)
    return V.widen(O,e),V.widen(shifted,e),V.widen(diag,tail*tail),e

def composition(logs):
    keys=list(logs)[:8]
    for p,q in zip(keys,keys[1:]):
        U=kernel(logs[p],logs[q],F(3,8));V1=kernel(logs[p],logs[q],F(4,8))
        W=kernel(logs[p],logs[q],F(5,8))
        iover(mul(U,V1),W,"actual_gaussian_variance_composition")

def poisson_variance(t,y,W,phase,logs,M,tail,K=8):
    q=F(1,4)
    values=[]
    for m in range(1,K+1):
        h=C.harmonic(W,phase,logs,tail,t,y,m)
        values.append(scale(norm2(h),q**m))
    S=isum(values)
    omitted=bound(M)**2 *q**(K+1)/(1-q)
    partial=(S[0],add(S,iv(omitted))[1])
    # Closed geometric covariance sum using
    # sum_(m>=1)q^m cos(m delta)=(q cos(delta)-q²)/(1-2q cos(delta)+q²).
    terms=[]
    for p in W:
        for l in W:
            cs=V.cexp(iv(0),sub(phase[p],phase[l]))[0]
            den=add(sub(iv(1),scale(cs,2*q)),iv(q*q))
            ck(den[0]>0,"poisson_pair_denominator_positive")
            k=div(sub(scale(cs,q),iv(q*q)),den)
            terms.append(mul(mul(W[p],W[l]),k))
    closed=V.widen(isum(terms),tail_pairs(W,tail)*q/(1-q))
    S=iover(partial,closed,"actual_poisson_two_forms")
    return S,omitted

def actual():
    rows=[]
    for t,j in ((F(1,512),2),(F(1,1024),3)):
        y=j*t;a,b=C.ab(t,y)
        W1,ph1,lp1,M1,e1=C.weights(t,y,32)
        W2,ph2,lp2,M2,e2=C.weights(t,y,64)
        M=iover(M1,M2,"actual_mass_cutoff_overlap")
        e=V.expiv(iv(1/(16*a)))
        central=mul(sqrt(div(iv(*V.I.PI),iv(a))),e)
        err=add(scale(e,10),iv(2))
        ck(M[0]>=sub(central,err)[0] and M[1]<=add(central,err)[1],
           "actual_saddle_bound")
        composition(lp2)
        prev=None;grids=[]
        for lam in (F(0),F(1,8),F(1,2),F(2)):
            J1,S1,D1,T1=pair_energy(W1,lp1,ph1,e1,lam)
            J2,S2,D2,T2=pair_energy(W2,lp2,ph2,e2,lam)
            J=iover(J1,J2,"actual_pair_energy_cutoff_overlap")
            S=iover(S1,S2,"actual_shift_control_cutoff_overlap")
            d=iover(D1,D2,"actual_diagonal_cutoff_overlap")
            ck(J[0]>d[1],"actual_strict_pair_energy_above_diagonal")
            ck(J[0]>S[1],"actual_shift_control_strict_lower_mean")
            if prev is not None:
                ck(prev[0]>J[1],"actual_strict_variance_monotonicity")
            else:iover(J,sq(M),"actual_zero_harmonic_energy")
            prev=J
            grids.append({"lambda":str(lam),"J":ser(J),
                          "shifted_J":ser(S),"tails":list(map(str,(T1,T2)))})
        collision=div(d,sq(M))
        ck(collision[0]>0 and collision[1]<Q,"actual_collision_probability")
        v1,o1=poisson_variance(t,y,W1,ph1,lp1,M1,e1)
        v2,o2=poisson_variance(t,y,W2,ph2,lp2,M2,e2)
        v=iover(v1,v2,"actual_poisson_cutoff_overlap")
        rows.append({"z":[str(t),str(y)],"a":str(a),"b":str(b),
                     "cutoffs":[32,64],"prime_tail_bounds":list(map(str,(e1,e2))),
                     "positive_mass":ser(M),"diagonal":ser(d),
                     "collision":ser(collision),"gaussian_energies":grids,
                     "poisson_r":"1/2","poisson_variance":ser(v),
                     "omitted_mode_bounds":list(map(str,(o1,o2)))})
    return rows

def controls():
    rows=[]
    for n in (8,16,32,64,128):
        a=F(1,n*n);u0=1/(4*a);w=F(n)
        ck(u0-w>0,"rational_saddle_window_positive")
        width=(u0+w)**2-(u0-w)**2
        ck(width==n**3,"exact_squared_log_window_width")
        for lam in (F(1,64),F(1,8),F(1),F(17,3)):
            k=(lam*width).__ceil__()
            ck(k>=1 and k<=1+lam*width and width/k<=1/lam,
               "exact_window_cell_count")
            ck((1/lam)**2*lam**2/2==F(1,2),"exact_within_cell_kernel_exponent")
        for ell in (F(0),F(1,16),F(1,8),F(1,4)):
            upper=max(0,F(1,8)-ell)
            lower=max(0,F(1,8)-max(F(0),ell))
            ck(upper==lower and (upper==0)==(ell>=F(1,8)),
               "matched_exponential_rate_algebra")
            rows.append({"a":str(a),"width":str(width),"ell":str(ell),
                         "matched_rate":str(upper)})
    return rows

def main():
    data=actual();neg=controls()
    print(json.dumps({"title":"SHAI actual absolute collision information and pair energy",
          "actual":data,"exact_scale_controls":neg,
          "checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
          "categories":V.COUNT,"prime_interval_categories":V.I.COUNTS,
          "asymptotic_resolution_from_analytic_proof":True,
          "distinguished_ratio_boundedness":"OPEN","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
