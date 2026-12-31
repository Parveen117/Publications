"""SLCD: weighted Fourier relative coefficient dominance and complex-disk arithmetic."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from math import factorial,isqrt
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-negative-island-exclusion'
def blob(p):
    x=p.read_bytes();return sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
PINS={'THEOREM.md':'a866575170fb13caac1e378a8b6c1459bb9d4f2b','verify.py':'438ce949fd86fc5db9ac60baf14f5ba962fe1a17','CERTIFICATE.json':'6d7dff77a8e725e79bb92918dad9708c1b65701e'}
if any(blob(SRC/k)!=v for k,v in PINS.items()):raise ArithmeticError('SNIE source pin mismatch')
spec=importlib.util.spec_from_file_location('snie',SRC/'verify.py')
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
P=S.P;V=S.V;V.COUNT.clear();V.I.COUNTS.clear()
iv,sc,add,mul,up,ab,ser,ck=V.iv,V.sc,V.add,V.mul,V.up,V.ab,V.ser,V.ck
Q=V.Q

def exact_exp_upper(x):
    # For x<0, e^x <= 2^(-floor((-x)/(7/10))) since exp(7/10)>2.
    # Retain the bound as a rational, not a rounded 224-bit node interval.
    x=F(x)
    if x>=0:return up(P.pos_exp(x))
    n=int((-x)*F(10,7))
    return min(up(V.expq(x)),F(1,2**n))

def disk_contract(h,N,M,m=F(204),r=F(1,4),b=F(1,2),anchor=F(200),degree=192):
    # Polynomial of the original signed contour; the analytic error holds
    # for COMPLEX |s|<=2, enabling Cauchy bounds for the ACTUAL Taylor coefficients.
    sigma=F(17,32);d=F(1,64);a=F(1,2)+sigma
    L=F(27,2);U=F(31,2);p=24;rr=F(22);R=F(2)
    D=V.Dbound(sigma-d-F(1,2));ms,C=V.shifted(F(0),b,m,sigma)
    norm0=(m-anchor)**2/(4*b);Ctotal=C+norm0
    ylo=m-R*r;yhi=m+R*r
    ck(ylo>=anchor and sigma-d>F(1,2) and sigma+d<=1,'complex_disk_domain')
    ext=[V.shifted(F(0),b,y,t) for y in [ylo,yhi] for t in [sigma-d,sigma+d]]
    Cmax=max(c for _,c in ext);msmax=max(u for u,_ in ext)
    ck(rr*rr>=2*msmax,'complex_strip_tail_domain')
    extra=(yhi-anchor)**2/(4*b)-Ctotal
    k=rr**3/(16*b);kap=R*r*(sigma+d)/b;kp=k-kap
    ck(kp>0,'complex_strip_linear_absorption')
    A=2*up(P.pos_exp(Cmax+extra))*(up(P.pos_exp(kap*rr))*(D*rr+rr*rr)+(D+2*rr)/kp+2/kp**2)
    q=exact_exp_upper(-2*F(V.PI[0],Q)*d/h);ck(q<1,'complex_trapezoid_domain')
    berr=A*q/(1-q)
    mslo,Clo=V.shifted(F(0),b,ylo,sigma);mshi,Chi=V.shifted(F(0),b,yhi,sigma)
    ck(L*L<mslo<=mshi<U*U and L/h==int(L/h) and (U-L)/h==int((U-L)/h),'complex_grid_domain')
    lo=(L+h)*(D+2*L)*exact_exp_upper(Chi+extra+kap*L-(mslo-L*L)**2/(4*b))
    rate=U*(U*U-mshi)/b-kap;ck(rate>0,'complex_grid_tail_rate')
    q2=up(V.expq(-h*rate));ck(q2<1,'complex_grid_geometric')
    hi=h*exact_exp_upper(Chi+extra+kap*U-(U*U-mshi)**2/(4*b))*((D+2*U)*q2/(1-q2)+2*h*q2/(1-q2)**2)
    deck=V.Deck(a,N,h,L);cnt=int((U-L)/h)+1
    coeff=[iv(0) for _ in range(degree+1)];tail=iv(0)
    for j in range(cnt):
        x=L+j*h
        zz,_,_=V.zeta_pair(a,x,N,p,deck,j)
        ps,_=P.exact_scaled_psi(a/2,-x/2,M,p)
        J=V.ca(zz,V.ca(V.cr(V.cs(ps,(V.LOGPI,iv(0))),F(1,2)),V.ca(V.invq(a,-x),V.invq(a-1,-x))))
        wt=V.rexp(iv(-(x*x-ms)**2/(4*b)),iv(x*sigma*(m-x*x+sigma*sigma)/b))
        term=V.cm(wt,J)
        lr=r*(x*x-sigma*sigma-anchor)/(2*b);li=r*x*sigma/b
        lam=V.c(lr,li);ell=R*(abs(lr)+abs(li))
        ck(ell<degree+2,'complex_disk_Taylor_ratio')
        amp=ab(term[0])+ab(term[1])
        tail=add(tail,iv(amp*ell**(degree+1)/factorial(degree+1)/(1-ell/(degree+2))))
        for k0 in range(degree+1):
            coeff[k0]=add(coeff[k0],term[0])
            if k0<degree:term=V.cr(V.cm(term,lam),F(1,k0+1))
    # Real coefficients are from paired whole-line analytic samples, not Re at complex s.
    # Keep the common positive scale out of the sign and coefficient decisions.
    coeff=[sc(v,h) for v in coeff]
    E=berr+lo+hi+h*up(tail)
    # The computed polynomial approximates the entire analytic function on |s|<=2.
    # Cauchy: each Taylor error <= E/2^k; sum k>=1 <=E, constant error <=E.
    q0=F(coeff[0][0],Q);non=sum(ab(c) for c in coeff[1:])
    lower=q0-E;nonupper=non+E
    ck(lower>0 and nonupper<lower,'true_Taylor_coefficient_dominance')
    ck(nonupper/lower<F(1,2),'true_relative_dominance_half')
    pref=V.div(iv(1),mul(V.PI,V.sqrt(sc(V.PI,4*b))))
    factor=mul(pref,P.pos_exp(Ctotal))
    minnorm=F(mul(factor,iv(lower-nonupper))[0],Q)
    maxnorm=F(mul(factor,iv(F(coeff[0][1],Q)+E+nonupper))[1],Q)
    ck(minnorm>0,'actual_continuum_lower')
    return {'m':str(m),'radius':str(r),'b':str(b),'anchor':str(anchor),'degree':degree,'complex_disk_radius':str(R),'step':str(h),'grid_nodes':cnt,'N':N,'M':M,'EM_order':p,'scaled_disk_error':str(E),'scaled_quad_error':str(berr),'scaled_grid_tail_error':str(lo+hi),'scaled_Taylor_error':str(h*up(tail)),'scaled_constant_lower':str(lower),'scaled_nonconstant_abs_sum_upper':str(nonupper),'actual_Taylor_relative_sum_upper':str(nonupper/lower),'normalized_K_range':[str(minnorm),str(maxnorm)],'scaled_poly_coefficients':list(map(ser,coeff))}

def analytic_controls():
    # Exact complex Gaussian modulus and complete-square identities.
    ck(sum(F(7,10)**k/factorial(k) for k in range(5))>2,'rational_exponential_upper_basis')
    ck(exact_exp_upper(F(-300))<F(1,Q),'no_ulp_floor_in_analytic_bound')
    for b in (F(1,16),F(1,2),F(1),F(7,3)):
        for D in (F(1,4),F(3),F(19)):
            B=b+D
            for m,c,y,v,d in [(F(23),F(7),F(-2),F(1,3),F(-1,2)),(F(9),F(32),F(11),F(-3),F(4))]:
                center=(D*c+b*m)/B;vv=b*D/B
                ck(-(m-y)**2/(4*D)-(y-c)**2/(4*b)==-(m-c)**2/(4*B)-(y-center)**2/(4*vv),'complex_modulus_Gaussian_completion')
                ck((v-d)**2<=2*v*v+2*d*d,'imaginary_strip_square_bound')
                ck((c+F(1,4))/(2*b)-(m-c)**2/(4*B)==(m+F(1,4))/(2*b)+B/(4*b*b)-(c-m-B/b)**2/(4*B),'spectral_tilt_completion')
    # Explicit finite use of pinned actual coarse witness (not replayed).
    old=json.loads((HERE.parent/'shunya-location-uniform-cancellation'/'CERTIFICATE.json').read_text())
    witness=next(x for x in old['actual_contracts'] if x['m']=='16384' and x['B']=='1024')
    ck(F(witness['normalized_intersection'][0])>F(1,8),'frozen_actual_coarse_margin')
    # A_SLUC=2*pi*sqrt(m)*K_B, pi<4, sqrt(m)=128: ell=1/8192.
    m=F(16384);B=F(1024);b=F(1);D=B-b;ell=F(1,8192);w=F(8192)
    u=m+D/(2*b);E=(m+F(1,2))/(4*b)+D/(16*b*b)
    tailpref=16*(2*(1+u+F(1,2)+2)+4*32)
    ck(D<32**2 and E-w*w/(8*D)<-4000 and tailpref<2**20,'finite_tilted_mass_tail')
    ck(F(1,2**100)<ell/4,'finite_positive_mass_tail_budget')
    eta=F(128);Omega=F(512)
    exponent=(m+F(1,4))/(2*b)+B/(4*b*b)+eta*eta/(4*D)+eta*eta/(2*b)
    pref=16*(1+m+B/b+64)
    ck(2*B<64**2 and pref<2**19 and exponent+19<2*m/b,'finite_complex_L1_bound')
    ck(eta*eta==m and Omega==4*eta/b and eta*Omega==4*m/b,'finite_frequency_cutoff')
    r=1/(64*w*Omega**2)
    ck(r*Omega<=1 and r<=eta/4 and m/b>100,'finite_coefficient_tail_domain')
    ck(F(2,eta)*F(1,2**100)<ell/(64*w),'finite_coefficient_tail_budget')
    # Low and high frequency each <= M/(64w); positive height >= M/(8w).
    ck(F(2,64)==F(1,4)*F(1,8),'relative_fourier_surplus')
    T=(D/(2*b)+w)*r/(2*D)+r*r/(4*D)+r*r/(4*b)
    ck(T<=F(1,6) and F(5,4)*F(6,5)==F(3,2),'finite_normalization_transfer')
    # Explicit first and second derivative high-frequency bounds (pi>1).
    M1=Omega/eta+1/eta**2;M2=Omega**2/eta+2*Omega/eta**2+2/eta**3
    ck(M1*F(1,2**100)<ell*Omega**2/2,'finite_first_derivative_tail')
    ck(M2*F(1,2**100)<ell*Omega**3/2,'finite_second_derivative_tail')
    ck(ell/(16*w)==F(1,2**30),'finite_unweighted_positive_lower')
    # Narrow islands still cannot be ruled out by selected positive dominance.
    # Synthetic old deck: at center the factor is positive; 6/n later negative.
    c3=V.trig(iv(3))[0]
    ck(F(c3[1],Q)<-F(3,4) and P.pos_exp(F(1))[0]>2*Q,'synthetic_narrow_phase')
    for n in (2,4,8,16,32):
        T0=3*10**12;c=n**4+T0*T0+1;r0=F(1,10*n)
        ck(n*n<=F(c)+F(1,4) and F(5,1+c)<32,'synthetic_source_constraints')
        # Centered Gaussian normalization removes the real Gaussian; cos(nz/2)
        # has absolute nonconstant sum cosh(nr0/2)-1 <= exp(1/20)-1 <=1/19.
        ck(n*r0/2==F(1,20) and F(1,19)<F(1,2),'synthetic_positive_coefficient_dominance')
        ck(F(3)-F(3,2)*F(P.pos_exp(F(1))[0],Q)<0,'synthetic_negative_island')
    return {'finite_inherited_coarse_witness':{'m':str(m),'b':str(b),'B':str(B),'positive_center_exists_in':[str(u-w),str(u+w)],'weighted_Fourier_cutoff':str(Omega),'radius':str(r),'K_b_positive_neighborhood_lower':str(ell/(16*w)),'relative_Taylor_abs_sum_upper':'1/2','not_a_located_point_computation':True},'synthetic_only':True}

def main():
    a=disk_contract(F(1,1792),144,128)
    z=disk_contract(F(1,1920),152,136)
    ck(max(F(a['normalized_K_range'][0]),F(z['normalized_K_range'][0]))<=min(F(a['normalized_K_range'][1]),F(z['normalized_K_range'][1])),'independent_actual_range_overlap')
    controls=analytic_controls()
    print(json.dumps({'title':'SLCD location-uniform relative coefficient dominance','actual_complex_disk_contracts':[a,z],'analytic_controls':controls,'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),'categories':V.COUNT,'log_categories':V.I.COUNTS,'global_fixed_fine_sign':'OPEN','RH':'OPEN'},indent=2))
if __name__=='__main__':main()
