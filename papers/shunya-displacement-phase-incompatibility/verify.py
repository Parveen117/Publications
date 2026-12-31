"""SDPI: exact signed Poisson localization and stationary phase restraints."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from math import factorial
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-negative-minimum-exclusion'
def blob(p):
    x=p.read_bytes();return sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
PINS={'THEOREM.md':'fe918a296a8dd69bd2c6fcc63c86fc5c41f868ea','verify.py':'ea6405400ae72f65401b0e04bd188269cf1eacd6','CERTIFICATE.json':'cd7c31a8469853be4f366e3e3da9c2f15811ff19'}
if any(blob(SRC/k)!=v for k,v in PINS.items()):raise ArithmeticError('SANM source pin mismatch')
spec=importlib.util.spec_from_file_location('sanm',SRC/'verify.py')
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
P=S.P;V=S.V;V.COUNT.clear();V.I.COUNTS.clear()
iv,sc,add,mul,ser,ck=V.iv,V.sc,V.add,V.mul,V.ser,V.ck
Q=V.Q
s1=F(9,8);s2=F(5,4);lam=F(255,256);L=F(5,4);M=F(3,2);kap=F(1,2)

def J_real(s,t,N,shift):
    t=F(t);deck=V.Deck(s,N,F(1),t)
    z,_,_=V.zeta_pair(s,t,N,24,deck,0);ps,_=P.exact_scaled_psi(s/2,-t/2,shift,24)
    J=V.ca(z,V.ca(V.cr(V.cs(ps,(V.LOGPI,iv(0))),F(1,2)),V.ca(V.invq(s,-t),V.invq(s-1,-t))))
    return J[0]

def contract(t,N,shift):
    a=J_real(s1,t,N,shift);b=J_real(s2,t,N,shift)
    W=V.sub(a,sc(b,lam))
    return {'t':t,'N':N,'digamma_shift':shift,'J1_real':ser(a),'J2_real':ser(b),'signed_filter':ser(W),'forces_local_zero':W[0]>0}

def controls():
    h=s2-s1
    D=lam*s2-s1;C=s1*s2*(s2-lam*s1)
    ck(D>0 and C/D<L*L and s1*s2<L*L,'signed_Poisson_radius')
    ck(C/D==F(11925,7872),'exact_concrete_filter_radius_squared')
    # Exact rational forms of per-zero numerator and denominator; samples only.
    for i in range(33):
        beta=F(i,32);a=s1-beta;z=s2-beta
        for x in (F(0),F(1,2),L,F(3,2),F(5),F(17)):
            num=(a-lam*z)*x*x+a*z*(z-lam*a)
            ck(a/(a*a+x*x)-lam*z/(z*z+x*x)==num/((a*a+x*x)*(z*z+x*x)),'signed_Poisson_numerator')
            if x>=L:ck(num<0,'exterior_filter_nonpositive')
    # Parametric choice condition for any L>1 (representative rational radii).
    for L0 in (F(101,100),F(11,10),F(5,4),F(2)):
        a=1+(L0-1)/4;z=1+(L0-1)/2
        threshold=a*(z*z+L0*L0)/(z*(a*a+L0*L0));l=(1+threshold)/2
        ck(1<a<z and a*z<L0*L0 and a/z<threshold<l<1,'parametric_filter_existence')
        ck(a*z*(z-l*a)<L0*L0*(l*z-a),'parametric_exterior_threshold')
    # Digamma comparison and prime tail constant arithmetic.
    ck(F(1,2)*(4+2)==3,'digamma_shift_bound')
    ck((s1-1)**-2+(s1-1)**-1==72 and (s2-1)**-2+(s2-1)**-1==20,'prime_arithmetic_bound')
    ck((1-lam)/2==F(1,512) and F(2**17,1024)>76+28*lam,'large_height_positive_filter')
    ck(F(1,1024)*(s1-1)==F(1,8192),'local_count_coefficient')
    # Uniform exponent gap as polynomial in (R-128).
    # A=2 M R-M²-(1+kap)/2-1/4, B=2 L R+L²+1/4.
    A0=M*M+(1+kap)/2+F(1,4);B0=L*L+F(1,4)
    p2=4*(M*M-L*L)-(1+2*kap);p1=-4*(M*A0+L*B0);p0=A0*A0-B0*B0-(1+kap)**2/4-F(1,4)
    T=F(128);ck(p2>0 and 2*p2*T+p1>0 and p2*T*T+p1*T+p0>0,'remote_gap_positive_polynomial')
    ck((2*M+(M*M+F(1,4))/T)*(1+M/T)/2<F(31,20),'local_phase_small_displacement')
    x=F(31,20);ck(1-x*x/2+x**4/24-x**6/720>F(1,100),'local_phase_cosine_margin')
    ck(F(32,T**6)<F(1,200) and kap==F(1,2),'remote_tail_contradiction')
    # Relative phase-minimum conditions from nonnegative cosines.
    ck(1-F(1,4)**2>F(1,4) and V.trig(iv(1))[0][0]>Q//2,'near_zero_cosine_sine_gate')
    # For finite illustrative parameters, tail budgets are exact rational upper bounds.
    m=F(2**20);b=F(1);r=F(1024);A=4*M*r;D0=2*r
    e=S.S.exact_exp_upper(-kap*m/(4*b))
    T0=32*(1+4*b/kap)*e
    T1=32*((m+1)+(m+3)*4*b/kap+2*(8*b/kap)**2)*e
    T2=32*((m+1)**2+2*b+((m+1)**2+2*b+4*(m+1))*4*b/kap+(4*(m+1)+4)*(8*b/kap)**2+4*(12*b/kap)**3)*e
    E1=T1+A*T0;E2=T2+(A*A+D0*D0+2*b)*T0
    ck(E1<b/(8*M*r) and (E2+2*A*E1)*4*M*r/b<F(1,2**100),'finite_phase_balance_error')
    # Algebraic centroid identities for representative signed moment configurations.
    for pairs in [[(F(-2),F(3)),(F(4),F(-2))],[(F(3),F(7)),(F(-1),F(-3)),(F(2),F(-4))]]:
        pos=sum(q for a,q in pairs if q>0);neg=sum(-q for a,q in pairs if q<0)
        ap=sum(a*q for a,q in pairs if q>0)/pos;an=sum(-a*q for a,q in pairs if q<0)/neg
        ck(sum(a*q for a,q in pairs)==pos*(ap-an)+(pos-neg)*an,'stationary_sine_centroid_identity')
    # This is a constants test only; log R of this finite illustrative choice is below the asymptotic threshold.
    return {'poisson_filter_max_radius_squared':str(C/D),'local_count_radius':str(L),'local_count_coefficient':'1/8192','negative_value_radius':str(M),'negative_value_displacement_threshold':'b/(2*m)','uniform_b_upper':'m/(32 log m)','finite_error_control_not_actual_high_window':True}

def main():
    # Round ordinates selected as finite tests, not supplied zero coordinates.
    rows=[]
    for t in (14,21,25,30,32,64,128):
        a=contract(t,128,128);b=contract(t,144,144)
        p=[F(a['signed_filter'][i]) for i in range(2)];q=[F(b['signed_filter'][i]) for i in range(2)]
        z=(max(p[0],q[0]),min(p[1],q[1]));ck(z[0]<=z[1],'independent_filter_overlap')
        rows.append({'t':t,'contracts':[a,b],'intersection':list(map(str,z)),'forces_local_zero':z[0]>0})
    ck(any(v['forces_local_zero'] for v in rows),'actual_local_source_witness')
    out={'title':'SDPI signed-Poisson displacement-phase incompatibility','actual_filter_contracts':rows,'analytic_controls':controls(),'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),'categories':V.COUNT,'log_categories':V.I.COUNTS,'global_fixed_fine_sign':'OPEN','RH':'OPEN'}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
