# QG-H259–H273 · Winding, effective inertia and quantum shape

17 December 2026 · Written derivations and Python certificates · Marked periodic sectors

[Replay and prediction checks](VERIFICATION.md) · [H261 field test](H261.md) · [H262 quantum shape](H262.md)

[H273 · Uncertain comparisons and the tidal sign](H273.md) includes endpoint half-trace, adjacent-reading and area-spacing errors in one finite certificate. A direct target bound retains both H271 signs at an adjacent-error budget where the reference reconstruction test withholds them. Near-degenerate examples include both resolvable and provably ambiguous records. [Exact reader](uncertain_observer.py) · [Example](example_uncertain_observer.json) · [Certificate](H273.json).

[H272 · Observation as a map of relations](H272.md) shows how to read midpoint memory after changes of reference. For a physically turning path the sum of two comparisons corrects the magnitude inferred from their difference. [Certificate](H272.json).

### What must the mirror remember?

[H270](H270.md) gives two histories that agree at both ends of a comparison. They arrive at the same mirror with opposite tidal signs. In this coherent diagonal sector the next inertia ratios are about 0.2643 and 0.4131 in the worked example. One intermediate comparison selects the branch. [H271](H271.md) shows why the magnitude matters when mixed sources are admitted. [Exact pair](H270.json) · [Mixed witnesses](H271.json).

[H267](H267.md) bounds how far BC can turn from AB. [H268](H268.md) uses three cuts to enclose a dimensionless source invariant. [H269](H269.md) tests whether opposite windings can be distinguished after reflection. [Try the rounded example](example_triangle.json) with [the reader](gap_readout.py).

### Earlier comparisons

**[H266 · Śūnya as mirror](H266.md)** tests whether equal readings determine inertia and gravity. Three vacuum solutions distinguish the signs of tidal acceleration. [Certificate](H266.json).

**[H264 · What survives a change of diagonal?](H264.md)** Matching readings can arise from a shared classical bit. Two independent copies allow a stronger test using local exchange signs. It needs stable relative alignment. [Count protocol](swap_readout.py) · [Certificate](H264.json).

**[H265 · No chosen circle origin](H265.md)** retains the sine and cosine amplitudes, then projects onto zero circle momentum. For this two-mode vacuum, the probability of one neutral pair at area 11/10 lies between 1.270% and 1.507%. The two-copy double-minus probability lies between 1.253% and 1.592%. The marked and neutral models use different vacua. [Certificate](H265.json).

**[H263 · Evolution and a joint test](H263.md)** supplies the positive-area evolution used in H262 and narrows its probability interval to 0.669%–0.739%. Joint fidelity with a specified target exceeds 0.577. Separable mixtures cannot exceed 0.5 for these operators. [Python verifier](verify_evolution.py) · [Exact record](H263.json).

**Evidence status.** The H259–H272 baseline reports fourteen Python verifiers, 69 exact groups and 78 rejection controls, including 40 bounded circumference comparisons. H273 adds eight groups and fifteen rejection controls; its source-pin checks reuse the inherited witnesses without regenerating them. The H273 run does not claim a fresh replay of the baseline. No laboratory data are used. H259–H260 are the nine-page paper. H261 and H262 are separate extensions with distinct preparations.

[Read the nine-page paper](winding.pdf) · [LaTeX](winding.tex) · [Equations and sources](SOURCE_MAP.md) · [Research direction](../../QUANTUM_GRAVITY_DIRECTION.md)

**Can a relation keep its identity while the mass an observer measures changes?** Take a massless ray on a spacetime with one periodic direction. A reduced observer keeps the momentum $\ell$ around the circle and sees an effective inertia $m_\ell$. Write $\mathcal C=2\pi a$ for the proper circumference. Then

$$
m_\ell=\frac{|\ell|}{a},\qquad
\boxed{m_\ell\,\mathcal C=2\pi|\ell|}.
$$

The mass varies as the circle expands. The product survives. The source has its own integer winding $\nu$, which can change how the circle grows. The two labels can be varied separately.

## A test that joins the source to the probe

