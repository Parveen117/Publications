# Reviewed Vault LaTeX in Publications

This directory contains public, corrected scientific source selected from the
private Vault's arXiv-style LaTeX tree at commit
161f3b07bc358aa390be9769ced7b9c94ce61914 (8 December 2026 review).

**Verification here means** a source-pin comparison, an internal reading of
the stated mathematical assumptions and proofs, exact finite controls where
applicable, and a complete TeX source build. It does not mean formal
proof-assistant certification, external peer review, experimental validation,
or verification of every draft in the Vault.

## Contents

- [Clock-free recognition-seam calculus](clock_free/main.tex): a corrected
  16-file manuscript. See [its proof and build audit](clock_free/REVIEW.md)
  for the repaired proof step, explicit domain assumptions, and outstanding
  release metadata.
- [Exponential change operator](operator_exponential/main.tex): an exact
  finite-dimensional theorem for the mixed circular/seam generator. The
  completed carrier and generator-domain treatment remains in the existing
  [GE1 theorem](../../papers/generalized-euler-evolution/THEOREM.md).
- [Corrected finite recognition-Stokes identity](discrete_stokes/main.tex):
  oriented additive edge cochains with local/boundary closure separated.
- [Seam-aware normal forms](seam_confluence/main.tex): confluence on a
  terminating, locally confluent quotient under a prior ledger equivalence.
- [Vault inventory and disposition](SOURCE_AUDIT.md): all 52 arXiv-style
  LaTeX files by manuscript group, the 9 filing-package LaTeX files, and
  an itemized review of the 15-file legacy seam-calculus package.
- [Exact controls](verify_exact.py) and [source pins](SOURCE_MANIFEST.json).

From this directory run:

    python3.12 -B verify_exact.py

Build each manuscript from its own directory with a standard TeX Live
installation:

    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

The review host compiled the corrected clock-free source to a 27-page DVI
with no undefined references or citations. It lacked the system font map
needed to emit a PDF in that host. A fresh PDF build and rendered-page
inspection remain publication release gates.

The 16-file manuscript and three single-file corrected extracts make 19
LaTeX files in this review packet. The original private files remain at
their pinned Vault commit. The public files are reviewed derivatives; the
changes are itemized in the audit.
