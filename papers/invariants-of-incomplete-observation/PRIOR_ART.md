# What does the incomplete-observation experiment add?

**Literature and method comparison, 22 December 2026.** [Theorems and assumptions](THEOREM.md) · [Exact comparison](certificate.json)

The most specific contribution to evaluate is **IO-4**, the worst-case maximum depth of any balanced two-axis scalar query, including adaptive changes of angle or word. **IO-6** states exactly what finite native refinement can retain in the limit. The three-reading statistic alone has elementary conventional equivalents. Priority remains unestablished.

## 1. An independent calculation from the same observations

For an even sequence with F₀ = 0 form Cₙ = Fₙ₊₁ − 2Fₙ + Fₙ₋₁. In the stated model Fₙ = g E[(1−cos(nψ))/2]. The cosine addition formula gives

    Cₙ = 2g E[x cos(nψ)],       C₀ = 2F₁,       x = (1−cos ψ)/2.

Normalize by C₀ > 0. In the probability law tilted by x, let z = cos ψ. Then

    m = E_tilt z = C₁/C₀,          q = E_tilt z² = (1 + C₂/C₀)/2.
    (q − m²)/(1 − m)² = [F₁F₃ − (F₂−F₁)²]/(4F₁−F₂)².

This is an identity of rational functions for all readings with nonzero denominators, including perturbed readings. Identical arithmetic targets have identical input sensitivity. Floating-point implementations may still round differently.

For r responses set Gᵢⱼ = (C_{i+j}+C_{|i−j|})/2 for 0 ≤ i,j < r. This is the weighted Gram matrix of cos(iψ) = Tᵢ(1−2x). Those polynomials form a triangular change of basis from the monomials of IO-3 with nonzero diagonal. Thus G and the shifted Hankel matrix have the same exact rank by congruence. Both consume F₁ through F_{2r−1}. [invariants.py](invariants.py) computes the two transforms separately.

### Same-data comparisons

| Question | Conventional analysis | Result under this protocol |
|---|---|---|
| Is the one-strength prediction falsified? | Fit a single cosine response with unknown amplitude using two points. Predict F₃ = (F₂−F₁)²/F₁. | Same third observation and residual. D removes common angle dependence under the model. |
| Are at least r strengths visible? | Cosine Gram test above, or a shifted moment Hankel matrix. | Equal maximum depth and identical exact rank. No shot or complexity advantage shown. |
| How are individual strengths and weights recovered? | Prony, ESPRIT or quadrature can estimate spectral locations and masses given adequate information. | Our basic decision gives a threshold only. Without t or a calibration operation even x does not give an absolute K. |
| What does sweeping individual leg angles reveal? | Single commutator scans measure gM₁ times a known or unknown angular factor. | More settings alone never separate the two example models. Coherent full-loop powers supply higher moments at the cost of longer sequences. |
| Can calibration help? | Known gain gives the zeroth moment. | With silent mass excluded it saves one full pass. An invisible component removes that worst-case saving. |
| Which method is better with noise? | Cosine bases can avoid the scaling of very small monomial moments. Standard spectral methods can use many more noisy readings. | No universal stability advantage. IO-5 gives only a sufficient three-pass bound. Collecting deeper powers also increases control and loss exposure. |

The [certificate](certificate.json) checks 210 exact equalities of D and 630 matched determinant decisions. These are structured, noiseless checks across related examples. They do not constitute independent trials. The checks compare with an algebraic cosine estimator, not a benchmark of full Prony implementations or experimental accuracy.

## 2. Prior art and attribution by claim

