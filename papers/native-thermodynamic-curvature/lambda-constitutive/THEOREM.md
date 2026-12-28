# NTO-7–12 — Constitutive response from the native λ-tower and an ordered source cut

20 December 2026. Continuation of [NTO-1–6](../ONSAGER_RETURN_CUT.md) at Publications commit 01da3348f3594b378a04535d83be0dd3127c0e79. The preceding conditional transduction L=S+mu B^TgUB is no longer taken as a free constitutive array in this particular construction. It is derived as the response of a selected, explicitly ordered finite source/preparation/transport/receive protocol. A theorem also proves why the equilibrium lambda tower, even at all depths, cannot select the kinetic protocol by itself.

## 1. Which relation changes the next relation?

Use an admitted finite stage of the existing Morphic/TVSP lambda-compass carrier. The complete packet retains the source germ, ordered words, grading, winding and Smriti record, unit/dual pairing, and the observer's fixed or co-transported receive port. Choose two preparations with identical source and earlier force injection, but opposite orientation of the subsequent native transport. Which crossed receive response distinguishes them? Compare also a co-moving receiver on the same transported state. Retain these distinctions before applying a zero reading.

The component model is TLM's actual regular affine thermodynamic chart: normalized S,V>0, derivatives in the corresponding normalized affine increments s,v, stable smooth potential u(s,v), H=D²u=[[a,b],[b,c]], P=-u_v, Delta=ac-b²>0, a>0. NT-3 selects A_i^H=H^{-1} partial_i H /2 in that source trivialization and then transports it as a connection. The six actual TLM responses, with their established names and units normalized, are

\[
\Lambda=(\lambda_P,\lambda_V,\lambda_S,z_T,z_S,\lambda_T)
=(-S\Delta/c,-Sa,-Vc,-V\Delta/a,P/c,Pa/\Delta).
\]

This is not the older four-component uniform entropy-scaled tetrad. Assume TLM's declared flat connection on the six-component response fiber and its Hessian tangent connection for the derivative slots. The genuine covariant tower is L_1=Lambda, L_(k+1)=nabla L_k; its depth is not time, loop count, or a coupling. The physical equation of state and the context giving S,V and their normalization are inputs. The present construction does not supply a different primitive carrier or universal lambda hierarchy.

## 2. NTO-7: source-only reconstruction of the selected geometry

TLM previously retained both H and Lambda context jets. On the above regular Hessian source class, H's jet is not an independent additional input if sufficiently many actual Lambda layers are retained.

**Theorem.** The point values and first ordinary source derivatives of the six responses determine H, both first derivatives of H, and therefore the selected NT-3 connection and curvature. Explicitly,

\[
a=-\lambda_V/S,\quad c=-\lambda_S/V,\quad P=cz_S,\quad
b=-\partial_s(cz_S),
\]
\[
H_s=\begin{pmatrix}a_s&a_v\\a_v&c_s\end{pmatrix},\qquad
H_v=\begin{pmatrix}a_v&c_s\\c_s&c_v\end{pmatrix},\qquad
\boxed{F^H_{sv}=-\tfrac14[H^{-1}H_s,H^{-1}H_v].}
\]

For every integer n>=1, the n-jet j^n Lambda in its admitted context determines j^n H. For a derivative of b with multi-index (i,j) and i+j>=1,

\[
\partial_s^i\partial_v^j b =
\begin{cases}
\partial_s^{i-1}\partial_v^{j+1}a,&i\ge1,\\
\partial_s\partial_v^{j-1}c,&i=0,\ j\ge1.
\end{cases}
\]

**Proof.** The definitions recover a,c,P. The source identity P=-u_v gives b=u_sv=-P_s. Equality of mixed derivatives of the supplied smooth Hessian gives b_s=a_v and b_v=c_s and then the stated higher derivatives. Division by the positive S,V is regular. This avoids needing a derivative of b's formula P_s one order beyond the target: its constant term uses the first layer, and the positive-degree coefficients use already admitted Hessian compatibility. Substituting H's first jet into NT-3 gives the last equation. The three remaining Lambda coordinates are consistency conditions, not independent constitutive knobs. Existence of such a smooth source is a hypothesis, not proved by a finite jet passing those checks.

