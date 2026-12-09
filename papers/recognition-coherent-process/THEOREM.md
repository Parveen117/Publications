# RCP-1 — A recognized process with analytic and finite-tail witnesses

9 December 2026. Statements below are mathematical results in the specified
Banach and finite-matrix/clock-scan representations. The source distinction
between a finite cut and an admitted infinite completion is retained.

## 1. Typed comparison, rather than a stationary object

At refinement `n`, let the complete path packet include its endpoint shadow,
phase/scale, cut memory and oriented path response. An admitted comparison to
a common carrier `V` transports **all target-relevant channels**. This is a
hypothesis: a norm limit of endpoint shadows alone does not supply it. We do
not assert that every native cut packet possesses such a Banach realization.
The earlier Morphic Algebra D-layer proposes a nonpointwise limit as a
projection onto invariant structure, but its universal D10-1 statement is
marked incomplete in its source audit. T28 already proves a conditional
recognition-complete **operator-norm** cut limit. Here we add a complex
analytic parameter and specified finite-tail witnesses; the scan/refinement
labels are not physical elapsed time.

Let `D` be a complex domain and `V` a complex Banach space. In the
matrix/operator specialization, let `V` also be a unital Banach algebra,
with a path residual `R_n(z)` and an invertible adapter `A_n(z)` in that
algebra. Define the co-moving reading

\[
 B_n(z)=A_n(z)^{-1}R_n(z)A_n(z)\in V.
 \tag{1}
\]

For general Banach-valued packets give `B_n` directly via a declared
comparison map; matrix conjugation is only one example. The chosen
`B_n` must actually be holomorphic on `D`. Real-time unitary covariance of a
quadratic Gram form by itself is **not** holomorphy in a complex variable.

### RCP-T1 — Analytic recognition completion

Suppose `B_n:D→V` is holomorphic and, for every closed disk
`\overline{D(z_0,R)}⊂D`, there are source-proved nonnegative numbers
`ε_n(z_0,R)` with

\[
 \sup_{|z-z_0|\le R}\|B_{n+1}(z)-B_n(z)\|
 \le\epsilon_n(z_0,R),\qquad
 E_N(z_0,R):=\sum_{n=N}^{\infty}\epsilon_n(z_0,R)<\infty.
 \tag{2}
\]

Then a unique holomorphic `B_∞:D→V` is the compact-uniform limit and

\[
\sup_{|z-z_0|\le R}\|B_\infty(z)-B_N(z)\|\le E_N(z_0,R).
\tag{3}
\]

For a bounded linear target `Π:V→W`, `W` Banach, any `0<ρ<R` and integer
`m≥0`,

\[
\|\Pi B_\infty^{(m)}(z_0)-\Pi B_N^{(m)}(z_0)\|
\le \|\Pi\|\,m!\,E_N(z_0,R)/\rho^m.
\tag{4}
\]

For an *effective finite certificate*, supply a source-proved evaluable
upper bound `widehat E_N(z_0,R)≥E_N(z_0,R)` and, if the finite target is
measured rather than exact, an error bound `δ_N`. A finite packet with
`||observed Π B_N^(m)(z_0)|| > ||Π|| m! widehat E_N/ρ^m + δ_N`
then certifies a nonzero limiting `m`-th response. Convergence of the
unquantified series alone gives no finite decision. The case `m=0` tests the value;
derivatives can detect structure at a point where the value vanishes.
As in T45, when a numerical backend is used, distinguish an outward
arithmetic radius from the analytic tail: write `δ_N=ρ_N^arith+η_N` for a
certified arithmetic error and an independently bounded observation error.
The exact rational integer-scan and loop witnesses below have zero arithmetic
radius for the finite identities they check; numerical values of logarithms
and exponentials require their own outward enclosures.

