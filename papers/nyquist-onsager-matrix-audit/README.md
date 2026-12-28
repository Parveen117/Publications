# Nyquist–Onsager matrix audit

[Research paper and written proofs](THEOREM.md) · [shift variation and reconstruction companion](SIGNAL_VARIATION.md) · [Vault manuscript correction audit](VAULT_AUDIT.md) · [source and claim map](SOURCE_MAP.md) · [original finite certificate](CERTIFICATE.json) · [variation certificate](VARIATION_CERTIFICATE.json).

This paper separates a sample-count diagnostic, a real response-matrix skew diagnostic and a cyclic sample-matrix commutator. It proves that the proposed normalized commutator is fixed by sample count for nonzero signals, so a signal-sensitive physical curvature interpretation is open. It tests the original Vault winding and differential-form assertions with exact counterexamples. It preserves the already established finite Onsager split and states the missing physical and sampling assumptions.

The companion replaces the root-of-unity diagonal in the normalized commutator with the cyclic shift. Its squared score is the exact cycle-graph variation energy of the samples. It proves spectral and frame properties, periodic refinement under stated regularity, a finite sample reconstruction condition with additional indexed quadratures, and exact aliasing and all-lag ambiguity controls. Typed EMK edge transport and a *conditional* Onsager readout are kept separate from physical curvature and reciprocity.

Reproduce the selected exact rational/Gaussian-integer controls with Python 3.12:

    python3.12 papers/nyquist-onsager-matrix-audit/verify.py --check
    python3.12 papers/nyquist-onsager-matrix-audit/verify_variation.py --check

Both certificates are COMPUTATIONALLY_CALIBRATED for their listed examples. Written algebraic statements have their own proofs; this is neither experimental validation nor a formal-assistant proof of physical unification.
