# SHC — Śūnya heat-source sign coherence and the complementary Laplace law
28 December 2026 (IST). Continuation of [SCS](COMPLEMENTARY_SPLIT.md),
[SII](INTRINSIC_REFINEMENT.md), [SCR](COMPLEMENTARY_RESIDUE.md),
and [ILC](../../native-infinite-layer-cut/THEOREM.md).
Base: Publications PR #362, head 478361f13a2e9364f5c9c9e20decb22b2c6cd1de.

**Status.** Actual prime–Gamma heat source has positive alternating
derivatives of *every order* on the full small-time interval
0<t≤10^−6. For all positive times it has positive alternating
derivatives through the analytic order bound 562500000000000000.
Consequently actual complementary split words with arbitrary
positive native cut labels and arbitrarily many F branches are
strictly positive if they contain at most 562499999999999999
G branches. This is a uniform convolution theorem, not finite
word enumeration. Complete monotonicity on the whole positive
ray is equivalent to RH and remains open.

## SHC-T1. Actual prime–Gamma heat source and exact Laplace split

Use the canonical-grouping notation of SCS/SII:

    μ=(γ−iδ)², δ=β−1/2, ν positive multiplicity,
    Q(s)=ξ'(s)/ξ(s),
    q(a)=Q(1/2+√a)/(2√a)=Σ ν/(a+μ),  a>0.

At positive-height modes μ, Re μ>0. Use the published
Platt–Trudgian finite-height verification T=3×10^12
(doi:10.1112/blms.12460) and the Hasanalizade–Shen–Wong explicit
zero count (doi:10.1016/j.jnt.2021.06.032), as in SCR/SCS.
For t>0 define the actual heat source and derivatives

    H_m(t)=Σ ν μ^m e^(−t μ), m=0,1,2,...
    H_m(t)=(−∂_t)^m H_0(t).

Conjugacy makes these real. The series and all its finite
derivatives converge absolutely and locally uniformly in
Re t>0, since Re μ≥γ²−1/4 and |Im μ|≤γ, with the zero count.
(The same Gaussian majorant works on compact sets of
complex t with Re t>0.) Direct integration and absolute
convergence of Σν/(a+Re μ) yield

    q(a)=∫_0^∞ e^(−at)H_0(t)dt.                           (1)

The actual prime–Gamma source is
Q(s)=1/s+1/(s−1)−log π/2+ψ(s/2)/2−Σ_(p,j) log(p)p^(−js)
on Re s>1; (1) is a spectral Laplace representation of that
generator, not a replacement or an arbitrarily chosen heat model.
For a direct prime–Gamma expression the standard Guinand–Weil
explicit formula, with Fourier convention
g(y)=(1/(2π))∫h(x)e^(−ixy)dx, gives for h(x)=e^(−t x²):

    H_0(t)=e^(t/4)
      +(1/(4π))∫_R e^(−t x²)[Re ψ(1/4+ix/2)−log π] dx
      −(1/(2π))√(π/t) Σ_(p,j≥1)
             log(p) p^(−j/2) exp(−(j log p)²/(4t)).        (2)

Use the full-height even explicit formula divided by two
(positive-height grouping). The Gaussian is entire and
decays in each fixed strip; its transform is
√(π/t) exp(−y²/(4t))/(2π). Both the prime sum and the
Gamma integral, and each finite derivative in t on compact
positive-real intervals, are absolutely convergent.
Reference: Guinand–Weil explicit formula, e.g.
https://mathworld.wolfram.com/WeilsExplicitFormula.html .
Formula (2) is a standard identity, not claimed as novel;
the new bounds below apply to its actual combined source,
not to separately signed prime and Gamma terms.

At native cut label η>0 the two SII/SCS components are
F_η=η/(η+μ), G_η=μ/(η+μ).
For any finite interleaved word with labels η_i>0, let l
be the number of G branches, I_F the F-positions, and n
the total number of branches. Its actual reference q-EMK
curvature-weighted reading at anchor a is

    B_W=Σ ν a μ/(a+μ)^3 ∏_(i∈I_F)F_(η_i)
                         ∏_(i∉I_F)G_(η_i)
       =a(∏_(i∈I_F)η_i)
          ∫_(x>0, y_i>0) (x²/2)e^(−ax−Ση_i y_i)
                           H_(l+1)(x+Σy_i) dx dy.        (3)

