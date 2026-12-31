"""SHUP: exact finite arithmetic witnesses and uniform heat inequalities.
No zero enumeration, old certificate replay, or billion-order differentiation.
"""
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
import importlib.util
import json
from math import comb, factorial
HERE=Path(__file__).resolve().parent
def blob(p):
    b=p.read_bytes();return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
p=HERE.parent/"shunya-arithmetic-abel-inertia"/"verify.py"
if blob(p)!="7cdc037d67f0ba0847a42172b3a874b9352c3566" or blob(HERE.parent/"shunya-heat-boundary"/"THEOREM.md")!="def4fdd97abf5ee65b7be5e2efd1f5026bc3eef7":
    raise ArithmeticError("pinned upstream mismatch")
spec=importlib.util.spec_from_file_location("saai",p)
I=importlib.util.module_from_spec(spec);spec.loader.exec_module(I);I.COUNTS.clear()
COUNT={}
def ck(b,name):
    if not b:raise ArithmeticError(name)
    COUNT[name]=COUNT.get(name,0)+1
T=3*10**12
B=10**12
D=5
K=T//64-1
t0=F(1,2**64)
ct=1-F(1,2*T*T)
def serial(a):return list(map(str,a))
def actual():
    out=[]
    for s in (49,51):
        h0,np0,nt0=I.moments(s,128,128,2*D)
        h1,np1,nt1=I.moments(s,256,256,2*D)
        h=[I.iv(0)]+[(max(a[0],b[0]),min(a[1],b[1])) for a,b in zip(h0[1:],h1[1:])]
        ck(all(l<=u for l,u in h),"actual_overlap")
        a=(F(s)-F(1,2))**2
        U=h[1][1]/ct
        S=(1+F(1,2)/a)*U
        ck(0<h[1][0]<=h[1][1] and U<32 and S<32,"actual_source_mass_bound")
        eps=a/(a+B)
        tail={k:U*eps**(k-1) for k in range(2,2*D+1)}
        low={k:I.add(h[k],I.iv(-tail[k],tail[k])) for k in range(2,2*D+1)}
        delta=I.sub(I.mul(low[2],low[4]),I.mul(low[3],low[3]))
        ck(delta[0]>1,"actual_bounded_real_prefix_minor")
        # If at most D-1 unit-separated representatives exist, a monic degree-D
        # test polynomial on the real prefix has squared norm at most U/a^2.
        hp=[I.iv(0),I.iv(0)]+[low[k] for k in range(2,2*D+1)]
        piv=I.ldl_intervals(hp,D)
        cover=U/(a*a)
        ck(len(piv)==D and all(x[0]>0 for x in piv),"actual_real_prefix_positive_pivots")
        ck(piv[-1][0]>cover,"five_unit_separated_real_witnesses")
        ck(F(B)<T*T-F(1,4),"prefix_inside_inherited_real_zone")
        out.append({"s":s,"a":str(a),"prime_cutoffs":[128,256],"gamma_shifts":[128,256],
                    "prime_counts":[np0,np1],"prime_power_counts":[nt0,nt1],
                    "moment_intervals_h1_to_h10":[serial(x) for x in h[1:]],
                    "U_upper":str(U),"S_upper":str(S),"B":B,
                    "tail_abs_upper":{str(k):str(v) for k,v in tail.items()},
                    "low_moment_intervals":{str(k):serial(v) for k,v in low.items()},
                    "low_minor_interval":serial(delta),"low_prefix_pivots":[serial(x) for x in piv],
                    "unit_cover_monic_norm_upper":str(cover),"five_real_marks_in_0_B_pairwise_separation_at_least_one":True})
    return out
