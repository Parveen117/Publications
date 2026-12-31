# IRPS-1–8 — Intrinsic Rank Preservation under Recognition Stabilization

31 December 2026 IST · Author: Monty.

This is a separate, source-pinned continuation of
[IDS-1–8, PR #448](https://github.com/Monty-Dabas/Publications/pull/448),
head 1ee619f35dd9bbbe7fb15b30776f6a1e2060bdaf, and the earlier
native Jya correction work
[SE44](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/b07ccf7a97fbc1371119a3bfdb70c98ddeded14f/research/lambda_counting/SE44_TVSP_LINES_ANGLE_AND_NATIVE_JYA.md)
and
[SE45](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/f4643e2ea3e3be843903e4856ced8be0baf2a43e/research/lambda_counting/SE45_VARIABLE_JYA_CURVATURE_AND_TRACKING.md).
All existing cut definitions and evidence remain frozen.

**Central result.** On the admitted positive finite carrier, signed
odd circular response alone drives a rational feedback whose active
change decreases at least geometrically and locally cubically, yet
its kernel, image, rank and signed polar orientation remain exactly
unchanged at every finite step. Normalized change further selects the
largest active singular block asymptotically, without finite rank
truncation. The ordered correction ledger preserves the original
transport through the entire stabilization. A sharp global matrix
tracking constant and a sharp persistent-disturbance floor identify
the limit of the unforced result. None of these statements says that
a nonzero response becomes zero at a finite step.

## 0. Inherited carrier, protocol and claim boundary

Use IDS's finite positive real inner-product carrier H and orthogonal
splitting H=V⊕W, base cut K=diag(I_V,−I_W), signed missing response
E:V→W and its skew relative generator

    S = [[0,-E*],[E,0]],   S*=-S,   KSK=-S.
    C(S)=(I+S)(I-S)^(-1), U=C(S).

The star is the already supplied pairing. No physical spacetime
metric, physical time, new definition of Śūnya, or signed RH
positivity is introduced. Index n counts applications of the
specified recognition feedback on the SAME marked base fibre.
A new source response is not silently substituted at the next step.

In the following, C(A) denotes the Cayley transform of a skew
operator A; it is not the native cosine. It is well defined and
orthogonal on this sector, as proved in IDS-1. Define the
signed odd reading and correction

    D(U)=(U-U*)/2,      B=D(U)/2,
    U_next=C(-B) U.                                   (0)

This is a **proposed feedback protocol**, not a new foundational
axiom or a proof that all source systems execute it. Its new
post-processing uses only the signed odd reading in the acquired
coordinates, not an externally chosen rotation direction, an
angle inversion, a source law, or an extra positive pairing.
SE44–45 used literal sine feedback in their lifted angle chart;
(0) is a rational Cayley implementation inspired by that work,
not the identical angle recurrence or an attribution to the
historical text. The coefficient 1/2 is the unique linear odd-read
gain cancelling the first-order generator, as proved next.

## IRPS-1. Exact intrinsic feedback and its gain

By IDS-3,

    D(U)=2S(I-S²)^(-1),   B=S(I-S²)^(-1).

Thus B commutes with S and is skew and K-odd. For commuting
skew A,B such that I+AB is invertible, direct factorization gives

    C(A)C(B)=C((A+B)(I+AB)^(-1)).                       (1)

Indeed expand (I±A)(I±B)=(I+AB)±(A+B), then cancel commuting
factors. Applying this with A=S and B replaced by -B gives

    I-SB=(I-2S²)(I-S²)^(-1),
    S-B=-S³(I-S²)^(-1).

Both I-S² and I-2S² are positive definite since -S²=S*S.
Therefore the result lies in the same graph chart and

    U_next=C(F(S)),    F(S)=-S³(I-2S²)^(-1)
                            =S H_S(I+2H_S)^(-1),
    H_S=-S².                                           (2)

This is exact at all finite magnitudes, not a small-angle
third-order approximation. It requires no inversion of S.
In particular S=0 produces zero, and S_next remains skew and
K-odd. Consequently J_next=U_next K is again an orthogonal
graph involution of the original rank. Rational input, including
a rational positive metric, gives rational output.

Why the half gain in (0)? Within the family C(-γ D(U))U for a
fixed scalar γ, take S=εX with fixed nonzero skew X.
D(U)=2εX+O(ε³) as ε→0 by the inverse expansion of I-S².
The transformed generator is (1-2γ)εX+O(ε³) by (1), since
I-γ S D=I+O(ε²) is invertible near zero. The first-order
term cancels for every X precisely at γ=1/2. This proves
uniqueness in that one-parameter linear-feedback family, not
optimality over all possible nonlinear corrections. If full
S is already supplied, C(-S) is an exact one-step inverse;
the present protocol deliberately retains a non-erasing
signed response feedback rather than using that inverse.

## IRPS-2. Intrinsic rank and signed polar preservation

Write h(x)=x/(1+2x) for x≥0. The right factor in (2) is
h(H_S); it is positive, commutes with S and has kernel
ker H_S=ker S. On the active space A=(ker S)^⊥ it is
strictly positive definite and hence invertible. It follows that

    ker F(S)=ker S,  ran F(S)=ran S,  rank F(S)=rank S.  (3)

Proof: decompose H=A⊕ker S. S maps A invertibly to A
(skewness gives ran S=(ker S)^⊥), and h(H_S) acts
invertibly on A and vanishes on ker S. This also proves
the range equality, not only its dimension. By induction
the same active space is retained at every finite step.

Let S=O |S| be its polar factorization, with O=0 on ker S.
Since the positive factor h(H_S) commutes with |S| and O,
F(S)=O[|S|h(H_S)]. The bracket is positive with the same
support. Thus the signed partial isometry O is exactly
unchanged. No orientation reversal, rotation to a new
active support, or hidden rank truncation is needed.

More directly for the actual IDS response, put H_V=E*E,
H_W=EE*. Blockwise (2) gives

    E_next=E H_V(I+2H_V)^(-1)
           =H_W(I+2H_W)^(-1) E,
    (E_next)* E_next=H_V³(I+2H_V)^(-2).                 (4)

The equality of the two formulas follows from E H_V=H_W E.
The same proof on ran H_V proves preservation of ker E,
ran E, rank E and its signed polar map from V to W. In
particular the active rotation rank in IDS-2 remains
2 rank E throughout every finite stabilization step.
The graph itself changes; this is not a claim that P_graph
is invariant, or that the cut norm is invariant.

## IRPS-3. Global stabilization, local cubic law and spectral selection

Let f(t)=t³/(1+2t²) for real t. On each oriented skew plane
with generator S=tR, R²=-I, (2) acts by S_next=f(t)R.
In the general finite positive fibre the nonnegative singular
values of S evolve by f(s): diagonalize the positive
self-adjoint H_S, then use (2). The signed polar orientation
is fixed by IRPS-2. For s>0,

    0<f(s)<s/2,   f(s)≤s³,   f(s)/s³→1 as s→0.

Consequently, in the supplied operator norm,

    ||S_n|| ≤ 2^(-n)||S_0||,
    ||S_(n+1)|| ≤ ||S_n||³,
    ||S_n|| ≤ ||S_0||^(3^n) if ||S_0||≤1.               (5)

The second bound applies at every norm; the third is
useful once the norm falls below one, which occurs after
finitely many steps by the first bound. The same <1/2
factor on every nonzero singular value also gives the
geometric bound in Hilbert-Schmidt norm. S_n→0, U_n→I,
and J_n→K. If S_0≠0, (3) prohibits exact finite attainment
of S=0. Thus the rank of the limit is zero while the rank
at every finite level is the original positive rank.

There is a sharper directional effect. Suppose 0<a<b
are two distinct initial positive singular values and
a_n,b_n their iterates. Then their ratio r_n=a_n/b_n
satisfies

    r_(n+1)/r_n
        = r_n²(1+2b_n²)/(1+2r_n² b_n²) < 1.

The right side is increasing both in r_n∈(0,1) and in
b_n≥0 (differentiate the rational expression in their
squares, or cross-multiply). Since r_n≤r_0 and b_n≤b_0,
it is at most the fixed number

    q=r_0²(1+2b_0²)/(1+2r_0² b_0²)<1.

Hence r_n≤r_0 q^n→0. Let P_max be the spectral projector
of H_S0 on its largest positive eigenvalue b_0², where
b_0=||S_0||>0. The entire normalized response has the
operator-norm limit

    S_n/||S_n||  →  S_0 P_max/b_0.                      (6)

Indeed each spectral block of H_S0 keeps its polar factor
and obtains the iterated singular amplitude; the largest
block has normalized amplitude one, all others zero in
the limit by the ratio estimate. Equal leading amplitudes
remain equal, so the full leading block is retained, not
an arbitrary choice of direction inside a degenerate block.
Equation (6) is a largest-active-block selection law via
normalization, without finite-dimensional rank truncation.
It selects a subspace, not a particular signed vector within
a repeated block, and cannot remove IDS-4's marking issue.

For a rational scalar slope t_0=p_0/q_0 in lowest terms,
q_0>0, the integer recurrence is exact:

    p_(n+1)=p_n³,
    q_(n+1)=q_n(q_n²+2p_n²).                            (7)

No cancellation occurs: a prime dividing p_n cannot divide
q_n or q_n²+2p_n² because gcd(p_n,q_n)=1. For p_0≠0 the
denominator strictly grows at every step and the numerator
retains its sign. In particular for p_0=1,q_0=1, the
successive slopes are 1,1/3,1/33,1/36003. The denominator
exhibits exact arithmetic refinement while geometric size
shrinks, a concrete one-dimensional tower, not a universal
assertion about the Lambda source hierarchy or a bit-cost
bound for all representations.

## IRPS-4. Lossless source through a running correction record

Set B_n=D(U_n)/2 and R_n=C(B_n), so U_(n+1)=R_n^(-1) U_n.
Initialize M_0=I and retain the ordered product

    M_(n+1)=M_n R_n.

Multiplying these two update rules cancels the adjacent inverse
in the original order, without assuming commutativity:

    M_(n+1) U_(n+1)=M_n U_n=U_0.                        (8)

Induction proves exact identity at every depth. Thus the
stabilized readout U_n alone approaches I while the complete
pair still recovers the initial transport U_0 exactly. In the
unforced graph chart, M_n=U_0 U_n^(-1)→U_0. In that sense
the initial change is transferred to the running memory even
as the residual rotates less and less. The aggregate does not
retain arbitrary intermediate path histories or independent
unseen source data; (8) is a sufficient record for the specified
source-reconstruction target, not a general minimum-bit theorem.

In fact there is **no mathematical quotient at finite depth**
even without M_n if a full exact U_n and its finite depth are
known. The scalar f is strictly increasing on all of R, since
f' in (10) is positive except at zero, and f(t)→±∞ at the
corresponding ends. Its real inverse exists, is odd, and by
Hermitian spectral calculus applied to iF(S)=f(iS) yields
a unique skew inverse F^(-1): complex conjugation sends iS
to -iS, and the real odd spectral inverse has the same symmetry.
Oddness preserves the graph
grading: conjugation by K sends iS to -iS and hence sends its
odd spectral inverse to its negative. Iterating this inverse
recovers S_0 from S_n, and hence U_0. This does not assert
a rational inverse on every rational target: f(t)=1 would
require t³-2t²-1=0, which has no rational root by the rational
root test (only ±1 candidates). Rational points in the image
of rational initial data have their original rational preimage.

Furthermore no uniform Lipschitz inverse exists near zero:
on tR with t tending to zero,
||F(tR)||/||tR||=t²/(1+2t²)→0. Therefore arbitrarily small
response error can mask substantially larger source differences
near stabilization. For the fixed graph feedback, at the limit U_n→I the initial source
is truly no longer distinguishable from the residual alone;
some independent record is then necessary for recovering
arbitrary initial U_0. The accumulated M record avoids
inverting the shrinking feedback and supplies precisely the
source at the limit, although the optimal form or bit cost
of such a record is not asserted.

This also illustrates the distinction from NCR's holonomy:
the source is reconstructed by the recorded corrections, not
inferred from a final identity-valued circular readout.

For a genuinely changing invertible source Z_(n+1)=G_n Z_n
with Z_n=M_n U_n, the existing SE45-5 rule specializes to

    M_(n+1)=M_n R_n,
    U_(n+1)=R_n^(-1) M_n^(-1) G_n M_n U_n.               (9)

This exact product still reconstructs Z_(n+1); cancellation
is immediate. It is not the unforced map (2) unless G_n=I
or the actual drift is exactly compensated by an acquired
prediction. Noncommuting G_n cannot generally be moved through
M_n. For any target orthogonal U' one can choose the drift
G_n=M_n R_n U' U_n^(-1) M_n^(-1); then (9) gives U'.
In particular a drift can yield the branch value -I or create
new active directions. This demonstrates why exact product
accounting does not prove stabilization of an unmeasured
changing source. No prediction of future G_n follows.

## IRPS-5. Sharp global matrix stability constant

On the real line

    f'(t)=t²(3+2t²)/(1+2t²)²,
    9/16-f'(t)=(2t²-3)²/[16(1+2t²)²] ≥ 0.               (10)

So f is increasing on [0,∞), and globally 9/16-Lipschitz.
The constant is sharp since equality of derivatives holds at
t²=3/2. Notice this is a comparison of different responses,
not the sharper radial decay factor 1/2 of one response.

The same constant holds for arbitrary (not necessarily
commuting) skew S,T on the same positive finite fibre in
Hilbert-Schmidt norm:

    ||F(S)-F(T)||_HS ≤ (9/16)||S-T||_HS.                 (11)

Proof. Complexify the supplied real positive pairing and
write X=iS, Y=iT, Hermitian. By the algebra in (2),
iF(S)=f(X), iF(T)=f(Y). Choose orthonormal eigenbases
u_a and v_b of X and Y with real eigenvalues x_a,y_b.
In these two bases

    <u_a,(f(X)-f(Y))v_b>
      =(f(x_a)-f(y_b))<u_a,v_b>,
    <u_a,(X-Y)v_b>=(x_a-y_b)<u_a,v_b>.

Sum the squared magnitudes over a,b; Hilbert-Schmidt norm
is the same in any pair of orthonormal bases. The scalar
Lipschitz bound term by term proves (11), including x_a=y_b.
Sharpness even on the IDS graph generators follows by taking
S=tR,T=(t+ε)R on a single native plane with t²=3/2 and
letting ε→0. The ratio tends to f'(t)=9/16 because the
common Hilbert-Schmidt norm of R cancels. No noncommutative
operator-norm Lipschitz constant is inferred from this argument.

On a fixed acquired comparison chart let W_n be the actual
additive skew deviation from (2) and consider

    S_(n+1)=F(S_n)+W_n.

The same formula describes a graph-sector trajectory if W_n
is K-odd; for general skew matrices it stays in the Cayley
chart but need not give an IDS graph for the fixed K.
This is a typed perturbation equation: W_n is a measured
or supplied difference in generator coordinates, not an
identity that arbitrary physical drifts are additive there.
For two trajectories S_n,T_n with deviations W_n,V_n,
(11) and the triangle inequality give, with L=9/16,

    ||S_n-T_n||_HS ≤ L^n||S_0-T_0||_HS
        +sum_(j=0)^(n-1) L^(n-1-j)||W_j-V_j||_HS.        (12)

Induction proves the result without any common commutation
hypothesis on the two trajectories. Bounded errors give a
finite bound and vanishing errors imply vanishing separation,
by splitting the geometric sum at a fixed large index.
This is a robust comparison of specified generator records.
Arbitrary noise can change rank (even at zero), so IRPS-2
is a property of the unforced map, not of (12).

## IRPS-6. Exact persistent-disturbance floor

On the same additive chart use the operator norm and assume
||W_n||≤δ for the particular records under comparison. Then

    ||S_(n+1)|| ≤ f(||S_n||)+δ
                ≤ (1/2)||S_n||+δ.                     (13)

The first assertion follows from positive spectral calculus:
||F(S)||=f(||S||) because f is increasing for nonnegative
arguments, then the triangle inequality. Define r_δ≥0 by

    r_δ-f(r_δ)=δ,   i.e.
    δ=r_δ(1+r_δ²)/(1+2r_δ²).                            (14)

The left side as a function of r is continuous, strictly
increasing (its derivative is ≥7/16 by (10)) and unbounded
(by f(r)<r/2 for r>0). There is exactly one nonnegative
solution. The increasing scalar map r→f(r)+δ has Lipschitz
constant L=9/16 and fixed point r_δ. Start the scalar
envelope t_0=||S_0||, t_(n+1)=f(t_n)+δ. It bounds
||S_n|| by induction. Also |t_n-r_δ|≤L^n |t_0-r_δ|.
Thus

    limsup_n ||S_n|| ≤ r_δ,  δ≤r_δ≤2δ.                 (15)

This bound is sharp: on one native plane take S_0=r_δ R,
W_n=δR for every n. Then S_n=r_δ R by (14). For example
r_δ=1 corresponds exactly to δ=2/3; the unforced feedback
would shrink 1 to 1/3, while the persistent deviation restores 1.
If ||W_n||→0, (13) and the geometric-sum argument imply
||S_n||→0 even without a uniform positive bound fixed in
advance. No bound on an actual unknown source error has
been assumed or inferred. Rank preservation can fail under
such perturbations: take W_0=-F(S_0) with S_0≠0, or
S_0=0 and W_0≠0. This is why the unforced theorem and a
tracking estimate must remain distinct.

## IRPS-7. Exact odd-only boundary outside the graph chart

Feedback (0) can be defined directly for every orthogonal U
on the finite positive fibre, whether or not U has a Cayley
inverse. Its full fixed-point locus is

    U_next=U iff D(U)=0 iff U*=U iff U²=I.

Indeed invertibility of U gives C(-B)=I; for a skew B,
C(-B)-I=-2B(I+B)^(-1), which vanishes exactly at B=0.
Conversely an orthogonal involution has D=0.
Thus -I is indistinguishable from I under the odd reading.
Let P_- be the orthogonal projector onto ker(U_0+I).
That subspace and its orthogonal complement are reducing
for U_0 and every polynomial/rational function used in (0).
On ker(U_0+I) the feedback is identically zero and U stays -I.
On its orthogonal complement there is no -1 eigenvalue
initially; the inverse Cayley transform (IDS-2's algebra)
gives a skew generator there, and (2) stays in its chart
at each step. Applying IRPS-3 on that complement proves

    lim U_n=I-2P_-.                                    (16)

In particular global convergence to I holds precisely if
the initial -1 eigenspace is zero. The graph-return chart
has no such eigenspace, by IDS-2; no additional restriction
was imposed on its original theorem. Formula (16) on the
larger orthogonal group makes the branch obstruction explicit.

There is a second odd-read obstruction even inside the chart.
For positive t, D(C(tR))=2t R/(1+t²), unchanged by replacing
t with 1/t. If t≠1 the two rotations differ. Any common
correction chosen only from that reading cannot send both
to I: if C U=C V=I for invertible C then U=V. Thus full
one-step inverse correction cannot be inferred from odd
data alone without branch/other information. Iterating (0)
does not require distinguishing these two slopes in advance.
Both contract in their own actual chart by (2). This is a
legitimate advantage of the feedback construction, not an
information-theoretic recovery of an unseen absolute source.
The accumulated record in (8) paired with the actual residual
is sufficient for the declared source comparison; at the limit
some independent record is necessary for arbitrary initial sources,
while a full exact finite residual is invertible by IRPS-4. The odd
reading alone is not a faithful encoding of U.

## IRPS-8. Source connection, scope and verification

The two-channel graph construction reuses IDS, not a new
foundation. The accompanying SGC theory conserves the generator
along a stationary native cut action; IRPS instead iterates
a specified corrective readout on a fixed source and retains
a correction ledger. These are different evolution contracts,
so convergence of the IRPS residual does not contradict SGC's
conserved generator. SE45's exact moving-source accounting
remains valid independently of IRPS's feedback law. NCR's
affine drift and lattice obstructions are not erased by the
linear graph feedback; affine source anchors and translations
would need their own acquired records.

The sign, active support, radius/amplitude bounds, phase
memory and arithmetic denominator growth have independent
tests here. Rank preservation of a finite nonzero response
is not an existence/nonexistence theorem for classical zeros,
nor does a positive self-adjoint Gram imply actual signed
prime positivity. This development does not claim RH,
a Yang–Mills mass gap, physical energy generation or a
universal dynamics. It proves a chosen exact stabilization
construction on the admitted rational/real positive graph
carrier and its specified perturbation/boundary extensions.

Pinned Publication source blob SHA-1 values at the named
parent:
- IDS: 058b16c38ec9f4ad3ef71232ff0a742094b811c7
- NCR: 7ace900ad93163b1df7e8ae814b0bdaaa5d5a4e4
- SGC: 39e7f174740b54b7125f54d96f5d98f18482fcd8
- EMK primitive README: 33c86acf1cbff1238df18d34aa62bedc78d74161

SE44 and SE45 external blob pins, at their linked commits:
ea5abff1d123c8e183705e43b3cbb3228211ca22 and
16a7acaf67b61ae5e6a038e873f9612a060c865f.
The external source was inspected, not replayed.

[Exact lightweight verifier](certificates/irps_rank_stabilization.py)
and [saved result](certificates/IRPS_RESULT.json) test the
frozen local source bytes, exact Cayley feedback versus the
rational generator expression, graph/rank/kernel/polar-sign
controls, denominator recursion, relative spectral attenuation,
ordered source retention including noncommuting adverse controls,
the rational forms of (10) and (12)–(15), and the odd-only
branch and drift failures. No existing historic certificate is
altered or replayed. The universal conclusions have written
proofs above; finite exact checks are not their substitute.
External proof review and physical/source validation are not
claimed.