Start with [H258](../native-generalized-euler-return/README.md). Prepare the same nonzero winding, initial geometry, initial geometric rates and initial matter energy in two ways. The first uses a single classical field. The second quantizes a specific pair of Maxwell amplitudes and lets their symmetrically ordered second moments source a classical metric. The calculation uses a normalized transverse cell, an effective action unit $h>0$ and no vacuum subtraction.

Write $A$ for the normalized intensity that enters the focusing equation and $E$ for the complex source of transverse shear. The quantity

$$
\Delta^2=A^2-|E|^2
$$

is conserved in both evolutions. A single classical field gives zero. The chosen quantum prescription requires $\Delta^2\ge(h\nu/\pi)^2$. At equal intensity the maximum shear is therefore smaller. With $A(1)=1$ a centered squeezed state attains the bound whenever $0<h|\nu|/\pi\le1$.

At the same marked area $r=1+x$ with $0<x\le1/(2|\nu|)$, the paper proves

$$
\frac{\Delta^2x^4}{576(1+x)^2}
\le \log\frac{\mathcal C_q}{\mathcal C_c}
= \log\frac{m_{\ell,c}}{m_{\ell,q}}
\le \frac{\Delta^2x^4}{144}.
$$

Here $q,c$ denote the second and first preparations. The mass comparison uses the same nonzero $|\ell|$ in both. The first three area derivatives of the circumference agree initially. **The circumference difference first appears at fourth order.** Page 8 gives the finite bound and its resolution requirement. Equal area need not mean equal elapsed proper time.

A classical ensemble with the same second moments on a common mean metric can reproduce this response. The test distinguishes a single coherent classical configuration from one with a positive determinant. The geometry alone cannot certify that the state was quantum.

## Where to check the derivations

| Pages | Result | Decisive check |
| --- | --- | --- |
| 1–2 | H259-T1–T2 | On the regular homogeneous transverse sector, periodicity forces opposite integer phases. Three circumference readings distinguish zero from nonzero winding in the classical preparation. |
| 3 | H259-T3 | A necessary and sufficient trace test recovers the magnitude of the integer. Conjugation hides its sign. |
| 4 | H260-T1 | Energy per marked transverse cell decays. Its product with proper time tends to $2\pi$ for nonzero classical winding and to zero for zero winding in these units. |
| 5–6 | H260-T2–T3 | The reduced Maxwell pair has instantaneous level spacing $h|\nu|/a$. Quantum uncertainty prevents simultaneous matching of the single-field focusing and shear sources. |
| 7–8 | H260-T4–T5 | The moment equations close, preserve the determinant and admit a changed metric. A finite interval comparison controls the sign and size of the effect. |
| 9 | H260-T6 | The reduced particle action, dispersion and projected force agree. The scalar wave check tracks the same circle scale. |

## Two further tests

[H261](H261.md) changes the source state while retaining the same mean geometry as a classical Gaussian ensemble. For a particular excited preparation, four quadrature settings give $W=1-2/e-3/e^2<-1/8$. Every common positive distribution with the stated projection rule gives $W\ge0$. This test needs direct access to the source. The squeezed Gaussian example in H260 does not yield the violation.

[H262](H262.md) promotes the transverse shape to a quantum variable with an external area clock. Starting from a specified radial packet and a reference vacuum, the probability of occupation two lies strictly between $1/500$ and $1/64$ at area $11/10$ under the stated Hamiltonian and evolution assumptions. [H263](H263.md) resolves the evolution assumption for a specific form closure. This model uses a marked phase and leaves the full spatial constraints open.

## Controls and open questions

- A probe with $\ell=0$ stays null in the reduced metric even for a wound source. A probe with $\ell\ne0$ has effective inertia even with zero source winding.
- The three-reading classifier at $r=4,5,6$ assumes the classical H258 initialization. The two-preparation comparison on page 8 has a different interval and tests a different distinction.
- A compact direction, the metric identification and field dynamics are inputs. The integer, action scale, operator ordering and choice of reduced quantum sector require physical justification. H259–H261 use classical geometry. H262–H265 quantize the transverse shape in specified sectors.
- Next, derive coherent local swaps with constrained operations, bound relative phase drift and test stability under additional modes and stress subtraction.

These are analytical model results. No laboratory data, universal rest-mass law or full quantum-gravity solution is claimed.
