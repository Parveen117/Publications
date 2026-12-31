"""SHLC exact constants for arbitrary-rank cone and 2048 uniform rank.
The written proof supplies infinite-degree and all-time implications.
No zero locations, old certificate replay, or giant Hankel computation.
"""
from fractions import Fraction as F
from math import factorial, comb
from pathlib import Path
from hashlib import sha1
import importlib.util, json
HERE=Path(__file__).resolve().parent
def blob(p):
    b=p.read_bytes();return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
p=HERE.parent/"shunya-arithmetic-abel-inertia"/"verify.py"
if blob(p)!="7cdc037d67f0ba0847a42172b3a874b9352c3566" or blob(HERE.parent/"shunya-heat-rank"/"THEOREM.md")!="9c01f263a3a4e15087df04ca0cd0fa6132e2ed32":
    raise ArithmeticError("source pin mismatch")
spec=importlib.util.spec_from_file_location("saai",p)
I=importlib.util.module_from_spec(spec);spec.loader.exec_module(I);I.COUNTS.clear()
COUNT={}
def ck(x,k):
    if not x:raise ArithmeticError(k)
    COUNT[k]=COUNT.get(k,0)+1
def ser(seq):return [str(x) for x in seq]
T=3*10**12;D=2048;t=F(1,2**63);B=10**24;C=F(T*T,2)
cone=F(1,2**52)
ct=1-F(1,2*T*T)
def actual():
    vals=[]
    for s in (52,54):
        h0,np0,nt0=I.moments(s,128,192,1)
        h1,np1,nt1=I.moments(s,256,256,1)
        A=(max(h0[1][0],h1[1][0]),min(h0[1][1],h1[1][1]))
        a=(F(s)-F(1,2))**2
        S=(1+F(1,2)/a)*A[1]/ct
        ck(0<A[0]<=A[1] and S<32,"fresh_actual_arithmetic_S")
        vals.append({"s":s,"a":str(a),"h1_interval":ser(A),"S_upper":str(S),
            "prime_cutoffs":[128,256],"gamma_shifts":[192,256],
            "prime_counts":[np0,np1],"prime_power_counts":[nt0,nt1]})
    psi=I.scale(I.gamma_terms(F(1,2),320,1)[1],2)
    cg=I.sub(psi,I.LOGPI)
    ck(-7<cg[0]<=cg[1]<0,"gamma_constant")
    ck(F(2,3)<I.LOG2[0]<=I.LOG2[1]<F(7,10),"log2_interval")
    ck(3<I.PI[0]<=I.PI[1]<4,"pi_interval")
    return {"fresh_prime_Gamma_h1":vals,"psi_quarter_minus_logpi":ser(cg),"log2_interval":ser(I.LOG2)}
def cone_constants():
    ck(D*t==cone,"rank_time_product")
    # b^2 >= (log 2)^2 / t >= 128 m if m<=2D.
    ck(256*cone<F(4,9),"Hermite_contour_translation_threshold")
    ck(F(2,3)/(8*cone)>128,"prime_Gaussian_tail_exponent")
    prime=2*(F(1,2**127)+F(1,126*2**126))
    ck(prime<F(1,4),"prime_relative_error")
    ck(128*F(1,2**26)<F(1,4),"pole_relative_upper")
    # Lower Gamma constant: -21/2 - (log 256)/2 - 1 > -16.
    ck(F(21,2)+4*F(7,10)+1<16,"Gamma_log_lower_constant")
    alpha=F(52,3)-F(65,4)
    ck(alpha>1,"curvature_cone_alpha_lower")
    # 21 + log 3 < 23 (e^2>3); pole plus prime <1/2.
    ck(1+2+F(2**2,2)>3 and F(23)+F(1,2)<24,"Gamma_upper_constant")
    return {"rank_time_cone":str(cone),"alpha_at_cone_boundary_lower":str(alpha),
            "prime_relative_bound":str(prime),"pole_relative_bound":str(128*F(1,2**26))}
def witnesses_and_global():
    m=2*(D-1)
    ck(B<T*T-F(1,4) and C>2*B,"real_prefix_and_nonreal_tail")
    ck(1+B<2**81 and m+1<2**12 and t<=F(1,2**62),"witness_prefix_constants")
    # 4sqrt(pi*t)<8sqrt(t)<=2^-28, S(1+B)<2^86,
    # weighted derivative squared after a unit c-separation miss
    # <=256*t^2*(m+1)^3. Upper bound with sqrt(t)<2^-31.
    prefix=F(1,2**28)*2**86*256*t*t*2**36
    ck(prefix<F(1,4),"unit_separation_cover_norm_upper")
    ck(t*B>2*D-1 and 3*t*B<2**19,"witness_tail_monotone")
    # 8*32*(1+B)*(3tB)^(2D-2): log < 8+81+19*(2D-2)
    witness_ex=F(89+19*(2*D-2))
    ck(t*B-witness_ex>30000,"witness_tail_exponent_gap")
    witness_tail=F(1,30001)
    ck(witness_tail<F(1,4),"witness_tail_relative_bound")
    ck(1+C<2**82 and t*(1+C)>2*(2*D-1),"relative_tail_monotone")
    large_ex=F(7,10)*(2*(D-1)+82*(2*D-1))
    gap=t*C/2-large_ex
    ck(gap>6000,"large_time_log_gap")
    neg=F(D*32*2,6000**2)
    ck(neg<F(1,2),"large_time_relative_nonreal_tail")
    return {"D":D,"t_star":str(t),"real_prefix_B":B,"inherited_T":T,
        "witness_relative_prefix_upper":str(prefix),"witness_relative_tail_upper":str(witness_tail),
        "witness_log_gap_lower":str(t*B-witness_ex),"large_time_log_gap_lower":str(gap),
        "large_time_relative_nonreal_bound":str(neg)}
