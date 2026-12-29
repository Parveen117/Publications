# Which physical response does an internal clock measure?

A four-operation shift and phase loop on the R41 record returns the auxiliary marks. The remaining relative phase can be compared with the number of distinctions in the OCT tree. The loop takes signed response differences as input. It never looks up the event's target duration.

**Prediction.** A connected interaction that passes the stated tests on the original ports gives five times as much phase for distinction 34 as for 03. A different linear mixing of the same inputs gives equal turns, with the same endpoint and the same stationary generator. A crossed input predicts a signed return of 0 versus −4 in the declared 256-mark experiment. The two predictions separate for absolute error below two phase units. This is a proposed experiment. Material selection and physical time calibration remain open.

* [Derivation, hypotheses, failure cases and experimental test](THEOREM.md)
* [Precursor on clock composition, affine coordinates and continuum limits](count-and-phase/THEOREM.md)
* [Finite interaction results](selection.json) and [prefix and continuum results](count-and-phase/results.json)

## Reproduce from the repository root

Use CPython 3.12 with the standard library. Both programs read local source and snapshots. No external data, hardware access or network connection is needed.

```bash
python3.12 -IB papers/response-clock-selection/count-and-phase/verify.py --check
python3.12 -IB papers/response-clock-selection/verify_selection.py --check
```

Omit --check to print recomputed JSON without editing any file. Failed checks raise exceptions even under Python optimization. The paths above are also used by [the dedicated workflow](../../.github/workflows/response-clock.yml).

## Evidence map

| Test | Scope |
| --- | --- |
| [Prior comparison](count-and-phase/verify.py) | Rebuilds the five-role graph, 173 prefixes, 580 arrows, 819 diamonds and 38,304 schedules by dynamic programming. Replays rational process quadratures, two detectors, negative controls and refinement families. |
| [Interaction verifier](verify_selection.py), orbit_forms and rigid | Solves signed relations for all 100 entries under five port quarter-turns and four linked interchanges. Two free modular parameters and one order-two parameter survive. Only a scalar affects the repeated-input exponent. Removing links gives more symmetric forms. |
| finite_loops and evaluate | Computes 16,640 one-factor words on the declared input ranges covering all 256 initial marks. Checks ten-factor return examples, basis crosses, both detectors, all legal edges and the six-distance inverse. |
| Adverse controls | Includes a noncentral phase profile, ambiguous endpoint gains, disconnected controls, loss of signed phase, a physically different port mixer, an inconsistent Gram matrix and an invisible direction. |

The verifier records exponents exactly modulo 256. It never approximates a root of unity by a floating-point sine or cosine. It does not simulate all possible ten-mark joint states. The tensor-product argument and general classifications are written proofs. The two compared devices, gain choices and error bounds are mathematical inputs. No instrument readings have been supplied.
