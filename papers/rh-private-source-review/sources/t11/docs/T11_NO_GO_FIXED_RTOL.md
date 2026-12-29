# Fixed-RTOL No-Go

Let a fixed solver configuration have maximum native relative residual
`rho_fixed>0`.  T11 gives the shift-independent scaled-Gram error floor

\[
e_{fixed}=C_s\rho_{fixed}>0.
\]

The T10 solve allocation requires `e_fixed <= eta/48`, which fails whenever

\[
\eta<48C_s\rho_{fixed}.
\]

Thus one fixed solver tolerance cannot certify a cofinal eta sequence unless the
residual is exactly zero.
