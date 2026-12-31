"""SACE: exact paired-Poisson and adverse-Gaussian controls; actual J intervals."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'shunya-displacement-phase-incompatibility'
PINS={'THEOREM.md':'73c3d7a658b087a7112b6d31201a1b190be8d12d',
      'verify.py':'8cfe8728cf435c32c0ba4f5e99cc20097a63f767',
      'CERTIFICATE.json':'46bb6fd5728c49e73d5849eb353d9ec1b61f17bc'}
def blob(path):
    b=path.read_bytes()
    return sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
if any(blob(SRC/k)!=v for k,v in PINS.items()):
    raise ArithmeticError('SDPI source pin mismatch')
spec=importlib.util.spec_from_file_location('sdpi',SRC/'verify.py')
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
V=S.V;ck=V.ck
V.COUNT.clear();V.I.COUNTS.clear()
L=F(9,16);M=F(13,16);C=F(5,4);k=F(1,8)
a1=F(33,64);a2=F(17,32);s1=a1+F(1,2);s2=a2+F(1,2)
lam=1-F(1,2**25);T=F(128)

def controls():
    for a in (a1,a2,F(3,4),F(1),F(3,2)):
        for d in (F(0),F(1,64),F(1,4),F(1,2),-F(1,4)):
            for p in (F(0),F(1,100),F(1),F(16)):
                x2=a*a+p;u=a-d;v=a+d
                num=(x2-u*u)*(x2+v*v)**2+(x2-v*v)*(x2+u*u)**2
                poly=2*p**3+(8*a*a+2*d*d)*p*p+(8*a**4+24*a*a*d*d-2*d**4)*p+2*d*d*(12*a**4-d**4)
                ck(num==poly and num>=0,'paired_derivative_polynomial')
    for LL in (L,F(51,100),F(3,5),F(3,4),F(2)):
        aa=F(1,2)+(LL-F(1,2))/4;zz=F(1,2)+(LL-F(1,2))/2
        cc=2*(1-zz**2/LL**2)**3/(1+(zz+F(1,2))**2/LL**2)**4
        ll=1-(zz-aa)*cc/(4*zz)
        ck(F(1,2)<aa<zz<LL and cc>0 and 0<ll<1,'parametric_pair_filter')
        for d in (F(0),F(1,8),F(1,4),F(1,2)):
            for x in (LL,2*LL,10*LL):
                def g(a):return (a-d)/((a-d)**2+x*x)+(a+d)/((a+d)**2+x*x)
                ck(g(aa)-ll*g(zz)<=-(zz-aa)*cc/(2*x*x),'paired_exterior_budget')
    cc=2*(1-a2**2/L**2)**3/(1+(a2+F(1,2))**2/L**2)**4
    ck(cc==F(343000,49213429281) and 2*a2*(1-lam)<=(a2-a1)*cc/2,'concrete_filter_budget')
    def const(s):return (s-1)**-2+(s-1)**-1
    low=4+const(s1);high=3+1/s2+1/(s2-1)+const(s2)
    ck(low==4164 and high<1092 and (1-lam)*2**41/4>low+lam*high,'actual_log_threshold')
    ck((s1-1)*(1-lam)/4==F(1,2**33),'local_count_coefficient')
    A=M*M+(1+k)/2+F(1,4);B=L*L+F(1,4)
    p2=4*(M*M-L*L)-(1+2*k);p1=-4*(M*A+L*B);p0=A*A-B*B-(1+k)**2/4-F(1,4)
    ck(p2==F(1,8) and p2*T*T+p1*T+p0==F(5216385,4096) and 2*p2*T+p1>0,'remote_gap_polynomial')
    ck(2*L+B/T<=F(23,20) and 2*C*(1+M/T)<=F(13,5),'core_displacement_envelopes')
    ck(F(23,20)*F(13,10)==F(299,200)<F(3,2),'core_phase')
    x=F(3,2)
    ck(1-x*x/2+x**4/24-x**6/720>F(1,16),'core_cosine_lower')
    ck(F(V.PI[0],V.Q)>F(78,25),'strict_pi_lower')
    gap=F(36,25)-F(529,400)-F(169,25600)
    ck(gap>F(1,16),'adverse_phase_exponent_gap')
    ck(F(192,T**6)<F(1,32),'total_tail_budget')
    ck(k*256/4==8 and F(1,16)*256/4==4,'tail_log_exponents')
    # A synthetic local adverse phase, not a claim of an actual off-line zero.
    phase=F(13,8)
    ck(V.trig(V.iv(phase))[0][1]<0,'synthetic_adverse_cosine_allowed')
    ck(F(13,10)**2-F(529,400)-F(169,25600)>F(1,16),'synthetic_adverse_weight_gap')
    return {'L':str(L),'M':str(M),'C':str(C),'lambda':str(lam),
            'C_star':str(cc),'log_R_lower':'2^41','b_upper':'m/(256 log m)',
            'count_coefficient':'1/2^33','adverse_gap_coefficient':str(gap),
            'synthetic_phase_not_actual_zero':str(phase)}

def contract(t,N,shift):
    u=S.J_real(s1,t,N,shift);v=S.J_real(s2,t,N,shift)
    w=V.sub(u,V.sc(v,lam))
    return {'N':N,'digamma_shift':shift,'J1':V.ser(u),'J2':V.ser(v),'filter':V.ser(w)}
def main():
    c=controls();rows=[]
    for t in (14,21,25,30,32,64,128):
        a=contract(t,128,128);b=contract(t,144,144)
        u=list(map(F,a['filter']));v=list(map(F,b['filter']))
        z=(max(u[0],v[0]),min(u[1],v[1]))
        ck(z[0]<=z[1],'independent_actual_filter_overlap')
        rows.append({'t':t,'contracts':[a,b],'intersection':list(map(str,z)),
                     'forces_local_zero':z[0]>0})
    ck(any(r['forces_local_zero'] for r in rows),'actual_local_witness')
    out={'title':'SACE paired-Poisson adverse-cosine elimination',
         'analytic_controls':c,'actual_filter_contracts':rows,
         'checks':sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
         'categories':V.COUNT,'log_categories':V.I.COUNTS,
         'global_adverse_cosine_elimination':'OPEN','global_fixed_fine_sign':'OPEN','RH':'OPEN'}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
