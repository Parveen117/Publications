"""SHDC exact rational constants and intrinsic finite-rank control.
Analytical proofs carry the rank 2^28 result; no enormous matrix allocation.
"""
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
from math import factorial
import importlib.util,json
HERE=Path(__file__).resolve().parent
def blob(p):
    b=p.read_bytes();return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
p=HERE.parent/"shunya-arithmetic-abel-inertia"/"verify.py"
if blob(p)!="7cdc037d67f0ba0847a42172b3a874b9352c3566" or blob(HERE.parent/"shunya-heat-curvature"/"THEOREM.md")!="47876dc2742a121a74915fe095a6c8eddcb8b510":
    raise ArithmeticError("source pin mismatch")
spec=importlib.util.spec_from_file_location("saai",p)
I=importlib.util.module_from_spec(spec);spec.loader.exec_module(I);I.COUNTS.clear()
COUNT={}
def ck(x,k):
    if not x:raise ArithmeticError(k)
    COUNT[k]=COUNT.get(k,0)+1
def ser(s):return [str(v) for v in s]
T=3*10**12;D=2**28;t=F(1,2**45);B=10**24;C=F(T*T,2);sep=F(1,2**40)
cone=F(1,2**17);ct=1-F(1,2*T*T)
def actual():
    vals=[]
    for s in (46,48):
        h0,np0,nt0=I.moments(s,160,224,1)
        h1,np1,nt1=I.moments(s,320,320,1)
        A=(max(h0[1][0],h1[1][0]),min(h0[1][1],h1[1][1]))
        a=(F(s)-F(1,2))**2
        S=(1+F(1,2)/a)*A[1]/ct
        ck(0<A[0]<=A[1] and S<32,"fresh_actual_source_S")
        vals.append({"s":s,"a":str(a),"h1_interval":ser(A),"S_upper":str(S),
            "prime_cutoffs":[160,320],"gamma_shifts":[224,320],
            "prime_counts":[np0,np1],"prime_power_counts":[nt0,nt1]})
    cg=I.sub(I.scale(I.gamma_terms(F(1,2),384,1)[1],2),I.LOGPI)
    log43=I.logq(F(4,3))
    ck(F(-43,8)<cg[0]<=cg[1]<0,"actual_gamma_density_constant")
    ck(F(693,1000)<I.LOG2[0]<=I.LOG2[1]<F(7,10),"log2_enclosure")
    ck(log43[0]>F(28,100),"log_4_3_enclosure")
    ck(3<I.PI[0]<=I.PI[1]<4,"pi_enclosure")
    return {"fresh_h1":vals,"psi_quarter_minus_logpi_interval":ser(cg),
        "log2_interval":ser(I.LOG2),"log_4_3_interval":ser(log43)}
def constants():
    ck(t*D==cone,"rank_time_cone")
    # Exact coefficient and mass constants in the logarithmic Gamma proof.
    for j in range(1,33):
        ck(F(2*j-1,2*j)**2<=F(2*j-1,2*j+1),"Laguerre_hard_edge_induction")
    ehalf=1+F(1,2)+F(1,8)+F(1,48)/F(7,8)
    ck(ehalf<F(5,3),"exp_half_upper")
    ck(F(100,9)*F(2,3)<9,"hard_edge_mass_constant_3")
    ck(256*cone<F(693,1000)**2,"Hermite_translation_threshold")
    ck(F(693,1000)/(8*cone)>128,"gaussian_prime_decay_threshold")
    prime=2*(F(1,2**127)+F(1,126*2**126))
    ck(prime<F(1,1024),"prime_relative_error")
    # lower Gamma density A >= log y + c_g + 2log2 + 1/2;
    # log-X loss (log(9D)+2)/2; 2log2-log3=log(4/3).
    alpha_constant=F(-43,8)+F(28,100)-F(1,2)-F(1,1024)
    ck(alpha_constant>F(-28,5),"relative_gamma_alpha_constant")
    alpha_boundary=F(17*693,2000)-F(28,5)
    ck(alpha_boundary>F(1,4),"alpha_at_cone_boundary")
    ck(128*F(1,2**8)<=F(1,2),"pole_relative_upper")
    ck(F(23)+F(1,2)+F(1,1024)<24,"relative_upper_constant")
    m=2*(D-1)
    ck(B<T*T-F(1,4) and C>2*B,"real_prefix_and_nonreal_tail")
    ck(1+B<2**81 and m+1<2**29 and t<=F(1,2**44),"cover_constants")
    # 4sqrt(pi t)<2^-19, S(1+B)<2^86, derivative squared
    # cover bound 256 (t sep)^2 (m+1)^3 <= 256 (t sep)^2 2^87.
    pre=F(1,2**19)*2**86*256*t*t*sep*sep*2**87
    ck(pre==F(1,256) and pre<F(1,16),"scaled_separated_cover")
    ck(t*B>2*D-1 and 3*t*B<2**37,"witness_tail_monotone")
    witlog=89+37*(2*D-2)
    gap=t*B-witlog
    ck(gap>8*10**9,"witness_tail_log_gap")
    wittail=F(1,8*10**9+1)
    ck(pre+wittail<F(1,4),"witness_cover_contradiction")
    ck(1+C<2**82 and t*(1+C)>2*(2*D-1),"intrinsic_tail_monotone")
    logfac=F(7,10)*(2*(D-1)*41+(2*D-1)*82)
    gap2=t*C/2-logfac
    ck(gap2>10**10,"intrinsic_tail_log_gap")
    nt=F(2*D*32,10**20)
    ck(nt<F(1,2),"all_time_relative_tail_bound")
    return {"rank":D,"t_star":str(t),"rank_time_cone":str(cone),
        "alpha_boundary_lower":str(alpha_boundary),"real_prefix_B":B,"separation":str(sep),
        "prefix_cover_upper":str(pre),"witness_log_gap_lower":str(gap),
        "witness_tail_upper":str(wittail),"large_time_log_gap_lower":str(gap2),
        "large_time_nonreal_fraction_upper":str(nt)}