**Proof.** On each closed disk, telescoping the increments gives a uniformly
Cauchy sequence by (2). Completeness of `V` gives a compact-uniform limit;
uniform limits of Banach-holomorphic maps are holomorphic. Telescoping from
`N` gives (3). Apply `Π`, Cauchy's integral formula on the radius-`ρ` circle,
and (3) to get (4). The strict inequality and the reverse triangle inequality
give the finite witness. ∎

If all derivatives of `ΠB_∞` vanish at one point of a connected `D`, the
identity theorem gives `ΠB_∞=0` throughout `D`. This is an **infinite jet
condition** unless a separately proved finite-order equation closes the jets.
A single zero, or a trace zero, does not prove flatness. For a visible map
`E` and path target `Π` on an admitted finite-dimensional path space, the
MR-02 condition `ker E⊆ker Π` is necessary and sufficient to infer the
target from all endpoint observations. A nonzero witnessed target needs no
global faithfulness; inferring *absence* of a hidden target from a zero
reading does. Here `E` and `Π` are linear maps on the admitted path
space. Quantitative recovery under noisy readings additionally needs
a stability constant.

## 2. An exact clock-free process already in the four papers

Use the **declared fixed-step model** of *Clock-Relation Reconstruction*
(TR2–TR4). Take positive `q,p,s,t`, set

\[
r=q/p,\quad k=qp,\quad A=s^2,\quad B=t^2,\quad
c=(r,r^{-1},k,k^{-1})^{\mathsf T},\quad
D=\operatorname{diag}(A,A^{-1},B,B^{-1}),\quad C=(1,1,1,1).
\]

Its integer scan settings `j≥0` give

\[
Y_j=CD^jc=rA^j+r^{-1}A^{-j}+kB^j+k^{-1}B^{-j},
\qquad\chi_j=16/Y_j^2. \tag{5}
\]

Here `Y_j=4/sqrt(χ_j)` is the positive normalized loop reading. These are
dimensionless comparison records; `j` is **not** a physical time coordinate.
The scan uses the continuous Cayley family **before** imposing both exact
zero-leakage cut-preservation conditions of *Cut Quantisation*. Those two
conditions select `q,p=±1` in the nontrivial sector and are not asserted at
every generic scan setting.
Put `O` for the four-row matrix with rows `C,CD,CD²,CD³` and
`b_j=(Y_j,Y_{j+1},Y_{j+2},Y_{j+3})^T`. The source theorem proves that `O`
is invertible exactly for positive `s,t` obeying

\[
s\ne1,\quad t\ne1,\quad s\ne t,\quad st\ne1. \tag{6}
\]

Its inversion also requires positive coefficients with `c_1c_2=c_3c_4=1`
to admit a positive `q,p` pair.

### RCP-T2 — Co-moving comparison and a finite memory of a vanishing shadow

Assuming (5)–(6) and the source admission checks, at **every** integer stage

\[
\boxed{D^{-j}O^{-1}b_j=c.} \tag{7}
\]

Let `λ=max(A,A^-1,B,B^-1)>1`, and let `c_λ>0` be the corresponding entry
of `c` (uniqueness follows from (6)). Then

\[
0<\chi_j\le 16c_\lambda^{-2}\lambda^{-2j},\qquad
0<\mathcal L:=\sum_{j=0}^{\infty}\chi_j<\infty,
\]

with the certified remainder

\[
0<\mathcal L-\sum_{j=0}^{N}\chi_j
\le {16\over c_\lambda^2}
{\lambda^{-2(N+1)}\over1-\lambda^{-2}}. \tag{8}
\]

There is a sharper signature inside this vanishing scalar. Let
`M=Y_0=Σ_i c_i` and let `μ<λ` be the second-largest of the four distinct
positive nodes. For `j≥0`,

\[
{16\over M^2}\lambda^{-2j}\le\chi_j\le
{16\over c_\lambda^2}\lambda^{-2j},\qquad
\boxed{\lim_{j\to\infty}\lambda^{2j}\chi_j
={16\over c_\lambda^2}.} \tag{8a}
\]

