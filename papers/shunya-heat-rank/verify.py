"""SHRP: exact fresh arithmetic, analytic constants and synthetic rank controls.
No previous certificate replay; no numerical evaluation of unknown zeros.
"""
from fractions import Fraction as F
from math import factorial, comb
from pathlib import Path
from hashlib import sha1
import importlib.util
import json
HERE=Path(__file__).resolve().parent
def blob(p):
    b=p.read_bytes();return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
p=HERE.parent/"shunya-arithmetic-abel-inertia"/"verify.py"
if blob(p)!="7cdc037d67f0ba0847a42172b3a874b9352c3566" or blob(HERE.parent/"shunya-heat-uniform"/"THEOREM.md")!="5295cc2baf9a7db892b09b724821de37c2e0c0ee":
    raise ArithmeticError("source pin mismatch")
spec=importlib.util.spec_from_file_location("saai",p)
I=importlib.util.module_from_spec(spec);spec.loader.exec_module(I);I.COUNTS.clear()
COUNT={}
def ck(x,k):
    if not x:raise ArithmeticError(k)
    COUNT[k]=COUNT.get(k,0)+1
def conv(p,q):
    c=[F(0)]*(len(p)+len(q)-1)
    for j,v in enumerate(p):
        for k,w in enumerate(q):c[j+k]+=v*w
    return c
def inner(p,q,h):return sum(v*h[j] for j,v in enumerate(conv(p,q)))
def ser(seq):return [str(v) for v in seq]
T=3*10**12;B=10**22;D=16;sep=F(1,2**64);t0=F(1,2**64)
ct=1-F(1,2*T*T)
def arithmetic():
    ret=[]
    for s in (53,55):
        h0,np0,nt0=I.moments(s,128,512,2*D)
        h1,np1,nt1=I.moments(s,256,768,2*D)
        h=[I.iv(0)]+[(max(x[0],y[0]),min(x[1],y[1])) for x,y in zip(h0[1:],h1[1:])]
        ck(all(l<=u for l,u in h),"fresh_interval_overlap")
        a=(F(s)-F(1,2))**2
        U=h[1][1]/ct;S=(1+F(1,2)/a)*U
        ck(0<h[1][0] and U<32 and S<32,"actual_absolute_source_bound")
        tail=[U*(a/(a+B))**(k-1) for k in range(2,2*D+1)]
        low=[I.add(h[k],I.iv(-e,e)) for k,e in zip(range(2,2*D+1),tail)]
        mid=[(l+u)/2 for l,u in low];err=[(u-l)/2 for l,u in low]
        # basis p(u)=u q(u), q_j monic degree j.
        # midpoint orthogonalization is ONLY a preconditioner: exact interval
        # checks against original moments decide positive definiteness.
        Q=[];norm=[];sc=[]
        for j in range(D):
            q=[F(0)]*j+[F(1)]
            for v,n in zip(Q,norm):
                z=inner(q,v,mid)/n
                for k,w in enumerate(v):q[k]-=z*w
                q=[F(round(w*2**192),2**192) for w in q]
            n=inner(q,q,mid)
            ck(n>0 and q[-1]==1,"preconditioner_monic_midpoint")
            scale=F(1)
            while scale*scale*n<F(1,2):scale*=2
            while scale*scale*n>2:scale/=2
            Q.append(q);norm.append(n);sc.append(scale)
        P=[[w*v for v in q] for q,w in zip(Q,sc)]
        G=[]
        for p in P:
            row=[]
            for q in P:
                c=conv(p,q);z=sum(v*mid[j] for j,v in enumerate(c))
                e=sum(abs(v)*err[j] for j,v in enumerate(c))
                row.append((z-e,z+e))
            G.append(row)
        margins=[G[j][j][0]-sum(max(abs(l),abs(u)) for k,(l,u) in enumerate(G[j]) if k!=j) for j in range(D)]
        ck(min(margins)>F(1,2),"actual_preconditioned_real_prefix_margin")
        monic=F(1,2)/sc[-1]**2
        cover=U*(sep/a)**2
        ck(monic>cover and B<T*T-F(1,4),"actual_16_separated_marks")
        ret.append({"s":s,"a":str(a),"prime_cutoffs":[128,256],"gamma_shifts":[512,768],
            "prime_counts":[np0,np1],"prime_power_counts":[nt0,nt1],
            "moments_h1_to_h32":[ser(x) for x in h[1:]],"U_upper":str(U),"S_upper":str(S),
            "real_prefix_B":B,"separation":str(sep),"prefix_moment_intervals_h2_to_h32":[ser(x) for x in low],
            "monic_q_coefficients":[ser(q) for q in Q],"dyadic_scales":ser(sc),
            "row_margin_lower_bounds":ser(margins),"monic_norm_lower":str(monic),"cover_norm_upper":str(cover)})
    return ret
