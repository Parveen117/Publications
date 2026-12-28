# Layered Śūnya: forced complementary dimension and source-selected cut propagation

28 December 2026. Exact finite-dimensional theorems with a conditional infinite-depth extension and independently replayed source interval inequalities.

## Result

The existing RH derivative tower supplies a positive contraction at each certified finite depth. The requirement that it be a compression of a genuine idempotent recognition cut **forces** a hidden complementary fibre of at least the same dimension. At the minimum dimension the completion is unique up to a change of hidden basis. Its two source reflections select a unique least-cost midpoint cut. This midpoint is on the positive return branch, so the previously derived stationary cut-action law propagates it without an externally supplied future generator. Every dyadic refinement has identically zero compressed odd motion and an explicitly nonzero, rescaled second return that converges monotonically to the squared native turn.

## Source and type contract

Use the unchanged [ILC-1 theorem](https://github.com/Parveen117/Publications/blob/07dc290add2577dd9f95d27d352f4cf00e0c8f70/papers/native-infinite-layer-cut/THEOREM.md) and [ILC-1 exact source certificate](https://github.com/Parveen117/Publications/blob/07dc290add2577dd9f95d27d352f4cf00e0c8f70/papers/native-infinite-layer-cut/CERTIFICATE.json), [RH cut equilibrium](https://github.com/Parveen117/Publications/blob/07dc290add2577dd9f95d27d352f4cf00e0c8f70/RH_CUT_EQUILIBRIUM_MEMORY.md) and [Śūnya potential](https://github.com/Parveen117/Publications/blob/07dc290add2577dd9f95d27d352f4cf00e0c8f70/RH_SHUNYA_POTENTIAL.md). The stationary cut-action theorem used here is proved below (T2a). The standard linear-algebra tools (orthogonal projection dilation, polar decomposition, spectral calculus, positive square root, trace variational principle) are used explicitly, not claimed as new individual theorems.

At source anchor a=3249/4 (original s=29), with normalized ILC Taylor readings c_j, define H_N=(c_(i+j)), A_N=(c_(i+j+1)), B_N=H_N-A_N. In particular H_N-A_N-B_N=0 entrywise: a tower of exact balance identities, not the vanishing of the constituent forms. For both A_N and B_N strictly positive, Y=H_N^(-1) A_N is self-adjoint in H_N and 0<Y<I. Work in the acquired positive pairing, or its orthonormal frame. No primitive spacetime or physical clock is supplied.

Index N is source derivative depth. Index k below is dyadic *seam subdivision* depth; the two are not silently identified. Infinite N at a fixed anchor requires the all-order ILC sign premise equivalent to RH.

## T1. Complementary capacity is forced by the source

Let the visible fibre V have dimension N and let a genuine self-adjoint idempotent P on V⊕M compress to Y on V. Write

    P = [[Y,C],[C*,D]].

The upper diagonal equation in P²=P is CC*=Y-Y². Since Y is strict positive contraction, Y(I-Y) is positive definite and has rank N. Hence C is surjective and dim M≥N. This is not a choice of hidden dimension. No completion on V alone works.

At minimum dimension dim M=N, put S=sqrt(Y(I-Y)). Polar decomposition gives the unitary U=S^(-1)C from M to V. The off-diagonal equation YC+CD=C gives UDU*=I-Y. Thus after only a hidden-basis change there is exactly one minimal completion

    Pi = [[Y,S],[S,I-Y]].

Direct multiplication proves Pi*=Pi=Pi². The visible embedding fixes its leg reflection Z=diag(I,-I); the boundary of the completed cut is J_2=2Pi-I. Thus both arise from the specified source reading, the original leg split, and minimal idempotent closure, modulo complementary gauge. This derives the minimality and uniqueness of the already known ILC dilation rather than assuming it is the unique choice in arbitrary larger spaces. It does not derive the initial source functional or prior visible embedding from literal uncut existence. With Y=0 or I, the hidden-rank obligation vanishes.

## T2. The source selects the unique stationary midpoint

Set J_0=Z. The ILC return is W=J_2 J_0=[[2Y-I,-2S],[2S,2Y-I]]. Define C0=sqrt(Y), D0=sqrt(I-Y),

    T=[[C0,-D0],[D0,C0]],  J_1=T Z.

Then T is unitary, T²=W and its Hermitian part is diag(sqrt(Y),sqrt(Y))>0. J_1 is a self-adjoint involution, J_1 J_0=T=J_2 J_1, and J_2=J_1 J_0 J_1.

This midpoint is not a guessed half-angle. For fixed endpoints, minimize the sum of the two native squared cut costs c(J,K)=||J-K||_HS²/4 over self-adjoint involutions J with the existing balanced rank split. The varying term is -Tr[J(J_0+J_2)]/2. The invertible Hermitian M=J_0+J_2 satisfies M²=4 diag(Y,Y). For every involution J, diagonal entries in M's eigenbasis lie in [-1,1]; hence Tr(JM)≤Tr|M|. Equality forces J on each eigenvector to act by sign of that eigenvalue, so J=sign(M) uniquely. The sign is exactly T Z and has the required split.

Consequently the first intermediate comparison is determined by minimal cut cost itself and lies in the positive return branch. The prior variational cut-action theorem then gives the unique stationary successor on that branch

    J_(n+1)=J_n J_(n-1) J_n,   J_n=T^n Z.

The ordered state law is reversible; stationarity of the cut action is a declared variational principle inherited from that development, not a proof that nature must realize it. Without the positive branch stationary continuations can be nonunique. A pure zero scalar or an arbitrary uncut object supplies no direction in the absence of the response and leg split.

### T2a. Stationary propagation from the cut action

On a chain of fixed-rank-split self-adjoint involutions, vary each interior cut by dagger-unitary conjugation, δJ_i=[X,J_i] with X anti-dagger. Stationarity of the sum of c(J_i,J_(i-1)) is equivalent to

    [J_i,J_(i-1)+J_(i+1)]=0.

Indeed the derivative is -Re Tr([J_i,J_(i-1)+J_(i+1)] X)/2; testing all anti-dagger X forces the bracket to vanish. With relative unitary U_i=J_i J_(i-1), this conserves U_i-U_i*. Write U_i=S_i+A_i with S_i self-adjoint and A_i anti-dagger. Unitarity gives [S_i,A_i]=0, S_i²=I+A_i². On S_i>0 the conserved A_i uniquely determines S_i, so U_(i+1)=U_i and J_(i+1)=J_i J_(i-1) J_i. The converse is verified by direct multiplication. The update preserves ranks, the return branch and cost; it is invertible. Without positive S_i, distinct stationary continuations with the same A_i exist. The minimum source midpoint above places the entire resulting propagation on the positive branch, but stationarity is still an explicit variational condition, not a claim that every real system realizes it.

## T3. A hierarchy of exact zeros with a retained nonzero second response

In the doubled carrier let R=[[0,-I],[I,0]] and Θ=arccos(2Y-I) on both legs, using the branch [0,π] fixed by the ordered two-channel source. W=exp(RΘ) and R anticommutes with Z. Recursively insert the unique minimizing midpoint at each seam; at subdivision depth k≥1 this gives T_k=exp(RΘ/2^k), and the ordered cuts are

    J_(k,n)=T_k^n Z,     P_(k,n)=(I+J_(k,n))/2,
    J_(k+1,2n)=J_(k,n).

The principal square roots here carry the specified seam orientation, not an arbitrary principal-log selection after discarding winding. They are functions of the source Y. Define K_k=(T_k-T_k*)/2=R sin(Θ/2^k). Since J_(k,n) anticommutes with K_k,

    P_(k,n) K_k P_(k,n)=0,
    P_(k,n) K_k^(2m+1) P_(k,n)=0               for every m≥0,
    -P_(k,n) K_k² P_(k,n)=sin²(Θ/2^k) P_(k,n).

Thus all odd-order zero readings persist at every subdivision, even though the transverse second return is strictly positive on every finite cut fibre. This is a concrete layered balance-zero instance, not a claim that literal Śūnya is an operator.

Compare at the same source reference (or the same dyadic seam fraction after transport). B_k=4^k sin²(Θ/2^k). For k≥1,

    B_1=4(I-Y),
    B_(k+1)-B_k=4^(k+1) sin^4(Θ/2^(k+1))≥0,
    0≤Θ²-B_k≤π^4/(3·4^k) I.

Indeed sin(2x)=2sin(x)cos(x), and for x∈[0,π/2],
0≤x²-sin² x≤x^4/3 by |x-sin x|≤x³/6. Spectral calculus gives the bound and norm convergence. All formulas use dimensionless seam subdivisions, not seconds. The squared turn survives the arbitrarily fine zero readings without an external dynamical rate. It cannot be inferred from the zero reading alone (K=0 obeys the same first-zero identities). The nonzero response resides in the ordered complementary record.

## T4. Actual finite source and conditional double-depth limit

The pinned archival 16 source moment intervals at a=3249/4 already include the complete Euler-prime and Gamma tails. We independently construct the two 8×8 forms from that extract and replay outward 110-decimal interval LDL. All eight lower pivots of each A, B, A-H/10000, 81H/100-A are positive. Therefore

    1/10000 I < Y_8 < 81/100 I,
    Y_8(I-Y_8) > 9999/100000000 I,
    Re T > 1/100 I,
    B_k ≥ 4(I-Y_8) > 19/25 I  (k≥1).

All leading sub-banks N≤8 inherit strict positivity. Every one of the eight certified source directions requires one independent hidden direction and every subdivision of its minimum completion has a positive rescaled second-return bound. This is a *source-derived finite certificate*, not a re-evaluation of the analytic tails and not a measured physical quantity.

Conditionally on the all-order ILC premise, the positive completed Y has finite compressions extended by zero which converge strongly. The function Θ(y)=acos(2y-1) is continuous on [0,1]. The bounded dyadic functions with the specified R orientation extend continuously even at the padded endpoint y=0. Strong functional calculus plus the uniform error bound in T3 shows that taking the infinite source-depth and fine seam-depth limits in either order gives Θ² strongly. If an endpoint has a genuine atom at Y=0, midpoint uniqueness at that endpoint is lost; the specified orientation is a continuous extension, not a unique endpoint-only rule. The all-order actual source positivity is equivalent to RH and is not derived here.

## What is and is not closed

Closed: minimum dimension and uniqueness up to hidden gauge; variationally selected first intermediate cut from the source pair; positive-branch stationary propagation; compatible dyadic cut subdivision; identically zero odd compressions with monotone positive recovered second return; actual finite arithmetic source bounds supporting these constructions.

Not closed: derivation of the specified RH source functional from a completely uncut primitive; identification of derivative depth with physical time; unconditional all-order positivity; empirical thermodynamic/field dynamics. The RH zeros and balance-zero constraints are different objects. Neither the inherited finite source calculation nor the new finite source replay proves RH.

The derivation is checkable in the accompanying verifier and frozen source interval extract. The written proofs establish the dimension, variational and limit results; the verifier checks exact finite controls.

## T5. Source-depth innovation makes the recovered turn square strictly increase

This continuation closes the next source-refinement question, not just the dyadic subdivision at a fixed source depth. Use the unchanged [LDC-1 depth theorem](../native-layer-depth-compatibility/THEOREM.md), especially T1 and T4. Denote the acquired isometric polynomial embedding by E:V_N→V_(N+1). Write X_N=I-Y_N and

    F(x)=4 arcsin²(sqrt(x)) = acos²(1-2x), 0≤x≤1.

The refined squared turn from T3 is F(X_N). LDC gives E*X_(N+1)E=X_N and a rank-one boundary block B from the new orthogonal polynomial direction, with ||B||²=β_N=h_N/h_(N-1)>0. For each admitted strictly positive N+1 source bank,

    Δ_N=E*F(X_(N+1))E−F(X_N) ≻ 0,
    Tr Δ_N > (4/3) β_N.

So a single new boundary direction gives a strictly positive refined turn-square increase on *every* nonzero old direction, not just the rank-one boundary. This is an operator comparison on the acquired source pairing, not a thermodynamic quantity or proof of RH.

**Proof of the positive resolvent representation.** The power series F(x)=Σ_(n≥1) a_n x^n satisfies

    2x(1-x)F''+(1-2x)F'=4,   F(0)=0,
    a_n=2·4^n/(n² binom(2n,n)).

Indeed direct differentiation verifies the equation and hence a_1=4 and a_(n+1)/a_n=2n²/((n+1)(2n+1)); this gives the printed coefficients by induction. For u,v∈(0,1) put t=4u(1-u)v. Integrating powers gives

    a_n = 2 ∫_0^1∫_0^1 t^n du dv/(uv),

using the elementary beta integral ∫u^(n-1)(1-u)^n du=1/[n binom(2n,n)]. Monotone summation of the nonnegative series proves

    F(x)=2∫∫ [(1−t x)^(-1)−1] du dv/(uv).

For a strictly contractive positive finite operator, this formula holds in norm by the spectral calculus and integrable majorization by a constant times t. In particular a_2=4/3.

**Proof of strictness and trace bound.** In the orthonormal decomposition of the next acquired fibre into the old fibre and its one independent boundary direction, let

    X_(N+1)=[[X_N,B],[B*,d]], M_t=I−t X_N,
    s_t=1−t d−t² B* M_t^(-1) B.

Both M_t and s_t are positive. For 0<t<1, Schur elimination gives the exact compressed resolvent difference

    E*(I−t X_(N+1))^(-1)E−(I−t X_N)^(-1)
      = t² M_t^(-1) B s_t^(-1) B* M_t^(-1) ≽ 0.

For a putative null vector of Δ_N, the positive integral implies B* M_t^(-1) x=0 for every t in (0,1): the weight assigns positive mass to every open interval, and the integrand is continuous and nonnegative. Analytic expansion at zero then gives B* X_N^m x=0 for all m≥0. In the ordered orthonormal monic polynomial basis the compression of multiplication by the source variable is a Jacobi tridiagonal matrix. Every consecutive adjacent coefficient is nonzero (equal to the positive square root of h_j/h_(j-1), up to the sign of X=I−Y). This follows by multiplying the degree-j normalized polynomial by y, comparing its leading coefficient and using self-adjointness against all lower-degree polynomials. B is a nonzero multiple of the last basis vector by LDC-T1, which is cyclic for this irreducible tridiagonal matrix: successive powers reach each previous basis vector with a nonzero coefficient. Thus x=0, proving strict positive definiteness.

Furthermore s_t<1 (d>0), M_t^(-1)≥I. Therefore the trace of the displayed resolvent defect is strictly greater than t²||B||²=t²β_N. Integrating gives Tr Δ_N > a_2 β_N=(4/3)β_N. This proof does not assume the square of a compression equals the compression of its square. Positivity without the cyclic condition only gives a positive-semidefinite defect; the negative control below exhibits a noncyclic boundary where strictness fails.

**Actual source replay.** From the same archived 16 moment intervals, re-run outward LDL of H_8. Its successive pivots are the monic Schur norms h_0 through h_7. Exact interval division gives the following rational lower bounds for the traces (rounded downward before printing):

| N→N+1 | Certified strict lower bound for Tr Δ_N |
|---|---:|
| 1→2 | 0.083350 |
| 2→3 | 0.064039 |
| 3→4 | 0.057948 |
| 4→5 | 0.048331 |
| 5→6 | 0.038931 |
| 6→7 | 0.035206 |
| 7→8 | 0.036582 |

Each of these seven operators is strictly positive definite by the written cyclic proof. The trace numbers are conservative certificate bounds, not exact eigenvalues. The actual arithmetic moments are inherited complete-source enclosures, not newly evaluated analytic tails. Finite strict positivity does not establish infinite-depth positivity at the same anchor. No change to the RH status, physical dynamics, or thermodynamic interpretation follows solely from this result.

This is the key new depth result over LDC's known rank-one quadratic defect: the resolvent representation amplifies the source's single boundary innovation into a strictly positive full-fibre refined turn-square comparison. The operator-convex integral and Schur tools are established mathematics; the novelty within the programme is this source-bound synthesis and exact lower-bound replay.
