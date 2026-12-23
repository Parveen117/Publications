# Invariants of incomplete observation

**Can two different systems give the same readings even if we can change the rotation angles at will?** Yes. Here is a case where the third traversal of the same loop is decisive.

| Blank-subtracted signal | One visible strength | Two visible strengths |
|---|---:|---:|
| First traversal | 16 | 16 |
| Second | 54 | 54 |
| Third | 90.25 | 91 |
| Dimensionless dispersion D | 0 | 0.12 |

These values are exact predictions under a two-mode model. The two explanations have different unknown gains. Their one- and two-traversal observations agree at **every** common angle setting. The first two readings predict 90.25 for a single visible response. A third reading of 91, with error bounded by 0.04 on each reading, excludes that explanation under the specified assumptions.

[Theorems IO-1–IO-6](THEOREM.md) · [Prior art and matched conventional methods](PRIOR_ART.md) · [Certificate](certificate.json) · [Native measure theory](../../MEASURE_THEORY.md)

## How much error can hide a third strength?

The [IO-5 bounded-error addendum](IO5_NOISE.md) gives a test for any finite rank threshold. For the synthetic report **(1/2, 5/6, 1/2, 1/2, 1/2)**, every compatible mixture needs at least three positive strengths when the absolute error bound on each echo is strictly below **(√201 − 14)/30 ≈ 0.005914896**. At equality an explicit two-strength mixture fits. This sharp boundary assumes unknown common gain or unit gain with a silent population allowed. It applies to this report. For planning with equal uncertainty on either hypothesis, the guaranteed separation budget is half as large.

The addendum shows when a single error pattern settles the full matrix test, how a shared blank can imitate extra responses, and where a classical two-node fit fails. [Exact checks](io5_certificate.json) · [Example input](io5_example.json) · [Python verifier](verify_io5_noise.py). Optical validation remains open.

## Which measurement is necessary?

A block is a rotation about either of two fixed axes. The basic loop goes around a commutator with four blocks. Each reading is a scalar mean trace defect. The experiment may change the angles and order and may choose later settings adaptively. Each allowed word balances both axes separately. The target counts distinct positive squared sines of the axis angle, so several components may still look identical.

| Target | Unknown gain or possible silent component | Known gain without silent mass |
|---|---:|---:|
| At least 2 strengths | 3 passes, 12 blocks | 2 passes, 8 blocks |
| At least 3 | 5 passes, 20 blocks | 4 passes, 16 blocks |
| At least 4 | 7 passes, 28 blocks | 6 passes, 24 blocks |
| At least r, r ≥ 2 | 2r−1 passes, 8r−4 blocks | 2r−2 passes, 8r−8 blocks |

These are sharp bounds on the deepest single query in the worst case. They are not total shot counts. IO-4 gives explicit indistinguishable ensembles for all shorter balanced queries and a sequence attaining the bound. IO-6 gives a rank criterion for completed native simple functions. The [matched cosine analysis](PRIOR_ART.md) recovers exactly the same information from the same data. This packet establishes no advantage in precision, speed or energy use over that analysis. Independent priority review and physical replication remain open.

## Reproduce the checks

From the repository root, use a clean Python 3.12 environment.

```sh
cd papers/invariants-of-incomplete-observation
python3.12 -IB verify.py
python3.12 -IB check_content.py
python3.12 -IB verify_io5_noise.py
python3.12 -IB io5_noise.py io5_example.json
```

The default recheck needs only the standard library. It compares the computed results and executable hashes with the stored certificate. For the full SU(2) matrix and symbolic replay, use a virtual environment with SymPy 1.14.0.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install sympy==1.14.0
python -IB verify.py --matrices
```

The noise addendum runs 1,107 separate checks. The original full check includes 5,264 standard-library checks, 228 additional symbolic and matrix equalities and two expected blind-setting rejections. To generate a new copy use `python -IB verify.py --matrices --write /tmp/new-loop-certificate.json` with a fresh output path. A pass means the finite checks agree. The [general proofs](THEOREM.md) are written arguments.

| File | What to inspect |
|---|---|
| [invariants.py](invariants.py) | Exact cosine and power-moment estimators, sharp witness pairs, conditional error check |
| [check_words.py](check_words.py) | Independent expansion in the I,A,B,AB basis for 103 balanced words |
| [check_content.py](check_content.py) | Common refinements, scalar correction and failure of continuity at a blind limit |
| [verify.py](verify.py) | Comparison from r = 2 through 8 across three calibration regimes and five angle factors |
| [verify_su2.py](verify_su2.py) | Explicit SU(2) matrices, rotation and rank controls, detector drift |

A useful independent report includes the revision, Python and SymPy versions, command, first failed equality or verified result, and any change to the observation assumptions. A laboratory test should also report the blank, gain stability, actual rotation sequence and raw readings. See [the experiment](THEOREM.md#8-a-discriminating-experiment).
