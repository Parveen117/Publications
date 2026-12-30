# SCE-1–7 — Śūnya and change: exact marked-cut / signed-change equivalence

30 December 2026. Recognition Kernel Framework, Publications. A scoped
unification of the two representations, with an actual-source recognition
bridge. The unmarked identity “zero = change” is not asserted.

## Frozen antecedents and domain

Base: Publications `fe7fd904a964be308641d2752cb1bcdb9eb5469c`.

- [SGC-1–7: stationary generator closure](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/layered-shunya/GENERATOR_CLOSURE.md):
  a positive acquired fibre with metric connection, involutive cut J,
  G=(D_s J)J, D_sG=0 under the declared stationary cost, oriented principal
  source branch, and composable even-return depth recognition.
- [Layered Śūnya T1–5](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/layered-shunya/THEOREM.md):
  strict acquired response 0<Y<I and minimal doubled reflection closure.
- [ICT-T1–2: invariant-change transport](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/rh-invariant-change-transport/THEOREM.md):
  actual completed-zeta response, return integration and generator on its
  analytic germ; this latter identity does not assume RH.
- [LDC depth compatibility](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/native-layer-depth-compatibility/THEOREM.md)
  and [ILC source](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/native-infinite-layer-cut/THEOREM.md):
  acquired polynomial pairing and compression. Frozen actual-source
  intervals: [source_intervals.json](../source_intervals.json),
  Git blob `15e97bcac744b1cc0297c7608db6edaaf037471e`, anchor a=3249/4.

No new constitutive hypothesis is introduced. The finite geometric results
use precisely SGC's positive acquired fibre, marking/leg orientation and
principal branch when those are required. The actual-source germ result
uses ICT alone and does not assume positivity. No physical time, universal
physical coupling, global parallel transport or all-depth positive RH
realization is assumed or concluded. Matrix Cayley coordinates, principal
logarithms, differentiation of involutions, and Taylor and Chebyshev
triangularity are standard mathematics; the contribution here is their
explicit combined recognition/reconstruction and sharp finite information
budget in the existing framework.

## SCE-1. Infinitesimal equivalence and the information that must be retained

Work in a parallel frame as in SGC-1. Write Z for the marked cut,
Z*=Z, Z²=I, P_±=(I±Z)/2. A cut tangent V satisfies V*=V and ZV+VZ=0
(differentiate Z²=I). Define the intrinsic signed change

    G = VZ.

Then G*=-G, ZGZ=-G. Conversely, for every G with these properties,

    V = GZ,       V*=V,       ZV+VZ=0.

These are mutual inverses by Z²=I. They preserve the Hilbert–Schmidt
norm (right multiplication by the unitary Z) and intertwine reversal
V→−V, G→−G. Thus the cut 1-jet (Z,V) and marked intrinsic change
(Z,G) are isomorphic, without discarding data. In particular

    P_± G P_± = 0,
    G = P_+ G P_- + P_- G P_+,
    G² commutes with Z.

The two cross channels are adjoint negatives of one another. This
is exactly zero same-leg change with potentially nonzero complementary
change, not absence of change. Conversely the complementary matrix
blocks of an anti-adjoint G with zero same-leg blocks determine the
whole G.

**Stationary consequence.** By SGC-1, all allowed stationary cut paths
are precisely J(s)=exp(sG)Z for marked initial data (Z,G) as above.
The inverse is Z=J(0), G=(D_sJ)(0)Z. For a general metric frame restore
the reference transport Q_s by conjugation. The proof is differentiation,
the anticommutation identity Zexp(sG)=exp(−sG)Z, and uniqueness of the
linear ODE; conservation D_sG=0 is inherited from the stationary cost,
not inferred from scalar zero.

## SCE-2. Finite exact equivalence in the existing short seam

Let Z and K be the ordered initial and final involutions in a common
positive reference fibre, with W=KZ and −1 absent from the spectrum of W.
The latter condition is guaranteed by SGC-2's strict source-angle branch.
Define the rational signed seam change

    A = (W−I)(W+I)^(-1) = (K−Z)(K+Z)^(-1).

Since W*=W^(-1) and ZWZ=W^(-1), rational substitution gives
A*=-A and ZAZ=-A. Conversely every anti-adjoint A anticommuting with Z
has I±A invertible, and

    W = (I+A)(I−A)^(-1),       K = WZ.