The theorem can be stated using the **covariant** tower L_1,...,L_(n+1) rather than ordinary jets. L_2 is the ordinary first derivative in the declared flat response frame; this recovers j^1H and Gamma. At each further order k>=2, the k-th covariant derivative is the ordinary k-th derivative plus terms involving lower Lambda derivatives and derivatives of the tangent connection of order at most k-2. Those connection derivatives are determined by H through order k-1, already recovered inductively. Thus recover the next ordinary derivative by subtraction, and recover the next H layer by the displayed identities. The full tensor slots, not merely one scalar plot, are needed. The proof is in the original affine source frame; the recovered objects are transported according to TLM/TET. One cannot change to arbitrary nonlinear coordinates and recompute a bare Hessian as though it transformed tensorially.

**Minimum witness.** TLM-T5's supplied potentials u_m=10s-10v+s²+sv+(5/2)v²+(m/2)s²v have the same complete point Lambda and H for all m at p=(0,0), S=V=1, but F^H_sv(p)=m²[[5,25],[-10,-5]]/324. Zero additional layers cannot recover this curvature even using all six point responses. The first layer suffices in the selected connection. A different compatible connection with the same H still need not have that curvature (TLM-T4); the connection-selection hypothesis is essential.

## 3. NTO-8: a probe coupling derived from actual λ responses

Choose the two normalized scalar response readings f=(-lambda_V,-lambda_S). This is a specific two-port recognition choice; the full six responses remain in the packet. Let C=df_p map a tangent displacement z to the two-component change of f. The force port x is in the dual of f's range, with pairing x^T C z. At p the positive H defines a tangent/dual identification.

Use the existing TF-1/U36 stationary quadratic source construction in its tangent-normalized form

\[
\mathcal E(z;x)=\tfrac12 z^T H z-\gamma\,x^T C z,
\]

where gamma is a shared calibrated port gain (gamma>0; gamma=1 in the normalized fixtures). This is the exact chosen quadratic cost on the local perturbation carrier, not the complete nonlinear physical energy at a finite displacement. It follows TF-1's declared quadratic source pattern, with the linear source term now supplied by the response Jacobian. The port choice and the unit calibration are explicit physical/model inputs.

**Theorem.** The stationary source cut selects uniquely

\[
z_x=\gamma H^{-1}C^Tx=\gamma Bx,\qquad B=H^{-1}C^T.
\]

At a subsequent receive cut with state w retained, use its independently variable dual test port y and the same coupling term -gamma y^T Cw. Its conjugate output is J_rec(w)=gamma Cw; this follows by taking the negative derivative in y, or exactly by subtracting the port energy at 0 and at a unit basis y while w is frozen. The receive port is the dual of the injected port: B^TH=C. With no intervening transport the direct response is

\[
G=\gamma^2 C H^{-1} C^T.
\]

**Proof.** Complete the square or solve Hz=gamma C^Tx. Positive H implies uniqueness, and the paired receiving functional is linear in the independent test port. G is symmetric positive semidefinite and positive definite when C has full row rank. These facts follow from the selected source cost, not from an imposed Onsager identity. The source and receive role are independent, and the receive operation does not re-minimize the retained transported state under x.

This derives the previously free B for the selected two-port experiment from the actual lambda source. Other legitimate probe pairs change C. Neither these two channels, their gain, nor their physical identification as kinetic conjugate variables is forced on all materials by the algebra.

## 4. NTO-9: the Morphic midpoint return and its induced kinetic law

Use any independently admitted isometric ordered return U of the source tangent carrier at p, with U^T H U=H, and its inverse for the reverse orientation. For an actual path-pair return this is the NTO-1 packet; TET-1 supplies ordered exponentials with the selected strain connection. For a **finite native local curvature protocol**, choose the anti-self-dagger generator K=F^H_sv(p) and use the U27/RKF51 represented Cayley step, written in the H pairing:

