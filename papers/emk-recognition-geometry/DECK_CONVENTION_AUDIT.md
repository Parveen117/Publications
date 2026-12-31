# EMK-G3 — Deck-action sign convention audit and four representation horizons

29 December 2026 (IST). Written correction note for the exact [G3 source at 7761e93a2a2b](https://github.com/Parveen117/Publications/blob/7761e93a2a2ba2e588d2a4438a1de3b2963ee294/papers/emk-recognition-geometry/certificates/emkg3_helical_sheet_memory.py) (blob a840a6827aa5853bbd8d3544ac44ac65c9ac42e5); do not rewrite any frozen source or certificate.

## Observed inconsistency

T1 defines the deck action (u,v,f)→(u+nL,v,rho^(-n)f), with rho the positive translation of phase, support and sheet labels by (alpha,beta,q). T2 defines the minus-pitch compensation (phi-alpha*u/L, sigma-beta*u/L) and verifies it under (u+L,phi+alpha,sigma+beta). This is a correct identity for that simultaneous positive shift, but not for T1's actual deck transformation. Hence the T2 wording that the minus-pitch coordinates are invariant under the T1 deck needs a convention correction.

For T1 as written the invariant choices are

    [phi+alpha*u/L] modulo Kmod,
    sigma+beta*u/L,
    k+q*u/L,

since the deck decreases the fibre by n(alpha,beta,q) while advancing u by nL. The sheet compensator is a real/rational invariant, not an integer branch label away from a chosen fundamental domain. The minus-pitch scale coordinate changes by -2 beta per positive deck step; on the actual G3 input beta=2/5 this is exactly -4/5, so the discrepancy cannot be dismissed as a phase wrapping. The lifted phase mismatch is -2 alpha (modulo Kmod it may be invisible for the actual alpha=3, Kmod=6). The source's T1 positive monodromy rho is recovered by reducing (u+L,f) via the inverse deck to (u,rho f). The T2 positive-shift calculation remains correct in its own convention. This audit does not assert that the frozen source's other blocks fail, or that a fresh replay passed.

The actual visible phase return counts are 2Z for alpha=3, Kmod=6, whereas nonzero beta=2/5 and q=2 imply full return counts {0}; after two positive circuits the visible phase returns, support increases 4/5 and sheet index by 4. Exact lift, conventional phase, and metric holonomy are separate targets.

## Written proof collection

The Recognition Kernel Framework [four representation horizons](https://github.com/Parveen117/Recognition-Kernel-Framework/tree/4f9d7d3d9dc1f808605310bd4492993035524391/calculus) are independent of individual open-problem work:
- [TH topology](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/4f9d7d3d9dc1f808605310bd4492993035524391/calculus/geometry-topology/TOPOLOGY_HORIZON.md): cut-stable topology's discrete T0 quotient and actual RST-1 two-stage information loss, reflection orbit and homology correspondence.
- [CH calculus](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/4f9d7d3d9dc1f808605310bd4492993035524391/calculus/01-recognition-seam/CALCULUS_HORIZON.md): T24 ordered finite chain rule, EMK matrix/angle derivative and distributional coordinate invariance.
- [GH geometry](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/4f9d7d3d9dc1f808605310bd4492993035524391/calculus/geometry-topology/GEOMETRY_HORIZON.md): exact intrinsic orbit distance min(d(x,y),d(x,jy)), positive-domain completeness boundary and curvature flux.
- [HH holonomy](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/4f9d7d3d9dc1f808605310bd4492993035524391/calculus/geometry-topology/HOLONOMY_HORIZON.md): branch cocycle, nonsplitting and the full deck convention proof.

The new evidence is exact written derivation from declared carriers, not a new certificate, external validation or universal geometric closure. No claim concerning individual mathematical conjectures is made.

## Executable follow-up · 30 December 2026

The [companion proof and replay](ACTUAL_DECK.md) now checks the actual T1 deck. The [historical geometry README](README.md) is pinned by downstream verifiers. Read its G3 T2 row as the simultaneous positive-shift calculation only. For the inverse-fibre action use the plus-pitch coordinates above. The [new certificate](certificates/EMKG3_ACTUAL_DECK_RESULT.json) records the −4/5 defect and 5,880 exact comparisons. The [regression tests](tests/test_emkg3_actual_deck.py) include 12 mutation controls. The original evidence remains byte-identical.
