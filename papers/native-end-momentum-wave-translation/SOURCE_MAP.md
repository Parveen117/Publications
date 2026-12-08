# Source and verification map — QG-H101

| Source | Imported input | Boundary |
| --- | --- | --- |
| [H87-T4](../native-maxwell-thermo-balance/THEOREM.md) | \(P(x)=P_0-\int u^2/(2e^2)\), \(P_+-P_-=-\mathcal I/2\) | Noncompact momentum ends and selected flat initial coframe |
| [H93](../native-balanced-seed-exact-development/THEOREM.md) | Exact \(W,Z,Q,E\) solution and uniform positive slab | H101 rewrites the same solution in \(t,x\), not a new field equation |
| [H100](../native-balanced-family-symplectic-pullback/THEOREM.md) | Initial family two-form and fixed-end flux control | H101 extends bulk flux argument to moving ends |
| [H94](../native-balanced-seed-end-response/THEOREM.md), [H96](../native-balanced-wave-variance-gate/THEOREM.md) | Exact finite-time end response and profile blindness | Position blindness applies to all two-end time derivatives in this family |
| [H99](../native-quantum-edge-shift/THEOREM.md) | Regulated edge graph and shift algebra | Relative shift commutator matches, independent edge phase still declared |
| [Lee and Wald, *Local symmetries and constraints*](https://doi.org/10.1063/1.528801) | Primary on-shell symplectic-current framework | No added boundary action or claim of a complete covariant phase space |

**Independent checks.** Changing variables
in H93's W difference gives
\(Q=1-\kappa_g\int_{x-t}^{x+t}P(s)ds\);
the W' ratio gives
\(E=P(x+t)/(P(x-t)\sqrt Q)\).
Each tail depends on one number \(P_\pm\)
so its antisymmetric bulk current flux
vanishes even if that number varies.
The full two-form therefore equals
H100's initial chiral pullback over
the common positive short-time slab.
The derived end momentum
\(P_+=P_0-\mathcal I/2\) generates
\(\{\alpha,P_+\}=\alpha'/2\),
matching H99's dressed-mode
commutator after chosen quantization.
Translated compact sources have
identical end histories at every
finite time in the common patch.

**Numerical cross-check, not proof.**
For two independent smooth compact
profile variations, and separately
for a profile/\(P_0\) pair, direct
evaluation of H93's ADM momenta
and the full canonical two-form
at \(t=0\) and \(t=0.08\)
agreed to about \(4\times10^{-9}\)
and \(3\times10^{-10}\), respectively,
in a finite-grid check. The analytic
tail and symplectic-current argument
is the actual claim.

**Open.** Added boundary/corner action,
edge conjugate, local quantum
constraints, physical observer,
positive coframe and native
identification.
