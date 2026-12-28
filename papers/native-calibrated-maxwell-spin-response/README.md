# QG-H161 — calibrated Maxwell source and spin response

[Theorem](THEOREM.md) · [Sources and audit](SOURCE_MAP.md)

In H155's fixed incident polarization calibration, the Maxwell
pseudoscalar \(\mathcal I=(\mathcal F\wedge\mathcal F)/\mathrm{vol}_g\)
and selected transverse curvature satisfy the exact corner-jet
relation
\(\partial_u^2\partial_v(d\omega)_{uv}|_0
=-pr\,\partial_u\mathcal I|_0\).
Equivalently, the local response is
\((d\omega)_{uv}=-(pr/2)uv\,\mathcal I+O(d^4)\).
Optical phase labels give a boost-stable relational form and a
weighted source integral for the finite loop. The aligned and
reflection controls fix the sign; an exact electromagnetic
duality rotation disproves a universal version of the law.
This is a scoped classical response identity, not a new
Einstein equation or a quantum-gravity completion.

Focused exact check (Python 3.12, SymPy 1.14):
`python3.12 verify_exact.py`.
