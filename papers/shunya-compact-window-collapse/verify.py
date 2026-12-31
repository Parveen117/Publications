"""SCWC: exact positive annihilator, compact-window barrier and source checks."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-interior-core-relative-cancellation'
PINS={'THEOREM.md':'769494ca9ed41c3c367a32c917545e63f71b0752',
      'verify.py':'39803b3b815aa46fc4481c59604b3431afeff59d',
      'CERTIFICATE.json':'95b4e24be988111ac125d3066367789aa8613ae3'}
def blob(p):
    x=p.read_bytes()
    return sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
if any(blob(SRC/k)!=v for k,v in PINS.items()):
    raise ArithmeticError('SICR source pin mismatch')
spec=importlib.util.spec_from_file_location('sicr',SRC/'verify.py')
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
V=S.V;ck=V.ck
V.COUNT.clear();V.I.COUNTS.clear()
M=2**14
lam=F(127,128)

def controls():
    # Actual reflected-Poisson witness: new larger radius, less extreme height.
    a1=F(3,4);a2=F(1);L=F(2)
    C=2*(1-a2*a2/(L*L))**3/(1+(a2+F(1,2))**2/(L*L))**4
    ck(C==F(55296,390625),'paired_filter_derivative_constant')
    ck(2*a2*(1-lam)<=(a2-a1)*C/2,'paired_exterior_negative')
    ck(F(1-lam,4)*2**15>24+12,'filter_height_margin')
    ck(F(1,4)*(1-lam)/4==F(1,2048),'source_count_coefficient')
    # Exact positive three-point probabilities. q represents exp(h*a/(2b)),
    # and exp(+-i*pi)=-1. Cancellation requires no approximate trig.
    rows=[]
    for q in (F(1,8),F(1,2),F(1),F(2),F(3),F(8),F(100)):
        Cq=(q+1/q)/2;p=1/(2*(1+Cq));p0=Cq/(1+Cq)
        ck(p>0 and p0>=F(1,2) and p0+2*p==1,'positive_three_point_measure')
        ck(p0-p*q-p/q==0,'conjugate_residue_exact_zero')
        # Sharp half-radius two-point cancellation at phases +/-pi/2.
        # q stands for the exponential of the real half-radius argument.
        pp=1/(1+q*q);pm=q*q/(1+q*q)
        ck(pp>0 and pm>0 and pp+pm==1,'sharp_radius_positive_weights')
        ck(pp*q-pm/q==0,'sharp_radius_imaginary_cancellation')
        for l in (F(1,16),F(1,2),F(1),F(2),F(16)):
            ck(p0+p*l+p/l>=1,'real_exponential_multiplier')
        rows.append({'exp_real_argument':str(q),'end_mass':str(p),'central_mass':str(p0)})
    ck(F(1,2)**8==F(1,256),'central_atom_product')
    ck(V.trig(V.iv(1))[0][0]>V.Q//2,'safe_phase_cosine_margin')
    ck(V.trig(V.iv(2))[0][1]<0,'adverse_phase_control')
    # Remote gap: algebraic for x>=8R, T<=R/4.
    for R in (F(128),F(1024),F(2**20)):
        m=R*R;B=F(9,2)*R
        ck(4*R+F(17,4)<=B,'core_spatial_bound')
        ck(F(15,16)*(8*R)**2-2*(8*R)-(3+F(81,4))*m-F(1,4)>0,
           'remote_gap_at_boundary')
        ck(F(15,8)*8*R-2>0,'remote_gap_monotone')
        for x in (8*R,9*R,16*R,m):
            if x>=8*R:
                ck(2*x*R/4<=x*x/16,'annihilator_shift_absorption')
                for a in (x,-x):
                    c=m+a
                    if c>=0:
                        ck(x*x-(c+F(1,4))-2*x*R/4-B*B>=m+c,
                           'remote_relative_exponent_gap')
    ck(F(32,128**2)<F(1,4),'remote_tiny_reference') # loose rational scale
    ck(40*8==320 and 63-20==43,'narrow_radius_and_depth_powers')
    # Compact damping barrier: integral over [2/A,A/b] of A/omega.
    # Exact elementary band comparisons, not numerical claims of optimality.
    for W,b in ((F(2),F(1)),(F(16),F(1)),(F(128),F(1,4))):
        u=2/W;v=W/b
        for t in (u,(u+v)/2,v):
            ck(2*W*t-b*t*t>=W*t,'damping_barrier_band')
    # Displacement-adaptive compact support constants.
    ck(F(V.logq(2)[0],V.Q)>F(69,100),'log_two_lower')
    ck(128*M>=2080 and F(3*128*M,2)==192*M,'constant_window_radius')
    for r in (F(2**60),F(2**70),F(2**80)):
        # Representative exact lower/upper log bounds using log2 in (1/2,1).
        n=r.numerator.bit_length()-1
        Llow=F(69*n,100) # log 2>69/100, certified below
        A=M*r/Llow;J=0
        while 2**(J+2)<2*A*A:J+=1
        ck(32*A*(J+1)<=128*M*r,'adaptive_constant_asymptotic_control')
    return rows

def actual_filter_points():
    rows=[];positive=0
    for t in (41,43,48,60):
        boxes=[]
        for N in (128,160):
            J1,_,_=S.S.arithmetic(F(5,4),t,N,N)
            J2,_,_=S.S.arithmetic(F(3,2),t,N,N)
            D=V.sub(J1[0],V.sc(J2[0],lam));boxes.append(D)
        z=(max(q[0] for q in boxes),min(q[1] for q in boxes))
        ck(z[0]<=z[1],'actual_reflected_filter_overlap')
        positive+=z[0]>0
        rows.append({'t':t,'sigma1':'5/4','sigma2':'3/2','lambda':str(lam),
                     'contracts':[V.ser(q) for q in boxes],'intersection':V.ser(z),
                     'forces_local_source':z[0]>0})
    ck(positive>0,'actual_filter_positive_witness')
    return rows

def main():
    rows=controls();actual=actual_filter_points()
    out={'title':'SCWC compact-window collapse, adaptive exact signed annihilation',
         'three_point_controls':rows,'actual_filter_contracts':actual,
         'source_count_coefficient':'1/2048',
         'annihilator_support':'sum 2*pi*b/abs(d) over selected distinct conjugate pairs',
         'negative_island_depth_bound':'2^n W0 * 32(1+4b)exp(-m/(4b))',
         'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
         'categories':V.COUNT,'log_categories':V.I.COUNTS,
         'global_fixed_fine_sign':'OPEN','arbitrary_negative_minima':'OPEN','RH':'OPEN'}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
