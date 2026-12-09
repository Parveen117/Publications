# Source and review map — QG-H137

| Source | Imported result | Scope condition |
| --- | --- | --- |
| [H93 exact single-polarization wave](../native-balanced-seed-exact-development/THEOREM.md) | H93.1–12 exact noncompact Einstein–Maxwell ansatz, initial momenta and positive short-time slab | H137 rechecks the coupled equations after adding the second source component |
| [H87 dynamic zero](../native-maxwell-thermo-balance/THEOREM.md) | H87.3–9 signed balance/Maxwell chart, H87.15–16 constrained seed | Vector chirality is a two-component extension in the same isotropic transverse metric |
| [H136 transverse-area memory](../native-transverse-area-memory/THEOREM.md) | Magnitude reconstruction and finite positive area response | Signed orientation remains invisible to geometry |
| [H133 signed matter lift](../native-two-current-event-lift/THEOREM.md) | Signed two-channel source recovery for one polarization | The two-polarization vector requires both signed components |
| [Torre, *The Spacetime Geometry of a Null Electromagnetic Field* (2013)](https://arxiv.org/abs/1308.2323) | Classical null electrovacuum reconstruction and duality freedom | No new priority asserted for geometrical ambiguity |
| [Hogan and Walsh, *Collision of High Frequency Plane Gravitational and Electromagnetic Waves* (2003)](https://arxiv.org/abs/gr-qc/0307076) | Primary example of null electromagnetic waves with real or complex polarization amplitude and squared magnitude in geometry | H137 is a particular exact initial-data adapter, not the discovery of arbitrary polarization |

**Focused analytic verification.** In H93's diagonal transverse metric,
both components have \(\sqrt{-g}F^{Va}=-\alpha_{a,U}\) and only
\(T_{UU}=|\boldsymbol\alpha_U|^2/(e^2Q)\). The existing H93 Ricci
formula and \(P'=-|\boldsymbol u_0|^2/(2e^2)\) give the field equation
for all x on the same positive slab. Replacing scalar squares by vector
norms in the initial ADM identities checks both constraints;
transverse null stress leaves the y/z equality consistent. For the
separated packets, expand (H137.5) pointwise: their cross term is zero
and \(\cos^2\theta+\sin^2\theta=1\), so every metric function is
angle independent, while the second packet's Maxwell two-form moves.
The \(\theta\leftrightarrow-\theta\) pair is a negative control for an
area-plus-one-signed-channel observer.

An independent focused SymPy check in Python 3.12.16 evaluated the
four-dimensional Christoffel/Ricci component for the nontrivial local
polynomial source \(\alpha_{y,U}=2U\), \(\alpha_{z,U}=3U^2\) with
\(e^2=\kappa_g=1\) and a matching \(W''=-(4U^2+9U^4)/2\). It asserted
\(R_{UU}-\kappa_gT_{UU}=0\) exactly, including both nonzero
polarizations. This focused symbolic example corroborates the written
general proof; it is not a certificate of the full solution family.

**Boundary.** These are analytic identities in a chosen classical
4D Einstein–Maxwell model and its marked torus. They give no native
dimension-selection law, quantum physical Hilbert space, quantum
constraint algebra, detector evidence or novelty claim over known
electrovacuum polarization freedom. No numerical replay is needed
for these finite-form source checks.
