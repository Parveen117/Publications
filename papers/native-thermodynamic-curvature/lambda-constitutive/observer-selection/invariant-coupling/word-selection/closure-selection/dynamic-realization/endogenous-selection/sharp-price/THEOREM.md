# NTO-49–51 — Sharp recognition-price transition and observable selection

20 December 2026. Continuation of [NTO-43–48](../THEOREM.md) at parent a39de107b80cace7613d39e66a1802d1d2f82726. The earlier absolute-amplitude penalty of six was sufficient, not necessary. Here we derive the exact boundary in the same model; we do not assume that nature implements this penalty.

## NTO-49 — Sharp theorem: no partial optimum under the absolute residual price

Use exactly the frozen balanced native paired Cayley catalogue, connected common controller metric, independent fresh tag per block and same-carrier event readout of NTO-46. Write k=5/8, f(u)=2[arctan(3u/4)-arctan(u/4)], g the inverse on the increasing branch, and theta=arcsin|sin Phi| in [0,pi/2] for any finite word. For positive theta the minimum resource is C(theta)=min(C1,C2) where Cn=n+kn g(theta/n)^2 with one block feasible only up to pi/3, by NTO-46; at zero the empty reference has C(0)=0. Let u*=g(pi/4), C*=2+2k u*^2, the minimum cost of perfect exchange.

Consider the same actual allowed words under the objective

    F_lambda = C_ctrl + lambda |cos Phi|, lambda >= 0.

**The exact price threshold is lambda=C*.** Below it the empty word is the unique minimum. Above it only minimum-cost perfect exchange words attain the minimum (two equal rising blocks, with both orientations if not independently fixed). At it precisely those endpoint choices tie. No positive partially recognizing word minimizes for any price. The relative normalized price, not an absolute physical energy, is determined by the stated catalogue.

Proof. We establish C(theta)>C*(1-cos theta) for 0<theta<pi/2. NTO-46 has a unique switch theta_c with 0.6722<sin²(theta_c)<0.6724, hence pi/4<theta_c<1: sin²(pi/4)=1/2 and sin(1)>5/6 by its alternating Taylor expansion. For theta<=theta_c, f'(u)<=1 implies g(theta)>=theta. The exact u* bracket gives 3<C*<13/4. Since 1-cos theta<=theta²/2,

    C1(theta)-C*(1-cos theta)
       >= 1 - (C*/2-k) theta² > 0,

because C*/2-k<1 and theta<1. For theta>=theta_c the minimizing count is two. On the rising branch u<=u*<1, f'(u)>208/425, so C2'(theta)=2k g(theta/2)/f'(g(theta/2))<M=2125/832. Set epsilon=pi/2-theta, with 0<epsilon<pi/4<4/5 (or <= pi/4 at the harmless endpoint). Integrating the derivative and using sin epsilon >= epsilon(1-epsilon²/6),

    C* - C2(theta) < M epsilon
        < C*(1-(4/5)^2/6) epsilon <= C* cos theta.

The middle strict inequality follows already from C*>3. This proves the global strict gap at every partial load, including the hard-fidelity switch. Every signed, wrapped, independently tagged word has resource at least C(theta) by the preceding theorem; no equal-phase assumption is imposed on its input.

For lambda<C*, the gap implies F_lambda(theta)>lambda for every partial theta, while F_lambda(pi/2)>=C*>lambda. At theta=0 only the empty word has zero controller charge. For lambda>C* the gap gives F_lambda(theta)>C* for every partial theta, and zero costs lambda>C*. At equality only the two endpoints tie. Thus the boundary is both necessary and sufficient; the old price six remains a conservative sufficient value. The price dependence is discontinuous in the selected load, despite smooth phase dynamics. It is an exact endpoint phase selection in this mathematical controller, not a claim of a thermodynamic phase transition.

The algebraic value is fixed by the ascending solution t(u*)=sqrt(2)-1 with t(u)=8u/(16+3u²). Equivalently u*=4(sqrt(2)-1)/(1+sqrt(1-3(sqrt(2)-1)^2)). The certificate encloses

    3.19208917436 < C* < 3.19208917438.

## NTO-50 — Inverse selection from independent interventions

The complete conservative native dynamics and the common controller form do not identify lambda or the penalty shape. Treat them as measured variables. For a hard target theta in the one/two-block common feasible region and independently measured drive coefficient k>0, replace the normalized marker charge by tau>0. The exact pairwise difference is

    C1-C2 = -tau + k [g(theta)^2-2g(theta/2)^2].

Thus a chosen one-block optimum supplies tau/k >= g(theta)^2-2g(theta/2)^2; a chosen two-block optimum supplies the reverse. A genuine tie identifies tau/k exactly. The right-hand side is strictly increasing by strict convexity of h=g² and its derivative. A bracket on a reproducible switch gives a bracket on the relative price; it cannot determine a dimensional energy scale. This is only a pairwise comparison if other word counts are not excluded by independently checked conditions.

The absolute-price theorem provides a distinct test: at a common calibrated cost ratio, sweep an independently measured reward/penalty on unresolved amplitude across C*. The model predicts a zero-to-perfect jump, not a sequence of optimal partial loads. A finite quadratic unresolved-load price instead cannot select perfection by NTO-47. At a fixed apparatus a persistent partial optimum in an absolute-price sweep refutes the conjunction of the catalogue, cost/readout and global minimization; a perfect word at finite squared-load price refutes that conjunction too. Measuring the objective/KKT conditions independently is necessary; fitting a price after observing a choice is not validation.

## NTO-51 — What is learned, and what remains open

The derived critical price equals the least controller charge to accomplish the exact event, rather than an arbitrary factor six. It comes from the native phase map and independently tagged controller metric. An observed transition could identify which normalized tradeoff applies, but reversible conservation alone cannot select the absolute penalty or the target. Changing the permitted word family, recutting, adding memory, changing marker accounting, using a different metric, or failing global optimization invalidates this prediction; those alternatives must be compared. A programmed realization is a test of the mathematical representation, not a measured natural material law. No dimensional constant, experimental discovery, universal perfect-recognition law, or priority claim follows.

## Reproduction

[Verifier](verify_sharp_price.py) · [Exact certificate](SHARP_PRICE_CERTIFICATE.json). 810 finite exact controls, symbolic quadratic-ring arithmetic and rational bounds (no floating-point decision). Tests include exact perfect exchange, root and price enclosures, proof constants and 160 finite rational words with signed steps, wrapping, cancellation, larger counts and descending-branch amplitudes; both sides of the critical price and the tie. All-real proof is above, not inferred from the finite grid.

    python3.12 -IB papers/native-thermodynamic-curvature/lambda-constitutive/observer-selection/invariant-coupling/word-selection/closure-selection/dynamic-realization/endogenous-selection/sharp-price/verify_sharp_price.py --check

SHA256 2833863ce951f9ed2fc2873f7e35d4644cca2c0b294917ca0de5a36d9c05b857. Finite model verification, not empirical certification.
