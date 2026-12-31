#!/usr/bin/env python3
"""Exact finite SCE controls; Python standard library only. No fresh xi evaluation."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from hashlib import sha1, sha256
import json
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "source_intervals.json"
PIN = "15e97bcac744b1cc0297c7608db6edaaf037471e"
SIZE = 16
counts = {}


def check(tag, condition):
    if not condition:
        raise ValueError("failed: " + tag)
    counts[tag] = counts.get(tag, 0) + 1


def add(A, B):
    return [[x+y for x, y in zip(a, b)] for a, b in zip(A, B)]


def scale(A, s):
    return [[s*x for x in a] for a in A]


def sub(A, B):
    return add(A, scale(B, -1))


def tr(A):
    return [list(row) for row in zip(*A)]


def matmul(A, B):
    return [[sum((x*y for x, y in zip(a, b)), F(0)) for b in tr(B)] for a in A]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inv(A):
    n = len(A)
    B = [list(map(F, a)) + e for a, e in zip(A, eye(n))]
    for j in range(n):
        k = next(i for i in range(j, n) if B[i][j])
        B[j], B[k] = B[k], B[j]
        q = B[j][j]
        B[j] = [v/q for v in B[j]]
        for i in range(n):
            if i != j:
                q = B[i][j]
                B[i] = [x-q*y for x, y in zip(B[i], B[j])]
    return [a[n:] for a in B]


def block(A, B, C, D):
    return [a+b for a, b in zip(A, B)] + [c+d for c, d in zip(C, D)]


def zero(n):
    return [[F(0)]*n for _ in range(n)]


def cayley(A):
    I = eye(len(A))
    return matmul(add(I, A), inv(sub(I, A)))


def uncayley(W):
    I = eye(len(W))
    return matmul(sub(W, I), inv(add(W, I)))


def test_cut(B):
    B = [[F(x) for x in row] for row in B]
    n = len(B)
    O, I = zero(n), eye(n)
    Z = block(I, O, O, scale(I, -1))
    A = block(O, scale(tr(B), -1), B, O)
    W = cayley(A)
    K = matmul(W, Z)
    big = eye(2*n)
    check("cut_tangent_inverse", matmul(matmul(A,Z),Z) == A)
    check("cut_tangent_self_adjoint", tr(matmul(A,Z)) == matmul(A,Z))
    check("change_skew", tr(A) == scale(A,-1))
    check("same_leg_zero", matmul(matmul(Z,A),Z) == scale(A,-1))
    check("endpoint_involution", matmul(K,K) == big and K == tr(K))
    check("relative_endpoint", matmul(K,Z) == W)
    check("cayley_roundtrip", uncayley(W) == A)
    check("cut_difference_chart", matmul(sub(K,Z),inv(add(K,Z))) == A)
    check("endpoint_reversal", uncayley(matmul(Z,K)) == scale(A,-1))
    check("complement_labels_not_reversal",
          matmul(scale(K,-1),scale(Z,-1)) == W)
    check("reversal_transport_inverse", matmul(W,cayley(scale(A,-1))) == big)
    return Z, A, W


def geometric_controls():
    for t in [F(0), F(1,7), F(-3,2), F(5), F(1,100)]:
        test_cut([[t]])
    for B in [[[2, 1], [1, 1]], [[1, 2], [-3, 4]],
              [[0, 1, 2], [3, 1, 0], [2, -1, 4]]]:
        test_cut(B)
    Z, A, W = test_cut([[F(1,2)]])
    _, A2, W2 = test_cut([[F(2,3)]])
    check("static_cut_does_not_select_change", A != A2 and W != W2)
    check("change_does_not_select_mark", Z != scale(Z,-1) and
          matmul(matmul(scale(Z,-1),A),scale(Z,-1)) == scale(A,-1))
    try:
        uncayley(scale(eye(2),-1))
    except StopIteration:
        check("antipodal_cayley_rejected", True)
    else:
        check("antipodal_cayley_rejected", False)
    for T in [[[F(1,2)]], [[F(2),F(1)],[F(1),F(1)]],
              [[F(3),F(1),F(0)],[F(1),F(2),F(1)],[F(0),F(1),F(2)]]]:
        n = len(T)
        _, A, W = test_cut(T)
        Y = inv(add(eye(n),matmul(T,T)))
        doubled = block(Y,zero(n),zero(n),Y)
        I = eye(2*n)
        check("source_inverse", inv(sub(I,matmul(A,A))) == doubled)
        even = scale(add(W,inv(W)),F(1,2))
        check("source_even_return", even == sub(scale(doubled,2),I))
        check("source_signed_even_collision",
              inv(sub(I,matmul(scale(A,-1),scale(A,-1)))) == doubled)
        if n > 1:
            Y1 = [[Y[0][0]]]
            Q1 = sub(inv(Y1),eye(1))
            check("nonlinear_not_linear_compression", Q1 != [[T[0][0]**2]])
        if n == 3:
            Y2 = [r[:2] for r in Y[:2]]
            Q2 = sub(inv(Y2), eye(2))
            check("depth_reconstruction",
                  inv(add(eye(2),Q2)) == Y2 and
                  sub(inv([[inv(add(eye(2),Q2))[0][0]]]),eye(1))
                  == sub(inv([[Y[0][0]]]),eye(1)))


# The fixed-size polynomial/series operations below use rational coefficients.
def pmul(a,b,m):
    out = [F(0)]*m
    for i,x in enumerate(a):
        for j,y in enumerate(b[:max(0,m-i)]):
            out[i+j] += x*y
    return out


def compose(a,b,m):
    power = [F(1)]+[F(0)]*(m-1)
    out = [F(0)]*m
    for x in a:
        out = [u+x*v for u,v in zip(out,power)]
        power = pmul(power,b,m)
    return out


def series_div(a,b,m):
    out = [F(0)]*m
    for i in range(m):
        out[i] = (a[i]-sum((b[j]*out[i-j] for j in range(1,i+1)),F(0)))/b[0]
    return out


def p_rows(m):
    # Row n-1 encodes P_n; length m, all derivatives in the same jet.
    old, cur = [F(0)]*m, [F(1)]+[F(0)]*(m-1)
    rows = []
    for n in range(1,m+1):
        rows.append(cur)
        old, cur = cur, [x+y for x,y in zip(old,[F(0)]+[F(2,n)*z for z in cur[:-1]])]
    return rows


def cheb_rows(m):
    prev = [F(1)]+[F(0)]*(m-1)
    cur = [F(-1),F(2)]+[F(0)]*(m-2)
    rows = [prev,cur]
    x = [F(-2),F(4)]+[F(0)]*(m-2)
    while len(rows) < m:
        prev,cur = cur,[a-b for a,b in zip(pmul(x,cur,m),prev)]
        rows.append(cur)
    return rows[:m]


def mv(A,v):
    return [sum((x*y for x,y in zip(a,v)),F(0)) for a in A]


def r_to_ell(r):
    # Homogeneous extension; physical normalized inputs have r_0=1.
    return [n*r[0]+2*sum(((n-k)*(-1)**k*r[k] for k in range(1,n)),F(0))
            for n in range(1,len(r)+1)]


def ell_to_r(e):
    ee = [F(0)]+e
    return [e[0]] + [F((-1)**n,2)*(ee[n+1]-2*ee[n]+ee[n-1])
                     for n in range(1,len(e))]


def matrices(m):
    p, q = p_rows(m), cheb_rows(m)
    pi, qi = inv(p), inv(q)
    L = tr([r_to_ell(e) for e in eye(m)])
    Li = tr([ell_to_r(e) for e in eye(m)])
    C2D = matmul(pi,matmul(L,q))
    D2C = matmul(qi,matmul(Li,p))
    check("return_integral_inverse",matmul(L,Li)==eye(m) and matmul(Li,L)==eye(m))
    check("moment_jet_matrix_inverse",matmul(C2D,D2C)==eye(m) and matmul(D2C,C2D)==eye(m))
    for j in range(m):
        check("generator_leading_term",p[j][j]==F(2**j,factorial(j)))
        check("chebyshev_leading_term",q[j][j]==(F(1) if j==0 else F(2**(2*j-1))))
        check("jet_moment_triangular",all(C2D[j][k]==0 for k in range(j+1,m)))
        check("jet_moment_leading_term",C2D[j][j]==(-1)**j*2**j*factorial(j))
    return p,q,pi,qi,C2D,D2C


def germ_controls(m,p,pi):
    u = [F(0) if j%2==0 else F(2,j) for j in range(m)]
    exp = [F(1,factorial(j)) for j in range(m)]
    num,den = exp[:],exp[:]
    num[0]-=1;den[0]+=1
    t = series_div(num,den,m)
    s1 = [F(j%2==0) for j in range(m)] # (1-t^2)^-1
    s2 = [F(1)]+[F(0)]*(m-1)
    s2 = [x-y for x,y in zip(s2,pmul(t,t,m))]
    ident = [F(0),F(1)]+[F(0)]*(m-2)
    check("germ_coordinate_forward_inverse",compose(u,t,m)==ident)
    check("germ_coordinate_inverse_forward",compose(t,u,m)==ident)
    for d in eye(m):
        ell = mv(p,d)
        analytic = pmul(compose([d[j]/factorial(j) for j in range(m)],u,m),s1,m)
        check("germ_generator_agreement",ell==analytic)
        back = pmul(compose(ell,t,m),s2,m)
        check("germ_inverse_derivative_jet", [x*factorial(j) for j,x in enumerate(back)]==d)
        check("generator_jet_inverse",mv(pi,ell)==d)


def ldl_pivots(A):
    L = eye(len(A)); P = []
    for i in range(len(A)):
        p = A[i][i]-sum((L[i][j]**2*P[j] for j in range(i)),F(0))
        if p <= 0:
            return None
        P.append(p)
        for k in range(i+1,len(A)):
            L[k][i]=(A[k][i]-sum((L[k][j]*L[i][j]*P[j] for j in range(i)),F(0)))/p
    return P


def moment_forms(c,n):
    H = [[c[i+j] for j in range(n)] for i in range(n)]
    M = [[c[i+j+1] for j in range(n)] for i in range(n)]
    return H,M,sub(H,M)


def source_moments(Y,H,n):
    power = [[F(1)]]+[[F(0)] for _ in range(n-1)]
    seed = power
    out = []
    for _ in range(2*n):
        out.append(matmul(matmul(tr(seed),H),power)[0][0])
        power = matmul(Y,power)
    return out


def prefix_controls():
    out=[]
    for n in range(1,9):
        c = [sum((F(k,n+1)**j for k in range(1,n+1)),F(0))/n for j in range(2*n)]
        _,_,_,_,C2D,D2C = matrices(2*n)
        H,M,K = moment_forms(c,n)
        check("synthetic_strict_moment_bank",all(ldl_pivots(A) is not None for A in (H,M,K)))
        Y = matmul(inv(H),M)
        check("finite_source_moment_recovery",source_moments(Y,H,n)==c)
        delta=F(1,2)
        for _ in range(256):
            c1=c[:];c1[-1]+=delta
            H1,M1,K1=moment_forms(c1,n)
            if all(ldl_pivots(A) is not None for A in (H1,M1,K1)):
                break
            delta/=2
        else:
            raise ValueError("could not construct strict perturbation")
        Y1=matmul(inv(H1),M1)
        d,d1=mv(C2D,c),mv(C2D,c1)
        check("strict_prefix_collision",d[:-1]==d1[:-1] and d[-1]!=d1[-1])
        check("sharp_prefix_delta",d1[-1]-d[-1]==(-1)**(2*n-1)*2**(2*n-1)*factorial(2*n-1)*delta)
        check("different_source_changes",Y!=Y1 and H==H1)
        check("perturbed_source_moment_recovery",source_moments(Y1,H1,n)==c1)
        check("synthetic_reverse_jet",mv(D2C,d)==c and mv(D2C,d1)==c1)
        out.append({"depth":n,"changed_moment":2*n-1,"positive_increment":str(delta)})
    return out


# Exact outward rational intervals using a fixed decimal grid; no floats.
GRID = 10**90


def floor_grid(q):
    return F(q.numerator*GRID//q.denominator,GRID)


def ceil_grid(q):
    return -floor_grid(-q)


def outward(lo,hi):
    return floor_grid(lo),ceil_grid(hi)


def ia(a,b):return outward(a[0]+b[0],a[1]+b[1])
def isu(a,b):return outward(a[0]-b[1],a[1]-b[0])
def im(a,b):
    v=[x*y for x in a for y in b]
    return outward(min(v),max(v))


def idiv(a,b):
    if b[0]<=0<=b[1]:
        raise ValueError("interval division contains zero")
    return im(a,(1/b[1],1/b[0]))


def interval_ldl(A):
    n=len(A);L=[[(F(0),F(0)) for _ in range(n)] for _ in range(n)];P=[]
    for i in range(n):
        p=A[i][i]
        for j in range(i):
            p=isu(p,im(im(L[i][j],L[i][j]),P[j]))
        if p[0]<=0:
            raise ValueError("nonpositive archive pivot")
        P.append(p)
        for k in range(i+1,n):
            v=A[k][i]
            for j in range(i):
                v=isu(v,im(im(L[k][j],L[i][j]),P[j]))
            L[k][i]=idiv(v,p)
    return P


def range_linear(row,box):
    lo=F(0);hi=F(0)
    for x,(a,b) in zip(row,box):
        lo+=min(x*a,x*b);hi+=max(x*a,x*b)
    return lo,hi


def actual_archive(C2D,D2C):
    raw=SOURCE.read_bytes()
    blob=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    check("pinned_source_blob",blob==PIN)
    src=json.loads(raw)
    check("pinned_source_anchor",src["anchor"]=="3249/4")
    c=[tuple(map(F,x)) for x in src["moments"]]
    check("archive_length",len(c)==SIZE and c[0]==(F(1),F(1)))
    check("archive_intervals_ordered",all(lo<=hi for lo,hi in c))
    H=[[outward(*c[i+j]) for j in range(8)] for i in range(8)]
    M=[[outward(*c[i+j+1]) for j in range(8)] for i in range(8)]
    K=[[isu(a,b) for a,b in zip(h,m)] for h,m in zip(H,M)]
    pivots={key:[str(lo) for lo,hi in interval_ldl(A)]
            for key,A in [("H0",H),("H1",M),("H0_minus_H1",K)]}
    for arr in pivots.values():
        for lo in arr:check("archived_strict_interval_pivot",F(lo)>0)
    d=[range_linear(row,c) for row in C2D]
    check("actual_normalized_first_jet",d[1]==(2*(1-c[1][1]),2*(1-c[1][0])))
    # Inversion must preserve correlated inputs. Verify matrix identity, not
    # falsely require independently widened derivative boxes to invert tightly.
    check("archive_correlated_linear_inverse",matmul(D2C,C2D)==eye(SIZE))
    short_grid=10**40
    def short(x,up=False):
        z=x*short_grid
        k=-((-z.numerator)//z.denominator) if up else z.numerator//z.denominator
        return str(F(k,short_grid))
    return {"source_blob":blob,"source_sha256":sha256(raw).hexdigest(),
            "anchor_a":src["anchor"],"anchor_b":"57/2","admitted_depth":8,
            "strict_interval_pivot_lower_bounds":pivots,
            "normalized_derivative_enclosures_outward_40_decimal_places":
                [[short(lo),short(hi,True)] for lo,hi in d],
            "note":"Archived interval reuse only; no fresh zeta evaluation or infinite positivity."}


def main():
    geometric_controls()
    p,q,pi,qi,C2D,D2C=matrices(SIZE)
    germ_controls(SIZE,p,pi)
    prefix=prefix_controls()
    actual=actual_archive(C2D,D2C)
    maps=[[[str(v) for v in row] for row in A] for A in [C2D,D2C]]
    report={"status":"PASS_SCE_EXACT_FINITE_CONTROLS",
            "version":"SCE-1-7","count":sum(counts.values()),
            "counts":counts,"max_jet_order":SIZE-1,
            "rational_map_sha256":sha256(json.dumps(maps,separators=(",",":")).encode()).hexdigest(),
            "prefix_controls":prefix,"archive":actual,
            "scope":"Exact finite rational controls and archived interval enclosure; written proof establishes general stated domains. No physical law or RH closure."}
    payload=json.dumps(report,indent=2,sort_keys=True)+"\n"
    if sys.argv[1:]==["--check"]:
        if (HERE/"CERTIFICATE.json").read_text()!=payload:
            raise ValueError("certificate mismatch")
    elif sys.argv[1:]==["--write"]:
        (HERE/"CERTIFICATE.json").write_text(payload)
    elif sys.argv[1:]:
        raise ValueError("use --write or --check")
    print(payload,end="")


if __name__=="__main__":
    main()
