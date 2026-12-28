#!/usr/bin/env python3
"""28 December 2026 — native cut-action closure, proof and exact replay.

SOURCES (read, not changed):
- Publications: native-cut-record-completeness/THEOREM.md (reflection products)
- Publications: native-thermodynamic-curvature/lambda-constitutive/
  observer-selection/THEOREM.md (stationary quadratic mismatch cost)
- Publications: native-tvsp-exponential-transport/THEOREM.md (positive fibre)
- TVSP_Irrational_Return_Cut_Cost.md (exact TVSP rectangle, doubled holonomy).

NEW CONTRACT: On a finite positive dagger fibre, consider a chain of
self-adjoint involutions J_i of fixed rank split. Use the existing squared
comparison cost c(J_i,J_(i-1))=||J_i-J_(i-1)||_HS^2/4 as a stationary
action over *ordered cuts themselves*, with endpoint values fixed. Require
the Hermitian part of each relative return U_i=J_i J_(i-1) to be strictly
positive. This is an explicit new selection condition, not a deduction of
stationarity from the uncut ground. It can also be imposed locally as the
Euler-Lagrange update and requires an initial ordered pair, not a supplied
future generator or physical clock.

THEOREM. Stationarity under every allowed tangent conjugation is equivalent
to [J_i,J_(i-1)+J_(i+1)]=0. In the positive return sector it forces
U_(i+1)=U_i and hence J_(i+1)=J_i J_(i-1) J_i. Conversely this update
is stationary and preserves the same return sector, ranks and cost. Given
an initial ordered pair in this sector it is the unique stationary successor.

PROOF. Vary J_i by exp(t X) J_i exp(-t X) with X anti-dagger;
dJ_i=[X,J_i]. The action derivative is
  1/2 Re Tr((2J_i-J_(i-1)-J_(i+1))[X,J_i])
  = -1/2 Re Tr([J_i,J_(i-1)+J_(i+1)] X).
The bracket is anti-dagger. Vanishing for every X is equivalent to the
bracket vanishing (take X equal to the bracket). Thus U_(i+1)-U_(i+1)^dagger
=U_i-U_i^dagger. For any unitary U=S+A, S=(U+U^dagger)/2 and
A=(U-U^dagger)/2 satisfy [S,A]=0 and S^2=I+A^2. With S>0,
S is the unique positive square root of I+A^2, so conserved A determines
the full U. In consequence J_(i+1)=U_i J_i=J_i J_(i-1) J_i.
Direct multiplication gives involution, self-adjointness, same rank split,
same U and hence both stationarity and positivity of its Hermitian part.
The law is invertible: J_(i-1)=J_i J_(i+1) J_i. No entropy arrow is forced.
In varying positive fibres, comparisons first require the retained isometric
transport into the same fibre. This is not a proof of physical dynamics.

Rank two: write q=Tr(J_i J_(i-1))/2. Then J_(i+1)=2q J_i-J_(i-1).
For the earlier TVSP source q=18501404/18501485 and b=54747/18501485.
The doubled return U has rational phase q+i b and infinite order:
1<2q<2 is a nonintegral rational trace: if U had finite order m, 2q
would solve the monic integer polynomial T_m(t)-2 (T_0=2,T_1=t,
T_(n+1)=t T_n-T_(n-1)), impossible. Thus this selected native cut sequence
does not repeat. The source geometry and first two cuts, not stationarity,
provide q,b. If first pair is identical, the unique evolution is static.

LIMIT: Without the positive return branch, the conserved anti-dagger
part does not select a unique U; the exact control below exhibits two
different stationary successors. Scalar cost/no-retracing alone also
fails in rank three. This closes the finite native free-cut propagation
gate under the stated variational and branch principles, not why the
first cuts exist, which action nature realizes, or an empirical field law.

RUN: python3 Native_Cut_Action_Closure.py
All calculations use Fraction. No physical simulation, CI or repo changes.
"""
from fractions import Fraction as F

