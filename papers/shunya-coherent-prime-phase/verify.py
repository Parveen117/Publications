"""SHCP actual coherent Gaussian phase harmonics and Fejer controls.
Asymptotic bounds proved analytically; the external ZFR is not certified here.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util
import json

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-distinguished-observer"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if (blob(SRC/"THEOREM.md")!="fe5692f9d44d029672dfb5cd5594d578953bd1fd"
    or blob(SRC/"verify.py")!="9677b136d0106b31f12a77cef102806634c86d2b"):
    raise ArithmeticError("SHDO source pin mismatch")
spec=importlib.util.spec_from_file_location("shdo",SRC/"verify.py")
D=importlib.util.module_from_spec(spec);spec.loader.exec_module(D)
V=D.V;R=D.R;V.COUNT.clear();V.I.COUNTS.clear()
iv,add,sub,mul,scale,div,sqrt=V.iv,V.add,V.sub,V.mul,V.scale,V.div,V.sqrt
cexp,cser,ser,ck=V.cexp,V.cser,V.ser,V.ck
isum,csum,over,iover,norm2=D.isum,D.csum,D.over,D.iover,D.norm2

def ab(t,y):
    n=4*(t*t+y*y)
    return t/n,y/n

def harmonic_map(t,y,m):
    a,b=ab(t,y);den=t*t+m*m*y*y
    s=t*(t*t+y*y)/den;v=m*y*(t*t+y*y)/den
    ck(ab(s,v)==(a,m*b),"exact_harmonic_transport")
    ck(v/s==m*y/t,"exact_harmonic_slope")
    ck(t/(m*m)<=s<=t and s*s+v*v<=t*t+y*y,"exact_harmonic_time_bounds")
    ck(v*v/(4*s)==1/(16*a)-s/4,"exact_harmonic_saddle_difference")
    return s,v

def weights(t,y,N):
    a,b=ab(t,y);ck(a*V.I.LOG2[0]>16,"actual_tail_exponent")
    W={};phase={};logs={}
    for p in V.I.primes(N):
        lp=iv(*V.I.logq(F(p)));l2=mul(lp,lp);logs[p]=lp
        W[p]=mul(div(lp,sqrt(iv(p))),V.expiv(scale(l2,-a)))
        phase[p]=scale(l2,b)
    tail=F(1,14*N**14)
    mass=V.widen(isum(W.values()),tail)
    ck(mass[0]>0,"actual_positive_normalization")
    return W,phase,logs,mass,tail

def harmonic(W,phase,logs,tail,t,y,m):
    s,v=harmonic_map(t,y,m)
    A=D.widen(csum(tuple(mul(w,z) for z in cexp(iv(0),scale(phase[p],m)))
                     for p,w in W.items()),tail)
    B=D.widen(csum(R.coefficient(s,v,logs[p],p) for p in W),tail)
    return over(A,B,"actual_harmonic_map_overlap")

def fejer_direct(W,phase,mass,tail,N,th):
    terms=[]
    for p,w in W.items():
        q=sub(th,phase[p])
        S=csum(cexp(iv(0),scale(q,j)) for j in range(N))
        K=scale(norm2(S),F(1,N))
        terms.append(mul(w,K))
    # K_N <= N analytically and nonnegative.
    J=V.widen(isum(terms),N*tail)
    return div((max(0,J[0]),J[1]),mass)

def fejer_fourier(hs,N,th):
    vals=[]
    for m in range(1,N):
        v=R.c_mul(hs[m],cexp(iv(0),scale(th,-m)))
        vals.append(scale(v[0],2*F(N-m,N)))
    return add(iv(1),isum(vals))

def actual():
    rows=[]
    for t,j in ((F(1,512),2),(F(1,1024),3)):
        y=j*t
        W1,ph1,lp1,M1,e1=weights(t,y,32)
        W2,ph2,lp2,M2,e2=weights(t,y,64)
        M=iover(M1,M2,"actual_mass_cutoff_overlap")
        hs={};records=[]
        for m in range(1,9):
            P1=harmonic(W1,ph1,lp1,e1,t,y,m)
            P2=harmonic(W2,ph2,lp2,e2,t,y,m)
            P=over(P1,P2,"actual_harmonic_cutoff_overlap")
            h=tuple(div(w,M) for w in P)
            ck(norm2(h)[1]<iv(1)[0],"actual_strict_relative_harmonic_sample")
            hs[m]=h
            s,v=harmonic_map(t,y,m)
            records.append({"m":m,"z_m":[str(s),str(v)],
                            "coherent_sum":cser(P),"normalized":cser(h)})
        dens=[]
        for n in (4,8):
            for k in (0,1,2):
                th=scale(iv(*V.I.PI),F(k,2))
                A=fejer_direct(W1,ph1,M1,e1,n,th)
                B=fejer_direct(W2,ph2,M2,e2,n,th)
                J=iover(A,B,"actual_fejer_cutoff_overlap")
                K=fejer_fourier(hs,n,th)
                I=iover(J,K,"actual_fejer_two_forms_overlap")
                ck(I[0]>=0 and I[1]<=iv(n)[1],"actual_fejer_density_range")
                dens.append({"N":n,"theta_over_pi":str(F(k,2)),
                             "density":ser(I)})
        rows.append({"z":[str(t),str(y)],"a_b":list(map(str,ab(t,y))),
             "cutoffs":[32,64],"tail_bounds":list(map(str,(e1,e2))),
             "positive_mass":ser(M),"harmonics":records,"fejer_densities":dens})
    return rows

def controls():
    rec=[]
    for t in (F(1,1024),F(1),F(4),F(50)):
        eps=1/(4000*(1+t))
        ck((4000*t)**3*eps**5<=1,"exact_epsilon_balance")
        for y in (F(2),F(128)):
            for m in (1,2,10,10**6):
                s,v=harmonic_map(t,y,m);R0=max(F(3),4*v/s)
                for eta in (F(1,56),F(1,2000)):
                    ck((1-2*eta)**2<=1-2*eta,"square_suppression_factor")
                    a,_=ab(t,y)
                    ck(1/(16*a)-(1-2*eta)**2*v*v/(4*s)>=eta/(8*a),
                       "exact_relative_suppression_exponent")
                    for gamma in (F(1),R0,2*R0):
                        d=(1-2*eta)*gamma;c=gamma*gamma-F(1,4)
                        maxv=s/4+(1-2*eta)**2*v*v/(4*s)
                        ck(-s*c+v*d<=maxv,"exact_completed_square")
                rec.append({"t":str(t),"y":str(y),"m":m,
                            "t_m":str(s),"Y_m":str(v),"epsilon":str(eps)})
    # Abstract probability density 1+2r cos(theta): Fourier masses
    # h_0=1, h_{+/-1}=r, all higher zero. No claim of actual source.
    neg=[]
    for n in (2,4,8,16,32):
        r=F(1,2**n)
        ck(1-2*r>=0 and r>0,"abstract_density_positive_nonzero_mode")
        # For N integer, exact Fejer density is 1+2(1-1/N)r cos.
        N=2**n
        ck(1-2*(1-F(1,N))*r>=0,"abstract_fejer_density_positive")
        neg.append({"n":n,"r":str(r),"higher_harmonics":0,
                    "minimum_density":str(1-2*r)})
    return {"rational_harmonic_parameters":rec,"abstract_density_controls":neg}

def main():
    data=actual();neg=controls()
    print(json.dumps({"title":"SHCP actual coherent phase harmonics and Fejer density",
      "actual":data,"controls":neg,"checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
      "categories":V.COUNT,"prime_interval_categories":V.I.COUNTS,
      "external_ZFR_reproved":False,"actual_asymptotic_cutoff_computed":False,
      "first_mode_absolute_scale":"OPEN","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