Then W is unitary, ZWZ=W^(-1), K*=K and K²=I. Moreover
W+I=2(I−A)^(-1) is invertible. The two displayed rational maps cancel
exactly in both directions. The path with tA, 0≤t≤1, shows the rank
split of K equals that of Z. This gives a bijection between ordered
short-seam endpoints and a **marked, signed Cayley change**. The marker
is intrinsic inherited data, not a new premise.

Reversal of the endpoints yields W^(-1) and −A; in the principal
logarithm G=log W, it yields −G. The finite change operator lies in the
same off-diagonal Lie-algebra space as G. Indeed on each imaginary
eigenvalue iθ of G (−π<θ<π), Cayley change has eigenvalue i tan(θ/2);
hence it and G determine each other by the principal spectral calculus.
No power-series radius assumption is required. This algebraic
representation does not replace SGC’s affine generator by an
unjustified linear time law for A.

## SCE-3. Source-selected Śūnya ↔ signed change, and compatible depth

Use the SGC-2 doubled carrier with marked leg cut Z=diag(I,−I) and
oriented R=[[0,−I],[I,0]], R²=−I. Write Y for the doubled response,
0<Y<I, commuting with R and Z. The inherited principal generator is
G=RΘ, Θ=acos(2Y−I) ∈ (0,π). Apply SCE-2 to W=exp(G):

    A = R tan(Θ/2) = R ((I−Y)Y^(-1))^(1/2),
    A² = −(I−Y)Y^(-1),
    Y = (I−A²)^(-1).

The square root is the positive one, uniquely fixed by the strict
source and orientation. The identities follow componentwise by spectral
calculus from tan²(θ/2)=(1−cos θ)/(1+cos θ); all functions of Y commute
with R. The inverse recovers exactly the doubled Y, hence the source
response on the original leg. The recovered endpoint and all stationary
cuts follow from SCE-2 and SCE-1. Reversing the orientation replaces A
by −A without changing Y; the even response alone cannot retain the
sign. In an unmarked space neither the sign nor the reference cut may
be silently inferred.

At admitted depths N≤M, let D_(N,M) be SGC-3's doubled isometric
embedding. The marked-change recognition map is exactly

    Y_N = D* (I−A_M²)^(-1) D,
    A_N = R_N ((I−Y_N)Y_N^(-1))^(1/2).

The inverse Y_A=(I−A²)^(-1) and the composition of source compressions
prove that these maps compose. They equal SGC-3's generator recognition
after the principal Cayley conversion. This is not the compression
A_N=D*A_MD or a linear intertwiner. SGC-4 already rules out literal
intertwining of consecutive strict source generators. Where only
non-strict endpoints are admitted, the finite Cayley coordinate may
be singular; no bounded infinite Cayley realization is claimed.

## SCE-4. Unconditional actual-source change germ ↔ integrated returns

Here use ICT's actual completed-zeta germ, without an acquired positive
metric. Put b=exp(τ) in its stated domain b≥57/2; write
L(w)=ξ'(1/2+w)/ξ(1/2+w), and C(τ)=2bL(b)=λ_1(b)>0.
Use a local complex analytic germ near the stated real anchor; ξ has no
zero there. ICT defines its derivative germ

    D_b(t) = Σ_(n≥1) λ_n(b)t^(n−1)
           = 2b L(b(1+t)/(1−t))/(1−t)².

Set u=log((1+t)/(1−t))=2 atanh(t), so w=b exp(u). Exact substitution
gives the scalar **change-to-reading** transform and its inverse:

    D_b(t) = C(τ+2 atanh(t))/(1−t²),
    C(τ+u) = (1−tanh²(u/2)) D_b(tanh(u/2)).

The maps are inverse as local analytic germs (the coordinate changes
have derivative 2 and 1/2 at zero). They also hold formally at each
finite jet order. No branch of the original ξ logarithm is needed for
this derivative statement. Neither coordinate is physical time, and
τ is not identified with SGC's dimensionless affine cut parameter s.

More explicitly, the ICT generator yields

    λ_0=0,   λ_1=C,
    λ_(n+1) = λ_(n−1) + (2/n) ∂_τ λ_n.

