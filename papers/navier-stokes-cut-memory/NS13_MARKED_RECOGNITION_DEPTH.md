# NS-13 — A source-marked frequency depth for finite observers

9 December 2026. NS-1, NS-7 and NS-8 display hidden information
returning after different numbers of nonlinear interactions. This
stage gives one exact combinatorial lower bound for their first
possible *distinguishing* low time derivative. It is a classical
Fourier-tree adapter of the proposed recognition language, not
a construction of the full native TVSP/lambda carrier.

## 1. Marked distance to an observer

Let `v_0,h_0` be real divergence-free trigonometric polynomials
on the unit three-torus, with finite labeled Fourier supports
`S_v,S_h` (overlapping frequencies may keep distinct source
labels). Consider the two smooth local unforced solutions from

\[
 u_0^\sigma=v_0+\sigma h_0,
 \qquad\sigma\in\{+1,-1\},\qquad\nu>0.         \tag{1}
\]

For an observer radius `N>=1`, define the **odd-marked source
distance** `d_N(v,h)` to be the least positive integer `m` for
which some choice of `m` frequencies from `S_v` or `S_h` sums
to an integer `k` with `0<|k|<=N`, and an **odd number** of the
chosen frequencies carry the `h` label. The same frequency can
be used repeatedly; if no such sum exists, take `d_N=infinity`.
This is only an arithmetic lower bound: a permitted Fourier
interaction can still vanish through incompressibility, Leray
projection, phase or cancellation.

## 2. NS13-T1 — no distinguished jet before the marked distance

For every integer `r>=0` with `r+1<d_N(v,h)`, the low jets
of the two actual solutions agree:

\[
 \boxed{P_N\partial_t^r u^+(0)
       =P_N\partial_t^r u^-(0).}              \tag{2}
\]

If the means of `u_0^+` and `u_0^-` agree, the zero mode also
agrees for all times by mean conservation; in the examples
below all means are zero. The first *possible*, not necessary,
distinguishing derivative is order `d_N-1`.

**Proof.** Replace `sigma` temporarily by a formal scalar `z`
in `u_0(z)=v_0+z h_0`. Induct on the time-jet recurrence NS-8
(2). Every Fourier monomial in `u^(r)(0;z)` consists of at most
`r+1` initial labeled leaves; its output frequency is their
sum, and its exponent of `z` equals the number of `h`
leaves. The heat operator changes neither the frequency nor
the label count, while the bilinear term adds both. In the
difference between `z=+1` and `z=-1`, every even power
cancels, leaving only odd-marked monomials. No such monomial
with at most `r+1` leaves can reach a retained nonzero mode
when `r+1<d_N`. This proves (2). QED.

For `N_1<=N_2`, the set of output modes grows, so
`d_(N_1)(v,h)>=d_(N_2)(v,h)`. Increasing resolution cannot
increase this **arithmetic lower bound** on the first
distinguishable jet. The actual first nonzero jet may still
occur later due to coefficient cancellations.

## 3. Three exact instances and the source reading

1. **NS-1:** mark the sign-flipped high `z` wave and retain the
   common low wave and other high wave. Their difference
   wavevector is in `P_N`; one marked and one common leaf
   suffice, so `d_N=2` for the stated cutoff. NS-1 (8) shows
   that the first low derivative actually differs.
2. **NS-7:** mark the hidden fourth wave `k_4` and retain the
   first three as common. One marked wave plus any one common
   wave has output length at least `sqrt(2)>1`, while
   `k_4+k_1+k_2=-e_3` is retained. Hence `d_1=3`.
   NS-7 (9) shows a nonzero distinguishing second derivative:
   this lower bound is attained.
3. **NS-8:** mark the sign-flipped `q` wave; `p,s` are common.
   The planar unimodular relation `e_1=q-Mp` needs
   `M+1` leaves, and `s` cannot shorten it while returning
   to zero third frequency. Hence `d_1=M+1`. NS-8 (7)
   proves a nonzero distinguishing `M`-th derivative.

The exact projected equation in NS-1 makes the corresponding
source order explicit. If the low jets agree through order
`r`, then their low/low terms and viscous terms agree through
order `r`; a difference in the next low derivative must come
from the `r`-th derivative of the complete hidden source.
Thus (2) says a finite observer may need a source history
before its first distinction is visible. The bound retains
source tags and derivative order, but it does **not** identify
time-jet depth with native lambda-tower depth or physical
measurement time.

## 4. Boundary and use

The distance is computable from a finite initial support and
helps reject a proposed finite-order closure before making a
PDE estimate. It gives no lower bound on the *size* of the
eventual signal, no upper bound on the actual delay, and no
estimate of the time-integrated stretching source. In NS-8,
even at fixed energy across depths, the first coefficient can
be tiny. The all-scale regularity or admissible-blowup gate
remains separate.

| Claim | Status |
| --- | --- |
| Marked jet exclusion (2) | Exact finite Fourier induction |
| Attained distances for NS-1, NS-7, NS-8 | Exact source-specific examples |
| Native lambda/TVSP identification | Open adapter bridge |
| Universal 3D continuation or blowup | Not established |
