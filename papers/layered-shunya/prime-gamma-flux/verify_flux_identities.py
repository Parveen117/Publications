#!/usr/bin/env python3
"""Exact checks of written exterior-power identities and complete-source flux barriers."""
import argparse, hashlib, json
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial
import sympy as sp
from verify_prime_gamma_flux import I,strict_pow10,overlap_source

def simp(x):return sp.cancel(sp.expand(x))
def eq(a,b):assert simp(a-b)==0,(a,b)
def wedge_controls():
    checks=0
    # Symmetric real and hypothetical conjugate off-line fixtures, not zeta zeros.
    for ts in ([sp.Rational(j) for j in (-5,-3,-2,2,3,5)],
               [sp.Rational(-2),sp.Rational(2),-10-sp.I/4,-10+sp.I/4,10-sp.I/4,10+sp.I/4]):
        b=sp.Rational(57,2);a=b*b
        w=[simp(b/(a+t*t)) for t in ts]
        z=[simp((sp.I*t-b)/(sp.I*t+b)) for t in ts]
        y=[simp(a/(a+t*t)) for t in ts]
        dz=[simp(-b*sp.I*t/(b+sp.I*t)**2) for t in ts]
        for m in range(1,5):
            g={k:simp(sum(wi*zi**k for wi,zi in zip(w,z))) for k in range(-m,m+1)}
            gd={k:simp(sum(wi*((sp.Rational(1,2)-yi)*zi**k+k*zi**(k-1)*dzi)
                           for wi,yi,zi,dzi in zip(w,y,z,dz))) for k in range(-m+1,m)}
            G=sp.Matrix(m,m,lambda i,j:g[i-j]);Gp=sp.Matrix(m,m,lambda i,j:gd[i-j])
            for k in range(-m+1,m):
                eq(gd[k],((k+1)*g[k+1]+(1-k)*g[k-1])/4);checks+=1
            terms=[]; derivatives=[]
            for ss in combinations(range(len(ts)),m):
                v=sp.prod((ts[j]-ts[i])**2 for i,j in combinations(ss,2))
                W=simp(b**(m*m)*2**(m*(m-1))*v/sp.prod((a+ts[i]**2)**m for i in ss))
                terms.append(W);derivatives.append(simp(W*(sp.Rational(m*m,2)-m*sum(y[i] for i in ss))))
            eq(G.det(),sum(terms));checks+=1
            adj=G.adjugate(); v=sp.Matrix([g[m-j] for j in range(m)])
            e=sp.zeros(m,1);e[m-1]=1
            eq(sp.trace(adj*Gp),sum(derivatives));checks+=1
            eq(sum(derivatives),(sp.Rational(m,2)*(e.T*adj*v)[0]));checks+=1
    # An equally high conjugate pair gives strictly negative invariant wedge.
    # Its denominator product is positive, so arbitrary height does not repair sign.
    t1=10**13+sp.I/4;t2=10**13-sp.I/4
    eq((t2-t1)**2,-sp.Rational(1,4));checks+=1
    # Relative anchor barrier on a real-node fixture; exact rational comparison.
    b0,b1=sp.Rational(57,2),sp.Rational(61,2)
    for m in range(1,5):
        for ss in combinations([sp.Rational(j) for j in (-5,-3,-2,2,3,5)],m):
            ratio=(b0/b1)**(m*m)*sp.prod(((b1*b1+t*t)/(b0*b0+t*t))**m for t in ss)
            assert (b0/b1)**(m*m)<=ratio<=(b1/b0)**(m*m);checks+=1
    # Centered prime discrepancy kernel: coefficient form of s(z)exp[-u z/(1-z)].
    # Direct finite Taylor composition vs Laguerre polynomial identity.
    u=sp.symbols('u');s=sp.Rational(29);B=sp.Rational(57)
    def lag(n):return sum(sp.Rational((-1)**j*comb(n,j),factorial(j))*u**j for j in range(n+1)) if n>=0 else 0
    f=[sp.Integer(1)]
    for n in range(1,13):
        f.append(sum(sp.Rational(comb(n-1,k-1),factorial(k))*(-u)**k for k in range(1,n+1)))
    for n in range(13):
        direct=s*f[n]+B*sum(f[:n])
        eq(direct,s*lag(n)+(B-s)*lag(n-1));checks+=1
    return checks