def transpose(A):return list(map(list,zip(*A)))
def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in transpose(B)] for row in A]
def add(A,B,s=1):return [[x+s*y for x,y in zip(a,b)] for a,b in zip(A,B)]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def inverse(A):
    A=[list(map(F,r))+v for r,v in zip(A,eye(len(A)))];n=len(A)
    for i in range(n):
        k=next(k for k in range(i,n) if A[k][i])
        A[i],A[k]=A[k],A[i];p=A[i][i];A[i]=[v/p for v in A[i]]
        for j in range(n):
            if i!=j:
                p=A[j][i];A[j]=[x-p*y for x,y in zip(A[j],A[i])]
    return [r[n:] for r in A]
def det(A):
    A=[list(map(F,r)) for r in A];d=F(1)
    for i in range(len(A)):
        k=next((k for k in range(i,len(A)) if A[k][i]),None)
        if k is None:return F(0)
        if k!=i:A[i],A[k]=A[k],A[i];d=-d
        p=A[i][i];d*=p
        for j in range(i+1,len(A)):
            v=A[j][i]/p
            for k in range(i+1,len(A)):A[j][k]-=v*A[i][k]
    return d
def trace(A):return sum(A[i][i] for i in range(len(A)))
def transport(reals,pairs,phase):
    # Each pair has weight 2; square-root of total pair weight is 2.
    # t=0 proxy, or independent rational phase block, not actual xi.
    J=len(pairs);N=len(reals)+2*J
    old=[[F(0) for _ in range(J)] for _ in range(J)]
    olddet=F(1);rows=[]
    for d in range(1,N+1):
        R=[[F(x)**i for i in range(d)] for x in reals]
        for z,rot in zip(pairs,phase):
            v=[I.cmul(rot,I.cpow(z,i)) for i in range(d)]
            R.append([2*x[0] for x in v])
        S=[[2*I.cmul(rot,I.cpow(z,i))[1] for i in range(d)] for z,rot in zip(pairs,phase)]
        A=R+S
        P=matmul(transpose(A),A)
        K=add(P,matmul(transpose(S),S),-2)
        M=matmul(matmul(S,inverse(P)),transpose(S))
        delta=add(M,old,-1)
        ck(I.inertia(delta)[1]==0 and I.inertia(delta)[0]<=1,"intrinsic_rank_one_increment")
        ck(I.inertia(M)[1]==0 and I.inertia(add(eye(J),M,-1))[1]==0,"intrinsic_contraction")
        Md=add(eye(J),M,-2)
        ck(I.inertia(K)[1:]==I.inertia(Md)[1:],"signed_inertia_threshold")
        current=det(Md)
        ck(det(K)==det(P)*current,"intrinsic_determinant_factor")
        if olddet:
            Rinv=inverse(add(eye(J),old,-2))
            correction=trace(matmul(Rinv,delta))
            ck(current/olddet==1-2*correction,"intrinsic_local_gate")
        else:correction=None
        rows.append({"rank":d,"relative_trace":str(trace(M)),"relative_determinant":str(current),
                     "curvature_gate":None if correction is None else str(correction),
                     "signed_inertia":list(I.inertia(K))})
        old=M;olddet=current
    ck(old==eye(J),"full_discrete_pair_saturation")
    return rows
def controls():
    # Two distinct pairs, unit phase; then rotated rational unit phases.
    reals=[1,3]
    pairs=[(F(4),F(1,8)),(F(6),F(1,16))]
    one=transport(reals,pairs,[(F(1),F(0))]*2)
    two=transport(reals,pairs,[(F(3,5),F(4,5)),(F(-5,13),F(12,13))])
    ck(one[-1]["signed_inertia"]==[4,2,0] and two[-1]["signed_inertia"]==[4,2,0],"two_pair_exact_inertia")
    Cs=T*T+1;delta_exponent=10**20
    ck(2*Cs+2<2**86 and D*D*t==2048,"synthetic_prefix")
    ck(4096*F(693,1000)>2048,"synthetic_prefix_lower_dyadic")
    ck(2*D*(D-1)+2<2**58,"synthetic_derivative_prefactor")
    exponent=D+2+58+86*D*(D-1)
    ck(exponent+4096<delta_exponent,"synthetic_tiny_pair_control")
    ck(D+1<2**29 and 2+29*F(7,10)<32,"synthetic_S_upper")
    return {"synthetic_only":True,"two_pair_unit_phase":one,"two_pair_rational_phases":two,
            "uniform_rank_control":D,"high_pair_real_part":Cs,"imaginary_dyadic_exponent":-delta_exponent,
            "perturbation_derivative_log2_bound":exponent}
def main():
    data=actual();c=constants();neg=controls()
    print(json.dumps({"title":"SHDC intrinsic discrete curvature and rank 2^28",
        "actual":data,"analytic_constants":c,"negative_controls":neg,
        "checks":sum(COUNT.values())+sum(I.COUNTS.values()),"categories":COUNT,
        "prime_interval_categories":I.COUNTS,
        "inherited_height_reverified":False,"unknown_nonreal_pairs":"NOT EVALUATED","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
