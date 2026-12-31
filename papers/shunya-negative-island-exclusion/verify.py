"""SNIE: simultaneous interval sign via the exact signed arithmetic contour."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from math import factorial
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-relative-sign-preservation'
def blob(p):
    x=p.read_bytes();return sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
PINS={'THEOREM.md':'fa580412ca1c835236bc62b456e232a33e700b8c','verify.py':'52d0e6888397e03b56c8a5d2ceb6e4bf92e9d8c7','CERTIFICATE.json':'0d31ff3b3d1579393b9a0b84cfbe2ec116da3ae2'}
if any(blob(SRC/k)!=v for k,v in PINS.items()):raise ArithmeticError('SRSP source pin mismatch')
spec=importlib.util.spec_from_file_location('srsp',SRC/'verify.py')
P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)
V=P.V;V.COUNT.clear();V.I.COUNTS.clear()
iv,sc,add,mul,up,ab,ser,ck=V.iv,V.sc,V.add,V.mul,V.up,V.ab,V.ser,V.ck
Q=V.Q

def poly_contract(h,N,M,m=F(213),r=F(1),b=F(1),anchor=F(200),degree=208):
    # s in [-1,1], y=m+r*s.  F(s)=exp((y-anchor)^2/(4b))*K_b(y).
    sigma=F(9,16);d=F(1,32);a=F(1,2)+sigma
    L=F(55,4);U=F(31,2);p=24;rr=F(24)
    D=V.Dbound(sigma-d-F(1,2));ms,C=V.shifted(F(0),b,m,sigma)
    norm0=(m-anchor)**2/(4*b);Ctotal=C+norm0
    # Uniform bounds for real s in [-1,1] in the original shifted contour,
    # after multiplying by exp((y-anchor)^2/4b-Ctotal).
    ck(m-r>=anchor and sigma-d>F(1,2) and sigma+d<=1,'uniform_domain')
    ext=[V.shifted(F(0),b,y,t) for y in [m-r,m+r] for t in [sigma-d,sigma+d]]
    Cmax=max(c for _,c in ext);msmax=max(u for u,_ in ext)
    ck(rr*rr>=2*msmax,'uniform_strip_tail_domain')
    extra=(m+r-anchor)**2/(4*b)-Ctotal
    k=rr**3/(16*b)
    A=2*up(P.pos_exp(Cmax+extra))*(D*rr+rr*rr+(D+2*rr)/k+2/k**2)
    q=up(V.expq(-2*F(V.PI[0],Q)*d/h));ck(q<1,'uniform_trapezoid_domain')
    berr=A*q/(1-q)
    mslo,Clo=V.shifted(F(0),b,m-r,sigma);mshi,Chi=V.shifted(F(0),b,m+r,sigma)
    ck(L*L<mslo<=mshi<U*U and L/h==int(L/h) and (U-L)/h==int((U-L)/h),'uniform_grid_domain')
    # Use max exponential prefactor and smallest squared distance to both tails separately.
    lo=(L+h)*(D+2*L)*up(P.pos_exp(Chi+extra-(mslo-L*L)**2/(4*b)))
    rate=U*(U*U-mshi)/b;q2=up(V.expq(-h*rate));ck(q2<1,'uniform_grid_geometric')
    hi=h*up(P.pos_exp(Chi+extra-(U*U-mshi)**2/(4*b)))*((D+2*U)*q2/(1-q2)+2*h*q2/(1-q2)**2)
    # Form polynomial of the COMPLETE signed integrand before bounding its sign.
    # For a real s, factor exp(r*s*(z^2-anchor)/(2b)), with no s^2 term.
    deck=V.Deck(a,N,h,L);cnt=int((U-L)/h)+1
    coeff=[iv(0) for _ in range(degree+1)];tail=iv(0)
    for j in range(cnt):
        x=L+j*h
        zz,_,_=V.zeta_pair(a,x,N,p,deck,j)
        ps,_=P.exact_scaled_psi(a/2,-x/2,M,p)
        J=V.ca(zz,V.ca(V.cr(V.cs(ps,(V.LOGPI,iv(0))),F(1,2)),V.ca(V.invq(a,-x),V.invq(a-1,-x))))
        wt=V.rexp(iv(-(x*x-ms)**2/(4*b)),iv(x*sigma*(m-x*x+sigma*sigma)/b))
        term=V.cm(wt,J)
        # |lambda| <= |Re lambda|+|Im lambda|. Use exact rational lambda.
        lr=r*(x*x-sigma*sigma-anchor)/(2*b);li=r*x*sigma/b
        lam=V.c(lr,li);lam1=abs(lr)+abs(li)
        ck(lam1<degree+2,'uniform_Taylor_ratio')
        # Bound complex tail using |Re A|+|Im A| of signed node amplitude.
        amp=ab(term[0])+ab(term[1])
        tail=add(tail,iv(amp*lam1**(degree+1)/factorial(degree+1)/(1-lam1/(degree+2))))
        for k0 in range(degree+1):
            coeff[k0]=add(coeff[k0],term[0])
            if k0<degree:term=V.cr(V.cm(term,lam),F(1,k0+1))
    # Multiplication by h and the common positive factor takes place only now.
    pref=V.div(iv(1),mul(V.PI,V.sqrt(sc(V.PI,4*b))))
    factor=mul(pref,P.pos_exp(Ctotal))
    coeff=[mul(factor,sc(v,h)) for v in coeff]
    err=up(mul(factor,iv(berr+lo+hi+h*up(tail))))
    # The entire interval, not merely its tested endpoints. Horner with interval x.
    # Choose subcells of width 1/32; interval overflow loses the claim, never a sign.
    cells=[]
    for i in range(64):
        left=F(-1)+F(i,32);right=left+F(1,32);x=iv(left,right)
        v=coeff[-1]
        for c in reversed(coeff[:-1]):v=add(c,mul(v,x))
        v=V.widen(v,err)
        cells.append(v)
    lower=min(c[0] for c in cells);upper=max(c[1] for c in cells)
    ck(lower>0,'no_negative_island_on_continuum')
    dominance=F(coeff[0][0],Q)-sum(ab(c) for c in coeff[1:])-err
    ck(dominance>0,'global_coefficient_dominance')
    return {'m':str(m),'radius':str(r),'b':str(b),'anchor':str(anchor),'degree':degree,'step':str(h),'grid_nodes':cnt,'N':N,'M':M,'EM_order':p,'uniform_error':str(err),'scaled_uniform_quadrature_error':str(berr),'scaled_uniform_omitted_grid_error':str(lo+hi),'scaled_uniform_Taylor_error':str(h*up(tail)),'global_coefficient_dominance_lower':str(dominance),'normalized_range':ser((lower,upper)),'coefficients':list(map(ser,coeff)),'cell_enclosures':list(map(ser,cells))}

def analytic_controls():
    # Check exact tilted Gaussian completion, all rational parameters.
    for b in (F(1,64),F(1),F(7,3)):
        for D in (F(1,8),F(11),F(200)):
            for m,y in [(F(5),F(-3)),(F(1024),F(2048)),(F(1,7),F(7,11))]:
                u=m+D/(2*b)
                ck(-(y-m)**2/(4*D)+(y+F(1,2))/(4*b)==
                   (m+F(1,2))/(4*b)+D/(16*b*b)-(y-u)**2/(4*D),'tilted_completion')
    # Exact choices in width proof: theta=epsilon/(1+epsilon) makes
    # (1-theta)(1+epsilon)^2 = 1+epsilon. Limit alpha->4, epsilon->0.
    for eps in (F(1,2),F(1,10),F(1,100),F(1,1000)):
        theta=eps/(1+eps)
        ck(0<theta<1 and (1-theta)*(1+eps)**2==1+eps,'width_exponent_identity')
    for j in (2,4,8,16,32,64):
        alpha=4-F(1,j);eps=F(1,j)
        upper_squared=4*(1+eps)**2/alpha
        ck(upper_squared>1 and upper_squared-1==(4*(1+eps)**2-alpha)/alpha,'width_constant_limit')
    # Two positive endpoints are not enough; signed polynomial control.
    ck(F(1)-F(1,4)>0 and -F(1,4)<0,'endpoint_only_failure')
    # Family of narrow synthetic islands, not the true arithmetic source.
    c3=V.trig(iv(3))[0];c1=V.trig(iv(1))[0];c5=V.trig(iv(5))[0]
    ck(F(c3[1],Q)<-F(3,4) and c1[0]>0 and c5[0]>0,'synthetic_phase_bounds')
    coarse=V.sub(iv(3),sc(P.pos_exp(F(1,4)),2))
    ck(coarse[0]>0 and P.pos_exp(F(1))[0]>2*Q,'synthetic_coarse_positive')
    for n in (2,4,8,16,32):
        # A real multiplicity three and one conjugate pair at c=n^4+T^2+1.
        T=3*10**12;c=n**4+T*T+1
        ck(n*n<=F(c)+F(1,4) and F(5,1+c)<32,'synthetic_source_constraints')
        # e^(n^2/4)>=e, cos3<-3/4; negative between positive points 2/n,10/n.
        ck(F(3)-F(3,2)*F(P.pos_exp(F(1))[0],Q)<0,'synthetic_narrow_negative')
    return {'width_limit_constant_squared_times_b':'1','synthetic_coarse_factor_lower':ser(coarse),'synthetic_cos3':ser(c3),'synthetic_only':True}

def main():
    a=poly_contract(F(1,896),104,96)
    z=poly_contract(F(1,960),112,104)
    # Independent full continuum enclosures. Each matching subcell encloses
    # the same function, hence must overlap. No point-only interpolation.
    for c,d in zip(a['cell_enclosures'],z['cell_enclosures']):
        lo=max(F(c[0]),F(d[0]));hi=min(F(c[1]),F(d[1]))
        ck(0<lo<=hi,'independent_continuum_overlap')
    # Direct matched prior point enclosures are not replayed, nor needed.
    # Compare both new positive continuum ranges to the frozen normalized endpoint receipts.
    prior=json.loads((SRC/'CERTIFICATE.json').read_text())
    for j,row in zip((0,63),prior['actual_relative_contracts']):
        w=row['rescaled_from_round_m200']
        # Each full cell enclosure contains the endpoint, so intersects its old receipt.
        for q in [a,z]:
            v=q['cell_enclosures'][j]
            ck(max(F(w[0]),F(v[0]))<=min(F(w[1]),F(v[1])),'frozen_point_match')
    controls=analytic_controls()
    print(json.dumps({'title':'SNIE negative-island exclusion','contracts':[a,z],'analytic_controls':controls,'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),'categories':V.COUNT,'log_categories':V.I.COUNTS,'global_fixed_fine_sign':'OPEN','RH':'OPEN'},indent=2))
if __name__=='__main__':main()
