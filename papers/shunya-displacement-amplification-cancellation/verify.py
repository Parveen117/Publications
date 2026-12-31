"""SDAC: exact arithmetic edge exclusion, contour descent, and exponent controls."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from math import factorial,prod
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-adverse-cosine-elimination'
PINS={'THEOREM.md':'66a53a4dc29aa243d36aa91766881c5647a7803a',
      'verify.py':'69919ecdf45434459aa66c92ac5db90516427747',
      'CERTIFICATE.json':'f0a90105cb75d17452d997eb2314e3e714cf4971'}
def blob(p):
    x=p.read_bytes()
    return sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
if any(blob(SRC/k)!=v for k,v in PINS.items()):
    raise ArithmeticError('SACE source pin mismatch')
spec=importlib.util.spec_from_file_location('sace',SRC/'verify.py')
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
V=S.V;P=S.S.P;ck=V.ck
V.COUNT.clear();V.I.COUNTS.clear()
k=F(1,50)

def controls():
    # The trigonometric Euler-product positivity is an exact polynomial.
    for j in range(-32,33):
        c=F(j,32);ck(3+4*c+2*c*c-1==2*(1+c)**2>=0,'prime_trigonometric_identity')
    ck(F(4,1)/(F(55,2))-F(1,8)==F(9,440)>k,'zero_free_edge_constant')
    ck(3+F(25,2)+F(1,2)==16,'Gamma_constant_budget')
    ck(F(3,16)/(F(3,16)**2+F(1,8)**2)==F(48,13)>F(55,16),'edge_cluster_multiplicity')
    ck(3*F(1024,400)>7 and 6*F(1024,400)>15,'uniform_fine_relative_saving')
    ck(1212+1616+64+4==2896 and 2*32*4==256,'polynomial_prefactor_budget')
    # At log R>=18, log(4R)<log R+2; exp(18)>20² follows
    # from one term of the positive exponential series.
    ck(F(18**4,factorial(4))>20**2 and F(18**4,factorial(4))**2>2896,'large_height_prefactor')
    for L in (F(16),F(17),F(32),F(100),F(10**6)):
        h=k/(2*L);y=F(1,2)-h;q=(1-4*h)**2
        ck(0<h<F(1,4) and F(1,4)<y<F(1,2),'contour_descent_strip')
        ck(4*(1+1/h)*L<=404*L*L,'J_strip_bound')
        ck(4*y*y<=1-3*h and 8*y**4<=F(1,2),'contour_amplification_saving')
        ck(1-q>=6*h,'divisor_amplification_saving')
        for m in (F(256),F(4096),F(10**6)):
            for u in (F(0),m/4,m/2,m,2*m,4*m,8*m):
                for z in (y,F(1,2),F(1)):
                    A=4*u*z*z-(m-u+z*z)**2
                    B=4*m*z*z+8*z**4-(u-m-3*z*z)**2
                    ck(A==B,'exact_contour_exponent_square')
                    if u<=m/4 or u>=4*m:
                        ck(abs(m-u+z*z)>=(m+u)/2 and A<=-(m*m+u*u)/8,'remote_contour_tail')
                a=u-m
                ck(q*(u+F(1,4))-a*a==q*(m+F(1,4))+q*q/4-(a-q/2)**2,'exact_divisor_exponent_square')
                if u<m/2 or u>2*m:
                    ck((u-m-F(1,2))**2/2>=m*m/8,'remote_divisor_gap')
    # Synthetic strip-edge mark: the old strip alone permits it, the
    # arithmetic zero-free gate excludes it at the chosen log ordinate.
    L=F(32);delta=F(1,2)-k/(2*L)
    ck(delta<F(1,2) and delta>F(1,2)-k/L,'synthetic_near_edge_excluded')
    # An interior phase with negative cosine is NOT excluded by the gate.
    ck(F(1,4)<F(1,2)-k/L and V.trig(V.iv(2))[0][1]<0,'synthetic_interior_adverse_not_excluded')
    return {'edge_constant':str(k),'edge_exact':'9/440','log_ordinate_lower':16,
            'contour_height':'1/2-1/(100 log(4R))',
            'edge_cluster_budget':'at most one right-edge zero per window, counted with multiplicity',
            'synthetic_controls_not_actual_zeros':True}

def zeta_ratio(a,t,N,p):
    # Independent EM continuation of the inherited routine: for 0<a<1
    # use N^(1-a-q)<=N^(1-q), i.e. enlarge both remainders by N.
    # No Euler product below Re s=1 is used.
    t=F(t);deck=V.Deck(a,N,F(1),t)
    s=V.c(a,-t);powers=deck.powers(0)
    z=V.c(0);zp=V.c(0)
    for u,l in zip(powers[:-1],deck.logs[:-1]):
        z=V.ca(z,u);zp=V.cs(zp,(V.mul(l,u[0]),V.mul(l,u[1])))
    u=powers[-1];l=(deck.logs[-1],V.iv(0))
    inv=V.invq(a-1,-t);A=V.cr(V.cm(u,inv),N)
    z=V.ca(z,V.ca(A,V.cr(u,F(1,2))))
    zp=V.cs(zp,V.ca(V.cm(A,V.ca(l,inv)),V.cr(V.cm(u,l),F(1,2))))
    r,rp=V.c(1),V.c(0)
    for j in range(1,2*p):
        v=V.ca(s,V.c(j-1));r,rp=V.cm(r,v),V.ca(V.cm(rp,v),r)
        if j%2==1:
            m=(j+1)//2
            fac=V.BNO[2*m]/(factorial(2*m)*N**j)
            z=V.ca(z,V.cr(V.cm(u,r),fac))
            zp=V.ca(zp,V.cr(V.cm(u,V.cs(rp,V.cm(r,l))),fac))
    q=2*p;prod_bound=prod(a+j+abs(t) for j in range(q))
    der=prod_bound*sum(F(1)/(a+j) for j in range(q))
    d=a+q-1;C=F(4,6**q*N**q)*(N if a<1 else 1)
    err=C*prod_bound/d
    errp=C*(der/d+prod_bound*(V.up(deck.logs[-1])/d+1/d**2))
    z=V.cw(z,err);zp=V.cw(zp,errp)
    ck(V.add(V.sq(z[0]),V.sq(z[1]))[0]>0,'continued_zeta_denominator_excluded_zero')
    return V.cd(zp,z)

def arithmetic(a,t,N,M):
    rat=zeta_ratio(a,t,N,24)
    psi,_=P.exact_scaled_psi(a/2,-F(t)/2,M,24)
    A=V.ca(V.cr(V.cs(psi,(V.LOGPI,V.iv(0))),F(1,2)),
           V.ca(V.invq(a,-F(t)),V.invq(a-1,-F(t))))
    J=V.ca(A,rat)
    return J,rat,A

def overlap(a,b,label):
    c=(max(a[0],b[0]),min(a[1],b[1]))
    ck(c[0]<=c[1],label)
    return c

def actual():
    rows=[];a=F(65,64)
    for t in (14,21,32,64):
        budgets=[];config=[]
        for N,M in ((128,128),(144,144)):
            vals=[arithmetic(a,x,N,M) for x in (0,t,2*t)]
            # Gamma budget minus real Poisson budget equals nonnegative prime combination.
            B=V.iv(0);G=V.iv(0);Z=V.iv(0)
            for n,(J,rat,A) in zip((3,4,1),vals):
                B=V.sub(B,V.sc(rat[0],n))
                G=V.add(G,V.sc(A[0],n));Z=V.add(Z,V.sc(J[0],n))
            diff=V.sub(G,Z)
            ck(B[0]>=0,'actual_prime_trig_positive_budget')
            ck(overlap(B,diff,'joint_prime_Gamma_budget_identity')[0]>=0,'joint_budget_positive')
            budgets.append(B);config.append({'N':N,'M':M,'prime_budget':V.ser(B),'Gamma_minus_J':V.ser(diff)})
        z=overlap(*budgets,'independent_prime_budget_overlap')
        rows.append({'t':t,'sigma':str(a),'contracts':config,'intersection':V.ser(z)})
    descended=[]
    # These are finite point checks of actual J inside Re s<1, NOT
    # a zero-free rectangle or a numerical verification at exp(16).
    for t in (14,21,32,64):
        a=F(255,256);contracts=[]
        for N,M in ((128,128),(144,144)):
            J,_,_=arithmetic(a,t,N,M);contracts.append(J)
        box=[overlap(contracts[0][i],contracts[1][i],'descended_J_overlap') for i in (0,1)]
        descended.append({'t':t,'sigma':str(a),'boxes':[[V.ser(x) for x in J] for J in contracts],
                          'intersection':[V.ser(x) for x in box]})
    return rows,descended

def main():
    c=controls();rows,descended=actual()
    print(json.dumps({'title':'SDAC arithmetic displacement-amplification cancellation',
        'analytic_controls':c,'actual_joint_prime_Gamma_budgets':rows,
        'actual_descended_J_points':descended,
        'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
        'categories':V.COUNT,'log_categories':V.I.COUNTS,
        'global_fixed_fine_sign':'OPEN','interior_displacement_elimination':'OPEN','RH':'OPEN'},indent=2))
if __name__=='__main__':main()