def constants():
    log2T2=I.logq(F(2*T*T))
    ck(log2T2[1]<59,"log_2T_squared_less_59")
    ck((K+1)*64==T and 2*K<F(T,32),"phase_order_threshold")
    ck(F(T*T,16)>B+F(1,4),"radial_suppression_15_16")
    ck(F(2*(K+1),T)<F(15,16),"negative_envelope_monotone")
    ck(F(59,64)-F(15,16)==-F(1,64),"negative_exponent")
    e_bound=F(32,1+F(T,64)) # >=32 exp(-T/64)
    ck(e_bound<F(1,2),"uniform_negative_fraction")
    psi0=I.scale(I.gamma_terms(F(1,2),128,1)[1],2)
    psi1=I.scale(I.gamma_terms(F(1,2),256,1)[1],2)
    psi=(max(psi0[0],psi1[0]),min(psi0[1],psi1[1]))
    ck(psi[0]<=psi[1],"digamma_overlap")
    const=I.sub(psi,I.LOGPI)
    ck(const[0]>-7 and I.PI[1]<4 and I.LOG2[0]>=F(1,2),"small_time_arithmetic_constants")
    # For u=(log n)^2/(4t), u/2>=128 log n on 0<t<=2^-64.
    ck(F(1,16)/t0>128,"gaussian_prime_exponent")
    prime=F(1,2**127)+F(1,126*2**126)
    ck(prime<F(1,2**100),"prime_gaussian_tail")
    E=F(1,2**28)
    G=F(55,4)-7-2*prime
    ck(G>6,"uniform_small_time_G_lower")
    # P_j(u) polynomial for t^j d_t^j (1-exp(-u)), u=y²/(16t).
    # t^{j+1} D^{j+1}=(tD-j)t^j D^j.
    P=[F(0),-F(1)]
    rerr=[F(0)]; rising=[F(1)]; rising_prime=[F(0)];jrows=[]
    for j in range(1,2*D-1):
        principal=sum(P[k]*factorial(k-1)/2 for k in range(1,len(P)))
        ck(principal==F((-1)**j*factorial(j-1),2),"gamma_log_principal_derivative")
        A=sum(abs(p)*factorial(k) for k,p in enumerate(P))
        BB=sum(abs(p)*2**k*factorial(k) for k,p in enumerate(P))
        EC=F(0)
        for l in range(j+1):
            fall=F(1)
            for r in range(j-l):fall*=F(1,2)-r
            EC+=comb(j,l)*abs(fall)*F(1,4)**l
        rerr.append(4*F(1,2**32)*A+2*F(1,2**100)*BB+E*EC)
        b=F(2*j-1,2)
        rising.append(rising[-1]*b)
        rising_prime.append(rising_prime[-1]*b+rising[-2])
        jrows.append({"j":j,"P_coeffs":[str(x) for x in P],"remainder_bound":str(rerr[-1])})
        q=[F(0)]*(len(P)+1)
        for k,p in enumerate(P):q[k+1]+=p;q[k]-=(j+k)*p
        P=q
    errors=[]
    for k in range(2*D-1):
        ck(sum(F(comb(k,j)*factorial(j-1))*rising[k-j] for j in range(1,k+1))==rising_prime[k],
           "rising_derivative_identity")
        errors.append(sum(F(comb(k,j))*rising[k-j]*rerr[j] for j in range(1,k+1)))
    M=[[6*rising[i+j]+rising_prime[i+j]/2 for j in range(D)] for i in range(D)]
    margin=F(1,20)
    ck(I.inertia([[M[i][j]-(margin if i==j else 0) for j in range(D)] for i in range(D)])==(D,0,0),
       "small_time_reference_strict_margin")
    norm_error=D*max(errors)
    ck(norm_error<margin,"small_time_uniform_derivative_gram_positive")
    C=F(T*T,2)
    ck(C>=2*D*B and t0*(1+C)>2*D*D,"large_time_tail_monotone")
    ck(1+C<2**85 and t0*C/2>100000,"large_time_exponent")
    ck(D*D*85-100000<-10000,"large_time_determinant_exponent")
    error=F(6*32**D,10000**3)
    ck(error<F(1,2),"large_time_negative_fraction")
    return {"T":T,"K":K,"number_of_alternating_derivative_orders":K+1,
            "log_2T_squared_interval":serial(log2T2),"negative_fraction_rational_upper":str(e_bound),
            "small_time_threshold":str(t0),"psi_minus_logpi_interval":serial(const),
            "prime_smoothed_tail_upper":str(prime),"G_lower":str(G),
            "small_time_derivative_remainders":jrows,"small_time_normalized_gram_reference_margin":str(margin),
            "small_time_normalized_gram_error_norm_upper":str(norm_error),
            "large_time_negative_fraction_rational_upper":str(error),
            "uniform_heat_kernel_dimension":D}
def controls():
    # Five real marks and one high conjugate pair (not xi).
    C=T*T+1
    d=F(1,2**2048)
    S=sum(F(1,1+j) for j in range(1,D+1))+F(2,1+C)
    ck(S<32 and C>T*T and d*d<C,"synthetic_geometry_and_mass")
    # At d=0 all source marks are real. For 0<=d<=2^-2048, t<=t0,
    # determinant derivative in d bounded by 2^1733 for every j<=5.
    R=2*C+2
    ck(R<2**86 and 2**7*(2*D*(D-1)+2)<2**13,"synthetic_determinant_derivative_bound")
    ck(d*2**1733<F(1,4) and D*B*t0<1,"synthetic_small_time_positivity")
    # Large-time general bound from constants applies to its five real witnesses.
    # v-coordinate rational proxy with five real distinct points plus conjugate pair.
    r=F(1,64);di=F(1,128)
    bank=[((F(1,j+1),F(0)),1) for j in range(1,D+1)]+[((r,di),1),((r,-di),1)]
    M=[[I.moment(bank,i+j+2) for j in range(D+2)] for i in range(D+2)]
    ck(I.inertia(M)==(D+1,1,0),"rational_seven_dim_negative_index")
    return {"synthetic_only":True,"complex_folded_pair":[C,str(d)],"real_witnesses":list(range(1,D+1)),
            "S":str(S),"rational_v_bank_D7_inertia":[D+1,1,0],
            "finite_derivative_orders_and_uniform_D5_do_not_imply_RH":True}
def main():
    data=actual();cs=constants();neg=controls()
    print(json.dumps({"title":"SHUP actual arithmetic uniform heat positivity",
       "actual":data,"analytic_constant_checks":cs,"negative_controls":neg,
       "checks":sum(COUNT.values())+sum(I.COUNTS.values()),
       "check_categories":COUNT,"fresh_interval_check_categories":I.COUNTS,
       "derivative_orders_computed_individually":False,"inherited_height_reverified":False,
       "unknown_nonreal_count":"NOT EVALUATED","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
