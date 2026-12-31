# JCR-1–8 — Reproduction and review

[Written proofs](THEOREM.md) · [Exact verifier](verify.py) · [Frozen certificate](CERTIFICATE.json)

Joint absolute-cut conjugate-source recovery and exact weighted phase residue. The actual nine mixed moments and RH equality remain unevaluated.

From the repository root, use Python 3.12:

```sh
python3.12 -B papers/joint-cut-recognition/verify.py --check
python3.12 -B -O papers/joint-cut-recognition/verify.py --check
````

The frozen replay contains 522 exact checks. The dedicated workflow compares both normal and optimized output to the committed certificate. Written proofs establish the general results; finite replay is not a formal proof assistant or experiment.
