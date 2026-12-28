# SGC — Śūnya generator closure: invariant change, covariant seams and source-depth recognition

28 December 2026. Final mathematical synthesis of the admitted positive recognition-cut action and the Layered Śūnya source hierarchy. The statements below are exact on their specified domains. The finite-source construction does not assume RH; the all-order actual-source extension remains conditional on ILC-1.

## Central result

A cut is a self-adjoint involution J (equivalently P=(I+J)/2). Its intrinsic change is the anti-dagger relative generator G=(D_s J)J. In the stationary native quadratic cut action, the equation for J is **equivalent** to

    D_s G = 0,       D_s J = GJ.

Thus the generator, rather than the represented cut, is conserved. This is not an exponential assumed in advance. In a parallel frame the cut is J(s)=Exp(sG_0)J(0). The ordered source boundaries determine the oriented short-branch generator. At a fixed maximal certified source depth M, a single such generator gives every smaller depth by an exact, composable recognition map on its even return. An infinite master exists on the acquired ILC completion under its all-order premise. The finite-depth generators themselves are not equal or conjugate restrictions: indeed their spectra at consecutive strict source depths are disjoint. The distinction between seam subdivision, coordinate transport and source-depth expansion is essential.

## SGC-1. Inverting the ontology in the native cut action

Sources: [Layered Śūnya T1–T5](THEOREM.md), [CID-D1](https://github.com/Parveen117/Publications/blob/b5a0b0afda826db25a8b99777bd99c55d64e19ec/papers/native-loop-concentration/CUT_INFORMATION_DYNAMICS.md), [TET-1](https://github.com/Parveen117/Publications/blob/302a12a7bb749c0ee91bdf89fa126ff92dcd2760/papers/native-tvsp-exponential-transport/THEOREM.md), and [GEL-1–7](https://github.com/Parveen117/IEL-Information-Entropy-Ledger/blob/9566f8bb870ac3f21607789267855d64261fe0f1/covariant/GEL_THEOREM.md). Established metric connections, variational calculus, matrix exponentials, orthogonal polynomials and spectral calculus are reused, with the source-depth synthesis specified here.

Let s be an affine, dimensionless ordered seam coordinate, not an assumed physical clock. Let D_s denote differentiation on endomorphisms induced by a metric-compatible reference connection on a finite positive acquired fibre. Work locally in its parallel orthonormal frame, in which D_s is ordinary differentiation; all formulas are frame covariant. Require J*=J, J²=I, fixed rank split, and sufficient C² regularity. Set

    G = (D_s J)J.                                  (1)

Differentiating J²=I proves J(D_s J)=−(D_s J)J. Consequently G*=-G and JGJ=-G. Also D_sJ=GJ. The minimal off-diagonal generator for the projection's commutator motion in CID-D1 is V=G/2: D_s P=[G/2,P]. The factor of two is a consequence of using the relative product of reflections instead of conjugation.

The retained native cut mismatch is c(J,K)=||J-K||²_HS/4. On uniform seam partitions with spacing h, the rescaled action Σ c(J_(i+1),J_i)/h converges to

    S[J] = (1/4) ∫ ||D_s J||²_HS ds,                 (2)

by the uniform continuity of the derivative in a parallel frame. For variable frames the compared endpoints are first transported to a common fibre. Equation (2) is the continuum limit of the declared native stationary cost; stationarity itself is not a deduction from scalar zero.

Vary J by endpoint-fixed infinitesimal dagger-unitary conjugations δJ=[X,J] with X*=-X. In the parallel frame,

    δS = −(1/2) ∫ Re Tr([J,D_s²J] X) ds.

Testing arbitrary compactly supported X shows stationarity iff [J,D_s²J]=0. The second derivative of J²=I is

    (D_s²J)J + 2(D_sJ)² + J(D_s²J)=0.

Using the stationary commutation condition gives (D_s²J)J=−(D_sJ)²; hence

    D_s G = (D_s²J)J + (D_sJ)² = 0.                (3)

Conversely D_sG=0 implies (D_s²J)J=−(D_sJ)². Since (D_sJ)² commutes with J, D_s²J commutes with J. Thus (3) is equivalent to the full stationary equation, not merely one sufficient ansatz.

Let Q_s be reference transport from the origin, then Q_s^{-1}G(s)Q_s=G_0 and

    J(s)=Q_s Exp(sG_0) J(0) Q_s^{-1}.              (4)

Differentiation verifies (4); the solution is unique given J(0), G_0 with G_0*=-G_0 and J(0)G_0J(0)=-G_0. No future generator is supplied to the evolution. The initial generator must, however, be selected by source data or boundary observations. Equation (3) also conserves all spectral readings of G and ||G||_HS, while J can move. This is a precise meaning of invariant change in the declared action.

The affine seam scale is fixed by its endpoints and equal subdivisions. If s is replaced by f(s) with f''≠0, the new relative generator is f' G_0 and need not be covariantly constant. A linear rescaling changes the numerical rate. No physical second or universal numerical value is derived.

## SGC-2. Source-selected generator, no future exponent assumption

Use T1–T3 of Layered Śūnya. The strict source response Y and the minimal complement select Z, J_2 and W=J_2 Z. On the doubled carrier the EMK-oriented quarter-turn is R=[[0,-I],[I,0]], R²=−I, RZ=−ZR. Write Θ=acos(2Y−I) on both legs; spectrum Θ lies strictly inside (0,π). Then W=Exp(RΘ).

Normalize the two endpoints to seam s=0 and s=1, and use the unique least-cost midpoint argument recursively. At every dyadic s=m/2^k, the selected cut is

    J(s)=Exp(sG)Z,          G=RΘ.                  (5)

The source determines the first step via the positive square root of W, not a prescribed exponent; iteration gives (5) on the dyadic set. Continuity fixes its extension uniquely therefrom. Its generator computed by (1) is exactly RΘ. This also agrees with (3). Without the oriented short branch, the boundary return alone admits additional winding lifts (e.g. Θ+2πI), and without source data zero alone is compatible with many generators.

The self-adjoint balance identities J(s)²−I=0 and P(s)K(s)P(s)=0 for an anti-commuting relative motion K, including G, hold at every observation; they do not imply G=0. Indeed J(s)GJ(s)=−G and −P G²P=Θ² P>0 on the strict fibre. This is a concrete invariant balance with nonzero dynamics. It is not an identification of literal pre-observational Śūnya with an operator.

## SGC-3. One invariant master generator, correctly read across the source tower

The source embedding E_N:L_N→L_(N+1) from [LDC-T1](../native-layer-depth-compatibility/THEOREM.md) is isometric in the acquired polynomial pairing, and E_N*Y_(N+1)E_N=Y_N. Write E_(N,M) for its composite to a larger admitted depth M, D_(N,M)=diag(E_(N,M),E_(N,M)) for the doubled embedding, C_N=2Y_N−I doubled, and G_N=R_N acos(C_N), where R_N is the doubled EMK quarter-turn. Do not confuse R_N here with LDC's quadratic defect (denoted L_N below).

Then the even part of the one-return master transfer is exactly

    (Exp(G_M)+Exp(−G_M))/2 = C_M.

It follows that

    C_N = D_(N,M)* C_M D_(N,M),
    G_N = R_N acos(D_(N,M)* [Exp(G_M)+Exp(−G_M)]/2 D_(N,M)).   (6)

The right side reconstructs the smaller principal-oriented generator, without a second evolution law. Define this recognition map on source-typed generators by R_(N←M)(G_M)=G_N. It composes exactly: R_(N←L)∘R_(L←M)=R_(N←M), because the even response of the recognized generator is the compressed C and isometric embeddings compose. At fixed M, G_M is conserved under (3) and all generated smaller source laws are recovered from it by (6). This is a nonlinear compression law, **not** linear covariance of G.

For any chain of finite positive source banks, the largest bank supplies such a master. For an entire nested infinite positive ILC source, the bounded form multiplication operator Y on the acquired polynomial completion is unique (it is determined on the dense polynomial span, as proved in ILC-T2), 0≤Y≤I. Then G_infty=R acos(2Y−I), ||G_infty||≤π, is the unique bounded master of this oriented principal form. Each finite G_N obeys (6) by compression from it. The finite zero-padded contractions converge strongly to Y; uniform polynomial approximation of the continuous acos function on [−1,1] (or directly that function of Y on [0,1]) proves strong convergence of the corresponding generators with the padded endpoint convention. An endpoint value Y=0 makes the midpoint orientation ambiguous without its specified limiting orientation, as in T4. This conditional infinite conclusion does not prove RH; ILC all-order source positivity is equivalent to RH. For the actual finite source the verified depth is M=8.

## SGC-4. Sharp obstruction to literal cross-depth invariance of the finite generators

There is no isometry intertwining G_N with G_(N+1) for consecutive strict source banks, even if one attempts a different embedding than the native E_N. Proof: in the acquired orthonormal polynomial basis, Y_(N+1) is an irreducible real Jacobi tridiagonal matrix with leading principal block Y_N. The successive characteristic polynomials p_j(z) obey

    p_0=1, p_1=z−a_0,
    p_(j+1)=(z−a_j)p_j−b_j² p_(j−1),  b_j²=h_j/h_(j−1)>0.

A common root of p_N,p_(N+1) would by descent be a root of p_0, impossible. Thus their spectra are disjoint. Since acos(2y−1) is injective on (0,1), G_N and G_(N+1) have disjoint complex spectra ±i acos(2y−1). An isometric intertwiner maps an eigenvector of the complexified first operator to a nonzero eigenvector of the second with the same eigenvalue, contradiction. This rules out the proposed literal equality of every finite generator. T5 already proves the stronger signed energy defect for the *native* embedding (its trace lower bound is >4β_N/3), without requiring the spectrum argument.

The corrected conservation law is therefore (3) within a fixed carrier and (6) across distinct source depths. The deeper master can be unchanged while its recognized finite descriptions change. Neither a new boundary direction nor a new generator spectrum implies that the master itself evolved.

## SGC-5. Exact integer-return visibility law

This gives an independently testable new consequence of (6). For integer n≥0 let

    M_N(n) = (Exp(nG_N)+Exp(−nG_N))/2 = T_n(C_N),

where T_0=1, T_1=x, T_(n+1)=2xT_n−T_(n−1) are Chebyshev polynomials of the first kind. The identity follows from Exp(G_N)Exp(−G_N)=I or the cosine addition formula. At n=1 the compressed return is invariant. At n=2 the exact doubled comparison is

    D* M_(N+1)(2) D − M_N(2)
      = 8 diag(L_N,L_N),   L_N=E*Y_(N+1)²E−Y_N².

By LDC-T1 the nonzero eigenvalue of L_N is β_N=h_N/h_(N−1). Hence on one leg the trace difference is exactly 8β_N; on the doubled carrier it is 16β_N. This is a rank-one effect per leg, not a full-rank defect; the different recovered squared generator in T5 has the strictly positive full-rank defect.

There is also an exact first-visible integer return at the cyclic seed e=1 in one leg. Let r_N(n)=<e,T_n(2Y_N−I)e>. The resolvent identity LDC-T2 says that the first 2N Taylor coefficients of the next source response, through degree 2N−1, agree with those of the current bank, while the degree 2N difference is h_N>0. Expanding (I+λ Y)^(-1) proves that the moments <e,Y^j e> agree for j<2N, and the moment difference at degree 2N is h_N. Since T_n(2y−1) has degree n and leading coefficient 2^(2n−1) for n≥1,

    r_(N+1)(n) − r_N(n) = 0               (0≤n<2N),
    r_(N+1)(2N) − r_N(2N) = 2^(4N−1) h_N > 0.       (7)

This is the first distinguishing return in that exact scalar observation protocol. It is not a statement about all observers, all higher returns, or physical time, and n is an ordered return count, not an identified RH zero index or seam integer. Conversely the full integer return sequence uniquely determines the cyclic source moments because the Chebyshev polynomials have nonzero leading coefficients and span the polynomial algebra by their degrees. All-order cyclic positive moments determine the bounded source operator in its acquired pairing, and thus its oriented master (6) up to source-preserving unitary equivalence. A finite prefix need not determine a deeper continuation.

### Actual finite arithmetic replay

Exact outward interval-LDL on the inherited 16 actual derivative intervals at original s=29 gives positive Schur norms h_0,...,h_7. The following are strict rational lower bounds on the first seed-return difference in (7) (rounded down); no new analytic tails or real experiments are evaluated. Values are dimensionless.

| Source depth N→N+1 | First distinguishing integer return | Strict lower bound |
|---|---:|---:|
| 1→2 | 2 | 0.500101 |
| 2→3 | 4 | 0.384312 |
| 3→4 | 6 | 0.267245 |
| 4→5 | 8 | 0.154997 |
| 5→6 | 10 | 0.072410 |
| 6→7 | 12 | 0.030592 |
| 7→8 | 14 | 0.013429 |

The proof of (7) is general on the strict source banks; the lowered numerical bounds are exact rational inequalities independently recomputed by the verifier from the pinned source.

## SGC-6. Covariant seams and curvature: exact domain of a universal generator

For a compatible reference transport P_γ between equal-dimensional positive fibres (as in TET/GEL), a preserved generator has the covariant relation G_q=P_γ G_p P_γ^{-1}. The seam-path-independent existence of such a global parallel section with prescribed G_p is equivalent to

    [Hol_γ,G_p]=0 for every closed loop at p.        (8)

Necessity: transport the section around a loop. Sufficiency: define the section by conjugation along any path from p to q; comparing two paths gives a loop at p and hence the same result. Smooth connection transport supplies smoothness locally. In a moving frame with connection Γ, (3) reads ∂_s G+[Γ_s,G]=0. For multiple directions D_a G=0 implies [F_ab,G]=0 (with the usual frame correction for noncommuting control directions), by commuting the covariant derivatives; curvature commutation at a single point is not sufficient for the global holonomy criterion. This is the concrete obstruction from native EMK curvature and recovered GEL seam transports. If there is a loop that does not commute with G, the same G cannot be globally parallel on all paths. One can preserve an entire transported conjugacy class, not assert that all loop orientations are invisible.

Coordinate covariance is distinct from actual source-depth change in (6). In particular the noncommuting curvature gate cannot be removed by changing a frame. No general premise in the consulted native source theorems forces all holonomies to centralize the recovered generator.

## SGC-7. Necessary boundaries of closure

1. The balance identities hold for arbitrary smooth cut paths, including a variable-speed path J(s)=Exp((s+s²)G_0)J(0). This path satisfies J²=I at all s but D_sG=2G_0≠0 in the fixed frame. It is a counterexample to deducing generator conservation from zero alone. The stationary cut-cost principle and affine seam parametrization are indispensable.
2. Two nonzero oriented rates produce the same balance identity. Even the zero generator satisfies that identity. The source response, ordered leg split, orientation/short branch and normalization are required to select the particular conserved generator. The abstract exponential is not enough to derive e, π as physical numbers, universal coupling constants or a physical clock.
3. The stationary dynamics is reversible (Exp(−sG) is the inverse on the fixed reference fibre); irreversible record loss needs an additional observation or forgetting contract. Nonrepeating winding is not by itself thermodynamic entropy production.
4. The larger master is exact for the admitted finite bank; the infinite actual RH-source master is conditional, other constitutive sources and arbitrary EMK geometry are not silently identified. This completes the **stationary positive recognition-cut branch** as an autonomous source-selected law and its compatible depth-readout theory. It neither proves literal ontological Śūnya nor closes all mathematics, physics or engineering of the entire framework. No historical priority for the underlying standard variational/spectral mathematics is claimed.

The symbolic statements are proved above. The dependency-free replay in verify_generator_closure.py tests exact matrix series, moving frames, branch counterexamples, finite-depth return visibility and the archived seven source bounds. It is an executable certificate of finite identities and comparisons, not a proof assistant or physical experiment.