\[
w-z=qK(w+z),\qquad
U_q=(I-qK)^{-1}(I+qK).
\]

Here q is the signed finite protocol parameter, independent of lambda depth and physical time. K is H-skew, by NT-3 compatibility or by the commutator of the H-self-adjoint H^{-1}H_i. For q real, I-qK is invertible since ||(I-qK)v||_H²=||v||_H²+q²||Kv||_H². Substitution proves U_q^THU_q=H and U_(-q)=U_q^{-1}. This is the native exact midpoint rule with RKF51's h=2q. It supplies a reversible local curvature-driven step. It is **not** claimed to equal the full parallel-transport holonomy of an arbitrary finite thermodynamic rectangle. TET-T5's smooth loop has leading I-hkF, and matching to first area order would use q=-hk/2; exact finite agreement needs the actual path/phase data. The exact response law below also works directly with that actual isometric return when available.

**Theorem.** For a frozen receiver after the ordered source cut and selected transport, the returned response matrix and its reverse are

\[
L_{\rm ret,+}=\gamma^2 C U H^{-1}C^T,\qquad
L_{\rm ret,-}=\gamma^2 C U^{-1} H^{-1}C^T=L_{\rm ret,+}^T.
\]

Indeed the state sent is z_x from NTO-8 and the receiver obtains w=Uz_x; evaluating the derived receive functional gives the formula, not an assumed response matrix. The extended conjugate-port energy gives the same cross block without any ansatz for L: let E(z;x,y)=z^THz/2-gamma x^TCz-gamma y^TCUz. Its stationary reduction is

\[
W(x,y)=-\tfrac{\gamma^2}{2}
(C^Tx+U^TC^Ty)^T H^{-1}(C^Tx+U^TC^Ty).
\]

Then -partial_y W(x,0)=gamma² C U H^{-1} C^T x. The transposed mixed block belongs to the reversed roles. **A cross block need not itself be symmetric even though the full Hessian of W is symmetric.** If x=y is varied jointly and the total conjugate output taken, that distinct preparation has a symmetric Hessian instead.

A concrete positive protocol retains two direct source/receiver branches, in addition to one returned branch, all using the same source and gain; outputs add as dual vectors. This is a declared copy count, not an adjustable skew fit. The following response is then derived:

\[
\boxed{L_\pm=2G+\gamma^2 C U^{\pm1} H^{-1} C^T}.
\tag{NTO-9}
\]

NTO-1 follows on this protocol with g=H, B=H^{-1}C^T, mu=gamma² and S=2G, all selected from the source and protocol before measuring cross response. This fixes the former arbitrary tuple for one class, rather than deriving an arbitrary S for all possible devices. Other orientation-even direct responses are also possible but not selected here.

The symmetric part satisfies

\[
(L_+)_s-G=\frac{\gamma^2}{2}C(U+I)H^{-1}(U+I)^T C^T\succeq0.
\]

Proof: expand and use UH^{-1}U^T=H^{-1}. Thus the total candidate production is at least x^TGx and strictly positive for x!=0 when C is full row rank. The reverse has the same production. The two direct branches are a sufficient construction of this margin, not a derivation of the second law for arbitrary source protocols. For a one-direct-branch protocol the corresponding coefficient is G rather than 2G and positivity is non-strict.

The construction is covariant in arbitrary constant tangent frames T: H'=T^{-T}HT^{-1}, C'=CT^{-1}, K'=TKT^{-1}, U'=TUT^{-1}. All factors cancel in L. A force/dual flux frame additionally transforms L by congruence. It would be incorrect to hold C or H fixed under a mere representation change. Physical non-co-moving observation is a specific comparison with the retained base port, not a coordinate trick.

## 5. NTO-10: finite closed form and the zero-sector gate