This follows from the Gamma identity for (a+μ)^−3 and
each elementary resolvent (η_i+μ)^−1. For n=0 the integral
has only x. The exchange of integrals and sum is legitimate:
the integrated absolute sum is
Σ ν |μ|^(l+1)/[(a+Re μ)^3 ∏(η_i+Re μ)], times fixed
positive constants, which is O(Σν γ^(−2(k+2))) with
k=n−l≥0. Thus this is an exact convolution of positive
Laplace kernels with a single signed heat derivative.
It is local in native labels; the labels need not coincide,
and no bound on the number of factors enters the identity.
SII's reference observer and weights can then be transported
to any other chart without changing B_W.

At a common label η=a and n=k+l we recover precisely SCS:

    b_{k,l}(a) = a^(k+1)/(n+2)!
                 ∫_0^∞ t^(n+2)e^(−at)H_(l+1)(t)dt.     (4)

By (3), a positive H_(l+1) on all positive t implies
strict positivity of every word with l G branches,
regardless of the number of F branches or the positive
native labels. If H_m>0 for every m,t, then (4) and SCS-T3
imply RH. Conversely RH makes each μ real positive, so
all H_m are strictly positive. Thus all-order/all-time
heat coherence is equivalent to RH, without invoking a
separate complete-monotonicity representation theorem.

## SHC-T2. Small-time all-order source theorem

**Theorem.** For every 0<t≤t_0=10^−6 and every integer m≥0,
H_m(t)>0. No bound on derivative order is imposed.

**Proof.** Put h=√t≤1/1000, x=hγ, y=hδ, s=√m,
r=√(x²+y²), and f_m(r)=r^(2m)e^(−r²) (f_0(0)=1).
If m>0 the maximum is at s, while for m=0 its maximum
is at 0. For every mode,

    t^m μ^m e^(−tμ)=(x−iy)^(2m)e^(−(x−iy)²),
    modulus=e^(2y²) f_m(r),
    phase=2xy−2m arctan(y/x).                            (5)

The unwrapped phase contains two terms of opposite sign.
Near the maximum r=s they almost cancel, including when
m is arbitrarily large. This matching is essential:
bounding the phase terms independently would incorrectly
make the result depend on derivative depth.

### Positive phase near the peak

For line modes the phase is zero. For other modes γ>T,
set θ=arctan(y/x); then |θ|≤1/(2T),
|θ|≤2|y|/r and |y|≤1/2000. The phase in (5) equals

    2(r²−m)θ + r²(sin(2θ)−2θ).

If |x−s|≤10 then |r−s|≤11. When m≥1 and r≥s/2,
use |sin v−v|≤|v|³/6 to get

    |phase|≤132|y|+(64/3)|y|³<1/2.

Indeed (r+s)/r≤3 and r≥1/2. When r<s/2,
s<22, m<484, x<11, so the direct bound
22|y|+484/T<1/2 suffices. For m=0, x≤10 gives
20|y|<1/2. These bounds are exact rational inequalities.
Thus every mode within the peak window contributes
nonnegatively, with real part at least half its modulus.
This holds for actual nonreal modes as well as line modes.

### Gaussian amplitude envelope

For s>0, log(r/s)≤r/s−1 yields

    f_m(r)≤f_m(s)e^(−(r−s)²).

For s≤r≤s+1, log(1+z)≥z−z²/2 for z≥0 gives
f_m(r)≥f_m(s)e^−2. The same inequalities hold when m=0
(with r−s=r). Since |r−x|≤|y|<1, (5) has an upper
amplitude bound 2 f_m(s)e^(−(r−s)²).

### A positive band with enough actual zeros

Let Λ_h=log((s+1)/h), so Λ_h≥6 since e<3 and 3^6<1000.
Use the actual band

    ( (s+1/4)/h, (s+3/4)/h ].

Each mode there has s≤r≤s+1 and |x−s|≤10, hence
its real contribution to t^m H_m is >f_m(s)/18 including
multiplicity ν (per counted zero), using e²<9.
The published count satisfies

    |N(Y)−Y/(2π)log(Y/(2πe))|≤log Y+10, Y≥e.

The lower endpoint is ≥(s+1)/(4h), so the derivative
of the main term is ≥(Λ_h−log 32)/8 ≥ Λ_h/24.
The combined endpoint error is ≤2Λ_h+20≤(16/3)Λ_h,
and since h≤1/1000 this is less than Λ_h/(96h).
Thus this band contains at least Λ_h/(96h) zeros
counted with multiplicity. They need not be line zeros.
Its positive contribution is greater than

    f_m(s) Λ_h/(1728 h).                                  (6)