Moreover define `g=λ^-2`, `θ=μ/λ`, `κ=(M-c_λ)/c_λ` and
`C_λ=16/c_λ²`. A **predeclared dominant-tail correction** has a
smaller explicit residue:

\[
0\le {C_\lambda g^{N+1}\over1-g}
-\left(\mathcal L-\sum_{j=0}^{N}\chi_j\right)
\le {2C_\lambda\kappa(g\theta)^{N+1}\over1-g\theta}.
\tag{8b}
\]

Thus `χ_j→0` although every finite response is positive and the transported
four-channel relation is exactly constant. Its decay exponent is `λ^-2`;
its rescaled amplitude retains `c_λ` within this admitted scan. `L` is a **protocol-dependent
response ledger**, not an invariant of arbitrary changes of `s,t` or a
physical action. With the source example `s=2,t=4,q=2,p=3`, one has
`λ=16,c_λ=6`, hence

\[
{144\over625}256^{-j}\le\chi_j\le {4\over9}256^{-j},
\qquad\lim_{j\to\infty}256^j\chi_j={4\over9},\qquad
0<\mathcal L-\sum_{j=0}^{N}\chi_j
\le {4\over9}{256^{-(N+1)}\over1-1/256}. \tag{9}
\]

**Proof.** The four readings at stage `j` equal `OD^jc`, proving (7).
Every term of (5) is positive, so `Y_j≥c_λ λ^j`; also
`Y_j≤Mλ^j` for `j≥0`. This gives (8), (8a)'s inequalities, and
positivity already from `χ_0>0`. Since the maximum node is unique,
`Y_j/(c_λ λ^j)=1+u_j` with `0≤u_j≤κθ^j`. Therefore
`λ^{2j}χ_j=C_λ(1+u_j)^-2→C_λ`. Finally
`0≤1-(1+u)^-2≤2u` for `u≥0`. Apply it to each tail term and sum
the two geometric series to obtain (8b). This correction is computed
from the admitted coefficients and scan parameters before observing any
held-out tail, rather than fitted to its residual. ∎

Equation (7) is exact for the declared scan. Inference from approximate
readings needs errors transported through `D^{-j}O^{-1}`; the norm of that
map may grow. Four readings alone cannot establish the fixed-step law for
all `j`. Separately, *Scale Compass* gives an explicit correction invisible
at its four tested corners, illustrating this finite-to-global gap without
being a direct counterexample to the TR3 scan. A scalar `χ` or its ledger
cannot reconstruct arbitrary
hidden cut spectra; *Cut Quantisation* gives a refinement preserving root
Schur cost while changing internal levels.

### RCP-T3 — Entire return and a zero-free comparison strip

The source fixed-step law, not just the four observed values, supplies the
unique interpolation within its four-exponential class. Write
`a=log A`, `b=log B`, `ω=max(|a|,|b|)>0` and `M=Y_0`. For **complex scan
coordinate** `z` define

\[
Y(z)=r e^{az}+r^{-1}e^{-az}+k e^{bz}+k^{-1}e^{-bz}.
\tag{10}
\]

This is entire and agrees with `Y_j` at integer `j≥0`. It satisfies the
finite closure equation

\[
(\partial_z^2-a^2)(\partial_z^2-b^2)Y=0. \tag{11}
\]

Let `μ_m=r a^m+r^-1(-a)^m+k b^m+k^-1(-b)^m` and
`T_N(z)=Σ_{m=0}^N μ_m z^m/m!`. For `|z|≤R`,

\[
|Y(z)-T_N(z)|\le
M e^{\omega R}{(\omega R)^{N+1}\over(N+1)!}.
\tag{12}
\]

