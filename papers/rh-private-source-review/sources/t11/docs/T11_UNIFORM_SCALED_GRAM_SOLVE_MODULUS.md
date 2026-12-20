# T11 Uniform Scaled-Gram Solve Modulus

## Purpose

The zero-cut endpoint uses the scaled source Gram

\[
\eta B_\eta,
\qquad
B_\eta=V_\eta^*M S_\eta^{-1}M V_\eta.
\]

The five source solves are numerical.  Their residual contribution must vanish
uniformly with the endpoint shift and cannot be controlled by one fixed positive
solver tolerance.

## Native setting

Let `M>0` be the native metric and assume

\[
S_\eta\ge \eta M.
\]

Let

\[
S_\eta X_\eta=M V_\eta
\]

be the exact five-column solve.  For an approximate solution
\(\widetilde X_\eta\), define the dual residual

\[
R_\eta=M V_\eta-S_\eta\widetilde X_\eta.
\]

For its columns assume

\[
\|r_{j,\eta}\|_{M^{-1}}
\le \rho_\eta\|v_{j,\eta}\|_M.
\]

The approximate Hermitian Gram is

\[
\widetilde B_\eta
=
\operatorname{sym}
\bigl(V_\eta^*M\widetilde X_\eta\bigr).
\]

## Theorem

Because `S_eta >= eta M`,

\[
\|S_\eta^{-1}\|_{M^{-1}\to M}\le \eta^{-1}.
\]

Therefore

\[
\begin{aligned}
\eta\|\widetilde B_\eta-B_\eta\|
&\le
\eta\|V_\eta\|_{\mathrm{HS},M}
\|S_\eta^{-1}R_\eta\|_{\mathrm{HS},M}\\
&\le
\|V_\eta\|_{\mathrm{HS},M}
\|R_\eta\|_{\mathrm{HS},M^{-1}}\\
&\le
\rho_\eta\|V_\eta\|_{\mathrm{HS},M}^{2}.
\end{aligned}
\]

The moving source family is

\[
V_\eta=
\bigl[r_{\rm odd},\ C_3(A_3+\eta I)^{-1/2}\bigr].
\]

Suppose

\[
A_3\ge a_0I>0,
\qquad
\|r_{\rm odd}\|_M^2\le\beta,
\qquad
\|C_3\|_{\mathrm{HS},M}^2\le\kappa.
\]

Then

\[
\|V_\eta\|_{\mathrm{HS},M}^2
\le
\beta+\frac{\kappa}{a_0}
=:C_s
\]

for every \(\eta\ge0\). Hence

\[
\boxed{
\eta\|\widetilde B_\eta-B_\eta\|
\le C_s\rho_\eta.
}
\]

## Adaptive solver schedule

The T10 E5 allocation gives the solve term the budget \(\eta/48\).  Choose

\[
\boxed{
\rho_\eta
\le
\frac{\eta}{48C_s}.
}
\]

Then

\[
\eta\|\widetilde B_\eta-B_\eta\|
\le\frac{\eta}{48}.
\]

A fixed positive residual tolerance \(\rho>0\) fails this allocation for every

\[
\eta<48C_s\rho.
\]

## Norm typing

The theorem requires the residual to be enclosed in the native dual norm

\[
\|r\|_{M^{-1}}^2=\langle r,M^{-1}r\rangle.
\]

An ordinary Euclidean residual printed by a Krylov solver is not automatically
this quantity.  The implementation therefore refuses to promote an untyped
Euclidean residual into the native solve modulus.

## Current native pins

The MP theorem stack proves qualitative exact positivity

\[
A_3>0
\]

by the exact `G3` plus `M3` Schur-complement argument.  T11 still needs three
quantitative outward constants:

```text
accepted A3 lower bound a0                 OPEN
odd boundary M-norm-square upper beta      OPEN
C3 Hilbert-Schmidt M-norm-square upper kappa OPEN
```

It also needs a validated `M^{-1}`-dual residual enclosure from the actual source
solver.  Once these pins are supplied, the solve component of E5 is closed
uniformly along the endpoint sequence.

## Claim boundary

The residual-to-scaled-Gram theorem and adaptive formula are proved.  The actual
native numerical value of `C_s` remains open until the three quantitative
outward constants and the typed residual enclosure are pinned.  No claim about
the other E5 terms, T03, the endpoint projection defect, or RH follows from this
theorem alone.
