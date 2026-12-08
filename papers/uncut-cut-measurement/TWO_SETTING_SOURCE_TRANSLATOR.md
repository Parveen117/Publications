# Two-setting source translator without an absolute phase reference

**Exploratory development — 7 December 2026.** Written exact argument and
countermodel comparison. This continues [GP-1/GP-2](GRAVITY_PHASE_TRANSLATOR.md)
and [QB-1](QUANTUM_CLASSICAL_BRIDGE.md); it is separate from the manuscript,
source-bound certificates and any claim of physical validation.

## The idea in ordinary language

Two different source networks can cast precisely the same quantum shadow at
one setting, even if we repeat that setting indefinitely. Change the *setting*
in a calibrated way, and the shadows can separate. In the symmetric two-site
model below, just two site-to-site probabilities recover the native source
response that a single setting cannot reveal. This is a proposed way to
interrogate the **same declared law** in two sectors; it does not establish
that the law is nature's gravity or that its step label is physical time.

## TS-1 — Two projective Cayley channels identify a nonscalar positive source law

Let `H` be one unknown positive-definite real symmetric grounded-graph
stiffness of finite dimension, with at least two distinct eigenvalues. The
identification argument also applies to a positive Hermitian matrix, but the
U36 source-cost interpretation uses the stated real graph. For two *known,
distinct, positive*
settings `h_1,h_2`, suppose the complete unitary state channels are available:

`C_h(rho)=U_h rho U_h†`, where `U_h=(I+i h H)(I-i h H)^(-1)`.

The same `H` must govern both settings. No absolute phase reference for either
`U_h` is assumed. Then the pair `(C_(h_1),C_(h_2))` determines `H` uniquely,
and so determines its native static Green operator `H^(-1)` and U36's
stationary response `H^(-1)b`, when source coordinates and units are supplied.

**Proof.** A full unitary channel fixes its implementing unitary up to one
scalar phase, hence fixes its spectral projectors and all ratios of its
eigenvalues. The Cayley map is one-to-one on positive real eigenvalues, so
the two channels have matching spectral projectors. Choose two distinct
eigenvalues `lambda_i,lambda_j` in corresponding projectors, and keep their
labels fixed across settings. Their channel-visible eigenphase ratio is

`u_j(h)/u_i(h)=exp(i delta_h)`, with
`delta_h=2[arctan(h lambda_j)-arctan(h lambda_i)] in (-pi,pi)`.

Set `t_h=tan(delta_h/2)`, `d=lambda_j-lambda_i != 0`, and
`p=lambda_i lambda_j>0`. The tangent subtraction identity gives

`t_h = h d/(1+h^2 p)`.                                            (TS.1)

Writing `t_k=t_(h_k)` and `r=(t_1/h_1)/(t_2/h_2)`, invert the two
different settings:

`p=(r-1)/(h_2^2-r h_1^2)`,
`d=(t_1/h_1)(1+h_1^2 p)`,
`lambda_i=(sqrt(d^2+4p)-d)/2`,
`lambda_j=(sqrt(d^2+4p)+d)/2`.                                      (TS.2)

The denominator is nonzero: substituting (TS.1) makes it
`(h_2^2-h_1^2)/(1+h_1^2 p)`. For any other spectral block `k`, the
channel-visible `t_(ik)=tan[(arg u_k(h_1)-arg u_i(h_1))/2]` gives

`lambda_k=(h_1 lambda_i+t_(ik))/(h_1-h_1^2 lambda_i t_(ik))`.     (TS.3)

Its denominator is positive after substituting the actual positive
eigenvalues. This recovers every eigenvalue on the known spectral projectors
and hence `H`. If `H=lambda I`, all state channels are identity, independent
of `lambda`: the nonscalar hypothesis is necessary. □

This is a **projective-channel** result. It does not say that one arbitrary
population measurement identifies a general matrix. It also does not use a
controlled unknown unitary; neither a global phase nor an unlicensed
phase-reference circuit is smuggled into the proof.

## TS-2 — Two site probabilities suffice in the symmetric graph family

Take the more restricted, supplied grounded two-site network

`H=[[g+c,-c],[-c,g+c]]`, with `g>0,c>0`.

Its symmetric and antisymmetric eigenvalues are `lambda_s=g` and
`lambda_a=g+2c`. Prepare site `1`, apply **one** `U_h`, and measure site `2`.
The transition probability `q_h=|(U_h)_(21)|^2` obeys

`q_h=t_h^2/(1+t_h^2)`,
`t_h=h(2c)/(1+h^2 g(g+2c))>0`.                              (TS.4)

Thus each observed ideal `q_h in (0,1)` supplies the *positive* root
`t_h=sqrt[q_h/(1-q_h)]`. Two known distinct settings determine `p,d` by
(TS.2), then `g=lambda_s`, `c=d/2`. In particular the native source/probe
cross response between different sites is

