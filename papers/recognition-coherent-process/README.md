# RCP-1 — Coherent process, analytic return and retained cut memory

**Status (9 December 2026): proved mathematical statements under the declared
models; physical interpretation open.** This note develops a precise version of
the idea that a recognition may stabilize while the raw representation keeps
changing. A finite observation is accompanied by a bound on what remains
unseen. No physical time variable, Hilbert space, or gravitational field is
introduced as a primitive.

Read the [theorem and proofs](THEOREM.md), [source map](SOURCE_MAP.md) and
[claim ledger](CLAIM_LEDGER.md). The small [exact witness](verify_exact.py)
checks source-derived rational identities; the analytic proofs do not depend on
running it. Run with Python 3.12: `python3 verify_exact.py`.

## Two source-grounded examples

1. In the four-reading clock comparison of *Clock-Relation Reconstruction*,
   a block of readings at scan setting `j` recovers the same four reciprocal
   coefficients after transport. The scalar response `chi_j` tends to zero
   along every admitted nontrivial fixed-step scan, but its rescaled decay
   recovers a leading source coefficient. The sum of all positive responses
   has a computable geometric tail and a sharper predeclared correction.
   The scan index labels
   experimental settings, not elapsed time. An entire interpolation of that
   **specified four-exponential model** gives factorial Taylor error bounds.
2. The exact rational shear loop of MR-07 has a nonzero commutator. A rotating
   representation alternates between two different matrix limits, but its
   co-moving path residual converges uniformly on compact complex sets to
   `exp(z²K)-I`. At the origin every finite loop is the identity, while its
   second response is exactly `2K`. A trace-only observer misses this oriented
   second response.

The resulting statement is a bounded **process certificate**: what was
transported, what is observed, and how large the remaining tail can be are
part of the result. It does not assert that irrationality itself creates
curvature. Here curvature comes from a noncommuting oriented loop and its
area scaling; an analytic completion represents its accumulated response.

## Boundary

The four clock-free PDFs provide a finite cut/observer model and a conditional
physical adapter. They do not establish that four successful readings force a
law at arbitrarily many physical settings. An older draft equating analyticity
with global path independence is explicitly marked uncertified in the first
PDF. This note keeps holomorphy, path response, positive realization and
physical calibration as separate obligations.