On an oriented two-dimensional carrier a compatible skew K satisfies K²=-omega²I with omega²>=0 (conjugate by a positive square root of H to a real alternating 2x2 matrix). Exact expansion of the Cayley step gives

\[
U_q=\frac{(1-q^2\omega^2)I+2qK}{1+q^2\omega^2},\quad
\tfrac12(U_q-U_q^{-1})=\frac{2qK}{1+q^2\omega^2}.
\]

Combining NTO-9 and NTO-7,

\[
\boxed{(L_+)_a=\frac{2\gamma^2 q}{1+q^2\omega^2}\,
C\left(-\tfrac14[H^{-1}H_s,H^{-1}H_v]\right)H^{-1}C^T}.
\tag{NTO-10}
\]

With full rank C and finite q!=0, the skew is zero iff K=0; more generally the zero for q=0 identifies a null protocol even for a curved source. The identity does not use an infinitesimal limit. The Cayley family excludes a nontrivial half-turn at finite q; there is no contradiction with NTO-2's half-turn obstruction for general isometries. Large finite q may suppress the skew despite large return; NTO-3's even channel remains necessary for stable general defect inference. Reversing q produces the opposite skew.

For the actual source u_m at p in NTO-7,

\[
H=\begin{pmatrix}2&1\\1&5\end{pmatrix},\quad
C=\begin{pmatrix}2&m\\0&5\end{pmatrix},\quad
K=\frac{m^2}{324}\begin{pmatrix}5&25\\-10&-5\end{pmatrix},\quad
\omega^2=\frac{25m^4}{11664}.
\]

Multiplication yields CH^{-1}C^T positive definite, det C=10, and C K H^{-1} C^T=(25m²/162)[[0,1],[-1,0]]. Therefore the predicted oriented entry is

\[
\boxed{(L_+ )_{a,12}=\frac{25\gamma^2 m^2 q}{81(1+25m^4q^2/11664)}}.
\tag{*}
\]

The full point Lambda=(-9/5,-2,-5,-9/2,2,20/9) is identical for all these sources; their first layers recover m=-partial_v lambda_V. For gamma=q=1, the exact finite contrasts are

| source m | L_a,12 | comparison |
|--:|--:|---|
| 0 | 0 | flat reference |
| 1 | 3600/11689 | curved |
| -1 | 3600/11689 | different first layer, same curvature/skew scalar |
| 2 | 450/377 | curved |
| 5 | 90000/27289 | curved |

Reverse q=-1 changes the signs; no fit to kinetic coefficients was made. This prediction is dimensionless, for a selected source and protocol rather than for graphene measured in physical units.

## 6. NTO-11: construct on the retained λ-layer algebra, then read zero

Apply these constructions on TLM's finite jet algebra J_N, not merely to displayed point numbers. Admit a regular germ with TLM's coordinate, connection, order, source/port and history metadata. Given n>=0, retain j^(n+1)Lambda (or L_1,...,L_(n+2) with the source context); NTO-7 gives j^(n+1)H and differentiation consumes one layer. On J_n form

\[
\mathfrak H=j^nH,\quad
\mathfrak C=j^n df,\quad
\mathfrak K=j^nF,\quad
\mathfrak U_q=(I-q\mathfrak K)^{-1}\star(I+q\mathfrak K),
\]
\[
\mathfrak G=\gamma^2\mathfrak C\star\mathfrak H^{-1}\star\mathfrak C^T,\qquad
\mathfrak L_\pm=2\mathfrak G+
\gamma^2\mathfrak C\star\mathfrak U_{\pm q}\star\mathfrak H^{-1}\star\mathfrak C^T.
\]

All inverses exist because their point terms are invertible by NTO-7/9, and the positive-degree ideal is nilpotent. Normalized coefficients multiply by the ordered convolution in TLM-T1. The higher Lambda record is not reconstructed by extrapolating a displayed number, and positivity is for actual source points, not a Hilbert positivity assertion on the nilpotent jet algebra. There is no new canonical Morphic engine.