def constants():
    Y=2**20
    psi=I.scale(I.gamma_terms(F(1,2),192,1)[1],2)
    ck(I.sub(psi,I.LOGPI)[0]>-7 and I.LOG2[0]>F(2,3),"gamma_density_constants")
    ck((Y.bit_length()-2)*F(2,3)-F(21,2)>2,"gamma_density_high_lower")
    ck(t0*Y*Y<=F(1,4*D),"laguerre_low_interval")
    # e^(1/2)<2 by strict comparison to geometric series; a_j/j! <=1.
    mass=8*D*Y*F(1,2**32)
    ck(2-9*mass>1,"gamma_density_positive_margin")
    ck(F(1,32)/t0>=128,"gaussian_prime_split")
    # Fresh upper bound for derivative prime term: N! (64t)^N
    N=16
    ex=factorial(N)*(64*t0)**N
    a=[F(1)];bp=[F(1)];r=[F(0),-F(1)]
    for j in range(1,2*D-1):
        a.append(a[-1]*F(2*j-1,2))
        bp.append(sum(abs(v)*2**k*factorial(k) for k,v in enumerate(r)))
        rr=[F(0)]*(len(r)+1)
        for k,v in enumerate(r):rr[k+1]+=v;rr[k]-=(j+k)*v
        r=rr
    P=[[(-1)**(j-k)*F(comb(j,k),factorial(j))*a[j]/a[k] for k in range(j+1)] for j in range(D)]
    diag=[a[j]/factorial(j) for j in range(D)]
    for i,p in enumerate(P):
        for j,q in enumerate(P):
            ck(inner(p,q,a)==(diag[i] if i==j else 0),"laguerre_exact_gram")
    E=[2*ex*sum(comb(k,j)*a[k-j]*bp[j] for j in range(k+1)) for k in range(2*D-1)]
    err=max(sum(sum(abs(v)*E[k] for k,v in enumerate(conv(p,q))) for q in P) for p in P)
    ck(err<min(diag)/2,"prime_perturbation_relative_norm")
    C=F(T*T,2)
    ck(C>2*B and t0*(1+C)>2*(2*D-1),"large_time_relative_envelope_monotone")
    ck(1+C<2**85 and t0*C/2>100000,"large_time_exponent")
    expo=2*(D-1)*65+(2*D-1)*85
    ck(expo<10000 and F(D*32,90001)<F(1,2),"large_time_relative_tail_bound")
    return {"T":T,"B":B,"dimension":D,"small_time_t0":str(t0),"Y":Y,
        "gamma_low_mass_fraction_upper":str(mass),"gamma_relative_margin_lower":str(2-9*mass),
        "prime_exp_bound":str(ex),"prime_gram_row_error_upper":str(err),
        "laguerre_min_diagonal":str(min(diag)),"relative_tail_log_positive_part_upper":expo,
        "large_time_relative_tail_upper":str(F(D*32,90001))}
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
def controls():
    # Taylor-jet at t=0 of a conjugate-symmetric synthetic three-node heat deck.
    bank=[((F(1),F(0)),1),((F(2),F(1,2)),1),((F(2),F(-1,2)),1)]
    h=[I.moment(bank,k) for k in range(9)]
    def minor(r,c):return det([[h[i+j] for j in c] for i in r])
    vals=[]
    for n in range(1,4):
        r=list(range(n));v=list(range(n-1))+[n]
        d=minor(r,r);dp=-minor(r,v);dpp=minor(v,v)
        ck(minor(r+[n],r+[n])*minor(r[:-1],r[:-1])==d*dpp-dp*dp,"toda_exact_identity")
        vals.append([str(d),str(dp),str(dpp)])
    ck(F(vals[1][0])>0 and F(vals[2][0])<0,"positive_rank_two_negative_next_curvature")
    # Exact rational phase congruence: a unit complex phase rotates, not erases,
    # one negative direction per distinct pair. Rational weights are proxies.
    for co,si in [(F(1),F(0)),(F(3,5),F(4,5)),(F(-5,13),F(12,13)),(F(-1),F(0))]:
        M=[[2*co,2*si],[2*si,-2*co]]
        ck(det(M)==-4 and I.inertia(M)==(1,1,0),"nonreal_phase_index_invariant")
    # Uniform-rank synthetic family at D=16 (not xi): low real marks 1,...,D,
    # high pair C_s +/- i*2^-25000. At low time derivative of determinant
    # in displacement is bounded by 2^22000, at high time same tail lemma.
    C=T*T+1;R=2*C+2
    ck(R<2**86 and 2**(D+2)*(2*D*(D-1)+2)<2**28,"synthetic_derivative_prefactor")
    ck(28+86*D*(D-1)<22000 and 22000-25000<-2,"synthetic_small_imaginary_perturbation")
    ck(D*D*t0<1 and C>2*D and C<2**85,"synthetic_uniform_boundary")
    ck(t0*C/2>100000 and D+2<32,"synthetic_large_time_bound")
    # Rational full evaluation control, unshifted degree 0,...,D+1.
    bank2=[((F(j),F(0)),1) for j in range(1,D+1)]+[((F(D+1),F(1,16)),1),((F(D+1),F(-1,16)),1)]
    h2=[I.moment(bank2,k) for k in range(2*D+3)]
    ck(I.inertia([[h2[i+j] for j in range(D+2)] for i in range(D+2)])==(D+1,1,0),"synthetic_full_negative_index")
    return {"synthetic_only":True,"toda_rank_1_to_3_D_Dprime_Dsecond":vals,
        "uniform_finite_rank":D,"high_pair_real_part":C,"imaginary_dyadic_exponent":-25000,
        "full_rational_proxy_inertia":[D+1,1,0]}
def main():
    data=arithmetic();cs=constants();neg=controls()
    print(json.dumps({"title":"SHRP actual uniform heat rank and transport",
        "actual":data,"analytic_constants":cs,"controls":neg,
        "checks":sum(COUNT.values())+sum(I.COUNTS.values()),"categories":COUNT,
        "fresh_interval_check_categories":I.COUNTS,"inherited_height_reverified":False,
        "unknown_nonreal_pairs":"NOT EVALUATED","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
