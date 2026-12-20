# NTO-25–30 — Signed observer cut and minimal interaction-return word

Date: 2026-12-20. Status: scoped exact mathematics and finite certificate; physical protocol selection hypothesis, not a material validation.

Parent: [NTO-19–24](../THEOREM.md), commit a5125e51da47bc921fd7f4ca67e17fea5f898651. Preserve the lambda-derived source and native ordered cut-word ledger of [NTO-7–12](../../../THEOREM.md) and [NTO-13–18](../../THEOREM.md). This chapter does not alter their certificates or assert that a relative readout is the complete chronological physical record.

## 1. NTO-25 — Signed seam, not a chosen coordinate angle

Let H be the positive metric on the real rank-two source carrier reconstructed from the retained lambda layers, P the H-self-adjoint rank-one source aperture, and K the nonzero H-skew source curvature. Adjoints, traces and norms below are on this carrier. Define

\[
\omega=\sqrt{-\operatorname{tr}(K^2)/2}>0,\qquad J=K/\omega,
\qquad N=2P-I .
\tag{1}
\]

In an H-orthonormal basis adapted to P, J is one of the two signed unit quarter-turns. Consequently J²=-I, J†=-J, N²=I, NJ=-JN, and A=[J,P]=JN obeys A†=A, A²=I, tr A=0. These are typed operator identities; no physical angle or clock is supplied.

**Selection criterion O (declared).** For a rank-one H-self-adjoint observer aperture Q, maximize the signed oriented seam

\[
S(P,Q;J)=\operatorname{tr}(J[P,Q])
         =\operatorname{tr}([J,P]Q).
\tag{2}
\]

The second expression is cyclic trace, not a new constitutive law. The sign is set by the actual oriented K; the choice to maximize positive rather than negative seam is a recognition objective. There is no arbitrary observer fitting parameter under this objective.

**Theorem (unique signed aperture).** The unique maximizer and minimizer are

\[
Q_+=\tfrac12(I+[J,P]),\qquad Q_-=I-Q_+,
\quad S(P,Q_+;J)=1,\;S(P,Q_-;J)=-1 .
\tag{3}
\]

Proof. The eigenprojectors of A are Q±. For any rank-one Q, S=2 tr(Q+ Q)-1 and

\[
1-S=\|Q-Q_+\|_{HS,H}^2,\qquad
1+S=\|Q-Q_-\|_{HS,H}^2.
\]

Positivity and equality of the Hilbert–Schmidt residual establish the strict uniqueness. Since tr(P[J,P])=0, tr(PQ±)=1/2. Thus the principal line angle in the reconstructed metric is 45 degrees; the normalized forward coupling c=||QP||²=1/2, the complementary coupling is also 1/2, and ||[P,Q]||²=1/2, the exact maximal value from NTO-19–24. Reversing K reverses J and exchanges the apertures. Under a common invertible change of frame, H transforms contragrediently and P,K,J,Q transform by conjugation. No Euclidean coordinate angle is preferred.

For K=0 the normalization (1) does not exist. Even a known P is insufficient to pick a *signed balanced* line: reflection fixing P exchanges the two balanced lines. P itself and its complement remain possible invariant choices under that stabilizer, not signed-seam solutions. An independent oriented memory could select a line but is a different hypothesis. This is a genuine singular selection gate, not a convention that treats zero curvature as a quarter-turn.

## 2. NTO-26 — Aperture versus lawful observer closure

The rank-one aperture Q+ is an interaction interface, not an invariant quotient of the oriented curvature action. Indeed JQJ⁻¹=I-Q for either selected line. A nonzero real J-invariant subspace must contain v and Jv, which are independent (J²=-I). Thus the smallest invariant real carrier containing either aperture is the full rank-two carrier. Equivalently Q and JQJ⁻¹ furnish the complete complementary pair. For a nontrivial Cayley rotation with nonzero J coefficient, the same independence argument applies.

The physical observer record in this finite model must retain both channels and their seam, or else declare an additional quotient/transport law with proof of admissibility. This separates the 45-degree *contact selection* from the lawful action/readout closure of U28–29; selecting Q+ alone is not a sufficient certification of the full physical cut. The source aperture P likewise has a complementary channel. The signed seam rule selects contact inside that full retained ledger. If a different model requires the entire invariant carrier as the interaction port, it must recompute the contact strengths rather than silently keep c=1/2.