Writing λ_n=P_n(∂_τ) C defines P_0=0, P_1=1,
P_(n+1)(x)=P_(n−1)(x)+(2/n)xP_n(x).
For n≥1, P_n has degree n−1 and leading coefficient
2^(n−1)/(n−1)! by induction. Thus at any fixed anchor the first
m integrated readings and the scalar derivative jet through order
m−1 determine each other exactly, by an invertible triangular map.
The analytic germ identities show that the entire germ equivalence
is not merely a finite formal analogy. These are actual-source
identities on the ICT domain, independent of global RH positivity.

## SCE-5. From local change to an acquired cut bank, and back

At the fixed anchor retain C_0=C(τ), and use normalized derivatives
d_j=C^(j)(τ)/C_0, d_0=1; no varying normalization is differentiated.
Likewise ℓ_n=λ_n(b)/C_0. SCE-4 gives the same triangular map from d
to ℓ. ICT-T1 supplies the exact two-sided maps

    ℓ_n = n + 2 Σ_(k=1)^(n−1)(n−k)(−1)^k r_k,
    r_n = (−1)^n(ℓ_(n+1)−2ℓ_n+ℓ_(n−1))/2,

with r_0=1, ℓ_0=0. Set c_j=ℒ_a[y^j], c_0=1 and
r_k=ℒ_a[T_k(2y−1)]. The Chebyshev polynomials are triangular in y
with leading coefficient 2^(2k−1) for k≥1. Consequently for each N

    (d_0,...,d_(2N−1))  ↔  (ℓ_1,...,ℓ_(2N))
                          ↔  (r_0,...,r_(2N−1))
                          ↔  (c_0,...,c_(2N−1)).

Here each first component is fixed to 1. Including C_0 restores
absolute (rather than normalized) change data. Every conversion is
rational, exact, and invertible on its declared data space.

In the acquired strict depth-N bank the polynomial Gram and compressed
response form have matrices H_0=(c_(i+j)), H_1=(c_(i+j+1)) for
0≤i,j<N. The assumptions H_0>0, H_1>0, H_0−H_1>0 are exactly the
inherited strict positive source criterion: Y=H_0^(-1)H_1 in this
basis is self-adjoint in H_0 and strictly between 0 and I. This is
the LDC/ILC multiplication-compression, not a fitted operator.
The marked leg and minimal response cut from SGC-2 then construct
the unique principal source generator and its finite Cayley change.

Conversely, from this source-typed depth-N marked change recompute Y,
retaining the cyclic seed e=1 and acquired metric. For j<N−1,
multiplication by y sends the basis monomial y^j to y^(j+1) in the
carrier, so Y^j e=y^j for j<N. By self-adjointness,
<e,Y^k e>=c_k for k≤2N−2 via splitting k=i+j with i,j<N.
For k=2N−1 the moment is
<Y^(N−1)e, Y Y^(N−1)e>=c_(2N−1) by H_1. Thus the
source-typed cut bank recovers exactly the stated finite change jet.
All equalities are independent of a chosen orthonormalization; the
source-preserving unitary freedom of the acquired carrier is retained.

This closes the finite diagram, with marked seed, leg conventions and
C_0 carried where necessary. The frozen actual s=29 (a=3249/4,
b=57/2) packet provides all 16 certified moments for N≤8. The
certificate checks the full finite linear maps and propagates the
archived interval bounds; it does not generate new ξ evaluations or
prove unbounded depth positivity.

## SCE-6. Sharp information budget in the admitted finite data class

For any n≥1, the coefficient of c_n in ℓ_(n+1) is
(−1)^n 2^(2n), by the previous Chebyshev leading term and ICT sum.
The coefficient of d_n in ℓ_(n+1) is 2^n/n!, by SCE-4. Therefore

    d_n = (−1)^n 2^n n! c_n + a linear expression in c_0,...,c_(n−1).

So the normalized (2N−1)-jet is sufficient and its last order cannot
be dropped uniformly in the strict finite-bank class. In fact change
only c_(2N−1) by a sufficiently small nonzero real increment, keeping
every earlier moment fixed. The positive definite H_0 is unchanged,
only the bottom-right entry of H_1 changes, and both strict H_1 and
H_0−H_1 remain positive by openness. The resulting distinct Y is
realized in the same polynomial pairing with the same cyclic seed;
the moment argument of SCE-5 verifies both retained banks. The two
banks have identical d_0,...,d_(2N−2) but different d_(2N−1).
They therefore have inequivalent source-typed responses and different
principal changes (a unitary preserving the seed and all moments
could not identify them).