`(H^(-1))_(12)=c/[g(g+2c)]=d/(2p)`.                       (TS.5)

**Proof.** In the symmetric/antisymmetric basis `U_h` has phases
`u_s,u_a`. Its off-diagonal site entry is `(u_s-u_a)/2`; hence its squared
modulus is `sin^2(delta_h/2)`. Both `h` and the spectral gap are positive,
so `delta_h in (0,pi)` and (TS.4) has no sign ambiguity. The two-setting
inverse above and direct inversion of `H` prove (TS.5). □

GP-2's exact negative-control pair is now separated without absolute phase:

| Grounded graph | `g` | `c` | `q_(h=1)` | `q_(h=2)` | `(H^(-1))_(12)` |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | `1` | `1` | `1/5` | `16/185` | `1/3` |
| B | `1/2` | `5/12` | `1/5` | `25/146` | `5/8` |

For A, `(d,p)=(2,3)`, so `t_1=1/2`, `t_2=4/13`. For B,
`(d,p)=(5/6,2/3)`, so `t_1=1/2`, `t_2=5/11`. The table follows by
`q=t^2/(1+t^2)`; these are exact model fractions, not measured frequencies.
At `h=1` the *entire state channels* of A and B coincide, as GP-2 proves.
Applying `U_1` two or more times leaves them indistinguishable. `U_2`
is a newly controlled Cayley setting, **not** `U_1^2`.

## What this tool establishes and what could defeat it

Under TS-2's graph contract, the two readouts repair a one-setting source-law
ambiguity with only site probabilities. Once reconstructed, the same `H`
predicts unused source responses and any *third* setting's `q_h`; such
held-out predictions can test the shared static/dynamic law. The operator
version TS-1 works on nonscalar positive `H` but needs the stronger full
state channels, including a consistent mapping of spectral blocks.

The following inputs are load-bearing:

1. Settings `h_1,h_2` must be independently calibrated and physically
   realizable for the *same* fixed `H`. If both `h_k` are unknown,
   `(H,h_k)->(a H,h_k/a)` leaves every channel unchanged and rescales
   `H^(-1)`; the source response scale cannot be recovered. Ordinary
   fixed-H time evolution `exp(-i t H)` does not automatically implement
   this variable-`h` Cayley family.
2. The two-site probability shortcut needs the declared symmetric, positive
   grounded graph and known site preparation/readout. Other graph families
   can have population-only ambiguities. With only one setting, GP-2's two
   graphs remain a counterexample even after arbitrarily many repetitions.
3. Near equal settings, a tiny spectral gap, or probability endpoints, the
   inverse can be ill-conditioned. No finite-noise confidence or sample-size
   guarantee follows from this exact algebra. Measurements require an
   instrument, calibration, state preparation and uncertainty budget.
4. The stationary source law is selected by U36's **supplied** positive
   graph and quadratic cost. Recovering `H` from a quantum-form experiment
   does not derive gravity, thermodynamic entropy, `hbar`, or a spacetime
   metric. Standard quantum mechanics with this same engineered graph makes
   the same predictions.

For a physical pilot, freeze the two settings, graph class, site preparation,
detector, source units, sample budget, decision rule and baseline first.
Estimate `q_(h_1),q_(h_2)` from raw counts; infer interval bounds on `H`
only where inversion remains well-conditioned. Test a predeclared third
setting and an independently measured static cross response without fitting
again. An IEL entry can hash the protocol and predictions before data, and
later link raw records, but it requires an independent timestamp/anchor and
original-file verification to make revision detectable. IEL's software
`E` counter is not a physical entropy measurement.

## Novelty and paradigm-shift gate

Hamiltonian identification from time-dependent observables is an established
research subject; see Zhang and Sarovar,
[*Quantum Hamiltonian identification from measurement time traces*](https://arxiv.org/abs/1401.5780)
(2014), and the primary study
[*Quantum process tomography of unitary maps from time-delayed measurements*](https://doi.org/10.1007/s11128-023-04008-y)
(2023). Their exponential-time settings are not the Cayley settings here.
TS-1/TS-2 are exact **programme-level** inverse formulas for the existing
U36/QB/GP contract, not a claim of a globally new inverse-problem method.

**Result:** GP-2's one-setting phase-reference obstruction has a precise
alternative repair if multiple independently calibrated Cayley settings are
admitted. This is a stronger, falsifiable internal bridge from dynamic
readouts to a static source prediction. It is not yet a physical paradigm
shift: the common `H` law and detector adapter are input assumptions, and
ordinary quantum mechanics predicts the same two-setting readings. A larger
claim would need an independently derived native law plus a predeclared
physical prediction or practical performance advantage that survives a
matched baseline and independent replication.
