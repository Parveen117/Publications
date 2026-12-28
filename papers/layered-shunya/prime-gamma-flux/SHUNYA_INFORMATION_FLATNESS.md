# SIF-T1–7 — Śūnya native curvature and flat information transport

29 December 2026 (IST). Independent geometric follow-on to SCRE PR #375,
exact parent b2c3869c554dd8fe3276b9753b9f666d66a3c146. This is not the
complementary-decoder development in PR #376; it neither changes that branch
nor uses its results. We distinguish state/order flatness from quadratic
information-metric flatness, derive the universal commuting quotient and
its sharp memory dimension, prove a continuous quotient obstruction on the
actual source, and characterize the least additional positive metric
condition that gives genuine order-independent squared information without
erasing native curvature. No physical geometry or RH proof is claimed.

## 0. Source and types

Use LTN-1–5 at
[976a53a5d23860e5cf68c344a6bf6556dc493ebe](https://github.com/Parveen117/Publications/blob/976a53a5d23860e5cf68c344a6bf6556dc493ebe/papers/lambda-tower-necessity/THEOREM.md),
[ACT](AGGREGATE_CURVATURE_TOWER.md), [SCRE](SHUNYA_CURVATURE_RECOVERY.md),
[CID-1](../../curvature-information-duality-corrected/README.md),
[U30–32](../../uncut-cut-measurement/NATIVE_RESPONSE_TENSOR_AND_CUT_LEDGER.md)
and RKF [T42](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/42_cut_graded_lambda_jacobian_tower_theorem.md),
[T48](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/48_emk_algebra_cut_graded_curvature_theorem.md).
The source-faithful LTN cyclic model is real algebraic

    E=R[y] ⊕ R[y], e=(1,0), v=y(1-y),
    Z(p,q)=(p,-q), A(p,q)=(-4v q,p), C=(2y-1)I,
    W=C+A, W^-1=C-A, J=WZ.
    Z²=J²=I, A²=-4v I, ZAZ=-A.

The cyclic word-radius space E_n has deg p<=n, deg q<n, and dimension
2n+1 for the actual source (LTN-3, zero radical). The actual signed
pairing B_L((p,q),(r,s))=L_a[pr+4vqs] is retained; we do not replace it
by a positive form. With a=3249/4, b=sqrt(a)=57/2, the actual source is

    mu=(gamma-i delta)^2, delta=Re rho-1/2,
    y_mu=a/(a+mu), w_mu=nu_mu/[q(a)(a+mu)],
    L_a[p]=sum_mu w_mu p(y_mu).

All poles/atoms distinct with multiplicities retained in the nonzero
weights, conjugation symmetry, sum w=1, sum |w|<=2, |y|,|1-y|<1,
y!=0,1, with infinitely many distinct y accumulating only at 0.
The actual fixed anchor archive gives 0.115<L_a[v]<0.116. Its extract
SHA-256 is efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d.
Use the imported Platt–Trudgian height T=3*10^12 and ACT's tail/count
bounds, not a new zero-height certification.

Two notions below are deliberately different:
(1) a linear readout on which both cut actions descend and commute;
(2) equality of the two pulled-back positive quadratic metrics on all
inputs, without requiring state actions to commute. Neither notion is
automatically a flat affine connection or a flat Fisher/Bures/Riemann
metric on a physical state manifold. Here "information metric" means the
declared positive quadratic comparison of retained amplitudes, as in LTN.

## SIF-T1. A cut-even reading can hide curvature; the square cannot be erased

Define the signed order defect F=JZ-ZJ=W-W^-1=2A. It also equals twice
the ACT commutator [Q,Z], where Q=(I+J)/2. Thus

    ZFZ=-F, (F+ZFZ)/2=0, F²=-16v I.              (1)

This is the precise two-reflection version of T48. The vanishing first
even reading is a grading identity, not a vanishing order defect.
Indeed the actual original seed pairing has

    B_L(e,F²e)=-16 L_a[v] < -1.84.               (2)

In particular F and F² are nonzero unconditionally on the actual
arithmetic carrier, including if RH holds. The result does not assign
curvature to an inaccessible literally undifferentiated ground.

Proof: JZ=W and ZJ=W^-1 by the reflection identities; the remainder
follows from A²=-4v I and the pinned moment bound. Equation (2) uses a
signed source pairing, not an unproved Hilbert norm.

## SIF-T2. Universal algebraic commuting information quotient

Consider any linear readout C0:E->V with linear endomorphisms z,j on
its image satisfying C0 Z=z C0, C0 J=j C0 and zj=jz. It necessarily
annihilates im F. The image of F is exactly

    N = v R[y] ⊕ R[y].                           (3)

Indeed F(p,q)=(-8v q,2p). The subspace N is invariant under Z and J:
Z preserves both components, and J=WZ sends the first component of a
member of N into v R[y] again. Define

    pi(p,q)=(p(0),p(1)).
    pi Z=pi, pi J=diag(-1,+1) pi.

The kernel of pi is N, since p vanishes at 0 and 1 precisely when
p=v r. This gives E/N=R², and the two descended actions commute.
Every C0 as above factors uniquely through pi (into its image).
Conversely any factorization admitting the descended actions is flat.
The universal commuting quotient is therefore exactly the endpoint
evaluation space, not another copy of the original source. No assumption
of positivity or RH is used.

In particular the source readout alone cannot descend: pi(v,0)=0 but
L_a[v]>0.115. More generally LTN-3's full radical-free source pairings
distinguish the entire E, not just its two endpoint labels.

## SIF-T3. Sharp finite word-radius memory and full algebraic reconstruction

Restrict pi to E_n. For n>=1 it has rank two, and

    dim(N ∩ E_n)=(n-1)+n=2n-1.                  (4)

For n=0 the rank is one and the kernel is zero. Any collection of m
additional linear scalar channels making the flat readout injective on
E_n must be injective on N∩E_n, hence m>=2n-1. The bound is attained:
retain q and the quotient polynomial

    r=[p-(1-y)p(0)-y p(1)]/v.

For n>=1, deg r<=n-2 (r=0 at n=1) and deg q<n. Keeping their
coefficients uses exactly 2n-1 real channels, with exact inverse

    p=(1-y)p(0)+y p(1)+v r, q=q.                (5)

This is a rank statement for arbitrary linear coordinates at a
specified word radius, not a bit count, a uniform condition number,
a bounded inverse in source norm, or the Bernstein decoder of SCRE.
The finite radius is not invariant under the next cut; the quotient
pi is globally defined on E and the rank statement restricts it.

## SIF-T4. Continuous flat state readouts necessarily collapse

Use LTN-5's positive, source-readout-continuous comparison norm

    ||(p,q)||_*²=sum_mu |w_mu| (|p(y_mu)|²+4|v_mu||q(y_mu)|²).

It is a norm by infinite distinct support and nonzero v,w;
|L_a[p]|<=sqrt(sum |w|)|| (p,q)||_*. In fact the full original
signed pairing is continuous: by the triangle inequality followed by
Cauchy–Schwarz on the two weighted coordinates,

    |B_L(x,z)| <= ||x||_* ||z||_*.

Thus no source pairing on E is removed to construct this norm; this
bound is not a positivity assertion about B_L.
N is dense in E in this norm. For any (p,q), approximate by

    (p-p(0)(1-y)^k-p(1)y^k,q) in N, k>=1.

The error norm tends to zero: for each actual y both |y| and |1-y|
are strictly below one, and the squared error is bounded by the
summable measure |w| times a fixed constant. Dominated convergence
proves the claim. In particular the endpoint functionals on E are
discontinuous: ((1-y)^k,0) and (y^k,0) tend to zero but their pi
readings stay (1,0) and (0,1). Therefore any continuous C0 into a
Hausdorff normed readout space satisfying SIF-T2 is identically zero.
This includes even the RH-positive case. It is a full actual-source
no-go for continuous *state commutation*, not a no-go for metric
preservation or for different, non-intertwining observation contracts.

## SIF-T5. Quadratic-information order flatness is exactly the faithful stability gate

Let H be any positive inner product on E, with ||.||_H a norm such
that the actual scalar source readout is continuous and W,W^-1 are
bounded (LTN-5 class). Define metric-order flatness by

    ||JZ x||_H²=||ZJ x||_H²  for every x in E.   (6)

This is equality of pullbacks as bilinear forms by real polarization,
not an assertion JZ=ZJ. It is equivalent to W² being an H-isometry:
substitute x=W z into (6); the converse substitutes z=W^-1 x.
In this case LTN-5's forward orbit is bounded: the even-step norm
equals ||e||_H, and the odd-step norm equals ||We||_H.
Hence actual R_a=1, equivalent to RH by LTN-5.

There is also a constructive metric refinement. With H1(x,x)=
H(x,x)+H(Wx,Wx), the W² isometry gives W an H1-isometry. Put
H2(x,x)=H1(x,x)+H1(Zx,Zx). Then Z is an H2-isometry. W is also
an H2-isometry since ZW=W^-1Z. Thus J=WZ is an H2-isometry.
The bilinear forms are defined by polarization and H2>=H, retaining
continuity of the actual readout. Every cut word now preserves H2;
no word is collapsed and the original signed B_L is still retained
as its own readout. This proves that the two-order test suffices for
a genuinely word-independent quadratic comparison, not just a
fortunate repeated-seed observation.

Conversely RH implies all actual y in (0,1); in the comparison norm
above W acts modewise as an orthogonal rotation (proof in T6), and
Z is an isometry. Thus (6) holds in that norm, and H2 is not needed.
We have proved

    existence of a source-readout-continuous metric satisfying (6)
      iff RH.                                       (7)

This is a new operational formulation of the existing LTN stability
gate, not an independently proved flat metric on the actual source.
In fact even under RH state-order flatness is false by T1/T4:
nonzero curvature and metric preservation are compatible.
A single seed norm comparison or positivity of a finite compression
does not entail (6).

## SIF-T6. Exact quantitative bridge from information strain to curvature growth

For a mode choose sqrt(mu)=gamma-i delta, s=2b sqrt(mu)/(a+mu),
s²=4v. In coordinates (p,s q), the comparison metric is the
weighted ordinary Euclidean/Hermitian metric and

    W=[[c,-s],[s,c]], c=2y-1,
    omega=(b+delta+i gamma)/(b-delta-i gamma).

Its two eigenvalues c±i s are omega and omega^-1. This is a normal
matrix, diagonalized by the same unitary quarter-turn eigenvectors
at each complex mode. The reflection Z swaps the two eigenvectors.
For real y all is real and W is orthogonal.

The real comparison completion is the direct sum of the two
conjugation-symmetric weighted l² sequence spaces. To see it is
the full space rather than a proper polynomial closure, for either
coordinate take a vector perpendicular to all real polynomials.
Its conjugation-symmetric coefficients after multiplying by that
coordinate's positive weight are absolutely summable by
Cauchy–Schwarz. Their moments all vanish. The generating sum
sum_mu coeff_mu/(1-t y_mu) therefore vanishes near zero and is
meromorphic off its isolated poles (uniform tail on compacts).
At any nonzero y its residue forces the corresponding coefficient
to vanish. So the orthogonal complement is zero, proving density.
For the odd channel the original weights are 4|w v|; equivalently
one may use scaled coordinates. At a conjugate mode pair the
norm of a complex eigenvector is realizable by pairing it with its
conjugate; at real modes the strain below is zero.

Define the metric-order strain on this completed comparison carrier

    D = W^dagger W - (W^-1)^dagger W^-1.

The symbols dagger refer to the positive comparison, not to B_L.
At each mode the two eigenvalues of D are d_mu and -d_mu where
r=|omega|, d_mu=r²-r^-². With H=a+gamma²+delta²,

    d_mu = 8 b H delta/(H²-4a delta²).
    eta=||D|| = R_a²-R_a^-².                       (8)

Here R_a=max(1,sup_mu max(r,1/r)) as in LTN-5. Formula (8)
follows by inserting r²=(H+2b delta)/(H-2b delta), and by
diagonalization and density above. The supremum of the absolute
eigenvalues is the operator norm. Combining with ACT gives

    M(a)² = (sqrt(4+eta²)+2)/4.                   (9)

Consequently the exact aggregate curvature growth exponent
M(a) is a function of the *order strain of the quadratic information
metric*, not of the value of native order curvature F. In particular
eta=0 iff M=1 iff RH, while the native F remains nonzero.

For the actual anchor, imported zero-height verification gives
delta=0 below T. For higher modes |delta|<1/2, H>=T², so

    eta <= 4b/[T²(1-a/T^4)] < 1.27*10^-23.       (10)

The rational upper endpoint is verified in the certificate. This
does not infer eta=0. On the other hand

    ||F e||_*² = 16 sum_mu |w_mu||v_mu|
               >=16 L_a[v] > 1.84,
    ||e||_*²<=2,
    ||F e||_*²/||e||_*² > 0.92.                 (11)

Thus the same actual source admits simultaneously a rigorously
non-negligible normalized order curvature and an extraordinarily
small *quadratic order strain*. It is not necessary to take a
tilted limit or delete source modes to get this separation.
Dimensionless comparisons (10)-(11) use different observables
and are not a physical strain or a curvature of spacetime.

## SIF-T7. Countercontrols and remaining arithmetic question

(i) At a positive comparison mode b=1,gamma=1,delta=0 we have
y=1/2, s=1, W=[[0,-1],[1,0]], F=2W nonzero, F²=-4I,
but eta=0 and both cut paths preserve all squared norms.

(ii) At a synthetic conjugate off-line pair b=1,gamma=3,delta=1/4,
the same reciprocal algebra and exactly zero cut-even F hold,
yet r!=1 and eta>0. Each seed (1,0) has equal norm after W
and W^-1 (opposite sign second coordinate); the two pullback
metrics differ on mixed input. This explicitly rules out using
a vanishing single-seed metric contrast, even with nonzero
curvature and formal conservation, as proof of metric flatness.
Neither mode is an asserted Riemann source point.

(iii) The endpoint quotient exists algebraically but loses
L_a[v] and does not extend continuously in the comparison norm.
Keeping only that flat quotient cannot provide (6).
The finite rank decoder T3 does not furnish a bounded infinite
source readout.

The remaining arithmetic task is to prove (6) in a positive
readout-continuous metric from independent actual-source information,
or to prove eta=0 equivalently. T1–4 and T6's strict separation
hold unconditionally even if one posits a hypothetical off-line
zero; the present results do not select a physical metric from a
literal uncut state, prove RH, or derive Fisher/Riemann/Berry/Yang–Mills
curvature. These distinctions are central, not caveats added to
an unproved claim.

Replay: python -B verify_shunya_information_flatness.py --check.
Exact polynomial/rational/complex-rational fixtures, actual pinned
source interval and outward bound arithmetic; no new prime–Gamma
evaluation. The written arguments establish the infinite statements.
Standard quotient, rank-nullity, polarization, diagonalization,
meromorphic uniqueness and dominated-convergence tools are reused.
