# Native phase recognition (NPR-1–8)

**Result:** the existing two native absolute cut labels determine the full cyclic
conjugacy-preserving phase algebra, up to seed-preserving isometry. The
cleared skew generator has square `-D(X,Y)`. Finite phase recognition has
the exact rank of the D-weighted joint Gram matrix. Equal consecutive
exact ranks certify completion of the phase sector, not completion of
the infinite even sector. The inherited actual high-mode estimates give
trace-class coupling; a small norm is not an exact zero proof.

- [Theorem and exact proofs](THEOREM.md)
- [Dependency-free verifier](verify.py)
- [Frozen JSON certificate](CERTIFICATE.json)

From the repository root (Python 3.12):

```sh
python3.12 -B papers/native-phase-recognition/verify.py --check
python3.12 -B -O papers/native-phase-recognition/verify.py --check
```

Both replays must match the frozen certificate byte for byte. The checks
cover synthetic positive orbit distributions, exact rational weighted
matrix and graph identities, phase rank completion, and inherited
actual-source bound arithmetic. They do not evaluate the actual joint
moments, independently verify the analytic antecedents, or settle RH.
No new constitutive or physical premise is used.