Moreover `Re Y(z)>0` on the strip `|Im z|<π/(2ω)`, since every
coefficient is positive and every exponential has positive real part
there. Therefore `χ(z)=16/Y(z)^2` is holomorphic on that strip. It agrees
with the source readout at integer `j≥0` and supplies a positive extension
to real scan coordinates **inside the declared model**. For
`R<log(2)/ω`, both `Y` and `T_N` have modulus at least
`M(2-e^{ωR})` on `|z|≤R`; the finite rational-function proxy
`χ_N=16/T_N²` obeys

\[
\sup_{|z|\le R}|\chi(z)-\chi_N(z)|
\le {32e^{2\omega R}(\omega R)^{N+1}
\over M^2(2-e^{\omega R})^4(N+1)!}. \tag{13}
\]

**Proof.** The source readout (5) supplies the four known distinct nodes;
`O^-1` reconstructs their positive coefficients from four admitted
readings. Taylor's
theorem for each exponential gives (12) after summing absolute values.
Equation (11) annihilates each of the four exponentials. On the strip,
`Re(e^{λz})=e^{λ Re z}cos(λ Im z)>0` for the four real exponents
`λ∈{a,-a,b,-b}`, proving zero-freeness. For the disk,
`|Y(z)-M|,|T_N(z)-M|≤M(e^{ωR}-1)`; combine this lower bound,
`|Y|,|T_N|≤M e^{ωR}`, (12), and
`|16/Y²-16/T_N²|=16|Y-T_N||Y+T_N|/(|Y|²|T_N|²)`.
This yields (13). ∎

This also instantiates T1 with `V=ℂ` and `B_N=T_N`: the exact increment
is `T_(N+1)-T_N=μ_(N+1)z^(N+1)/(N+1)!`, bounded on `|z|≤R` by
`M(ωR)^(N+1)/(N+1)!`. Summing these source-specific increments gives
the evaluable factorial tail (12), rather than merely naming a limit.

One can equally recenter Taylor at any real setting; the four exponential
weights remain positive after multiplication by `e^{λx_0}` (individual
Taylor coefficients may have either sign). The interpolated `z`
is an analytic parameter for the **model**, not a complex physical clock.
Unrestricted analytic functions through four values need not equal (10).
The source recurrence gives the fifth and later discrete readings *inside*
this class. Its finite-order closure (11) is why all analytic derivatives
follow from finite model data once that class has been justified.

The source's common affine clock-report transformation preserves the
dimensionless `q,p,s,t` and hence `c,Y(z),L`, provided the dimensional
calibration record transforms as specified there. An uncalibrated changing
gain has no such guarantee.

## 3. A loop that is flat at one point yet has an oriented second response

Use the **exact rational** MR-07 generators

\[
X=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad
Y=\begin{pmatrix}0&0\\1&0\end{pmatrix},\quad
K=[X,Y]=\operatorname{diag}(1,-1),
\]

and their oriented loop

\[
H_h=(I+hX)(I+hY)(I-hX)(I-hY)
=I+h^2K+h^3J+h^4Q,
\]

where `J=((0,-1),(1,0))`, `Q=diag(1,0)`. Here `J²=-I` and
`JKJ^-1=-K`. For `n≥0` let

\[
h_n(z)=z/2^n,\quad m_n=4^n,\quad F_n(z)=H_{h_n(z)}^{m_n},
\quad A_n(z)=J^nF_n(z)J^{-n}. \tag{14}
\]

Every `F_n` and `A_n` is an entire matrix polynomial with rational
coefficients at rational `z`. The `J` chart rotation is a **declared
finite-matrix adapter**, not a claimed native or physical frame law.

### RCP-T4 — Moving-frame analytic curvature return

In the induced maximum absolute row-sum norm, for every `R>0` and every
`n` with `2^n≥R`, the complex-parameter version of MR-07's telescoping
estimate gives

\[
\sup_{|z|\le R}\|F_n(z)-e^{z^2K}\|_\infty
\le E_n(R):=e^{R^2(1+2R/2^n)}
\left({2R^3\over2^n}+{R^4\over2\,4^n}e^{R^2/4^n}\right).
\tag{15}
\]

