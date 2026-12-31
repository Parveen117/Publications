# ORDC-1–8 — Reproduction and review

[Written proofs](THEOREM.md) · [Exact verifier](verify.py) · [Frozen certificate](CERTIFICATE.json)

Actual absolute-response boundary coupling and same-source apparent repetition. No biological memory or physical law.

From the repository root, use Python 3.12:

```sh
python3.12 -B papers/observer-response-distinction/verify.py --check
python3.12 -B -O papers/observer-response-distinction/verify.py --check
````

The frozen replay contains 1,370 exact checks. The dedicated workflow compares both normal and optimized output to the committed certificate. Written proofs establish the general results; finite replay is not a formal proof assistant or experiment.
