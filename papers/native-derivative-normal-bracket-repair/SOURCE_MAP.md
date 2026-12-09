# QG-H156 — sources and review boundary

## Source dependencies

- [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md), H86.3
  and H86.7: canonical pairs and the off-shell classical
  unmodified normal bracket.
- [H87](../native-maxwell-thermo-balance/THEOREM.md), H87.3
  and H87.13: the reduced Maxwell density independent of \(B\)
  and coupled classical constraint closure.
- [H104](../native-metric-sourced-projective-frame/THEOREM.md),
  H104.3: the normalized-length projective frame and its mean.
- [H112](../native-normal-response-frame/THEOREM.md), H112.1–2,
  H112.4–6 and H112.9: normal rate, its spatial weight and
  variation, the first projective response, and the second
  projective variation.
- [H113](../native-cubic-normal-rate-curl/THEOREM.md), H113.1–8:
  fixed nonzero rate branch, all-smear order-\(a\) cancellation,
  cubic term, and electric adjustment.
- [H154](../native-second-order-normal-bracket-gate/THEOREM.md),
  H154.3–18: the full, *adjusted* order-\(a^2\) residuals and
  the rate-only repair obstruction. H154 is a companion
  development, separate from the earlier pinned public snapshot.

H86/H87/H104/H112/H113 were read from
`Parveen117/Publications@78baeb84e579b3d2faa831c370df2b148d31c97f`.
The present draft does not publish or modify those sources.

## Proof and exact replay

The local proper-length derivative in H156.1 is a scalar under
orientation-preserving spatial relabeling, so H156.2 is a
weight-one Hamiltonian density. H112.4 supplies the unadjusted
normal variations; the sign of the added H–H cross bracket is
\(-\mathcal E_G\) because \(\delta_NF=\{F,H_0[N]\}\).

The independent `verify_exact.py` represents each trigonometric
mode by a finite Laurent dictionary. It derives H154's
self-bracket using H112.9, includes H113.8's first electric
adjustment, computes the H156 basis-response table, and checks
the two exact cancellations and the nonzero \((2,4)\) residual.
The latter self-bracket was additionally checked by direct
symbolic trigonometric integration, independent of the Laurent
replay. No floating quadrature or finite Fourier truncation of
the underlying operator algebra is involved: this is a finite
**classical smooth-profile calculation**.

The second `verify_local_operator.py` treats every derivative of
\(\gamma\) as an independent symbol in the circle differential
operators. It proves local cancellation at every derivative order
without substituting the cosine profile, restores H154's mean
terms, and checks the four remaining cosine-mode pairs by exact
Chebyshev moments. The disjoint-support kernel in H156.16–17
proves why another *local finite-jet* correction cannot repair
all lapses on a nonconstant cosine branch.

The second electric adjustment (H156.9) is needed before
asserting the pointwise corrected constraint zero. It changes
the order-\(a\) cross at \(a^3\) and does not affect the
order-\(a^2\) coefficients. The proof is exact in \(\epsilon\)
at that formal order in \(a\).

## Claim boundary

Closed: a finite local, spatially covariant derivative term
passes two selected normal-bracket gates on a positive
constrained branch; the all-lapse residual is an explicit
finite-rank mean form, and disjoint supports rule out a further
smooth finite-jet *local-only* repair on its nonconstant cosine
member. Open: nonlocal or earlier-generator repairs, off-branch
closure, higher \(a\) orders, source-action selection, a
common geometry–matter quantum regulator and physical states.
The coefficient solution is an exact fit within the stated
finite polynomial/derivative span; it is not unique in wider
counterterm classes or a new general gravity equation.
