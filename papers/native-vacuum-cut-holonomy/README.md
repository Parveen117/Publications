# QG-H151 — complementary cut representation of vacuum holonomy

[Theorem](THEOREM.md) · [Source and claim map](SOURCE_MAP.md)

Public two-by-two cut matrices give a typed representation of
H149's **on-shell classical vacuum** Levi-Civita transport.
Even and odd trace readings recover the loop's cosine and signed
sine. The odd reading is a cross-sector channel, distinct from
the diagonal \(Q U Q\). One compression between its two
rotation legs loses the
explicit return \(\sin(1/10)\sin(1/4)P\). A flat inverse-frame
control has a cut return despite zero physical curvature, so
the two quantities must be kept distinct. Standard Spin(2)
double-cover blindness prevents endpoint cuts from recovering
the spin sign or unwrapped winding.

To replay the polynomial matrix identities with Python 3.12 and
SymPy: `python3.12 verify_exact.py`. The transcendental phase and
strict return sign use the written analytic bounds in the theorem.
