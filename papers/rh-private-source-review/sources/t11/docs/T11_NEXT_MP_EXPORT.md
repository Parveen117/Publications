# Next MP Export: T11 Quantitative Solve Pins

The MP-side exporter must emit one immutable JSON/NPZ packet containing:

```text
source commit and semantic state hash
metric-orthonormal accepted block A3
outward lower bound a0 for lambda_min(A3)
odd boundary source M-norm square and outward upper beta
coupling Gram C3^* M C3 and outward trace upper kappa
per-column residuals in the M^-1 dual norm
maximum relative residual rho
proof identifiers for S_eta >= eta M
```

The RH-Framework evaluator will compute

\[
C_s=\beta+\kappa/a_0
\]

and verify

\[
\eta\|\widetilde B_\eta-B_\eta\|\le C_s\rho.
\]

Euclidean residuals may be included for diagnostics but are not accepted as the
native theorem input.
