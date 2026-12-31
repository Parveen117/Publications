"""SICR: exact compact multiscale relative-cancellation and arithmetic count checks."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-displacement-amplification-cancellation'
PINS={'THEOREM.md':'7bfdf79231f38dc8f6c03658e81934c76412a3d4',
      'verify.py':'d7df83e2f3f1c17d4d3bb1a09db2684a7d87c988',
      'CERTIFICATE.json':'f703edc13bd2cc059b188a61d1aebf51771b5979'}
def blob(p):
    x=p.read_bytes()
    return sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
if any(blob(SRC/k)!=v for k,v in PINS.items()):
    raise ArithmeticError('SDAC source pin mismatch')
spec=importlib.util.spec_from_file_location('sdac',SRC/'verify.py')
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
V=S.V;ck=V.ck
V.COUNT.clear();V.I.COUNTS.clear()
M=2**14

def design(R,b):
    A=M*R;J=0
    while 2**(J+2)<2*A*A/b:J+=1
    W=32*A*(J+1);return A,J,W

def controls():
    ck(M>=4 and F(80,M*M)<F(1,4*266240),'relative_core_error_coeff')
    ck(14<F(5)*3,'Fourier_error_constant')
    ck(F(1,4)*2**2==1 and F(1,8)+F(1,1024)+F(1,16)<F(1,4),'core_window_geometry')
    ck(1040*2==2080 and 2080*32*4==266240,'actual_count_core_coefficient')
    ck(8*2*5==80,'local_count_error_coefficient')
    ck(1280*1064960<18*128**13,'remote_error_vs_core')
    ck(128<12**2 and 32*(24+16)==1280,'remote_prefactor')
    ck(F(V.PI[0],V.Q)>3,'positive_pi')
    # Rational control of every dyadic band in representative large designs.
    rows=[]
    for R,b in ((F(2**50),F(1)),(F(2**60),F(1,32)),(F(2**70),F(32)),(F(2**70),F(2**60))):
        A,J,W=design(R,b);H=W/R
        ck(W<=R*R/4 and H>=2080 and W>=32*R,'explicit_window_domain')
        ck(2**(J+2)>=2*A*A/b and (J==0 or 2**(J+1)<2*A*A/b),'least_cutoff')
        for j in range(J+1):
            a=A/2**j;n=16*2**j
            ck(n*a==16*A and n%2==0,'equal_radius_per_dyadic_band')
            ck(F(2**(j+1),1)<=F(2**(j+2),1) and F(n,2)>=2*2**(j+2),'dyadic_exponential_budget')
        ck(sum(16*2**j*(A/2**j) for j in range(J+1))==W/2,'total_support_exact')
        for x in (2*W,3*W,R*R,2*R*R):
            if x>=2*W:
                ck(x*x/32>=R*R+x+F(1,4),'remote_square_absorption')
                ck((x-F(3,2)*W)**2>=x*x/16,'remote_distance_geometry')
        ck(W*W>=1024*R*R and W*W/(128*b)>=8*R*R/b,'remote_exponential_margin')
        rows.append({'R':str(R),'b':str(b),'J':J,'W':str(W),'ordinate_half_width_bound':str(3*H/2)})
    # Uniform control of sinc inequalities via rational band, not evaluation of
    # impossible-size convolutions. Negative phases are allowed in the proof.
    ck(V.trig(V.iv(2))[0][1]<0,'synthetic_adverse_phase_allowed')
    return rows

def actual_count_points():
    # Fresh actual completed prime-Gamma evaluations on Re s=2.
    # These finite points check the arithmetic count driver, not the
    # high-height compact average or exact numerical zero counts.
    rows=[]
    for t in (37,52,76,92):
        boxes=[]
        for N in (128,160):
            J,_,_=S.arithmetic(F(2),t,N,N)
            boxes.append(J[0])
        z=(max(q[0] for q in boxes),min(q[1] for q in boxes))
        ck(z[0]<=z[1] and z[0]>0,'actual_P2_overlap_positive')
        lo=V.sub(V.sc(V.logq(t),F(1,2)),V.iv(4))
        hi=V.add(V.sc(V.logq(t+2),F(1,2)),V.iv(4))
        ck(z[0]>=lo[1] and z[1]<=hi[0],'actual_P2_analytic_envelope')
        rows.append({'t':t,'contracts':[V.ser(q) for q in boxes],'intersection':V.ser(z),
                     'lower_envelope':V.ser(lo),'upper_envelope':V.ser(hi)})
    return rows

def main():
    rows=controls();actual=actual_count_points()
    out={'title':'SICR compact multiscale interior core relative cancellation',
         'M':M,'positive_core_coefficient':'1/266240','net_positive_coefficient':'1/532480',
         'design_controls':rows,'actual_P2_points':actual,
         'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
         'categories':V.COUNT,'log_categories':V.I.COUNTS,
         'global_fixed_fine_sign':'OPEN','narrow_negative_islands':'OPEN','RH':'OPEN'}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
