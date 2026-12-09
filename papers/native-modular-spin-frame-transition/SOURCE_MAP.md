# QG-H189 — sources and exact control

## Internal sources

- [H187](../native-transverse-spin-hyperbolic-area/THEOREM.md)
  derives \(d\omega=\tfrac12S^*\Omega_{\mathbb H}\) for the supplied
  block metric and \(\Theta=-\int d\omega\) for contractible
  parallel-vector loops. H189 asks how its local connection behaves
  under optional global shape re-marking.
- [H180](../native-homogeneous-shape-constraint-gate/THEOREM.md)
  defines the marked hyperbolic shape metric and computes the
  \(SL(2,\mathbb Z)\) fundamental-domain area \(\pi/3\). Its
  shape-only spectral quotient does not supply a representation
  of modular maps on transverse physical vectors.
- [H147](../native-relational-holonomy-phase/THEOREM.md)
  fixes the parallel-vector phase sign. The identified cusp loops
  here are not contractible base disks and require a transition
  rule in addition to a connection integral.

## Prior art and boundary

The modular action on the hyperbolic plane, local frame
transitions, and holonomy in associated bundles are established
geometry. H189 derives the coefficient and transition explicitly
for H187's transverse frame and H180's chosen shape coordinates.
Valkó and Virág, “The Sine\(_\beta\) operator,”
*Inventiones Mathematicae* **209** (2017), §2.2,
<https://arxiv.org/abs/1604.04381>, gives a primary published
source for the SPD₂ determinant-one realization and
\(SL(2,\mathbb R)\) hyperbolic action. The modular fundamental
domain area and local Stokes relation are also derived in H180
and H187. There is no claim of a new modular holonomy theorem.

## Verification

The exact script checks the orthonormal frame and connection,
the generators \(T:z\mapsto z+1\) and \(S_0:z\mapsto-1/z\),
the nontrivial generator frame rotation and differential
\(d\arg z\), a nonidentity modular re-marking, the central
\(-I\) sign, two rational-height cusp phases/strip area, and
endpoint-transition cancellation under an arbitrary linear
frame gauge rotation.
These controls do not choose a physical re-marking rule,
quantize the connection, or solve full quantum gravity.
