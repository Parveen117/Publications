# Nyquist–Onsager matrix audit

[Research paper and written proofs](THEOREM.md) · [Vault manuscript correction audit](VAULT_AUDIT.md) · [source and claim map](SOURCE_MAP.md) · [finite certificate](CERTIFICATE.json).

This paper separates a sample-count diagnostic, a real response-matrix skew diagnostic and a cyclic sample-matrix commutator. It proves that the proposed normalized commutator is fixed by sample count for nonzero signals, so a signal-sensitive physical curvature interpretation is open. It tests the original Vault winding and differential-form assertions with exact counterexamples. It preserves the already established finite Onsager split and states the missing physical and sampling assumptions.

Reproduce the selected exact rational/Gaussian-integer controls with Python 3.12:

    python3.12 papers/nyquist-onsager-matrix-audit/verify.py --check

The certificate is COMPUTATIONALLY_CALIBRATED for its listed examples. Written algebraic statements have their own proofs; this is neither experimental validation nor a formal-assistant proof of physical unification.
