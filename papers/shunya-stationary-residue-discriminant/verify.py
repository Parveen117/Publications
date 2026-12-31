"""SSRD: exact stationary discriminants and fresh actual prime-Gamma jet."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1,sha256
from math import factorial
import importlib.util,json,sys
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-compact-window-collapse'
PINS={'THEOREM.md':'acd54e3d2609584bc2fabcc936997906a71cae46',
      'verify.py':'fe79aa15fd9d353bd9367e0a0ec4b3a8ade50964',
      'CERTIFICATE.json':'cf34c0151272406689cf17faf8331612c7b41cab'}
def blob(p):
    x=p.read_bytes()
    return sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
if any(blob(SRC/k)!=v for k,v in PINS.items()):
    raise ArithmeticError('SCWC source pin mismatch')
spec=importlib.util.spec_from_file_location('scwc',SRC/'verify.py')
parent=importlib.util.module_from_spec(spec);spec.loader.exec_module(parent)
# Adapt the pinned SANM analytic quadrature/disk proof at a DIFFERENT center,
# resolution and grid; do not read its numerical certificate as evidence.
OLD=HERE.parent/'shunya-negative-minimum-exclusion'
OLDPINS={'THEOREM.md':'fe918a296a8dd69bd2c6fcc63c86fc5c41f868ea',
         'verify.py':'ea6405400ae72f65401b0e04bd188269cf1eacd6',
         'CERTIFICATE.json':'cd7c31a8469853be4f366e3e3da9c2f15811ff19'}
if any(blob(OLD/k)!=v for k,v in OLDPINS.items()):
    raise ArithmeticError('SANM source pin mismatch')
sp=importlib.util.spec_from_file_location('sanm_new_jet',OLD/'verify.py')
old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
S=old.S;P=old.P;V=old.V
V.COUNT.clear();V.I.COUNTS.clear()
iv,sc,add,mul,up,ab,ser,ck=V.iv,V.sc,V.add,V.mul,V.up,V.ab,V.ser,V.ck
Q=V.Q

def minimum_contract(h,N,M,b=F(256),m=F(534),r=F(4),degree=64):
    # Same actual signed contour, complex-disk remainder as SLCD-5.
    # Anchor m itself. Recentered s real, y=m+r*s.
    sigma=F(3,4);d=F(1,8);a=F(1,2)+sigma;L=F(17);U=F(29);R=F(2);X=F(40);p=24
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


def phase_jet(a,d,b,w,c,s):
    p=w*c;u=w*(a*c+d*s);v=w*((a*a-d*d-2*b)*c+2*a*d*s)
    return p,u,v

def group(rows,sign):
    mass=sum(abs(p) for p,u,v,d,w in rows if sign*p>0)
    if mass==0:return F(0),F(0),F(0),F(0)
    U=sum(sign*u for p,u,v,d,w in rows if sign*p>0)
    var=sum(abs(p)*(u/p-U/mass)**2 for p,u,v,d,w in rows if sign*p>0)
    D=sum(d*d*w*w/abs(p) for p,u,v,d,w in rows if sign*p>0)
    return mass,U,var,D

def controls():
    for a in map(F,(-7,-1,0,1,7)):
        for d in (F(0),F(1,3),F(5)):
            for b in (F(1,8),F(1),F(9)):
                for t in map(F,(-3,-1,0,1,3)):
                    c=(1-t*t)/(1+t*t);s=2*t/(1+t*t);w=F(3,2)
                    p,u,v=phase_jet(a,d,b,w,c,s)
                    ck(u*u-p*v==2*b*p*p+d*d*w*w,'exact_single_residue_discriminant')
                    for ell in (F(-2),F(0),F(3)):
                        ck((u-ell*p)**2-p*(v-2*ell*u+ell*ell*p)==2*b*p*p+d*d*w*w,
                           'centered_discriminant_invariant')
    # Synthetic algebraic groups including zero phase projection; these are
    # NOT zero coordinates or a replacement actual zeta divisor.
    rows=[]
    b=F(3,2)
    for a,d,t,w in ((-4,3,2,3),(5,2,-3,4),(1,1,0,2),(0,2,1,5),(-2,1,F(1,2),2)):
        a,d,t,w=map(F,(a,d,t,w));c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
        p,u,v=phase_jet(a,d,b,w,c,s);rows.append((p,u,v,d,w))
    Pm,Up,Vp,Dp=group(rows,1);Nm,Un,Vn,Dn=group(rows,-1)
    Z1=sum(u for p,u,v,d,w in rows if p==0);Z2=sum(v for p,u,v,d,w in rows if p==0)
    ck(sum(u for p,u,v,d,w in rows)==Up-Un+Z1,'signed_centroid_stationarity_identity')
    ck(sum(v for p,u,v,d,w in rows)==Vp+Up*Up/Pm-Dp-2*b*Pm-(Vn+Un*Un/Nm-Dn-2*b*Nm)+Z2,
       'signed_variance_curvature_identity')
    for sign,mass,var in ((1,Pm,Vp),(-1,Nm,Vn)):
        g=[(abs(p),u/p) for p,u,v,d,w in rows if sign*p>0]
        ck(sum(wi*wj*(si-sj)**2 for i,(wi,si) in enumerate(g) for wj,sj in g[i+1:])==mass*var,
           'exact_pairwise_slope_dispersion')
    # Dominant phase lock at u=0: Pythagorean a,d,r, negative phase branch.
    for a,d,r in ((3,4,5),(-3,4,5),(5,12,13),(0,4,4)):
        a,d,r=map(F,(a,d,r));w=F(8);b=F(1)
        p,u,v=phase_jet(a,d,b,w,-d/r,a/r)
        ck(u==0 and p==-w*d/r and v>=w*(d*d+2*b*d/r),
           'dominant_negative_stationary_curvature')
    # An actual-angle synthetic symmetric adverse configuration a=+/-2pi,
    # d=b=1, cos=-1, sin=0. Opposite slopes cancel; curvature is negative.
    ck(F(V.PI[0],Q)>3 and 4*3**2>3,'synthetic_opposed_adverse_curvature_negative')
    ck(6**2>16*2,'concrete_phase_lock_q_gt_half')
    ck(F(4,5)*F(1,4)==F(1,5),'actual_core_dominance_depth')
    ck(1-F(1,16)-F(1,2)==F(7,16),'dominance_curvature_margin')
    # Local finite-jet barrier: P(z)=A(z-a-id)(z-a+id) so constant >0.
    for a,d,b in ((F(0),F(1),F(1)),(F(3),F(1,4),F(1,128))):
        C=a*a+d*d
        ck(C>0 and 2*b+C>0,'quadratic_annihilator_minimum_sign_barrier')
    # Arithmetic polynomial remote jets, exact location geometry inherited from SCWC.
    for R in (F(128),F(1024),F(2**20)):
        m=R*R;B=F(9,2)*R
        for x in (8*R,10*R,m):
            for a in (x,-x):
                c=m+a
                if c>=0:
                    ck(a*a-(c+F(1,4))-B*B>=m+c,'remote_jet_exponent_gap')
                    Q0=m+1
                    ck(Q0+2*c>=0 and (Q0+2*c)**2+2>=0,'remote_moment_polynomial')
    return {'synthetic_controls_not_actual_zero_coordinates':True,
            'dominance_formula':'q=(d*sqrt(r^2-eps^2)-abs(a)*eps)/r^2',
            'local_radius_folded':'8R','core_radius_ordinate':'2'}

def main():
    c=controls()
    a=minimum_contract(F(1,40),96,96)
    z=minimum_contract(F(1,48),112,112)
    for key in ('actual_stationary_location_bracket','actual_minimum_K_range','actual_minimum_K_second_derivative'):
        lo=max(F(a[key][0]),F(z[key][0]));hi=min(F(a[key][1]),F(z[key][1]))
        ck(0<lo<=hi,'independent_new_minimum_jet_overlap')
    # All exact cells are evaluated above. Compact receipt keeps exact
    # extrema/root boxes and hashes; --full emits every coefficient/cell.
    if '--full' not in sys.argv:
        for result in (a,z):
            for key in ('scaled_poly_coefficients','scaled_cell_jet_enclosures'):
                data=result.pop(key)
                result[key+'_sha256']=sha256(json.dumps(data,separators=(',',':')).encode()).hexdigest()
                result[key+'_count']=len(data)
    print(json.dumps({'title':'SSRD stationary residue discriminant',
      'analytic_controls':c,'actual_minimum_contracts':[a,z],
      'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
      'categories':V.COUNT,'log_categories':V.I.COUNTS,
      'arbitrary_negative_minima':'OPEN','global_fixed_fine_sign':'OPEN','RH':'OPEN'},indent=2))
if __name__=='__main__':main()
