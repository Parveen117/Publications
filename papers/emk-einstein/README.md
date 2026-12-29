# Einstein field equations in EMK geometry, algebra and calculus

**EFE-1 through EFE-7 · 23 December 2026 · Mathematical development and exact checks**

Can two models agree on the 45° seam but predict opposite changes in curvature as one moves away? **Yes.** For one exact example the first model gives $K_S''(0)=+1/16$ and the second gives $-1/16$. Both give $K_S(0)=-1/8$. The distinction is measurable in principle using lengths at a second distance, without estimating four derivatives.

The first model interprets the tagged response metric of [R12](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/OBSERVER_METRIC_FOUNDATION_R12.md) as a transverse physical metric. The second solves Einstein's equations in a direct product with two oppositely winding scalar fields of constant kinetic coefficient. **The choice of source matters.** A field-dependent coefficient gives an exact Einstein solution with the first profile too. No astronomical or optical data entered this comparison.

[Read the separation proof and countermodel](STRANDS.md) · [Inspect the exact checks](certificate.json) · [Trace the prior work](SOURCES.md)

## The seven questions

| Stage | Result | Limit of the reverse map |
|---|---|---|
| [EFE-1 · Algebra](TRANSLATION.md) | A trace and commutator equation carries the full ten-component gravitational balance and preserves a nonzero residual. | A Lorentzian coframe is chosen up to gauge. Pure algebra alone does not select the action. |
| [EFE-2 · Geometry](TRANSLATION.md) | The EMK master curvature, response tensor $Q_Y$, seam metric and spacetime curvature have distinct maps. | The invariant $\chi$ loses orientation. A second derivative leaves higher derivatives free. |
| [EFE-3 · Calculus](CALCULUS.md) | First-order arrows recover differentiation with a smooth extension. Lengths and lifted slopes at $n$ levels determine seam curvature for the stated degree bound $d\le 2n$. | An explicit polynomial at $2n+1$ changes curvature without changing those readings. |
| [EFE-4 · Conservation](TRANSLATION.md) | The projected Bianchi identity retains a mixed term. Nine independent null contractions leave one scalar invisible. A timelike observation closes the algebraic test. | Conservation alone does not imply the field equation. Calibrated scalar access is assumed. |
| [EFE-5 · Solutions](SOLUTIONS.md) | Schwarzschild, [Kerr and Kerr–Newman](KERR.md), FLRW and exact plane waves return through the frame representations. | Metric observations lose the charge sign. The Ricci trace can miss both matter and tidal curvature. |
| [EFE-6 · Double helix](STRANDS.md) | Paired inverse returns can agree on the phase and disagree on sheet number. True tangent descent excludes feedback from the kernel. | A physical winding stress requires an extra law. |
| [EFE-7 · Decision](STRANDS.md) | The constant and variable kinetic models, and a separate metric $R+\alpha R^2$ correction with cosmological term, have distinct consistency tests. | The physical matter law, geometry family and coupling scales require independent determination. |

## What the translation says

Let $E_i$ be the vector-grade EMK coframe, $F_{ij}$ the Lorentz spin curvature, $\tau$ the normalized real trace and $\mathcal T_j=E^nT_{nj}$. Put $g_{ij}=\tau(E_i E_j)$ and $\mathcal R=g^{nj}\tau(E^i[F_{ij},E_n])$. Then on the torsion-free metric branch,

$$
\boxed{E^n\tau(E^i[F_{ij},E_n])+
(\Lambda-\mathcal R/2)E_j=\kappa\mathcal T_j .}
$$

Pairing with $E_m$ gives the original Einstein equation. This result uses the earlier [NP-1 and MG construction](../ugd-kahler-propagation/NATIVE_METRIC_DYNAMICS.md) and [R10 descent](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_CURVATURE_DESCENT_R10.md). The bridge works in both directions on the declared sector. The underlying field equations still require source equations, initial data and appropriate boundary conditions. No primitive selection of four dimensions, signature, Newton's constant or the cosmological constant is claimed.

## Reproduce

From the repository root in a Python 3.12 environment with SymPy 1.14.0 installed, run

```sh
python3.12 -IB papers/emk-einstein/verify.py
```

The replay is offline. It recomputes the identities and compares against a stored record including SHA-256 digests of the local texts, source list and executables with normalized line endings. Use the optional `--write` argument with a fresh output path for a separate comparison file. Independent source revisions are listed in [sources.json](sources.json). Upstream files are not downloaded or executed by this command.

| Module | Checks | Scope |
|---|---:|---|
| [algebra.py](algebra.py) | 440 | NP-1 traces, inverse lift, full residual, variation rank, mixed curvature, Bianchi projection and scaled null probes |
| [calculus.py](calculus.py) | 95 | Signed transport, mixed jets, polynomial inversion, angle ambiguity and error bounds |
| [geometry.py](geometry.py) | 75 | Symbolic product, spherical, FLRW and Brinkmann geometries, each with six curvature matrix comparisons |
| [kerr.py](kerr.py) | 351 | Exact rational-function Kerr–Newman family, two curvature routes, Maxwell and adverse controls |
| [helix.py](helix.py) | 110 | Response tensor, inverse strands, G3 returns, stress variation, reconstruction, finite gap and modified-action residual |
| **Total** | **1,071** | Aggregate of predicates, some testing a whole matrix and some a single entry |

The proof of the finite-distance comparison uses a differential inequality. The executable checks its algebraic ingredients and the rational example. A symbolic replay does not replace the proof or an experiment.
