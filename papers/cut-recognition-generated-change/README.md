# RCG-1–7 — Reproduction and review

[Written proofs](THEOREM.md) · [Exact verifier](verify.py) · [Frozen certificate](CERTIFICATE.json)

Retained least adequate recognition, marked graph/Cayley equivalence and exact rank budget. No physical activation or rate selection.

From the repository root, use Python 3.12:

```sh
python3.12 -B papers/cut-recognition-generated-change/verify.py --check
python3.12 -B -O papers/cut-recognition-generated-change/verify.py --check
````

The frozen replay contains 42,634 exact checks. The dedicated workflow compares both normal and optimized output to the committed certificate. Written proofs establish the general results; finite replay is not a formal proof assistant or experiment.