Hence `F_n→exp(z²K)` locally uniformly and analytically. At `z=0`,

\[
F_n(0)=I,\qquad F_n'(0)=0,\qquad
F_n''(0)=2K \quad\text{for every }n;\qquad
(e^{z^2K})''|_{z=0}=2K\ne0. \tag{16}
\]

For every real `z≠0`, the raw matrices `A_n(z)` have distinct even/odd
limits `e^{z²K}` and `e^{-z²K}` and therefore no pointwise limit.
Their co-moving residual
`J^-n(A_n(z)-I)J^n=F_n(z)-I` has one analytic limit.
The trace of its second response is zero, whereas the oriented linear
probe `Π(M)=M_11-M_22` reads `Π(F_n''(0))=4` at every finite stage.

**Proof.** MR-07's exact multiplication gives the loop polynomial above.
For complex `h` with `|h|≤1`, its remainder norm is bounded by
`|h|³+|h|⁴≤2|h|³`. The proof of MR-07 Lemma 2.1 applies with `|h|`
in all norm bounds and integer `m_n`; since `m_n h_n(z)^2=z²`, it yields
(15). For the exact second derivative, the coefficient of `z²` in
`H_{z/2^n}^{4^n}` is `4^n K/4^n=K` (cross terms begin at degree four).
Conjugation by `J` flips `K`; even powers of `J` are central and odd
powers yield the negative. For real nonzero `z`, the two diagonal
exponentials differ. Trace annihilates `K`, while `Π(2K)=4`. ∎

For `0<r<R`, the analytic error (15) also certifies every derivative on
`|z|≤r` by Cauchy's estimate `m! E_n(R)/(R-r)^m`, after choosing a
larger compact disk. In this example the second derivative has a stronger
exact finite identity. The local commutator `K` is a curvature **in this
declared connection/loop model**; an arbitrary nonzero matrix difference
would not automatically be curvature.

### Scaling and observation controls

- Replacing `m_n=4^n` by `m_n=2^n` makes the total loop area
  `m_n h_n²=z²/2^n→0`, so the limit is `I` uniformly on compact sets.
  Infinitely many steps alone cannot preserve a curvature response.
- Replacing `Y` with `X` makes every loop exactly `I`; reversing loop
  orientation reverses the quadratic commutator.
- Trace misses the **oriented second response**, even though it can see
  higher even responses. One diagonal-difference memory channel repairs
  the selected `span{K}` target only, not all hidden matrix directions.
- Uniform convergence on a real axis alone is no analyticity theorem:
  `sqrt(x²+1/n)` tends uniformly on bounded real intervals to `|x|`,
  which is not analytic at the origin. The common complex domain and
  majorant in T1/T4 perform essential work.

## 4. What this does and does not decide

Equations (7)–(9) show a persistent relation and a finite history ledger
behind a scalar response that approaches zero. Equations (14)–(16) show a
nonsettling raw frame with an analytic recognized loop and a curvature jet
at an apparently flat origin. These are **two distinct admitted models**,
not an identification of the clock scalar with the matrix curvature.

The source cut cell also has an exact rational operator satisfying
`(L-2I)²=2I`, hence spectral values `2±sqrt(2)`. This illustrates how an
irrational *reading* can emerge from finite exact arithmetic. It does not
make irrationality a mechanism of curvature: the loop curvature above is
the oriented noncommutativity `[X,Y]` under fixed-area refinement.

Analyticity does not imply global path independence: `f(z)=z` on the
punctured plane is holomorphic but `∮df/f=2πi`. It also does not imply a
positive Hilbert/unitary observer; LAR-1 has an explicit analytic negative
control. The first clock-free PDF itself marks an older all-angular
analyticity draft uncertified. Extending these results to physical spacetime,
quantum measurement, gravity, or a universal recognition completion needs
source dynamics, faithful memory, positivity, refinement compatibility and
independent physical tests.