### The total possible negative tail

Only |x−s|>10 can contribute negatively. Split its x-values
into unit shells j≤|x−s|<j+1, j≥10, so r-displacement is
at least j−1. Each shell consists of at most two intervals
of width 1/h in γ. An interval of that width ending at U
contains at most (2/h)log(U+e+1) zeros including endpoints.
To see this for a lower endpoint ≥e, enlarge it downward
by at most 1 to include an endpoint, use the upper bound
log(U+e+1) on the derivative of the counting main term
and error ≤2log(U+e+1)+20. If the enlarged lower endpoint
is <e, use N(U)≤U log U+log U+10 with U≤e+1/h+1,
or N(e)≤11 when U<e. In each case h≤1/1000 and
log(U+e+1)>1 imply the claimed conservative bound.
For either interval in shell j,
log(U+e+1)≤Λ_h+log(j+2)≤(j+2)Λ_h.
Hence the total absolute tail, and in particular its
negative part, is bounded by

    8 f_m(s) Λ_h/h Σ_(j≥10)(j+2)e^(-(j−1)²)
       ≤ [208/2^81] f_m(s) Λ_h/h,

using e>2, (j−1)²≥81+(j−10) and
Σ_(r≥0)(r+12)2^−r=26. The exact integer comparison
208/2^81<1/1728 makes this smaller than (6).
Dropping other positive contributions proves H_m(t)>0.
The proof is uniform for all finite m and all t in the
stated interval. There is no terminal derivative index.

## SHC-T3. Large-time source theorem and all-time derivative strip

**Theorem.** H_m(t)>0 also whenever t≥t_0 and
m≤t T²/16. In consequence

    H_m(t)>0 for ALL t>0 and every integer
    0≤m≤M=t_0 T²/16=562500000000000000.                    (7)

Retain one actual line zero γ_0∈(T/4,T/2], guaranteed by
the explicit count. Let z_0=γ_0², so T²/16<z_0≤T²/4.
Its contribution z_0^m e^(−t z_0)>0 is included in H_m.
All other verified-height contributions are nonnegative.
For γ>T,

    |μ|^m e^(−t Re μ)/(z_0^m e^(−t z_0))
       ≤ exp[m log(17γ²/T²)−t(γ²−1/4−T²/4)].

Use |μ|≤γ²+1/4, z_0>T²/16,
log17<3, and log(γ²/T²)≤γ²/T²−1. Since m≤tT²/16,
the exponent is at most

    −t[(15/16)γ²−(3/8)T²−1/4] ≤ −tγ²/2.

Hence the ratio of all high absolute mass to the selected
positive mode is at most Σ_(γ>T) ν e^(−tγ²/2).
From N(Y)≤Y log Y for Y≥T and dyadic bands,

    Σ_(γ>T) ν e^(−tγ²/2)
      ≤2T log T e^(−tT²/2) Σ_(j≥0)(j+2)4^−j
      < 8T log T e^(−tT²/2) < 1.

The geometric bound uses tT²/2≥1 and
4^j−1≥3j. For the last inequality use log T<T,
e^u≥u²/2 and the exact 64/(t_0² T²)<1.
This proves the large-time sector. Combining it with SHC-T2
gives (7) with no need to sample its huge derivative range.

## SHC-T4. Sign coherence for arbitrarily varying cuts

By the exact convolution (3) and (7), for any positive
reference anchor a and any finite word of positive native
labels η_i, arbitrary order and repetitions, B_W>0 if

    # G branches ≤ M−1 = 562499999999999999.

The number of F branches is unbounded, and *none* of the
native cut parameters themselves is required to be bounded.
This is distinct from SII's restricted-parameter native
cut polynomial words. It closes a large entire hereditary
part of the actual complementary split tree: F insertion
can be repeated without changing the relevant derivative
index; a G insertion increases it by one. A row with
both children in this strip satisfies the SCS local
sign-coherence condition exactly. Under anchor refinement
the same statement holds for the transported reference
observer, by SII. The proof also gives a positive contribution
from x+Σy_i≤t_0 to (3) for *any* word, since every
derivative is positive there. The region of convolution
with larger sum and m>t T²/16 is not controlled by this
kernel theorem.

