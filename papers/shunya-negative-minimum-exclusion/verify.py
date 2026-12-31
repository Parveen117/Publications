"""SANM: actual stationary minimum enclosure and local Poisson source exclusion."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from math import factorial
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-location-uniform-dominance'
def blob(p):
    x=p.read_bytes();return sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
PINS={'THEOREM.md':'0454b80300668c89f0db853b8b9d305fb93d9c15','verify.py':'91eb757d6e45c15300deefcadcf6290e79269b10','CERTIFICATE.json':'052e8b0b81d81b501cf63244ce091262e91c6e5f'}
if any(blob(SRC/k)!=v for k,v in PINS.items()):raise ArithmeticError('SLCD source pin mismatch')
spec=importlib.util.spec_from_file_location('slcd',SRC/'verify.py')
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
P=S.P;V=S.V;V.COUNT.clear();V.I.COUNTS.clear()
iv,sc,add,mul,up,ab,ser,ck=V.iv,V.sc,V.add,V.mul,V.up,V.ab,V.ser,V.ck
Q=V.Q

def minimum_contract(h,N,M,b=F(32),m=F(641,2),r=F(1,2),degree=96):
    # Same actual signed contour, complex-disk remainder as SLCD-5.
    # Anchor m itself. Recentered s real, y=m+r*s.
    sigma=F(3,4);d=F(1,8);a=F(1,2)+sigma;L=F(27,2);U=F(43,2);R=F(2);X=F(26);p=24
    D0=V.Dbound(sigma-d-F(1,2));ms,C=V.shifted(F(0),b,m,sigma);C0=C
    ylo=m-R*r;yhi=m+R*r;extra=(R*r)**2/(4*b)-C0
    ext=[V.shifted(F(0),b,y,t) for y in (ylo,yhi) for t in (sigma-d,sigma+d)]
    Cmax=max(c for _,c in ext);msmax=max(v for v,_ in ext)
    ck(ylo>0 and sigma-d>F(1,2) and sigma+d<=1 and X*X>=2*msmax,'minimum_disk_domain')
    kap=R*r*(sigma+d)/b;k=X**3/(16*b);kp=k-kap
    ck(kp>0,'minimum_strip_absorption')
    A=2*up(P.pos_exp(Cmax+extra))*(up(P.pos_exp(kap*X))*(D0*X+X*X)+(D0+2*X)/kp+2/kp**2)
    q=S.exact_exp_upper(-2*F(V.PI[0],Q)*d/h);ck(q<1,'minimum_quad_domain');berr=A*q/(1-q)
    mslo,Clo=V.shifted(F(0),b,ylo,sigma);mshi,Chi=V.shifted(F(0),b,yhi,sigma)
    ck(L*L<mslo<=mshi<U*U and L/h==int(L/h) and (U-L)/h==int((U-L)/h),'minimum_grid_domain')
    lo=(L+h)*(D0+2*L)*S.exact_exp_upper(Chi+extra+kap*L-(mslo-L*L)**2/(4*b))
    rate=U*(U*U-mshi)/b-kap;ck(rate>0,'minimum_grid_tail_rate');q2=up(V.expq(-h*rate));ck(q2<1,'minimum_grid_geometric')
    hi=h*S.exact_exp_upper(Chi+extra+kap*U-(U*U-mshi)**2/(4*b))*((D0+2*U)*q2/(1-q2)+2*h*q2/(1-q2)**2)
    deck=V.Deck(a,N,h,L);cnt=int((U-L)/h)+1
    coeff=[iv(0) for _ in range(degree+1)];tail=iv(0)
    for j in range(cnt):
        x=L+j*h;zz,_,_=V.zeta_pair(a,x,N,p,deck,j);ps,_=P.exact_scaled_psi(a/2,-x/2,M,p)
        J=V.ca(zz,V.ca(V.cr(V.cs(ps,(V.LOGPI,iv(0))),F(1,2)),V.ca(V.invq(a,-x),V.invq(a-1,-x))))
        wt=V.rexp(iv(-(x*x-ms)**2/(4*b)),iv(x*sigma*(m-x*x+sigma*sigma)/b));term=V.cm(wt,J)
        lr=r*(x*x-sigma*sigma-m)/(2*b);li=r*x*sigma/b;lam=V.c(lr,li);ell=R*(abs(lr)+abs(li))
        ck(ell<degree+2,'minimum_Taylor_ratio')
        amp=ab(term[0])+ab(term[1]);tail=add(tail,iv(amp*ell**(degree+1)/factorial(degree+1)/(1-ell/(degree+2))))
        for j0 in range(degree+1):
            coeff[j0]=add(coeff[j0],term[0])
            if j0<degree:term=V.cr(V.cm(term,lam),F(1,j0+1))
    coeff=[sc(c,h) for c in coeff];e=berr+lo+hi+h*up(tail)
    q1=[sc(coeff[j],j) for j in range(1,degree+1)]
    q2p=[sc(coeff[j],j*(j-1)) for j in range(2,degree+1)]
    a0=r*r/(2*b)
    def horner(c,x):
        z=c[-1]
        for v in reversed(c[:-1]):z=add(v,mul(z,x))
        return z
    def jet(x):
        # Cauchy radius 1 about every real s in [-1,1]; E, E, 2E errors.
        W=V.widen(horner(coeff,x),e);W1=V.widen(horner(q1,x),e);W2=V.widen(horner(q2p,x),2*e)
        ell=sc(x,a0)
        K1=V.sub(W1,mul(ell,W))
        K2=add(V.sub(W2,sc(mul(ell,W1),2)),mul(V.sub(V.sq(ell),iv(a0)),W))
        return W,K1,K2
    cells=[]
    for j in range(128):
        l=F(-1)+F(j,64);u=l+F(1,64)
        W,K1,K2=jet(iv(l,u));ck(W[0]>0 and K2[0]>0,'positive_strict_convex_minimum_cell')
        cells.append((W,K1,K2))
    # K_s' sign = sign of K1, K_ss'' sign = sign of K2.
    a1=jet(iv(-1))[1];b1=jet(iv(1))[1]
    ck(a1[1]<0 and b1[0]>0,'stationary_minimum_endpoint_signs')
    l=F(-1);u=F(1)
    method='signed_bisection'
    for j in range(24):
        mid=(l+u)/2;d1=jet(iv(mid))[1]
        if d1[1]<0:l=mid
        elif d1[0]>0:u=mid
        else:
            # Unique root already proved. MVT on g(s)=exp(-r²s²/(4b))*K1(s)
            # whose derivative is exp(-r²s²/(4b))*K2(s), uniformly positive.
            slope=(1-r*r/(4*b))*F(min(v[2][0] for v in cells),Q)
            ck(slope>0,'minimum_root_MVT_slope')
            radius=ab(d1)/slope
            l=max(l,mid-radius);u=min(u,mid+radius);method='signed_bisection_and_MVT'
            break
    ck(l<=u and u-l<F(1,64),'minimum_root_bracket')
    W,K1,K2=jet(iv(l,u))
    ck(W[0]>0 and K2[0]>0 and K1[0]<=0<=K1[1],'minimum_jet_at_root_bracket')
    # Restore positive scale. exp(-r²s²/(4b)) >= exp(-r²/(4b)); use constant across whole domain.
    pref=V.div(iv(1),mul(V.PI,V.sqrt(sc(V.PI,4*b))));factor=mul(pref,P.pos_exp(C0))
    factlo=mul(factor,V.expq(-r*r/(4*b)))[0];facthi=factor[1]
    # Multiplication once at 224-bit interval scale. Conversion to y derivatives.
    fac=(factlo,facthi)
    ylow=min(v[0][0] for v in cells);yhi=max(v[0][1] for v in cells)
    krange=mul(fac,(ylow,yhi));minrange=mul(fac,W);curv=V.sc(mul(fac,K2),1/(r*r))
    ck(minrange[0]>0 and curv[0]>0 and krange[0]>0,'actual_minimum_positive')
    return {'b':str(b),'m':str(m),'r':str(r),'step':str(h),'N':N,'M':M,'nodes':cnt,'degree':degree,'complex_disk_scaled_error':str(e),'scaled_quad_error':str(berr),'scaled_grid_tail_error':str(lo+hi),'scaled_node_Taylor_error':str(h*up(tail)),'scaled_left_derivative':ser(a1),'scaled_right_derivative':ser(b1),'root_method':method,'actual_stationary_location_bracket':[str(m+r*l),str(m+r*u)],'actual_minimum_K_range':ser(minrange),'actual_minimum_K_second_derivative':ser(curv),'whole_interval_K_range':ser(krange),'scaled_poly_coefficients':list(map(ser,coeff)),'scaled_cell_jet_enclosures':[[ser(a),ser(b),ser(c)] for a,b,c in cells]}

def arithmetic_J(t,N=128,M=128):
    # Actual zeta logarithmic derivative on the same Re>1 arithmetic contour.
    a=F(2);t=F(t);deck=V.Deck(a,N,F(1),t)
    z,_,_=V.zeta_pair(a,t,N,24,deck,0);ps,_=P.exact_scaled_psi(a/2,-t/2,M,24)
    J=V.ca(z,V.ca(V.cr(V.cs(ps,(V.LOGPI,iv(0))),F(1,2)),V.ca(V.invq(a,-t),V.invq(a-1,-t))))
    low=V.sub(sc(V.logq(t),F(1,2)),iv(4));high=add(sc(V.logq(t+2),F(1,2)),iv(4))
    ck(J[0][0]>0 and J[0][0]>=low[0] and J[0][1]<=high[1],'actual_Poisson_arithmetic_bound')
    return {'t':str(t),'Re_s':'2','Re_J':ser(J[0]),'elementary_lower':ser(low),'elementary_upper':ser(high)}

def analytic_controls():
    # Positive Poisson contribution on Re s=2: 1<a<2, |distance|<=1.
    for a in (F(1),F(5,4),F(3,2),F(7,4),F(2)):
        for x in (F(-1),F(-1,3),F(0),F(1,3),F(1)):
            ck(a/(a*a+x*x)>=F(2,5) and a/(a*a+x*x)<=1,'Poisson_local_count_weight')
    # Verify the paired-fold resolvent identity at arbitrary rational complex points.
    def qa(a,b):return a[0]+b[0],a[1]+b[1]
    def qm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def qi(a):d=a[0]*a[0]+a[1]*a[1];return a[0]/d,-a[1]/d
    for gamma,delta,t in [(F(14),F(1,5),F(17)),(F(32),F(-2,5),F(29)),(F(66),F(0),F(64))]:
        z=(F(3,2),t);p=(delta,gamma);mu=qm((gamma,-delta),(gamma,-delta))
        left=qm((2*z[0],2*z[1]),qi(qa(qm(z,z),mu)))
        right=qa(qi(qa(z,(-p[0],-p[1]))),qi(qa(z,p)))
        ck(left==right,'exact_folded_Poisson_resolvent')
    # log(t)>=16, local count using L=65. Tail <= (90+5 log t)/64 <3/16 log t.
    L=65;M=66;ck(F(90,16*(L-1))+F(5,L-1)<F(3,16),'uniform_Poisson_tail_constant')
    ck(F(1,4)-F(3,16)==F(1,16),'local_source_mass_lower')
    ck(M==L+1 and 2**16>M*M+L*L+2,'uniform_location_threshold')
    for r in (F(2**16),F(10**6),F(10**9)):
        A=2*M*r-M*M-F(5,4);B=2*L*r+L*L+F(1,4)
        ck(A-B>=r and A+B>=4*r and A*A-B*B-3*r*r-F(5,4)>0,'remote_exponent_gap')
        m=r*r
        for b in (F(1,64),F(1),F(32),F(128)):
            delta=b/(16*M*m)
            ck(8*M*m*delta/b==F(1,2),'local_phase_displacement_gate')
    ck(1-F(1,2)**2/2==F(7,8) and F(32,8**3)<F(1,4),'remote_tail_contradiction')
    # Pair moment identities / negative-minimum conditions are not contradictory alone.
    c1=V.trig(iv(1))[0];c3=V.trig(iv(3))[0];c5=V.trig(iv(5))[0]
    ck(c1[0]>0 and c5[0]>0 and F(c3[1],Q)<-F(3,4),'synthetic_bracket_phase_signs')
    ck(P.pos_exp(F(1))[0]>2*Q and V.sub(iv(3),sc(P.pos_exp(F(1,4)),2))[0]>0,'synthetic_negative_minimum_coarse_positive')
    return {'local_ordinate_radius':L,'adverse_displacement_radius':M,'local_count_lower_coefficient':'1/16','necessary_offline_displacement_constant':16*M,'finite_height_used':False,'synthetic_stationary_minimum_scope_only':True,'actual_J_samples':[arithmetic_J(t) for t in (32,64,128)]}

def main():
    a=minimum_contract(F(1,224),104,104)
    z=minimum_contract(F(1,256),112,112)
    for key in ('actual_stationary_location_bracket','actual_minimum_K_range','actual_minimum_K_second_derivative'):
        left=max(F(a[key][0]),F(z[key][0]));right=min(F(a[key][1]),F(z[key][1]))
        ck(0<left<=right,'independent_minimum_jet_overlap')
    controls=analytic_controls()
    print(json.dumps({'title':'SANM arithmetic negative-minimum exclusion','actual_minimum_contracts':[a,z],'analytic_controls':controls,'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),'categories':V.COUNT,'log_categories':V.I.COUNTS,'global_fixed_fine_sign':'OPEN','RH':'OPEN'},indent=2))
if __name__=='__main__':main()
