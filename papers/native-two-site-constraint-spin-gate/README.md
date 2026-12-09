# QG-H190 — two-site quantum constraint obstruction

[Theorem](THEOREM.md) · [Sources and checks](SOURCE_MAP.md)

A periodic two-site forward-difference Maxwell regulator has an
exact normal–normal bracket, but its naive constant shift fails
to commute with a constant-lapse Hamiltonian. Weyl ordering
preserves this nonzero residual exactly on one Schwartz domain.
The leading transverse spin has a separate self-adjoint tangent
operator on that same domain and begins at quadratic order.

This diagnoses the specified finite regulator. It neither
quantizes H170's full coupled constraints nor excludes other
spatial regulators.

Run `python3.12 verify_exact.py` for the symbolic Poisson,
operator and spin controls.
