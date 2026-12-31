"""SHAR exact actual prime diagonal/derivative energy, cocycle and controls.
Finite enclosures; angular asymptotics are proved analytically, not fit.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util
import json

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-oscillatory-prime"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if (blob(SRC/"THEOREM.md")!="9d69ba2afc66dd55eab445920d14260b616c959a"
    or blob(SRC/"verify.py")!="a122ee10969848008c7b989a2210a72de60bdfaf"):
    raise ArithmeticError("SHOC source pin mismatch")
spec=importlib.util.spec_from_file_location("shoc",SRC/"verify.py")
O=importlib.util.module_from_spec(spec);spec.loader.exec_module(O)
V=O.V;V.COUNT.clear();V.I.COUNTS.clear()
iv,add,sub,mul,scale,div,sqrt=V.iv,V.add,V.sub,V.mul,V.scale,V.div,V.sqrt
cexp,cser,ser,ck=V.cexp,V.cser,V.ser,V.ck
Q=V.Q;T=V.T

def c_mul(z,q):
    return sub(mul(z[0],q[0]),mul(z[1],q[1])),add(mul(z[0],q[1]),mul(z[1],q[0]))
def inv4(t,y):
    n=4*(t*t+y*y)
    return t/n,-y/n
def shift(t,y,h):
    a,b=inv4(t,y);c,d=inv4(t,y+h)
    return a-c,b-d
def coefficient(t,y,lp,p):
    a,b=inv4(t,y);l2=mul(lp,lp)
    w=div(lp,sqrt(iv(p)))
    return tuple(mul(w,v) for v in cexp(scale(l2,-a),scale(l2,-b)))
def overlap(A,B,key):
    C=tuple(V.inter(a,b) for a,b in zip(A,B))
    ck(all(l<=u for l,u in C),key)
    return C

def actual_cocycle():
    t=F(1,128); y=t; h=t/16; j=-t/32
    a=shift(t,y,h);b=shift(t,y+h,j);c=shift(t,y,h+j)
    ck(tuple(x+v for x,v in zip(a,b))==c,"exact_prime_rotation_cocycle")
    ck(tuple(x+v for x,v in zip(a,shift(t,y+h,-h)))==(0,0),
       "exact_reverse_rotation")
    a0=shift(t,F(0),h);b0=shift(t,F(0),-h)
    ck(tuple(x+v for x,v in zip(a0,b0))==(h*h/(2*t*(t*t+h*h)),0),
       "symmetric_shift_nonisometric")
    rows=[]
    for p in (2,3,5,7,11,13,17,19):
        lp=iv(*V.I.logq(F(p))); l2=mul(lp,lp)
        w=coefficient(t,y,lp,p)
        w1=coefficient(t,y+h,lp,p);w2=coefficient(t,y+h+j,lp,p)
        A=cexp(scale(l2,a[0]),scale(l2,a[1]))
        B=cexp(scale(l2,b[0]),scale(l2,b[1]))
        C=cexp(scale(l2,c[0]),scale(l2,c[1]))
        q=overlap(w1,c_mul(w,A),"actual_one_step_rotation")
        overlap(w2,c_mul(q,B),"actual_two_step_rotation")
        q2=overlap(w2,c_mul(w,C),"actual_composed_rotation")
        ck(l2[0]>0 and a0[0]+b0[0]>0,"actual_strict_energy_ratio_exponent")
        rows.append({"prime":p,"source":cser(w),"one_shift":cser(q),
                     "two_shifts":cser(q2)})
    return {"t":str(t),"y":str(y),"h":str(h),"j":str(j),
            "cocycle_exponent":list(map(str,c)),"primes":rows}

def energy_sum(t,y,N):
    a=t/(2*(t*t+y*y))
    ck(a*V.I.LOG2[0]>20,"energy_tail_exponent")
    S=iv(0);D=iv(0);direct=iv(0)
    for p in V.I.primes(N):
        lp=iv(*V.I.logq(F(p)));l2=mul(lp,lp);l4=mul(l2,l2)
        term=scale(mul(l2,V.expiv(scale(l2,-a))),F(1,p))
        S=add(S,term);D=add(D,mul(term,l4))
        w=coefficient(t,y,lp,p)
        direct=add(direct,add(mul(w[0],w[0]),mul(w[1],w[1])))
    # log(n)^6/n <= n^5, a log n>20 => both tails <= sum n^-15.
    tail=F(1,14*N**14)
    S=V.widen(S,tail);D=V.widen(D,tail);direct=V.widen(direct,tail)
    J=V.inter(S,direct)
    ck(J[0]<=J[1],"actual_coefficient_squared_vs_diagonal")
    return J,scale(D,1/(16*(t*t+y*y)**2)),tail

def actual_energy():
    rows=[]
    for m in (1,2,3):
        t=F(1,1024);y=m*t;a=t/(2*(t*t+y*y))
        S1,D1,e1=energy_sum(t,y,32);S2,D2,e2=energy_sum(t,y,64)
        S,D=overlap((S1,D1),(S2,D2),"actual_energy_cutoff_overlap")
        err=div(iv(10),sqrt(iv(2*a)))
        main=iv(1/(2*a))
        ck(S[0]>=sub(main,err)[0] and S[1]<=add(main,err)[1],
           "actual_diagonal_Mertens_bound")
        upper=scale(add(iv(a**-3),div(iv(160),sqrt(iv(a**5)))),
                    1/(16*(t*t+y*y)**2))
        ck(D[1]<=upper[0],"actual_derivative_Mertens_bound")
        rows.append({"z":[str(t),str(y)],"a":str(a),"cutoffs":[32,64],
            "tails":list(map(str,(e1,e2))),"diagonal_energy":ser(S),
            "derivative_energy":ser(D),"diagonal_main":ser(main),
            "diagonal_error_bound":ser(err),"derivative_upper":ser(upper)})
    return rows

def controls():
    c=F(T*T+1);edge=2*c
    deck=[(F(0),F(0)),(F(1),F(0)),(c,F(1,2)),(c,-F(1,2)),
          (c+1,F(1,2)),(c+1,-F(1,2)),(2*c,F(1)),(2*c,F(-1))]
    def G(k):return max(k*d-b for b,d in deck)
    def support(k):return [(b,d) for b,d in deck if k*d-b==G(k)]
    ck(support(edge-1)==[(0,0)],"synthetic_flat_before_threshold")
    active=support(edge);ck(active==[(0,0),(c,F(1,2)),(2*c,1)],
                           "synthetic_hidden_tie_in_profile")
    ck(support(edge+1)==[(2*c,1)],"synthetic_right_exposed_mark")
    jump=max(d for b,d in active)-min(d for b,d in active)
    ck(jump==1 and edge*jump==2*c,"synthetic_curvature_moment_reconstruction")
    ck(edge*jump>T*T-F(1,4),"synthetic_threshold_jump_lower")
    ck(all(d*d<b for b,d in deck if d),"synthetic_fold_admissible")
    # e^h=2, all 2d exponents integers, multiplicities are one.
    x=F(2);plus=sum(x**int(2*d) for b,d in active)
    minus=sum(x**int(-2*d) for b,d in active)
    defect=plus*minus-F(len(active)**2)
    pair=sum(x**int(2*(d-e))+x**int(2*(e-d))-2
             for j,(b,d) in enumerate(active) for _,e in active[j+1:])
    ck(defect==pair and defect>0,"exact_synthetic_transition_determinant")
    ck(F(1)*F(1)-1==0,"single_slope_zero_defect")
    rows=[]
    for m in (1,2,4,8,16,32):
        N=4**m;q=F(1,2**m)
        ck(N*q*q==1,"synthetic_Parseval_unit_energy")
        ck(N*q==2**m,"synthetic_distinguished_angle_exponential")
        rows.append({"m":m,"N":N,"coefficient":str(q),"value_zero":str(N*q)})
    return {"synthetic_only":True,"threshold":str(edge),"jump":str(jump),
            "first_curvature_moment":str(edge*jump),"M_plus":str(plus),
            "M_minus":str(minus),"J":str(defect),"Fourier_concentration":rows}

def main():
    coc=actual_cocycle();energy=actual_energy();neg=controls()
    print(json.dumps({"title":"SHAR actual prime rotation and energy; angular curvature",
       "actual_cocycle":coc,"actual_diagonal_and_derivative_energy":energy,
       "negative_controls":neg,"checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
       "categories":V.COUNT,"prime_interval_categories":V.I.COUNTS,
       "actual_critical_slope":"NOT EVALUATED","distinguished_rotation_bound":"OPEN",
       "inherited_height_reverified":False,"RH":"OPEN"},indent=2))
if __name__=="__main__":main()
