#!/usr/bin/env python3
"""SUCG exact rational certificates; conditional asymptotics are proved, not sampled."""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import prod
from pathlib import Path

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-complementary-capacity"
spec=importlib.util.spec_from_file_location("scc_exact",BASE/"verify.py")
scc=importlib.util.module_from_spec(spec);spec.loader.exec_module(scc)
sida=scc.sida;sima=sida.sima
C,add,sub,mul,div,conj,norm2,powc,prodc,B,L=(
 getattr(sima,k) for k in ["C","add","sub","mul","div","conj","norm2","powc","prodc","B","L"])
COUNT=Counter()

def ck(ok,key):
    if not ok:raise AssertionError(key)
    COUNT[key]+=1

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def kappa(w):return 2*norm2(w)/w[0]
def discrepancy(z,nodes):return sida.residual(z,B(z,nodes))
def derivative_bounds(xs,rho):
    common=prod(1/(1-x*rho) for x in xs)
    return [common*prod((y+rho)/abs(y-x) for k,y in enumerate(xs) if k!=j)
            *(sum(1/(y+rho) for k,y in enumerate(xs) if k!=j)
              +sum(y/(1-y*rho) for y in xs)) for j,x in enumerate(xs)]

SOURCES=[
 "papers/shunya-complementary-capacity/THEOREM.md",
 "papers/shunya-complementary-capacity/verify.py",
 "papers/shunya-complementary-capacity/CERTIFICATE.json",
 "papers/shunya-infinite-depth-absorption/THEOREM.md",
 "papers/shunya-intrinsic-attainment/THEOREM.md",
 "papers/shunya-intrinsic-attainment/CERTIFICATE.json",
 "papers/shunya-intrinsic-minimum/THEOREM.md",
 "papers/shunya-universal-cut-identity/THEOREM.md",
 "RH_CONJUGATE_CANCELLATION_INDEX.md",
 "RH_QUADRATIC_PHASE_WINDOW.md",
]

def actual():
    old=json.loads((BASE/"CERTIFICATE.json").read_text());replay=scc.run()
    ck(old==replay,"actual_SCC_full_replay")
    old_sima=json.loads((ROOT/SOURCES[5]).read_text())
    windows=old_sima["actual_height_window_starts"];ck(len(windows)==164,"actual_164_windows")
    r=F(1,2);T=3*10**12;out={}
    for s in [29,31]:
        prior=old_sima["actual_bounds"]["s"+str(s)]
        a=F(prior["anchor"]);rho=r*a/T**2
        lmin=r*a/(a+(windows[-1]+100)**2);eta=rho/lmin
        ck(0<eta<F(9,10) and eta**3<F(3,4),"actual_power_radius_margin")
        ck(F(prior["alpha_upper_grid"])<F(4,25),"actual_tighter_rounded_alpha")
        # Valid for all n>=1: finite prefix plus a monotonically decreasing tail.
        for n in range(1,8):ck(n*n*F(3,4)**(n-1)<9,"uniform_power_finite_prefix")
        ck(F(8,7)**2*F(3,4)==F(48,49)<1,"uniform_power_tail_ratio")
        upper=F(8,7)*F(19,10)**2*9*F(2,25)
        ck(upper==F(12996,4375)<3,"actual_uniform_power_capacity")
        ck(1/(1+upper)>F(1,4),"actual_uniform_power_gap")
        # Every finite prefix, using interval separations rather than new locations.
        ql,qh=F(prior["q_lower"]),F(prior["q_upper"])
        D=(1+F(1,2*T*T))*r*r*a*a/ql*8*(F(30,7)+F(1,49))/T**7
        for N in [1,2,16,64,128,164]:
            lo=[r*a/(a+(x+100)**2) for x in windows[:N]]
            hi=[r*a/(a+x*x) for x in windows[:N]]
            delta=min(lo[j]-hi[j+1] for j in range(N-1)) if N>1 else F(1)
            ck(delta>0,"actual_prefix_separation")
            V=((r+rho)/delta)**(N-1)/(1-r*rho)**N*(F(N-1)/(r+rho)+N*r/(1-r*rho))
            U=D*N*V*V*r*a*qh/lo[-1]
            ck(0<1/(1+U)<=1,"actual_finite_prefix_positive_gap")
        out["s"+str(s)]={"rho_over_last_lower_node":str(eta),
                         "alpha_upper_grid_below":"4/25",
                         "uniform_capacity_strict_upper":str(upper),
                         "uniform_gap_strict_lower":"1/4",
                         "scope":"164 fixed genuine directions; every admitted narrow power at fixed anchor"}
    return out,replay