For each k<=n the typed truncation from n to k commutes with sums/products/transposes and sends an existing inverse to the inverse of its image. Derivative uses one extra input layer: truncating the source from n+1 to k+1 and then differentiating is the same as truncating the differentiated output to k. NTO-7's reconstructive coefficients obey the same statement, including b's constant term. Hence

\[
\pi_{n\to k}\mathcal C_n(\text{source}_{n+1},q,\gamma)
=\mathcal C_k(\pi_{n+1\to k+1}\text{source}_{n+1},q,\gamma).
\]

The output map acts on constructed jet matrices while the complete input/output packet retains route, protocol, cut, source, winding and Smriti history. At k=0 this gives the ordinary point response constructed from **one source layer**, not from zero source derivatives. On the additional flat or null-protocol sector U=I the result is L_+=L_-=3G; this recovers the reciprocal flat-sector construction with no loss of the stored history. Distinguish zero output degree, zero skew, and full native cut return. The physical clock and a general full lambda/compass carrier beyond this admitted source stage remain unconstructed.

## 7. NTO-12: the remaining kinetic selection is logically independent

Hold the entire stable source germ, every Lambda layer, C, H, K and U fixed. In one protocol the receive port is base-fixed C. In another it is co-transported as C'=CU^{-1}, exactly the TET moving-observer rule. The state w=Uz_x is identical. In the latter protocol the received flux gamma C'w=gamma Cz_x, hence L_co=3G including the two direct branches, always symmetric. For any nonzero K and full-rank C, choose a nonzero finite q: NTO-10 gives L_fixed with nonzero skew, while L_co is symmetric. Both have the same positive source pairing and the same complete equilibrium Lambda tower, both use a legitimate conjugate port, and both are exact finite lawful constructions. In the joint stationary protocol of NTO-9, the response on one common port is again symmetric, since it is the Hessian of a single scalar reduced cost.

**No-go.** No function of the equilibrium Lambda tower alone, even of every derivative of the same source germ, determines the skew kinetic matrix over this admitted protocol class. One must include how a stored source perturbation is transported and which independent later relation is recognized. This is not merely an unverified assumption in the derivation: the indistinguishable-source/different-response pair is a counterexample. Choosing a law for actual matter selects the fixed, moving, symmetrized, or some other protocol. The theorem rules out identifying equilibrium data alone with a universal kinetic law. It does not rule out a future native dynamics on an enlarged carrier that includes those additional state/observer relations and selects the applicable kinetic protocol.

The genuine advance is that NTO-1's constitutive array is now deduced from three simpler source/operation choices, all typed: stationary quadratic preparation from actual response sensitivity, native curvature-generated reversible continuation, and paired fixed readout. The port choice, source potential/cost law, retained vs moving observation, direct branch multiplicity and q/gamma calibration are explicitly declared. They are not derived from the uncut primitive or uniquely selected by Morphic algebra. A material must realize these operations; Onsager-Casimir's microscopic reversal and field/parity conditions remain to be checked independently as in NTO-6. The fixed-orientation prediction is not a proof of violation of conventional reversal reciprocity.

**Discrimination experiment.** Keep independently estimated source derivatives and preparation constant. Preregister the force/flux units, receiver anchoring and reversed protocol. Independently determine U (or test a realizable Cayley step), gamma and direct-branch baseline, then test (*) and the full coefficient matrix against fixed-port held-out measurements. Use a co-moving control to test the same source/transport with no skew, and a flat source or q=0 control. Measurement of the same lambda source values alone cannot discriminate. Do not fit q or gamma to the crossed coefficient it is meant to predict. A physical rectangle uses the independently measured actual holonomy, not an arbitrarily substituted Cayley step. Independent errors, causal timing/calibration, and physical parity under actual reversal must be measured before claiming a material law. This defines a test of a candidate mechanism, not a report of graphene or other material validation.

## 8. Exact Python certificate, source and evidence boundaries