## 3. NTO-27 — Relative word and an exact one-block ceiling

Adopt the prior one-pass comparison graph with normalized rank-one source and observer anchors, zero oriented memory, and fixed selected contact c=tr(PQ) in [0,1]. NTO-19–24 gives the joint generators

\[
X_s=aK,\quad X_o=bK,\qquad
a=\frac{1+c}{1+2c},\quad b=\frac{c}{1+2c}.
\tag{4}
\]

A block is the pair of source and observer Cayley actions at a common finite real amplitude q; equivalently u=ωq. The protocol catalogue here permits finite signed real amplitudes (including algebraic radicals), repetitions with **frozen** generators, and both native action records retained. Neither q nor the number of blocks is physical time. Write

\[
U_s(u)=(I-auJ)^{-1}(I+auJ),\quad
U_o(u)=(I-buJ)^{-1}(I+buJ),
\quad W(u)=U_o(u)^{-1}U_s(u).
\tag{5}
\]

The denominators exist since 1+(au)²,1+(bu)²>0. The rotation parameters aJ,bJ commute, so the relative return of the recorded paired word is W(u_n)...W(u_1). All readout matrices are on the common typed carrier. The ordered source and observer words are kept separately. A relative word is not proof of identical recognition histories or admissibility as an entire physical RKF return.

The relative angle and half-angle parameter are

\[
\theta(u)=2\arctan(au)-2\arctan(bu),\qquad
t(u)=\frac{(a-b)u}{1+ab u^2},\quad
W(u)=\frac{(1-t^2)I+2tJ}{1+t^2}.
\tag{6}
\]

For b>0, (1+ab u²)≥2√(ab)|u| yields the sharp bound

\[
|t(u)|\le T(c)=\frac{a-b}{2\sqrt{ab}}
              =\frac1{2\sqrt{c(1+c)}} .
\tag{7}
\]

Equality is attained at |u|=1/√(ab). Hence |θ|≤2 arctan T(c), with the positive branch rising strictly up to this amplitude and falling thereafter. With b=0, θ=2 arctan(au) and t=au; all finite angles in (-π,π) occur. This ceiling comes from the coupled operator algebra, not an external rate or fitted energy.

**Selection criterion W (declared).** Demand W_total=J (zero even component and maximal positive signed skew); lexicographically minimize block count, then the sum of absolute dimensionless amplitudes Σ|u_i| for that minimal length. This is a target-recognition rule, not an assertion that a material physically minimizes block count or amplitude. The latter is a specified tie-breaker, not the prior quadratic edge cost.

## 4. NTO-28 — Complete minimal word in the specified catalogue

Let t_n=tan(π/(4n)). For c>0, a word of n blocks can reach the target with equal positive phases π/(2n) exactly when T(c)≥t_n; if n times the maximal relative angle is less than π/2, no signed word of length n reaches J (any winding representative of the target has magnitude at least π/2). The first three half-angle targets are 1, √2−1 and 2−√3. Therefore the exact minimum is

\[
n_{\min}(c)=
\begin{cases}
1 & 4c(1+c)\le1,\\
2 & 4c(1+c)>1,\quad4c(1+c)(3-2\sqrt2)\le1,\\
3 & \text{otherwise}.
\end{cases}
\tag{8}
\]

The orthogonal endpoint c=0 has a finite one-block solution. A third block is always sufficient over [0,1], because 4c(1+c)≤8 and 8(7−4√3)<1. At either boundary equality is included in the lower count; the maximum is attained at finite amplitude.

**Optimal amplitude.** Set n=n_min, t=t_n, δ=a−b>0 and D=δ²−4ab t²≥0. The unique minimum of Σ|u_i| is the equal positive word with each

\[
u_* = \frac{2t}{\delta+\sqrt D}.
\tag{9}
\]

For b>0 this is the smaller positive root of t ab u²−δu+t=0; for b=0 it gives u=t/δ. It is on the rising branch. Each relative block has the exact matrix (6) with t=t_n; their product is J.

Proof of the tie-break. For the minimal n, the sum of absolute phases of any word is less than π: n=1 gives a finite angle magnitude below π; if n=2 the first regime failed so each magnitude is below π/2; if n=3 the second regime failed so each is below π/4. Therefore the signed target requires total unwrapped phase +π/2. For any |u| beyond the turning amplitude use the smaller rising-branch root with equal absolute phase, lowering cost. The increasing phase f(v)=2(arctan(av)−arctan(bv)) for v≥0 on the rising branch is strictly concave there (away from the zero endpoint):