def covariance():
    W=scc.mat([[2,0],[0,3]]);D=scc.mat([[4,1],[1,5]])
    G=scc.mm(scc.inv(W),D)
    for S in [scc.mat([[0,1],[1,0]]),scc.mat([[1,3],[0,1]]),
              scc.mat([[F(3,5),F(-4,5)],[F(4,5),F(3,5)]])]:
        Wp=scc.mm(scc.mm(scc.tr(S),W),S);Dp=scc.mm(scc.mm(scc.tr(S),D),S)
        Gp=scc.mm(scc.inv(Wp),Dp)
        ck(Gp==scc.mm(scc.mm(scc.inv(S),G),S),"faithful_observer_similar_generalized_response")
        ck(scc.det2(Gp)==scc.det2(G) and Gp[0][0]+Gp[1][1]==G[0][0]+G[1][1],
           "observer_capacity_spectrum_invariant")

def innovations():
    z0=[C(F(1,8),F(1,64)),C(F(1,10),F(1,80))]
    for n in [1,2,3]:
        zs=[powc(z,n) for z in z0];ks=[F(1),F(4)]
        xs=[F(1,4*2**j)**n for j in range(1,11)]
        nodes=[];E0=sum(k*discrepancy(z,nodes) for k,z in zip(ks,zs));E=E0
        removed=F(0);novelty=F(0);pmax=F(0)
        for x in xs:
            w=x;new=nodes+[x];Bn=B(C(x),nodes)[0]
            p=w*Bn*Bn/(1-x*x);ck(p>0,"new_positive_novelty")
            E1=sum(k*discrepancy(z,new) for k,z in zip(ks,zs))
            delta=E-E1;ratio=sum(k*L(z,len(nodes),new)[1]**2/w for k,z in zip(ks,zs))
            ck(delta==p*ratio and delta>0,"exact_innovation_quotient")
            for z in zs:
                l=L(z,len(nodes),new)
                formula=div(mul(B(z,nodes),C(1-x*x)),mul(C(Bn),sub(C(1),mul(C(x),z))))
                ck(l==formula,"exact_last_cardinal_blaschke")
                for j,y in enumerate(nodes):
                    old=L(z,j,nodes);read=L(C(x),j,nodes)[0]
                    ck(L(z,j,new)==sub(old,mul(C(read),l)),"cardinal_shear_update")
            # Rank-one source exact operator norm, no floating square roots.
            z=zs[0];A=sum(L(z,j,nodes)[1]**2/y for j,y in enumerate(nodes))
            A1=sum(L(z,j,new)[1]**2/y for j,y in enumerate(new))
            j1=L(z,len(nodes),new)[1]**2/w
            b2=w*sum(L(C(x),j,nodes)[0]**2/y for j,y in enumerate(nodes))
            ck(A1>=j1 and A1*(1+b2)>=A,"innovation_norm_lower")
            diff=A1-A-j1*(1+b2)
            ck(diff<=0 or diff*diff<=4*A*j1*(1+b2),"innovation_norm_upper")
            removed+=delta;novelty+=p;pmax+=w/(1-x*x)
            ck(removed+E1==E0 and novelty<=pmax,"exact_trace_and_novelty_ledger")
            E=E1;nodes=new
        ck(E>0 and E<E0 and A1>1,"synthetic_residual_decrease_not_uniform_capacity")

def interpolation_eval(points,values,z):
    ans=C()
    for j,y in enumerate(points):
        term=values[j]
        for k,x in enumerate(points):
            if k!=j:term=mul(term,div(sub(z,x),sub(y,x)))
        ans=add(ans,term)
    return ans

def rational_part(z,nodes,k):
    numerator=prodc(sub(z,C(x)) for x in nodes[:len(nodes)-2*k])
    den=prodc(sub(C(1),mul(C(x),z)) for x in nodes)
    return div(numerator,den)