This is a sharp prefix-length statement, not a bound on arbitrary
nonlinear encodings or two distinct completions of the actual ζ
function. It applies to all inherited strict finite source banks.
For N=8 it identifies fifteen nontrivial normalized derivative
readings (and d_0=1) as the information sufficient for the eight-leg
acquired response. The full actual-source hierarchy corresponds to
the analytic germ unconditionally; only its all-depth *positive*
geometric realization remains conditional on ILC-1.

## SCE-7. Non-equivalence obstructions, signs and interpretation

(1) On a real two-dimensional carrier let
Z=diag(1,−1), R=[[0,−1],[1,0]]. Each A=tR for real t gives a distinct
Cayley endpoint, yet the same Z (and Z²=I). The zero balance is not
enough to select a change. Conversely a single nonzero A is compatible
with Z and the distinct −Z; more generally rotate Z by exp(φR).
Thus an unmarked change is not an oriented cut. Simultaneously negating
both endpoints leaves W and A unchanged, whereas reversing the
ordered endpoints changes A's sign. Complement label reversal and
change direction reversal are distinct involutions, not interchangeable.

(2) Without the short branch, K=−Z gives W=−I and an undefined finite
Cayley coordinate; adding a winding to G can leave the endpoint
return unchanged. The inherited branch and marking are essential.
A smooth variable-speed path still satisfies J²=I but can violate
D_sG=0, as in SGC-7. The proof does not replace stationarity with
the balance equation or derive physical duration.

(3) ICT's constant generator need not preserve positivity for
arbitrary sequences (ICT-T2). Its exact germ inverse therefore
does not prove all-order actual RH positivity. Likewise a local
marked equivalence imposes no new global holonomy law: SGC-6's
centralizer condition still controls global parallel generators.
No identification of literal pre-observation zero, an arbitrary
observerless physical universe, or all theories follows from this
calculation.

**Interpretation:** an *admitted marked moving Śūnya* and its
signed relative change are two losslessly convertible descriptions.
On the existing stationary positive source branch the response,
principal change and marked cut trajectory carry the same retained
information. The unmarked static cut, or the scalar number zero,
is not equivalent to change. The actual-source result adds an
unconditional analytic recognition equivalence and a finite lossless
bridge back to the verified source banks. This is a mathematical
closure of the stated representational question, not a proof of an
unrestricted ontological identity or a physical law.

## Physical-law interface (algebraic consequence of SCE-2)

On the open Cayley chart let K(s) be any differentiable cut, Z a fixed
reference cut in a parallel frame, W(s)=K(s)Z, and G(s)=K'(s)K(s).
Then W'=G W. Differentiating the exact rational inverse in SCE-2,
without commuting A with its derivative, gives

    W' = (I+W) A' (I−A)^(-1)
       = 2(I−A)^(-1) A' (I−A)^(-1),
    A' = (1/2)(I−A) G (I+A).

Conversely G=2(I−A)^(-1) A' (I+A)^(-1). This proves a lossless
local first-order evolution interface; it is valid also when G varies.
On the inherited SGC stationary branch, A is a spectral function of
sG and the expression simplifies to A'=G(I−A²)/2. These formulas
are coordinate identities on the existing chart, not an added force law.

For the already-derived [RCD interaction](../../relational-cut-dynamics/THEOREM.md)
with its declared stiffnesses, inertial weights and instantaneous
hidden-response regime, substitute K_i=(I+A_i)(I−A_i)^(-1)Z_i into
m_i G_i' = −Σ_j κ_ij [K_i,K_j]. Together with the first-order identity
above, this is an equivalent representation of the same interaction
on the chart, not a new empirical prediction. It makes the division
between kinematics/reconstruction and source-selected interaction
explicit: SCE supplies interchangeable state coordinates; the response
cost and physical calibration still choose G'. Chart crossings need
another chart, and arbitrary reference holonomy is still subject to SGC-6.
The finite certificate tests the underlying Cayley inverse and signed
controls; this differential identity follows from the displayed product
rule and is not an additional certified experiment.
