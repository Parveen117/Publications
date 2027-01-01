# REP-0 — Native recognition representations

This is a finite-dimensional first stage of representation theory for the
Recognition Kernel programme. It starts with a declared lawful operator
algebra, a prepared source, a cut, an observer and a target. Its central
question is precise: **which distinctions survive every admitted ordered
history and every declared readout?**

- [Definitions, proofs and exact examples](THEOREM.md)
- [Source lineage and claim boundary](SOURCE_MAP.md)
- [Common mathematical foundation](../../MATHEMATICAL_FOUNDATION.md)

## REP-1 continuation (compositional representations)

The proposed REP-1 extension preserves REP-0 and develops its prepared ordered-history semantics into exact hierarchical quotients, port-complete substitution, return-memory compression, interface rank and the inherited Λ-tower obstruction to fixed finite exact scalar recognition.

- [REP-1 definitions and proofs](REP1_COMPOSITION.md)
- [Pinned source audit and overlap review](REP1_SOURCE_MAP.md)
- [Exact Python verifier](rep1_verify.py) and [frozen certificate](REP1_CERTIFICATE.json)

This is a proof-first admission layer for URRL, not a replacement application adapter or a demonstrated runtime speedup.

## Result

For a finite prepared representation, the smallest carrier that reproduces
all its source-to-observer and source-to-target readings has dimension equal
to the rank of its word-response Hankel matrix. Two such minimal carriers
with the same labelled responses are uniquely intertwined. If both supplied
carriers have dimension at most `n`, words through length `2n-1` suffice to
check that exact response equivalence. The theorem is proved under the
stated finite linear hypotheses, not by a numerical sample.

The two-channel EMK action needs two cut-complex state coordinates for the
declared preparation and readout: the observer sees zero after one seam swap
and one after two. An explicit two-sector operator carrier has a lawful
zero-specialization, while compression of the mixed EMK carrier has a
nonzero returning-memory defect. These calculations distinguish an exact
representation quotient from a lossy observation.

## Scope

`REP-0` adapts established minimal-realization mathematics to this declared
native carrier and its source/target/zero-reading contracts. It does not
classify all Morphic Algebra representations. A positive Hilbert realization
requires the separate hypotheses of RKF N11; physical time, probabilities,
quantum measurement, zeta functions and prime distributions are not derived
here. The older [representation-complete native seam integer](../representation-complete-native-seam-integer/README.md)
is an RH-specific source pointer and has a different claim boundary.