| Result used | Closest source and its role | Assessment |
|---|---|---|
| Rotation algebra, loop and orientation | [NAC-1 §4](../native-angular-calibration/THEOREM.md), [QG-R2 F2](../native-loop-concentration/THEOREM.md), [Goldman, Trace Coordinates](https://arxiv.org/abs/0901.1404) | Established input inside the programme and classic trace algebra. The present mixture target forgets orientation. |
| Chebyshev powers and cosine moments | [NIST DLMF §18.5(i)](https://dlmf.nist.gov/18.5), [Derevianko, Plonka & Razavi, §2](https://doi.org/10.1007/s11075-022-01432-6) | Classical identities and structured cosine matrices. Their reconstruction setting and grid differ. The matched comparator above is derived directly for our integer echoes. |
| Nonnegative three-pass residual | [Klamkin & Meir, Ptolemy's inequality](https://msp.org/pjm/1982/101-2/pjm-v101-n2-p08-p.pdf), [Swan, Ptolemy's theorem and converse](https://math.uchicago.edu/~swan/expo/Ptolemy.pdf) | Classical distance geometry. IO-1 gives the explicit chord embedding, including coincident degeneracies. |
| Normalized spread | [Grainger, Some Useful Formulae, §1.3 and Table 1](https://eodg.atm.ox.ac.uk/user/grainger/research/aerosols.pdf), [Mailer, Clegg & Pusey](https://arxiv.org/abs/1504.06502) | Normalized variance is familiar in scattering. Grainger's area-weighted M₂M₄/M₃²−1 is shifted by one order relative to the K-weighted ratio here. |
| Finite support and moment matching | [Berg & Szwarc](https://arxiv.org/abs/1405.7267), [Wu & Yang, Gauss quadrature discussion](https://arxiv.org/abs/1807.07237), [ILC-1 T1–T3](../native-infinite-layer-cut/THEOREM.md) | Classical positive moment theory. With unknown gain, the tilted law has moments S_{j+1}/S₁. Matching its first 2r−3 moments by r−1 nodes already explains why the 2r−1 echo threshold is natural. |
| Traces of two-generator words | [Goldman](https://arxiv.org/abs/0901.1404), [Kapovich, On quantitative aspects of trace polynomials](https://arxiv.org/abs/2605.25265) | Polynomial dependence has deep precedents. IO-4 derives the needed degree bound directly and applies sign pairing and balance to the observation cost. |
| Repeated operations and self-calibration | [Helsen, Battistel & Terhal](https://arxiv.org/abs/1904.00177), [Brańczyk et al.](https://arxiv.org/abs/1112.4492), [Yang et al.](https://arxiv.org/abs/1906.03369) | Repeated-gate spectra, incomplete calibration and optical noncommuting transport all have precedents. The respective readouts and unknowns differ. None of these sources validates the hypothetical apparatus here. |

## 3. Priority and practical value

Searches covered scalar SU(2) commutators, trace-polynomial degree, repeated Wilson loops, cosine sums, echo spectroscopy, normalized moment ratios, finite support, quadrature and incomplete rotation calibration. The closest references establish the building blocks. This was a targeted literature search, not an exhaustive bibliography or a patent novelty determination.

The strongest defensible claim is the following combination within the stated experiment.

1. **A design limit.** Sign-pairing the components of any L-block balanced word reduces its response to a polynomial of degree at most floor(L/4) in K with no constant. An explicit positive pair of ensembles then defeats every shorter adaptive protocol. Full-loop powers attain the resulting bound. The same proof separates gain ambiguity from silent mass.
2. **A native interpretation.** On a fixed finite-content domain the moment test survives common refinement. In the tail completion, a deficient rank is equivalent to approximation by a fixed alphabet with fewer than r positive values. This needs no general native σ-additivity claim.
3. **A falsifiable comparison.** With readings 16 and 54 the single-strength prediction is 90.25. A third reading of 91 would reject it under IO-5's error assumption. Both conventional estimators and the proposed invariant see the same violation.

A shorter protocol using extra observables, a calibrated reference or a restricted orientation family would change the assumptions. A shorter correct protocol inside the stated class would directly challenge IO-4. Until the optical controls are performed, the demonstrated advantage over one-traversal sweeps is access to information, not improved laboratory accuracy, speed or energy efficiency.
