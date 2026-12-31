# IRH-1–8 — Reproduction and review

[Written proofs](THEOREM.md) · [Exact verifier](verify.py) · [Frozen certificate](CERTIFICATE.json)

Actual absolute-energy nonterminal linear recognition and finite cave obstruction. No signed RH positivity or finite-encoding universality.

From the repository root, use Python 3.12:

```sh
python3.12 -B papers/intrinsic-recognition-horizon/verify.py --check
python3.12 -B -O papers/intrinsic-recognition-horizon/verify.py --check
````

The frozen replay contains 2,490 exact checks. The dedicated workflow compares both normal and optimized output to the committed certificate. Written proofs establish the general results; finite replay is not a formal proof assistant or experiment.