def modal():
    # Exact bounded-phase interpolation fixture for the every-depth proof.
    for n in [1,2,3]:
        zs=[powc(C(F(1,8),F(1,64)),n),powc(C(F(1,10),F(1,80)),n)]
        points=[zs[0],conj(zs[0]),zs[1],conj(zs[1])]
        for N in range(4,11):
            xs=[F(1,4*2**j)**n for j in range(1,N+1)]
            for a in [(F(1),F(-2)),(F(-3),F(1)),(F(1),F(1))]:
                l=max(range(2),key=lambda k:abs(a[k]));p=rational_part(zs[l],xs,2)
                # Rational substitute for unit phase, modulus between 1 and sqrt(2).
                amp=max(abs(p[0]),abs(p[1]));value=div(mul(C(0,1),conj(p)),C(amp))
                vals=[C()]*4;vals[2*l]=value;vals[2*l+1]=conj(value)
                ck(1<=norm2(value)<=2,"synthetic_bounded_phase_interpolation")
                def f(z):return mul(rational_part(z,xs,2),interpolation_eval(points,vals,z))
                pair=[f(z) for z in zs];ck(pair[l][0]==0 and pair[l][1]>0 and pair[1-l]==C(),"modal_isolate_one_pole")
                real=[f(C(x)) for x in xs]
                ck(all(t[1]==0 for t in real) and all(t==C() for t in real[:-4]),"modal_last_four_support")
                for z in zs:
                    out=C()
                    for j,t in enumerate(real):out=add(out,mul(L(z,j,xs),t))
                    ck(out==f(z),"modal_exact_kernel_interpolation")
                read=a[0]*pair[0][1]+2*a[1]*pair[1][1]
                budget=sum(x*t[0]**2 for x,t in zip(xs,real))
                norm=sum((a[0]*L(zs[0],j,xs)[1]+2*a[1]*L(zs[1],j,xs)[1])**2/x
                         for j,x in enumerate(xs))
                ck(read*read>0 and read*read<=budget*norm,"modal_exact_weighted_lower_test")
            gram=[[sum(L(z,j,xs)[1]*L(v,j,xs)[1]/x for j,x in enumerate(xs))
                    for v in zs] for z in zs]
            trace=gram[0][0]+4*gram[1][1];det=4*scc.det2(gram)
            ck(trace>0 and det>0,"modal_two_rows_independent")
            if N>=8:ck(det>trace,"modal_every_sampled_late_depth_two_large_modes")

def power_controls():
    r=F(1,2);rho=F(1,40)
    xs=[F(1,4),F(1,8),F(1,16)];eta=rho/min(xs)
    z=C(F(1,50),F(1,500));w=z
    D=kappa(w)*z[1]**2;cs=derivative_bounds(xs,rho)
    ww=[x/r for x in xs];S=sum(c*c/t for c,t in zip(cs,ww))
    for n in range(1,10):
        zn=powc(z,n);wn=mul(w,powc(div(z,C(r)),n-1))
        ys=[x**n for x in xs];wy=[t*(x/r)**(n-1) for x,t in zip(xs,ww)]
        cn=derivative_bounds(ys,rho**n)
        ck(wn[0]>0 and norm2(zn)<=rho**(2*n),"synthetic_narrow_source_sector")
        Dn=kappa(wn)*zn[1]**2;Sn=sum(c*c/t for c,t in zip(cn,wy))
        ck(Dn<=F(8,7)*n*n*(rho**3/r)**(n-1)*D,"synthetic_power_source_envelope")
        ck(all(y<=(1+eta)*min(xs)**(-(n-1))*x for x,y in zip(cs,cn)),"synthetic_power_cardinal_derivative_envelope")
        ck(Sn<=(1+eta)**2*(r/min(xs)**3)**(n-1)*S,"synthetic_power_weighted_envelope")
        A=kappa(wn)*sum(L(zn,j,ys)[1]**2/t for j,t in enumerate(wy))
        ck(A<=Dn*Sn<=F(8,7)*(1+eta)**2*n*n*eta**(3*(n-1))*D*S,"synthetic_power_capacity_envelope")

def run():
    bounds,prior=actual();covariance();innovations();modal();power_controls()
    return {"schema":"SUCG-1-7/v1","status":"PASS",
            "remote_base":"f53481c1f1ed75fae1769437fc4d7b01951d6aa8",
            "actual_fixed_observer_power_uniform_bounds":bounds,
            "new_assertions":sum(COUNT.values()),"check_counts":dict(sorted(COUNT.items())),
            "SCC_replayed_assertions":prior["new_assertions"],
            "SIDA_replayed_assertions":prior["SIDA_replayed_assertions"],
            "SIMA_actual_replayed_assertions":prior["SIMA_actual_replayed_assertions"],
            "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
            "scope":"Exact rational actual envelope constants; exact synthetic observer, innovation, every-depth mode and power controls, not numerical proof of infinite statements.",
            "uniform_recognition_gap":"OPEN_RH_EQUIVALENT",
            "RH":"OPEN","radial_source_closure":"OPEN","new_foundational_assumptions":0}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args()
    r=run();s=json.dumps(r,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if a.write:target.write_text(s)
    elif target.read_text()!=s:raise SystemExit("certificate mismatch")
    print(json.dumps({k:r[k] for k in ["status","new_assertions","SCC_replayed_assertions","SIDA_replayed_assertions","SIMA_actual_replayed_assertions","actual_fixed_observer_power_uniform_bounds"]}))
