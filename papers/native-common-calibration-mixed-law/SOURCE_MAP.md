# H254 sources and checks

The earlier results were checked at [Publications at 55fcb57](https://github.com/Parveen117/Publications/tree/55fcb57c0c7efe7d0017bb24252841bf79495fe3).

- [H199, sections 1–3](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md) specifies the target Gram, potential and base equations. Its choice of frame for the cut lift is separate.
- [H215](../native-area-weighted-cut-action/THEOREM.md) derives the same bulk equations under an action and a determinant prescription. Its equation (H215.8) is the physical comparison for the focusing rule here. H254 instead classifies local rates by consistency of one shared calibration.
- [H201](../native-interaction-sector-selector-gap/THEOREM.md) locates the independent initial-field choice. [H207](../native-area-return-shape-obstruction/THEOREM.md) gives a rectangle test of the area and a limitation of area-only selection.
- G. A. Alekseev and J. B. Griffiths, [Collision of plane gravitational and electromagnetic waves in a Minkowski background](https://arxiv.org/abs/gr-qc/0410047), sections 2 and 4, gives background on the classical characteristic system and the relation between dynamical and constraint equations. H254 makes no claim of first deriving that physical system. The comparison uses the conventions of H199 and H215.

Run `python3.12 -B papers/native-common-calibration-mixed-law/verify_exact.py`
with SymPy. The [checker](verify_exact.py) tests the allowed bilinear
dimensions using an exact rotation, normalization of the single-line
cost, the three-cut expansion, the free second derivatives, ranks eight and twelve before and
after closure of the extra pair, two alternative families and the
Gram and field equations in a crossing frame with arbitrary frame
rates. The extension to smooth covariant laws uses the written proof.
