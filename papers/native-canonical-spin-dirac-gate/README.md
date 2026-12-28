# QG-H174 — canonical spin density and loop selection

[Theorem](THEOREM.md) · [Sources and checks](SOURCE_MAP.md)

H170's full transverse canonical chart defines the mixed
transverse curvature from a normal Hamiltonian flow and a
spatial derivative. Dividing its signed coefficient by the
proper base area gives a spatial scalar. On an exactly
constrained positive-energy pair, its value at a fixed
coordinate point still changes under the spatial constraint.

A closed-loop spin phase is invariant under internal transverse
frame rotations. Holding the coordinate loop fixed under an
active diffeomorphism produces an exact boundary term; moving
the loop with the fields preserves the integral but requires
a physical loop-selection rule. This is a classical Dirac
observable gate, not an operator or detector construction.

Run `python3.12 verify_exact.py` for symbolic transformation,
constraint and loop controls.