\[
f''(v)=-4v\left[\frac{a^3}{(1+a^2v^2)^2}
                  -\frac{b^3}{(1+b^2v^2)^2}\right]<0 .
\]

For b>0, the numerator after comparing positive square roots of the two terms factors as (√a−√b)(a+√(ab)+b−(ab)^{3/2}v²), which is positive when ab v²≤1. For b=0 strict concavity for v>0 is immediate. The inverse g of the ascending phase is strictly convex, including its endpoint by continuity. For any signed feasible word, Σ|θ_i|≥π/2 and Jensen gives Σ|u_i|≥Σg(|θ_i|)≥n g(π/(2n)). Equality requires same positive sign, equal phases, no descending root, hence (9). At a turning-boundary equality uniqueness still holds. This is an analytic inequality proof; the executable certificate checks the algebraic identities, not an enumeration of all real words.

## 5. NTO-29 — Combined selection and actual lambda source

Select the signed seam aperture first by criterion O, then the target word by criterion W. It follows from (3),(4),(7)–(9) that

\[
c=1/2,\quad a=3/4,\;b=1/4,\quad
\theta_{\max}=\pi/3,\quad n_{\min}=2,
\qquad t=\sqrt2-1,
\quad u_*=\frac{4t}{1+\sqrt{1-3t^2}}.
\tag{10}
\]

Exactly one relative block cannot reach J, although each of these two equal blocks supplies π/4 and the two-block word achieves J. The 45-degree metric aperture in (3) and the π/4 relative return per block in (10) are logically different quantities, not identified by definition. The selected total word is a quarter-turn even though the source and observer individual action words need not be quarter-turns.

For the actual NTO-7 TLM source at the stated point,

\[
H=\begin{pmatrix}2&1\\1&5\end{pmatrix},\quad
C=\begin{pmatrix}2&m\\0&5\end{pmatrix},\quad
K=\frac{m^2}{324}\begin{pmatrix}5&25\\-10&-5\end{pmatrix}.
\]

Use source port B e1 where B=H⁻¹ Cᵀ, with P its normalized span projector. For every m≠0, ω=5m²/108, and the exact control amplitude is q_*(m)=108u_*/(5m²), with no independently adjusted dimensionless q once the target and catalogue are fixed. The full readout is still the prior two direct references and delayed relative action, L=2G+γ² C W_total H⁻¹ Cᵀ, G=γ² C H⁻¹ Cᵀ. Direct multiplication gives the conditional prediction

\[
\operatorname{sym}L=2G,\quad
\operatorname{skew}L=\gamma^2 C J H^{-1}C^T
  =\frac{10\gamma^2}{3}\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{11}
\]

So after *target-normalized* word selection the finite signed skew is independent of nonzero m in this family, while the required amplitude changes with m². The coefficient 10/3 is a dimensionless source-adapter result at γ=1, not a material constant. A fixed q instead gives the earlier curvature-dependent response, and a finite amplitude budget can defeat the target near m=0. Do not extend (11) through m=0: without memory all returns there are I and no such word exists. The opposite signed target reaches -J and reverses the skew; physical reversal parity of all ports must be tested independently.

**Lambda tower compatibility.** The positive constant term of -tr(K²)/2 at each nonzero tested source selects the unique positive square-root germ. In a finite order ring its coefficients are solved recursively by division by twice the nonzero constant root; truncation commutes with this construction, with the aperture, and with the normalized contact. Thus J,Q±,ω and c=1/2 are compatible across retained lambda layers. At a zero constant curvature term the division gate fails; additional higher-layer information alone does not justify using the same normalized germ without a new domain/selection proof. This statement is about finite context layers, not time evolution.

## 6. NTO-30 — Why a physical law has not yet been obtained

This is a conditional derivation of an aperture and a minimal relative interaction-return word, replacing earlier independently chosen numerical cut and block amplitudes **inside specified objectives and a frozen action class**, not a universal selection of the physical interaction. The boundaries are constructive:

