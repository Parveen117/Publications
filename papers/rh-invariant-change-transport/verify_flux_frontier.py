#!/usr/bin/env python3
"""Rational constants and adversarial controls for the verified-height Li flux theorem.

No zero computation: the written proof uses the cited finite-height and
zero-counting theorems. All decisive arithmetic here uses Fraction.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse, json
from math import factorial

H=3*10**12
P_MAX=37*H*H

def exp_enclosure(x, terms=220):
    x=F(x)
    assert x>=0 and x<terms+2
    term=total=F(1)
    for k in range(1,terms+1):
        term*=x/k
        total+=term
    tail=term*x/(terms+1)/(1-x/(terms+2))
    return total,total+tail

def exp_lt(x,y): return exp_enclosure(x)[1] < y
def exp_gt(x,y): return exp_enclosure(x)[0] > y
def cos_upper4(x):
    return 1-x*x/2+x**4/24
def two_one_minus_cos_lower(x):
    return x*x-x**4/12

def verify_constants():
    checks={}
    def ck(name,value):
        assert value,name
        checks[name]=True
    # Elementary constants used in the written count and phase argument.
    ck("log_10000_gt_9",exp_lt(9,10000))
    ck("log_1000_gt_6",exp_lt(6,1000))
    ck("log_8_lt_3",exp_gt(3,8))
    ck("log_4pi_lt_3",exp_gt(3,F(88,7)))
    ck("log_H_gt_28",exp_lt(28,H))
    ck("log_H_lt_29",exp_gt(29,H))
    ck("log_36H2_gt_60",exp_lt(60,36*H*H))
    ck("small_p_exponent_lt_log2",exp_lt(F(10000,H*H),2))
    # Count lower bound on each slab, p >= 10000, length at least p/2.
    ck("density_after_two_endpoint_errors",F(7,66)-F(1,1000)>F(1,10))
    ck("endpoint_errors_per_slab_lt_1_over_1000",F(44,9)/5000<F(1,1000))
    # Count upper bound N(t) <= t log(t)/5, t >= 1000.
    ck("count_upper_error",F(1)+F(10,6)<F(1000,30))
    ck("gamma_fourth_tail_constant",F(4,15)*(29+F(1,3))<8)
    # tan and arctan bounds for b <= 30, gamma >= p/2 >= 500.
    ck("angle_lower_factor",1-F(3,25)**2/3>F(99,100))
    ck("angle_upper_factor",1/(1-F(30,500)**2)<F(101,100))
    ck("first_band_angle_reduced_min",2*3-F(404,100)==F(49,25))
    ck("first_band_cos_upper",cos_upper4(F(49,25))<-F(1,4))
    for label,x,L in [("band_2",F(99,100),F(7,8)),
                      ("band_3",F(99,200),F(23,100)),
                      ("band_4",F(99,400),F(3,50))]:
        ck(label+"_baseline",two_one_minus_cos_lower(x)>L)
    weighted=F(1,10)*(F(1,2)*F(5,2)+F(7,8)+2*F(23,100)+4*F(3,50))
    ck("total_baseline_margin",weighted>F(1,4))
    ck("small_p_phase_upper_lt_pi",F(8,3)<3)
    ck("small_p_baseline_minus_tail",F(1,6*10**8)-F(16,H**3)>F(1,10**9))
    # Integral split at u=4/5; rational domination for the complete high tail.
    ck("large_u_inverse_power",F(125,64)<2)
    ck("small_u_log_integral",F(29,3)+F(1,9)<12)
    ck("log_T_plus_one_div_six",F(30,6)==5)
    ck("log_T_count_error_twice",2*(29+10)==78)
    # Crude B/p for x <= 2, plus two endpoint bounds for 2 <= x <= 37.
    ck("exp2_lt_8",exp_lt(2,8))
    ck("coarse_relative_penalty",F(16*8,H)<F(1,4))
    ck("exp36_lt_44e14",exp_lt(36,44*10**14))
    ck("exp_16_over25_times36_lt_27e9",exp_lt(F(16*36,25),27*10**9))
    ck("exp37_lt_118e14",exp_lt(37,118*10**14))
    ck("exp_16_over25_times37_lt_2e10",exp_lt(F(16*37,25),2*10**10))
    def upper_relative(x,upper_e,upper_e_scaled):
        x=F(x)
        return 5*F(upper_e,H)/x**2+2*x*F(upper_e_scaled,H)+(
            F(78)+x*x/4)*F(upper_e,H*H)/x
    cost36=upper_relative(36,44*10**14,27*10**9)
    cost37=upper_relative(37,118*10**14,2*10**10)
    ck("relative_cost_until36_lt_7",cost36<7)
    ck("relative_cost_until37_lt_149_over10",cost37<F(149,10))
    ck("lower_baseline_2_to36",F(56,4)-7>F(1,10))
    ck("lower_baseline_36_to37",F(60,4)-F(149,10)==F(1,10))
    ck("lower_baseline_below2",F(9,4)-F(1,4)>F(1,10))
    # T10: the published count bound has slack for two added positive-height
    # zeros above H, and the reflected quartet has positive real inverse-square.
    ck("count_slack_for_two_added_zeros",F(6389,10000)*28>F(13675,10000))
    ck("mock_quartet_log_coefficient_positive",F(3)**2-F(1,4)**2>0)
    # A larger endpoint is deliberately not certified by these constants.
    ck("exp38_gt_31e15",exp_gt(38,31*10**15))
    ck("method_does_not_certify_38",5*F(31*10**15,H)/38**2>16)
    ck("log_38H2_lt_64",exp_gt(64,38*H*H))
    depths={}
    for caption,b in [("ordinary_Li",F(1,2)),("native_b_57_over_2",F(57,2)),
                       ("uniform_native_57_over_2_to_30",F(30))]:
        n=int(P_MAX/b)
        ck(caption+"_floor",n*b<=P_MAX<(n+1)*b)
        depths[caption]={"anchor":str(b),"positive_li_through":str(n),
                         "positive_flux_through":str(n-1)}
    return {"checks":checks,"verified_height":str(H),
            "p_max":str(P_MAX),"baseline_fraction":str(weighted),
            "relative_penalty_upper_36":str(cost36),
            "relative_penalty_upper_37":str(cost37),
            "depth_bounds":depths}

# Pair arithmetic, no numerical complex evaluation.
def plus(z,w): return z[0]+w[0],z[1]+w[1]
def mul(z,w): return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def inv(z):
    d=z[0]*z[0]+z[1]*z[1]
    return z[0]/d,-z[1]/d
def cayley(b,delta,gamma):
    return mul((delta+b,gamma),inv((delta-b,gamma)))
def li_sequence(b,positive_height_zeros,count):
    # Positive-height zeros, with multiplicity. Pair each to its negative.
    # This is a synthetic finite product, not the actual xi.
    us=[cayley(b,d,g) for d,g in positive_height_zeros]
    us += [inv(z) for z in us]
    cur=[(F(1),F(0)) for _ in us]
    out=[F(0)]
    for n in range(1,count+1):
        cur=[mul(x,z) for x,z in zip(cur,us)]
        assert sum(z[1] for z in cur)==0
        out.append(len(cur)-sum(z[0] for z in cur))
    return out

def controls():
    b=F(1)
    low=(F(0),F(1))
    pos=[low,(F(0),F(3)),(F(0),F(3))]
    bad=[low,(F(1,4),F(3)),(-F(1,4),F(3))]
    assert [g for d,g in pos]==[g for d,g in bad]
    assert all(d==0 for d,g in bad if g<=2) # mock finite verification, not actual count
    p=li_sequence(b,pos,180);q=li_sequence(b,bad,180)
    assert min(p[1:])>0 and q[1]>0
    n=next(k for k in range(1,len(q)) if q[k]<0)
    N=next(k for k in range(1,len(q)-1) if q[k]*q[k+1]<0)
    # Exact derivative and boundary law also hold for that failing finite model.
    # Differentiate inverse-pole powers: d_tau u=(u^2-1)/2.
    us=[cayley(b,d,g) for d,g in bad]
    us += [inv(z) for z in us]
    cur=[(F(1),F(0)) for _ in us]
    derivatives=[F(0)]
    for k in range(1,100):
        prev=cur;cur=[mul(x,z) for x,z in zip(cur,us)]
        nxt=[mul(x,z) for x,z in zip(cur,us)]
        dl=-F(k,2)*(sum(z[0] for z in nxt)-sum(z[0] for z in prev))
        assert dl==F(k,2)*(q[k+1]-q[k-1])
        derivatives.append(dl)
        assert sum(2*q[j]*derivatives[j]/j for j in range(1,k+1))==q[k]*q[k+1]
    return {"control":"synthetic finite products; not actual zero counts",
            "mock_verified_height":2,"first_offline_height":3,
            "online_positive_count":len(p)-1,"first_negative_li":n,
            "first_negative_flux":N,"exact_generator_flux_rows":99}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    result={"constants":verify_constants(),"controls":controls(),
            "scope":"analytic finite-region implication from cited zero verification and counting theorem, no newly checked zeta zeros or all-depth RH proof"}
    if a.output:a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(f"PASS {len(result['constants']['checks'])} exact rational constant checks")
    for k,v in result["constants"]["depth_bounds"].items():
        print(k, v)
    print(result["controls"])
    print("PASS VERIFIED_HEIGHT_LI_FLUX_FRONTIER")
if __name__=="__main__":main()
