# T09 Diagonal T03 Completion Schedule

## Purpose

The zero-cut source estimate proved in T08 has the form

\[
\|\eta B_\eta-R_\eta\|\le C_{\rm src}\eta.
\]

The native completion defect is split into the six T03 blocks

\[
D_{n,\eta}=\sum_{j=1}^{6}D_{j,n,\eta},
\]

with

```text
E1 visible finite compression
E2 five-label zero-cut blind repair
E3 both visible-blind cross blocks
E4 source, prime and Gamma tails
E5 quadrature, window, solve and rounding errors
E6 native/Feshbach/prime-torus/UGD chart transport
```

Assume stage-independent bounds

\[
\sup_{0<\eta\le\eta_0}\|D_{j,n,\eta}\|
\le \varepsilon_j(n),
\qquad
\varepsilon_j(n)\longrightarrow0.
\]

Assume also the Spectral-II margins are uniform:

\[
\sigma_n\ge\sigma>0,
\qquad
\gamma_n\ge\gamma>0,
\qquad
L_n\le L<\infty.
\]

## Theorem

Let \(\eta_k\downarrow0\). There exists a strictly increasing sequence of
reconstruction stages \(n_k\) such that

\[
\sum_{j=1}^{6}\varepsilon_j(n_k)\le\eta_k.
\]

Consequently

\[
\|D_{n_k,\eta_k}\|\le\eta_k
\]

and

\[
\|Y_{n_k,\eta_k}^*Y_{n_k,\eta_k}-\eta_k B_{n_k,\eta_k}\|
\le (C_{\rm src}+1)\eta_k.
\]

Thus the completion/readout and scaled zero-cut source Gram converge to the same
residue along the diagonal cofinal sequence.

## Proof

Put

\[
e(n)=\sum_{j=1}^{6}\varepsilon_j(n).
\]

Since every summand tends to zero, \(e(n)\to0\). Choose \(n_1\) so that
\(e(n_1)\le\eta_1\). Having chosen \(n_k\), choose
\(n_{k+1}>n_k\) with \(e(n_{k+1})\le\eta_{k+1}\). This is possible because
\(e(n)\to0\). The triangle inequality gives the completion estimate. Combining
it with the T08 zero-cut resolvent estimate gives the displayed bound.

The quantitative Spectral-II lift margin is

\[
\delta(\sigma,\gamma,L)
=
\left\|
\begin{pmatrix}
\sigma^{-1}&0\\
L(\gamma\sigma)^{-1}&\gamma^{-1}
\end{pmatrix}
\right\|^{-1}>0.
\]

Because \(\sigma,\gamma,L\) are independent of \(n\), target faithfulness does
not collapse along the selected diagonal sequence. The strong target-relative
completion theorem therefore passes the repaired observation to the endpoint.

## Why the old fixed-shift budget is not enough

A bound proved only at \(\eta=0.01\) cannot be divided by \(\eta\) and declared
uniform. In particular, a nonzero absolute rounding or truncation error fails the
endpoint requirement. T09 requires either:

1. an exact term;
2. a uniform error family \(\varepsilon_j(n)\to0\); or
3. a proved adaptive refinement rule producing the same conclusion.

The theorem deliberately needs no explicit convergence rate. Cofinality and
uniform Spectral-II margins are enough.

## Current source ledger

```text
E1 native finite compression
   available; uniform strong-convergence pin required

E2 Spectral-I minimal five-label repair
   proved abstractly; native zero-cut quotient isomorphism pin required

E3 Spectral-II matched cross-block theorem
   proved abstractly; native uniform sigma/gamma/L pin required

E4 source/prime/Gamma tails
   individual tail theorems available; uniform eta-refinement statement required

E5 numerical errors
   finite controls available; adaptive precision/refinement-to-zero required

E6 chart transport
   T07 finite UGD image proved; analytic unitary-limit pin required
```

## Claim boundary

The diagonal selection theorem is proved. The current finite repository packet
does not by itself prove the six infinite convergence hypotheses or their native
source pins. Therefore T03, the endpoint projection defect, and RH are not
promoted by this module alone.