def main(rawpath,prepath,refpath):
    raw=json.loads(rawpath.read_text()); pre=json.loads(prepath.read_text()); ref=json.loads(refpath.read_text())
    assert pre['source_sha256']==hashlib.sha256(rawpath.read_bytes()).hexdigest()
    assert raw['verifier_sha256']==hashlib.sha256(Path(__file__).with_name('verify_prime_gamma_flux.py').read_bytes()).hexdigest()
    assert pre['verifier_sha256']==hashlib.sha256(Path(__file__).with_name('verify_flux_preconditioner.py').read_bytes()).hexdigest()
    assert raw['archive_sha256']==hashlib.sha256(Path(__file__).with_name('source_intervals.json').read_bytes()).hexdigest()
    checks=wedge_controls(); print('exact exterior/flux/kernel controls',checks,flush=True)
    assert [x['s'] for x in raw['records']]==[29,31]
    overlap=[]
    for r in raw['records']:
        arc=next(x for x in ref['sources'] if x['s']==r['s'])
        overlap.append(overlap_source([I(*map(F,x)) for x in r['raw_wave']],arc))
    assert overlap==[20,20]
    r0,r1=pre['records']; assert r0['positive']==r1['positive']==64
    entries=[]
    for m in range(2,65):
        lo0,hi0=map(F,r0['determinants'][m-1]);lo1,hi1=map(F,r1['determinants'][m-1])
        assert lo0>0 and lo1>0
        ratio=lo0/hi1
        short_target=F(57,61)**(m*m)
        assert ratio>short_target,('short barrier',m)
        b_m=512*m
        # RBP upper bound T_m<=2 I and Q(s_m)<L, where L=bit_length(2b_m).
        L=(2*b_m).bit_length()
        large_target=F(57,2*b_m)**(m*m)*(2*L)**m
        assert lo0>large_target,('large barrier',m)
        qlo,qhi=map(F,raw['records'][0]['Q0'])
        entries.append({'m':m,'raw_lower_power10':strict_pow10(lo0),
                        'normalized_lower_power10':strict_pow10(lo0/qhi**m),
                        'short_relative_gap_power10':strict_pow10(ratio),
                        'short_barrier_surplus_factor_power10':strict_pow10(ratio/short_target),
                        'large_anchor_b':b_m,'large_barrier_surplus_factor_power10':strict_pow10(lo0/large_target),
                        'short_interval_flux_strictly_positive':lo1>hi0})
    summary={'schema':'PGF_SOURCE_BARRIERS_V1','status':'PASS_FINITE_64_NOT_RH',
             'raw_sha256':hashlib.sha256(rawpath.read_bytes()).hexdigest(),
             'preconditioned_sha256':hashlib.sha256(prepath.read_bytes()).hexdigest(),
             'ldc_extract_sha256':hashlib.sha256(refpath.read_bytes()).hexdigest(),
             'identity_verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             'actual_anchors':[{'s':x['s'],'prime_cutoff':x['cutoff'],'retained_primes':x['retained_primes'],
                                 'direct_positive':x['positive_pivots'],'preconditioned_positive':p['positive'],
                                 'strict_min_pivot_power10':min(p['strict_pivot_power10'])}
                                for x,p in zip(raw['records'],pre['records'])],
             'archived_moment_overlaps':overlap,
             'exact_fixture_checks':checks,'short_and_large_barriers_verified_orders':list(range(2,65)),
             'orders':entries,'all_order_flux_sign_open':True}
    for m in [16,32,48,64]:print(entries[m-2],flush=True)
    print('PASS 63 actual full-anchor barrier orders and 63 short barriers; RH open',flush=True)
    return summary
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--raw',default='PGF64_CERTIFICATE.json');p.add_argument('--pre',default='PRECONDITIONED_CERTIFICATE.json')
    p.add_argument('--ldc',default='ldc_reference_extract.json');p.add_argument('--output',default='PGF_SUMMARY.json');a=p.parse_args()
    r=main(Path(a.raw),Path(a.pre),Path(a.ldc));Path(a.output).write_text(json.dumps(r,indent=2)+'\n')