- Without O, the same oriented K and P allow Q+, Q−, P and I−P. These are distinct legitimate apertures. In fact minimizing *word length alone* prefers an orthogonal/low-contact choice (c=0 reaches the target in one block) over the maximum signed seam (c=1/2 needs two); c=1 needs three. Algebra does not rank the objectives. The ordered priorities O then W are new, not consequences of equilibrium or of the form of K.
- Without W, infinitely many amplitudes/words are lawful within (5). Maximum positive skew, minimum number of blocks and the amplitude tie-break are declared target requirements; zero memory and independent source/observer anchors also remain model inputs.
- Frozen repetition of the *Cayley return* is not repetition of the contact transfer QP in the cost graph. The latter recalculates the edge strength to c^(2n−1), e.g. 1/8 at two passes for c=1/2, as proved in NTO-23. Re-preparing memory, changing the graph or recutting between blocks invalidates (4) and minimality. Noncommuting or higher-rank generators require a new control problem.
- No physical clock, absolute action/energy unit, physical gain γ, feasible amplitude catalogue, universal material dynamics, empirical Onsager-Casimir violation, graphene result or complete chronological RKF return is derived. The selected relative word is covariant and metric-preserving on the full retained carrier, which is necessary here but not sufficient for empirical or complete-return admissibility.

**Prospective falsifier.** Independently reconstruct H,K,P, orient the curvature, calibrate the conjugate force/flux map, predeclare criterion O, amplitude catalogue and frozen-memory protocol, retain full complementary channels, and test the predicted observer aperture, one-block ceiling and two-block response versus orthogonal/coincident controls, opposite signed criterion and flat/decreasing curvature. Test individual ordered source and observer histories and any memory reset, plus physical energy/clock budgets and uncertainties. Reject the rule for a physical system if the recorded relative words, cut, or response disagree under the stated conditions. Do not infer the law by setting a measured output equal to target and then declaring q observed. The experimental objective itself must be justified or independently tested.

## Exact replay

[Python verifier](verify_word_selection.py) and [deterministic certificate](WORD_SELECTION_CERTIFICATE.json). Standard library Fraction, contextual rational jets from frozen NTO-7, and formal quadratic rings with exact sign comparisons; no float approximation and no solver package. The verifier independently reconstructs actual source lambda layers and signed cuts, checks covariant frame and rival-cut witnesses, complementary/full closure, layer truncation, orientation reversal, flat rejection, saturated kinetic matrix, exact word discriminants over 68 distinct rational contacts, algebraic small-root equation, rising-branch condition, independent composition of paired Cayley numerators/denominators, and exact full word identities. The finite controls support the written mathematics, not a numerical proof over all real inputs.

    python3.12 -IB papers/native-thermodynamic-curvature/lambda-constitutive/observer-selection/invariant-coupling/word-selection/verify_word_selection.py --check

Generation and independent byte replay: **707 exact controls passed**, SHA-256 c3aae2d5d44c204a8089a1cf7f355c8be26aa8b947e248333420d7eb757182ac. Prior NTO-7–12 (265), NTO-13–18 (1926), NTO-19–24 (947) replay unchanged. Application-first global fixture: 15 challenges, 30 examples, 30 reversals, 30 missing input rejections, 90 transitions, SHA-256 76b9913291e2743a9daf37241830673d8f43be2b6d90e03dbc9eea35ca1207e5; synthetic, not physical validation. No CI execution or main-branch merge claimed.

Source anchors: prior chapter and its pinned CF-1/2, U28–32, U36, NT-1/3, TLM sources; for full lawful observer action compare [U28](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md). Spectral projectors, Cayley rotations, trigonometric identities, AM-GM and convex optimization are standard mathematical tools. The research contribution here is the signed curvature-dependent input selection, minimal-word law in the actual invariant cost graph, compatible finite lambda layers, and their falsifiable source-bound response, with explicit non-selection boundaries.

| Gate | Status |
|---|---|
| Signed contact selection given P,K and O | Unique, exact rank-two result; 45-degree metric aperture |
| Full oriented observer action closure | Rank two; aperture alone not lawful |
| Minimal target word for fixed graph, zero memory and catalogue | Exact 1/2/3-block classification, amplitude tie-break |
| Combined signed selection | Two equal blocks, exact target; source-bound prediction |
| Layer compatibility at nonzero curvature | Formal proof, finite-depth replay |
| Objective selection, complete physical interaction word, material/clock calibration | Open; explicit counterexamples |
| Experimental validation and independent review | Not performed |