## SHC-T5. Actual remaining gap and why analytic continuation is insufficient

The exact recurrence H_m'=-H_(m+1) makes SHC-T2 positive
at every derivative order on a nonempty open interval.
This must not be extended to all positive t by the identity
theorem: analytic equality and analytic inequality have
different continuation properties.

A canonical-style synthetic heat source illustrates this,
without being a ξ zero catalogue:

    Ĥ(t)=4e^(−5t)+2e^(−t)cos t.

It is the sum of four positive real modes at μ=5 and
a conjugate pair at μ=1±i, all Re μ>0. For 0<t≤1/10,
every alternating derivative is strictly positive since
4·5^m e^(−5t)>2(√2)^m e^(−t); the inequality follows
from 5>√2 and e^(2/5)<2. At t=π the source is negative
because 4e^(−5π)−2e^(−π)<0. This refutes an inference
from local all-order sign plus analyticity to all-time sign.
It does not contradict the actual zero-count proof above.

The exact next gate is positivity of the actual prime–Gamma
heat expression (2) under derivatives in the remaining region
t>10^−6 and m>t T²/16. Equivalently prove the SCS mixed
branch sign using cancellations in the remaining convolution.
It is a single intrinsic source-law question, not a demand to
reach a terminal index. The theorem here does not establish it.

## SHC-T6. Exact heat-ray shear detector

There is a further reduction *inside* the uncontrolled sector,
which isolates a concrete prime-source growth bound. Fix a
positive ray parameter λ, and evaluate the m-th derivative at
t=m/λ, m≥1. Define

    L_μ(λ)=μ exp(−μ/λ),  A_μ(λ)=|L_μ(λ)|,
    R(λ)=max_μ A_μ(λ).

Since Re μ→∞ quadratically, A_μ→0 and Σν A_μ<∞ for every
fixed λ. Thus R>0 is attained by a finite set. The actual
observable satisfies

    H_m(m/λ)=Σ ν L_μ(λ)^m.                                (8)

Extract the dominant modes whose A_μ=R. Group equal phases
ζ=L_μ/R; their coefficients are sums of positive multiplicities,
not signed weights. Let B_m=Σ_j c_j ζ_j^m be this finite
dominant sum and V=Σ c_j²>0. The nondominant remainder in
H_m/R^m is bounded by
(Σν A_μ/R)(R_2/R)^(m−1), where R_2<R is a uniform bound
for the remaining amplitudes, or zero if there are none.
Finite geometric sums over any W consecutive integers yield
mean |B_m|² ≥ V−A/W, with
A=2Σ_(i≠j)c_i c_j/|1−ζ_i conjugate(ζ_j)|.
Choose finite W so A/W≤V/2; choose a finite initial m so
the remainder is ≤sqrt(V/8). In every resulting finite window
one actual |H_m|≥sqrt(V/8)R^m. Conversely
|H_m|≤R^(m−1)Σν A_μ. In the rate notation this says

    limsup_(m→∞) |H_m(m/λ)|^(1/m) = R(λ).                (9)

The finite-window form suffices; it is not necessary to
take an observation at infinity.

For every real positive μ the elementary maximum
x e^(−x/λ)≤λ/e gives A_μ≤λ/e. However if any nonreal
μ=α+iβ exists, take λ=α. Then

    A_μ(α)=|μ|/e > α/e.                                   (10)

The ratio |μ|/α is intrinsic and >1 precisely for β≠0.
By continuity (10) holds throughout a small open interval
of λ about α. The hypothetical μ has γ>T, so this
interval can be chosen in λ>T²/2. On a compact
subinterval only finitely many modes can attain the maximum:
the given mode gives a uniform positive lower bound and
A_μ→0 uniformly as height grows. For every candidate
nonreal mode its phase is arg μ−Im μ/λ, a nonconstant
function; equality to 0 modulo 2π occurs at only finitely
many λ in this compact interval. Choose a rational λ
inside it avoiding these values. All dominant modes
are nonreal because the line amplitude is strictly smaller,
and none of their grouped phases is 1. Conjugacy makes
B_m real.

