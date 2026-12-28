#!/usr/bin/env python3
"""Exact signed curvature/absolute tail bounds on inherited PGF source.
No zero catalogue or new prime-Gamma arithmetic. All comparisons rational.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, sys
from verify_prime_gamma_flux import I,S,strict_pow10
sys.set_int_max_str_digits(0)
N=31
T=3*10**12
U=T//2

def raw_moments(g,n):
    # B_l = Q0 L[chi y^l], y=(2-z-z^-1)/4; chi=(2-z²-z^-²)/16
    # integer Laurent powers collect shared g_k before applying intervals.
    p={0:1}; rows=[]
    for l in range(2*n-1):
        d={}
        for i,vi in p.items():
            for j,vj in ((0,2),(2,-1),(-2,-1)):
                k=abs(i+j);d[k]=d.get(k,0)+vi*vj
        rows.append([F(d.get(k,0),16*4**l) for k in range(len(g))])
        p={i:2*p.get(i,0)-p.get(i-1,0)-p.get(i+1,0) for i in range(-l-1,l+2)}
    return rows

def bound_linear(coeffs,g):
    low=F(0);high=F(0)
    for c,v in zip(coeffs,g):
        if c:
            a=c*v.lo;b=c*v.hi;low+=min(a,b);high+=max(a,b)
    return I(low//1,-((-high)//1),raw=True)

def propose(H):
    # rational grid proposal; not used as a sign proof
    m=len(H);t=[[F(v.lo+v.hi,2*S) for v in row] for row in H]
    # LDL of midpoint. Exact rational arithmetic for proposal, then quantize R.
    L=[[F(0) for j in range(m)] for i in range(m)];d=[]
    for i in range(m):
        for j in range(i):
            a=t[i][j]-sum(L[i][k]*L[j][k]*d[k] for k in range(j))
            L[i][j]=a/d[j]
        di=t[i][i]-sum(L[i][k]**2*d[k] for k in range(i))
        assert di!=0
        d.append(di);L[i][i]=1
    R=[[F(0) for j in range(m)] for i in range(m)]
    for i in range(m):
        R[i][i]=1
        for j in range(i-1,-1,-1):
            R[i][j]=-sum(R[i][k]*L[k][j] for k in range(j+1,i+1))
    return [[F(v*S//1,S) for v in row] for row in R]

def congruent_row(i,j,R,rows):
    n=len(R);c=[F(0)]*(2*n-1)
    for k in range(i+1):
        for l in range(j+1):
            c[k+l]+=R[i][k]*R[j][l]
    return [sum(v*rows[k][t] for k,v in enumerate(c) if v)
            for t in range(len(rows[0]))]

def upper_tail_radius(a,height):
    return a/(a+height*height-F(1,4))

def test_record(record):
    n=N;g=[I(*map(F,v)) for v in record['raw_wave']];a=F(2*record['s']-1,2)**2
    rows=raw_moments(g,n)
    B=[bound_linear(row,g) for row in rows]
    H=[[B[i+j] for j in range(n)] for i in range(n)]
    R=propose(H)
    assert all(R[i][i]==1 and all(R[i][j]==0 for j in range(i+1,n)) for i in range(n))
    # Exact original-wave interval congruence; preserve repeated source entries.
    A=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            A[i][j]=A[j][i]=bound_linear(congruent_row(i,j,R,rows),g)
    qlo,qhi=map(F,record['Q0']);assert qlo>0
    diag=[F(A[i][i].lo,S) for i in range(n)]
    assert min(diag)>0
    # |A_ij| <= sqrt(diag_i diag_j)/(2n) -> A >= (1/2) diag.
    for i in range(n):
        for j in range(i):
            b=F(max(abs(A[i][j].lo),abs(A[i][j].hi)),S)
            assert (2*n*b)**2<diag[i]*diag[j],(record['s'],i,j)
    out=[]
    for k in range(1,n+1):
        def tail(height):
            u=upper_tail_radius(a,height)
            K=[sum(abs(R[i][j])*u**j for j in range(i+1)) for i in range(k)]
            # E_{>height} <= 2u max_{|y|<=u}|p(y)|²
            return 4*u*qhi*sum(v*v/diag[i] for i,v in enumerate(K))
        BT=tail(T);BU=tail(U)
        assert BT>=0 and 0<BU<1
        beta=BT/(1-BU)
        rate=upper_tail_radius(a,T)/(a/(a+U*U))
        assert 0<rate<1 and beta<1
        gap=1/(1+2*BT)
        shifted=(1-beta)/(1+beta)
        # Report conservative rational decimal floors; no massive full fractions.
        def ceilgrid(x,scale=10**30):
            return F(-((-x.numerator*scale)//x.denominator),scale)
        out.append({'dimension':k,'tail_over_M_upper_T':str(ceilgrid(BT)),
                    'tail_over_M_upper_U':str(ceilgrid(BU)),
                    'deficit_1_minus_kappa_upper':str(ceilgrid(1-gap)),
                    'shifted_tail_ratio_upper_r0':str(ceilgrid(beta)),
                    'shifted_deficit_upper_r0':str(ceilgrid(1-shifted)),
                    'shifted_deficit_decay_base_upper':str(ceilgrid(rate*rate))})
    b=out[-1]
    assert F(b["deficit_1_minus_kappa_upper"])<F(11,10**17)
    assert F(b["shifted_deficit_upper_r0"])<F(11,10**17)
    assert F(b["shifted_deficit_decay_base_upper"])<F(1,15)
    return {'s':record['s'],'dimension':n,'relative_congruence_checks':n*(n-1)//2,
            'basis_sha256':hashlib.sha256(json.dumps([[str(x) for x in row] for row in R],separators=(',',':')).encode()).hexdigest(),
            'bounds':out}

def exact_controls():
    # Laurent-to-curvature map, exact synthetic real atom: no zeta claims.
    rows=raw_moments([0]*63,N)
    count=0
    for u in (F(1,4),F(2,3),F(3,5)):
        w=1-2*u
        g=[F(1),w]
        for _ in range(2,63):g.append(2*w*g[-1]-g[-2])
        for ell,coeff in enumerate(rows):
            assert sum(a*b for a,b in zip(coeff,g))==u*(1-u)*u**ell
            count+=1
    # Blind ideal and exact isolation on a synthetic conjugate packet.
    # Real tail extends indefinitely with r_j=2^(-j-3), weight 2^(-j).
    import sympy as sp
    x=sp.symbols('x',real=True)
    v=sp.Rational(1,2)+sp.I/4;vb=sp.conjugate(v)
    records=[]
    for nreal in (1,3,5):
        real=[sp.Rational(1,2**(j+3)) for j in range(1,nreal+1)]
        pts=[v,vb]+real
        Lv=sp.prod((x-t)/(v-t) for t in pts if t!=v)
        Lb=sp.prod((x-t)/(vb-t) for t in pts if t!=vb)
        for j in (0,2,4):
            pol=sp.Poly(sp.expand(x**j*(sp.I*Lv/v**j-sp.I*Lb/vb**j)),x)
            assert all(c.is_Rational for c in pol.all_coeffs())
            assert sp.expand(pol.eval(v))==sp.I and sp.expand(pol.eval(vb))==-sp.I
            assert all(pol.eval(t)==0 for t in real)
            # A rational upper bound on the omitted real tail.  E_pair=2,
            # M_pair=-2, omitted real mass=sum_{l>nreal}2^-l=2^-nreal.
            eta=sp.Rational(1,2**(nreal+4))
            cap=sum(abs(c)*eta**int(m[0]) for m,c in pol.terms())
            tail=cap**2*sp.Rational(1,2**nreal)
            eps=2*tail/(2+tail)
            assert 0<eps<2
            records.append({'cut_real_atoms':nreal,'depth':pol.degree()+1,
                            'epsilon_upper':str(eps)})
    # Exact blind ideal: p vanishes at every visible real node, but not outside.
    assert all(sp.prod(v-t for t in real)!=0 for v in (v,vb))
    return {'laurent_controls':count,'synthetic_isolation_controls':records,
            'synthetic_only':True}

def main():
    root=Path(__file__).resolve().parent
    source=root/'PGF_SOURCE_EXTRACT.json'
    payload=json.loads(source.read_text())
    prior=json.loads((root/'PGF_SUMMARY.json').read_text())
    assert payload['source_sha256']==prior['raw_sha256']
    assert [r['s'] for r in payload['records']]==[29,31]
    actual= root/'PGF64_CERTIFICATE.json'
    if actual.exists():
        assert hashlib.sha256(actual.read_bytes()).hexdigest()==payload['source_sha256']
        assert [r['raw_wave'] for r in json.loads(actual.read_text())['records']]==[r['raw_wave'] for r in payload['records']]
    controls=exact_controls()
    rows=[]
    for rec in payload['records']:
        row=test_record(rec);rows.append(row)
        print(json.dumps({'s':row['s'],'largest':row['bounds'][-1]},indent=2),flush=True)
    result={'schema':'SIGNED_GAP_V1','source_extract_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'verified_height_input':T,'split_height':U,'records':rows,'exact_controls':controls,
            'uniform_signed_packet_deficit_bound':'11/100000000000000000 * 15^(-r)',
            'fresh_source_arithmetic':False,
            'all_order_RH':False}
    (root/'SIGNED_GAP_CERTIFICATE.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
