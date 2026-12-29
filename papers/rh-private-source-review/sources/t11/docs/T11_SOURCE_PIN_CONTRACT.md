# T11 Source-Pin Contract

The uniform solve modulus becomes native only after the following four objects are
supplied with immutable provenance.

```text
accepted_A3_floor
  a0 > 0 with exact/outward proof that A3 >= a0 I

boundary_source_norm
  beta >= ||r_odd||_M^2

coupling_HS_norm
  kappa >= trace(C3^* M C3)

typed_solver_residual
  for every source column,
  ||r_j||_(M^-1) <= rho ||v_j||_M
```

The resulting constant is

\[
C_s=\beta+\kappa/a_0.
\]

The endpoint solver must then enforce

\[
\rho_\eta\le\eta/(48C_s).
\]

A source packet that reports only Euclidean residuals, a finite-grid negative
accepted eigenvalue, or qualitative positivity without a numerical outward floor
remains `OPEN` under this contract.