The same finite geometric sums now bound |mean B_m|≤C/W
and mean B_m²≥V−A/W uniformly in the window position.
Let K=Σ c_j. Choose W with C/W≤V/(8K)
and A/W≤V/2. Since |B_m|≤K, the average negative part
is at least 3V/(16K), so some B_m≤−V/(8K) in every
window. At a finite sufficiently large position the remainder
is ≤V/(16K). Thus an off-line zero forces repeatedly a
strictly negative actual H_m(m/λ) on a single rational ray,
without introducing a blind polynomial. The gap (10) also
forces repeated strict excess over any constant times
(λ/e)^m in the absolute reading. This witness lies within
the unresolved sector for large m (λ>T²/2, t=m/λ>t_0).

## SHC-T7. Isolate the remaining prime-only ray bound

Use the explicit Gaussian formula (2), differentiating
at fixed t before substituting t=m/λ. With
g_(m,t)(y)=(1/(2π))∫_R x^(2m)e^(−t x²)e^(−ixy) dx,
define the actual prime-power expression

    P_m(λ)=Σ_(p,j≥1) log(p) p^(−j/2)
                          g_(m,m/λ)(j log p).

For fixed m and positive t this converges absolutely:
g is a Gaussian times a polynomial, from derivatives of
its Fourier transform. The exact identity is

    H_m(m/λ)= (−1/4)^m e^(m/(4λ))
      +(1/(4π))∫ x^(2m)e^(−m x²/λ)
                   [Re ψ(1/4+ix/2)−log π] dx − P_m(λ). (11)

The pole and Gamma terms of (11) satisfy the line-mode
scale bound C_λ(λ/e)^m independently of RH for every
λ≥T²/2. For the Gamma term, use
(x²e^(−x²/λ))^m≤(λ/e)^(m−1)x²e^(−x²/λ)
and the finite constant obtained by integrating the Gaussian
times the absolute digamma factor. Finiteness also follows
directly from the digamma series at Re z=1/4:
|1/(n+1)−1/(n+z)|≤4|z−1|/(n+1)², so the factor
grows at most linearly in |x|. For the pole term,
(1/4)e^(1/(4λ))<λ/e already for λ≥2.

It follows from (8)–(11) that the remaining global law can
be written **entirely as a prime-source inequality**:

    RH iff for every rational λ≥T²/2 there exists
    a finite C_λ with |P_m(λ)|≤C_λ(λ/e)^m for all m≥1.    (12)

Under RH, (8) and the real-mode bound give the required
H_m estimate using Σν A_μ<∞; then (11) gives (12).
Conversely an off-line mode forces R(λ)>λ/e at a rational
ray by (10) and continuity, contradicting (12) via (9).
A strict finite witness follows from the finite-window result,
without knowing the actual hypothetical nonreal mode.

The finite-height input gives an exact unconditional
nearby bound. Since for high modes
|μ|/Re μ ≤ K_T=(T²+1/4)/(T²−1/4) and for low modes
this ratio is 1, we have
A_μ(λ)≤K_T λ/e. Equations (8) and (11) therefore give

    |P_m(λ)| ≤ C'_λ (K_T λ/e)^m.

The factor K_T−1=2/(4T²−1) is strictly positive, however
small. Removing that factor is equivalent to the target,
not a consequence of changing chart or finite derivative
tests. This isolates the missing arithmetic estimate in the
prime powers, with the Gamma and pole contributions already
controlled at the proper exponential scale.

## Replay and provenance

Run in prime-gamma-flux:

    python -B verify_heat_coherence.py

The replay checks every scalar bound in the two symbolic
sectors with rational/integer arithmetic, and the synthetic
logical-control constants. Fresh prime–Gamma Q jets at s=29
and 61 through order 34 use the 320-digit rational grid,
prime/power cutoff 65536 and rigorously bounded omitted
tails. The Laplace readout in (4) is evaluated in two
algebraic forms: the actual EMK Taylor moments and expansion
of μ^(l+1) in (a+μ) for the q-Stieltjes derivatives.
Their interval overlaps and strict positivity are checked.
Additionally, exact partial fractions from SII read actual
words with interleaved F/G labels corresponding to both
source anchors, verifying local conservation. These are
finite, exact arithmetic controls of the readout, not a
numeric heat-kernel calculation from enumerated zeros.
All-order statements are symbolic proofs using the published
height and count inputs; no additional height verification
is claimed.

Closed: all-order heat-kernel sign at small times, large-time
derivative sector, all-time derivative strip, arbitrary-label
and arbitrary-F-word positive generation with bounded G count.
Open: all-time/all-order heat coherence, the sharp prime-only
heat-ray bound (12), arbitrary G generation, actual unrestricted
split sign and RH.
