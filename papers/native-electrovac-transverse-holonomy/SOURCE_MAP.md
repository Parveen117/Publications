# QG-H153 — sources, exact audit, and claim ledger

## Programme dependencies

- [H147](../../H147_THEOREM.md): typed nonzero transverse
  source vectors, pair phase, endpoint cancellation, and the
  parallel-transport sign in the loop product.
- [H148](../H148/THEOREM.md): positive transverse block,
  Levi-Civita connection, shape-gradient commutator, and the
  distinction between selected SO(2) curvature and all curvature.
- [H149](../H149/THEOREM.md): exact vacuum transverse holonomy
  and the opposite Ricci/loop control.
- [H137](../../H137_THEOREM.md) and
  [H146](../../H146_THEOREM.md): active sourced yet spin-flat
  single-wave control; [H139](../../H139_THEOREM.md) and
  [H140](../../H140_THEOREM.md): unresolved joint quantum gate.

## Primary Einstein–Maxwell sources and priority

- Mustafa Halilsoy, *Colliding electromagnetic shock waves in
  general relativity*, Phys. Rev. D **37**, 2121 (1988),
  https://doi.org/10.1103/PhysRevD.37.2121 ; accessible
  author-hosted text:
  https://i-rep.emu.edu.tr/server/api/core/bitstreams/d41ac764-5f37-4405-b508-dad3cff17cda/content .
  Its abstract and §II–IV give an exact Einstein–Maxwell
  collision of arbitrarily polarized electromagnetic shocks,
  field equations (2)–(9), incoming electromagnetic data,
  and the polarization-dependent transverse cross term.
- Mustafa Halilsoy, *Large family of colliding waves in the
  Einstein–Maxwell theory*, J. Math. Phys. **31**, 2694 (1990),
  https://doi.org/10.1063/1.528971 ; publicly readable volume:
  https://electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Mathematical%20Physics/PDF/V31/JMP1990V31N11.pdf#page=152 .
  Equation (24) supplies this CPBS metric and the explicit
  \(F\), while Appendix A supplies the nonzero Maxwell spinors
  and physical electromagnetic field components. The metric
  family itself is established prior art.
- Ozay Gurtug and Mustafa Halilsoy, *Horizon Instability in
  the Cross Polarized Bell–Szekeres Spacetime*,
  https://arxiv.org/abs/gr-qc/0006038, §2 equations (1)–(2),
  §4 equations (18)–(34). For the clean metric transcription
  use **equation (34) with the scalar dressing \(\Gamma=0\)**:
  its last transverse term is \(-\delta/F\,(dx-q\tau dy)^2\)
  in the authors' \((+---)\) signature. Equation (1) in the
  available rendering instead shows \(\delta/\Delta\); that
  conflicts with equation (34) and the independently checked
  electrovac solution. We leave open whether this is a print
  or rendering error. Equation (2) gives
  \(2F=\sqrt{1+q^2}(1+\sigma^2)+1-\sigma^2\).

The explicit potential H153.5 is an independently checked gauge
reconstruction of this electrovac field, not a formula quoted
from these papers.

## Independent reproducibility audit

1. Work on \(0<w<\pi/2\), \(|z|<w\), \(|z|<\pi/2\)
   with \(q=3/4\), \(a=b=1\). Check \(G_{xx}>0\),
   \(\det G=\delta\Delta>0\), and \(\det g=-F^2\).
2. Differentiate H153.5 to obtain H153.6, then check
   \(d\mathcal F=0\) and all four components of
   \(\partial_\mu(F\mathcal F^{\mu\nu})=0\).
3. Build the full four-dimensional Christoffel symbols from
   H153.2 and all sixteen Ricci components from
   \(R_{ij}=\partial_k\Gamma^k_{ij}
   -\partial_j\Gamma^k_{ik}
   +\Gamma^k_{k\ell}\Gamma^\ell_{ij}
   -\Gamma^k_{j\ell}\Gamma^\ell_{ik}\).
   Check \(R=0\) and each entry of H153.9 against the
   Maxwell two-form; `python3.12 verify_exact.py` performs
   these direct checks for the rational member. The general
   formula follows from H153.1 and the displayed analytic
   identities in H153.5–9.
4. Independently form \(L_\tau=G^{-1}G_\tau\) and
   \(L_\sigma=G^{-1}G_\sigma\). Check
   \(-[L_\tau,L_\sigma]/4\) against \(d\omega J\)
   after changing to the oriented orthonormal frame.
   Verify the local exact value \((d\omega)_{uv}=168/841\).
5. Integrate H153.10 along the four oriented rectangle
   edges, apply H147's minus sign for parallel vector
   transport, and bound its exact nonzero angle between
   \(-\pi/36\) and zero. Check \(q=0\) separately: the
   Maxwell field and Ricci stay nonzero, while the transverse
   connection is flat. The script performs the last field and
   spin checks as exact identities.

## Claim ledger

**Closed:** an explicit smooth local electrovac solution with
active counterpropagating Maxwell Ricci channels, nonzero
transverse/base Weyl/SO(2) curvature for cross polarization,
an exact nonunit H147 cycle using nonzero Maxwell-derived
endpoint vectors, and an aligned sourced negative control.
The new result here is its use as a declared H147/H148 observer
adapter with exact finite-phase and control checks, not the
discovery of the CPBS spacetime.

**Open:** whether H145's cut-selected sources produce this
incoming polarization data; whether an instrument follows the
declared geometric loop; metric selection from a complete native
carrier; generic refoliation; and a joint anomaly-free quantum
constraint algebra and physical state space. The selected loop
alone cannot infer a unique Maxwell source or the whole Riemann
tensor: H149 has vacuum spin, while the aligned CPBS and H137
controls have nonzero Ricci and trivial selected spin.