def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def add(A,B):return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def sc(t,A):return tuple(tuple(t*x for x in a) for a in A)
def sub(A,B):return add(A,sc(-1,B))
def T(A):return tuple(zip(*A))
def I(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def comm(A,B):return sub(mul(A,B),mul(B,A))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def c(A,B):return tr(mul(T(sub(A,B)),sub(A,B)))/4
def block(A,B):
    n,m=len(A),len(B)
    return tuple(tuple(A[i][j] if i<n and j<n else B[i-n][j-n] if i>=n and j>=n else F(0) for j in range(n+m)) for i in range(n+m))
def rot(a,b):return ((a,-b),(b,a))
def reflection(v):return sub(tuple(tuple(2*x*y for y in v) for x in v),I(len(v)))

def main():
    Z=((F(1),F(0)),(F(0),F(-1)))
    a,b=F(18501404,18501485),F(54747,18501485)
    assert a*a+b*b==1 and 1<2*a<2
    prev,J=Z,mul(rot(a,b),Z)
    U=mul(J,prev); seen={prev,J}
    for _ in range(128):
        N=mul(mul(J,prev),J)
        assert N==sub(sc(2*a,J),prev)
        assert N==T(N) and mul(N,N)==I(2) and tr(N)==0
        assert c(N,J)==c(J,prev)==1-a
        assert N not in seen and mul(N,J)==U
        assert mul(mul(J,N),J)==prev
        seen.add(N); prev,J=J,N
    print("TVSP rank two: 128 exact successors, 130 distinct cuts; inverse and constant cost PASS")
    print("Normalized edge cost:",1-a)
    U4=block(rot(a,b),rot(F(3,5),F(4,5)))
    prev=block(Z,Z); J=mul(U4,prev)
    A=sc(F(1,2),sub(U4,T(U4))); S=sc(F(1,2),add(U4,T(U4)))
    assert all(S[i][i]>0 for i in range(4))
    assert all(S[i][j]==0 for i in range(4) for j in range(4) if i!=j)
    assert mul(S,S)==add(I(4),mul(A,A))
    for _ in range(32):
        N=mul(mul(J,prev),J)
        assert N==T(N) and mul(N,N)==I(4)
        assert comm(J,add(prev,N))==sc(0,I(4))
        assert comm(N,J)==comm(J,prev)==sc(2,A)
        assert mul(N,J)==U4 and c(N,J)==c(J,prev)
        for r in range(4):
            for s in range(r+1,4):
                X=tuple(tuple(F(1 if (i,j)==(r,s) else -1 if (i,j)==(s,r) else 0) for j in range(4)) for i in range(4))
                assert tr(mul(sub(sc(2,J),add(prev,N)),comm(X,J)))/2==0
        prev,J=J,N
    print("Rank four: 32 stationary successors, 192 tangent checks, conserved anti-dagger part PASS")
    Up,Um=rot(F(3,5),F(4,5)),rot(F(-3,5),F(4,5))
    J=Z; prev=mul(T(Up),J); N=mul(Um,J)
    assert N==T(N) and prev==T(prev) and mul(N,N)==I(2) and mul(prev,prev)==I(2)
    assert comm(J,add(prev,N))==sc(0,I(2))
    assert mul(J,prev)==Up and mul(N,J)==Um and Up!=Um
    assert sub(Up,T(Up))==sub(Um,T(Um))
    print("Branch omitted: distinct stationary successor with same anti-dagger part; negative control PASS")
    P=reflection((F(3,5),F(4,5),F(0))); J=reflection((F(1),F(0),F(0)))
    N=mul(mul(J,P),J); D=reflection((F(3,5),F(0),F(4,5)))
    assert c(P,J)==c(N,J)==c(D,J) and len({P,J,N,D})==4
    assert mul(mul(Z,Z),Z)==Z
    print("Rank-three nonuniqueness of scalar cost; identical-pair static control PASS")
if __name__=="__main__":main()