The standalone rational verifier evaluates the TLM cubic family at m=0,1,-1,2,5 with q=-1,0,1,2/3; it reconstructs H from actual Lambda coefficients through third order, computes the commutator, compares the explicit scalar coefficient, solves independent basis source/midpoint/receive experiments, verifies the positive production margin, reversal, nonorthogonal frame covariance, level truncations and zero readout, and tests the co-moving/joint-stationary non-identifiability. An independent quartic potential with nonconstant mixed and diagonal entries and nonunit gain checks reconstruction outside the TLM cubic fixture. Rejection tests exercise missing first layers and inconsistent unused response entries. Covariant L3 recovery is checked against the directly differentiated Hessian. Exact Fraction coefficients implement just this local reference verifier and do not replace the canonical native engine. Written proofs establish the general scoped statements; finite checks verify only the listed controls.

Run from repository root:

    python3.12 -IB papers/native-thermodynamic-curvature/lambda-constitutive/verify_lambda_constitutive.py --check

Executed on Python 3.12.16: **265/265 exact controls passed**, generated certificate then verified byte-for-byte; SHA-256 c3b4d17d47cc1ce83300665e33522625499237e7d90e07cc671da8e6eec6aa5a. See [certificate](LAMBDA_CONSTITUTIVE_CERTIFICATE.json). No hardware or experimental results. No CI or main merge claimed.

Application-first check (pinned Publications global_applications.py): Python 3.12 -IB; PASS, 15 challenges, 30 examples, 30 reversals, 30 missing inputs rejected, 90 portable transitions; commitment 76b9913291e2743a9daf37241830673d8f43be2b6d90e03dbc9eea35ca1207e5. Cold-chain fixture flags a six-minute excursion excess (18 vs 12 minutes) despite possible equal terminal readings. Real validation still requires calibrated independent loggers and custody/assay data. The application replay is not evidence for the kinetic theorem.

Sources at Publications 6f8c92b33da4589bde995cf7dfa1ba651c68a1bf:
- [TLM-1](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-tvsp-lambda-matrices/THEOREM.md), source-generated actual six responses, jet algebra, typed tensor tower, cubic family.
- [NT-1/3/4/8](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-thermodynamic-curvature/THEOREM.md), selected Hessian curvature, compatible connection and tower.
- [TET-T1/2/5](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-tvsp-exponential-transport/THEOREM.md), exact moving observer, ordered transport and actual rectangle return.
- [TF-1](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/THERMODYNAMIC_FOUNDATION_BRIDGE.md), stationary native quadratic source preparation as a selected cost law.
- [U27](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md) and [its source pins](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/INTERACTION_SOURCE_PINS.json), Morphic/EMK anti-self-dagger finite Cayley law from RKF51 at 927cdb6ca98221c0b4285da953a2c8b689fb202c. Dagger compatibility and cut grading remain distinct.
- [U30–U32](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_RESPONSE_TENSOR_AND_CUT_LEDGER.md), signed order-response and observer/ledger boundary.

| Gate | Status |
|---|---|
| Source-only geometry reconstruction from actual first/later λ layers | Written proof and exact finite controls, selected regular Hessian connection |
| Previously free probe map B and returned transduction within given cost/port/transport | Derived, not fitted, for the specified matched protocol |
| Finite source curvature -> cross-response magnitude/sign, symmetric flat sector | Derived on the Cayley model with full probes; certified finite fixtures |
| Lift to finite native context jets, ordered retained record, zero specialization | Written proof and exact truncation controls, not universal hierarchy |
| Unique selection of kinetic law from equilibrium lambda tower alone | Explicit obstruction; same source/transport with fixed vs moving detector |
| Actual thermodynamic material dynamics, reversal parities, absolute constants, experimental test | Open |
| External peer review, priority search | Not performed |

Standard Hessian/source elimination, Cayley maps, jet algebra, dual pairing, and linear response identities are used with their stated mathematical hypotheses; no claim of inventing those identities. The new result here is the source-derived assembly, independent lambda reconstruction, concrete nonlinear finite coefficient in (*), and the kinetic-selection no-go.

