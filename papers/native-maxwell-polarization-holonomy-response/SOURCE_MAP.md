# QG-H155 — Sources and verification

## Field equations and prior work

- G. A. Alekseev and J. B. Griffiths formulate the characteristic
  initial-value problem for colliding gravitational and electromagnetic
  plane waves with arbitrary polarization. Their later paper gives the
  symmetry-reduced data in sections 2–4 and treats incoming constant
  polarizations in section 7.3. H155 uses a local analytic characteristic
  argument for the specified data.
  [Physical Review Letters 87, 221101 (2001)](https://doi.org/10.1103/PhysRevLett.87.221101)
  · [Detailed treatment](https://arxiv.org/abs/gr-qc/0410047)
- In the Einstein–Maxwell initial-value problem, L. Witten already
  identified the possibility of different future geometry when the
  initial metric and Ricci data agree and the electromagnetic field
  changes. H155 computes the signed response for one marked transverse
  observable in a two-null-direction development.
  [Physical Review 120, 635 (1960)](https://doi.org/10.1103/PhysRev.120.635)
- The aligned control belongs to the Bell–Szekeres solution. With the
  present normalization an explicit representative is \(M=0\),
  \(G=\operatorname{diag}(\cos^2(pu+rv),\cos^2(pu-rv))\) and
  \(\alpha=(\sin(pu+rv),0)^{\mathsf T}\).
  [Bell and Szekeres (1974)](https://doi.org/10.1007/BF00770217)
- H148 derives the transverse Levi-Civita curvature
  \(-[G^{-1}G_u,G^{-1}G_v]/4\). H149 fixes the minus sign for parallel
  vector components, and H151 embeds the resulting rotation in the
  declared cut representation.
  [H148](../native-metric-transverse-holonomy/THEOREM.md) ·
  [H149](../native-vacuum-holonomy-witness/THEOREM.md) ·
  [H151](../native-vacuum-cut-holonomy/THEOREM.md)

## Reproduction

Run the adjacent [verify_exact.py](verify_exact.py) file with Python and SymPy.
It builds the four-dimensional corner metric with independent
unknown mixed derivatives and evaluates the Einstein components
through total degree one. It checks Maxwell divergence at the
corner, solves for the mixed derivatives, and checks the
commutator and interior square integral with exact coefficients.
A further full four-dimensional Christoffel and stress computation at a
rational, nondiagonal off-shell metric jet checks the nonlinear reduced
Ricci and Maxwell formulas away from the corner. The aligned solution
supplies a separate all-orders control.
The script checks local jets. Existence, constraint propagation,
Taylor remainder orders and the signed comparison are established
in [Theorem](THEOREM.md).

The two single-wave extensions have equal metric and null stress
profiles for all rotation rates. In the interaction region the
fields evolve with the metric. The signed phase uses a marked
orientation and calibrated double-null directions. Global regularity,
finite-resolution accuracy, a detector and joint quantum states
are outside the local existence and leading-response result.