def conv(p,q):
    z=[F(0)]*(len(p)+len(q)-1)
    for i,v in enumerate(p):
        for j,w in enumerate(q):z[i+j]+=v*w
    return z
def recurrence_checks():
    # Finite rational checks of the elementary identities used symbolically.
    N=14
    H=[[F(1)],[F(0),F(1)]]
    for j in range(1,N):
        q=[F(0)]+H[j]
        for k,v in enumerate(H[j-1]):q[k]-=F(j,2)*v
        H.append(q)
    def moment(k):
        if k%2:return F(0)
        n=k//2
        return F(factorial(2*n),4**n*factorial(n))
    def inner(p,q):return sum(v*moment(k) for k,v in enumerate(conv(p,q)))
    for j in range(N+1):
        if j: ck([k*H[j][k] for k in range(1,len(H[j]))]==[j*v for v in H[j-1]],"Hermite_derivative")
        for k in range(j+1):
            ck(inner(H[j],H[k])==(F(factorial(j),2**j) if j==k else 0),"Hermite_orthogonality")
    a=[F(1)]
    for j in range(1,2*N+3):a.append(a[-1]*F(2*j-1,2))
    for j in range(N+1):
        ck((a[j]/factorial(j))**2<=F(1,j+1),"Laguerre_eval_bound")
        if j:ck(F(2*j-1,2*j)**2<=F(j,j+1),"Laguerre_eval_induction")
    L=[[(-1)**(j-k)*comb(j,k)*a[j]/a[k] for k in range(j+1)] for j in range(N+1)]
    for j in range(N+1):
        for k in range(j+1):
            ck(sum(v*a[i] for i,v in enumerate(conv(L[j],L[k])))==(factorial(j)*a[j] if j==k else 0),"Laguerre_orthogonality")
    # Monic reference pivot ratio = n(n-1/2).
    for n in range(1,N+1):
        ck(F(factorial(n))*a[n]/(factorial(n-1)*a[n-1])==n*F(2*n-1,2),"curvature_reference_ratio")
    return {"identity_orders_checked":N,"all_degree_proofs_in_theorem":True}
def controls():
    # Arbitrary finite rank control at D=2048, analytic proof in theorem.
    Cs=T*T+1;shift=400_000_000
    ck(2*Cs+2<2**86 and D*D*t<1,"synthetic_prefix_bound")
    ck(2*D*(D-1)+2<2**24,"synthetic_derivative_prefactor")
    expo=D+2+24+86*D*(D-1)
    ck(expo+2<shift,"synthetic_tiny_pair_bound")
    # dyadic harmonic grouping: sum 1/(1+j)<=1+log(D+1)<13;
    # high pair <1, so S<32 (without huge fractions).
    ck(D+1<2**12 and 1+12+1<32,"synthetic_source_norm")
    # Finite proxy with one off-real pair: exact signed inertia.
    bank=[((F(1),F(0)),1),((F(2),F(1,2)),1),((F(2),F(-1,2)),1)]
    h=[I.moment(bank,k) for k in range(5)]
    ck(I.inertia([[h[i+j] for j in range(2)] for i in range(2)])==(2,0,0),"finite_rank_positive")
    ck(I.inertia([[h[i+j] for j in range(3)] for i in range(3)])==(2,1,0),"next_rank_negative")
    # Positive finite discrete source and a monic polynomial vanishing on it
    # yet having a positive reference Gamma norm (not an actual xi deck).
    p=conv(conv([F(-1),F(1)],[F(-2),F(1)]),[F(-3),F(1)])
    def val(p,x):return sum(v*x**j for j,v in enumerate(p))
    ck(all(val(p,c)==0 for c in (1,2,3)),"real_discrete_reference_lower_fails")
    a=[F(1)]
    for j in range(1,7):a.append(a[-1]*F(2*j-1,2))
    wnorm=sum(v*a[j] for j,v in enumerate(conv(p,p)))
    ck(wnorm>0,"continuous_reference_norm_positive")
    return {"synthetic_only":True,"uniform_rank_control":D,"nonreal_pair_real_part":Cs,
        "imaginary_dyadic_exponent":-shift,"derivative_log2_bound":expo,
        "finite_real_proxy_Gamma_norm":str(wnorm)}
def main():
    print(json.dumps({"title":"SHLC exact logarithmic curvature cone and rank 2048",
        "actual":actual(),"cone":cone_constants(),"global_rank":witnesses_and_global(),
        "recurrence":recurrence_checks(),"negative_controls":controls(),
        "checks":sum(COUNT.values())+sum(I.COUNTS.values()),"categories":COUNT,
        "prime_interval_check_categories":I.COUNTS,"inherited_height_reverified":False,
        "unknown_nonreal_pairs":"NOT EVALUATED","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
