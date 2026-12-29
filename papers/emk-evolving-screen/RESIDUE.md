# ES-19–21 · When can a small residual be neglected?

A weak signal can be detectable and still be negligible for a specified prediction. Conversely a small unresolved signal can matter after repetition. Here a decision is about a named observable, protocol, duration and error budget. It never deletes the original record.

[ES-15](AUTONOMY.md) supplies two opposite transfers. [ES-22–24](TWO_SOURCES.md) use the same measurement contrast on the three-coordinate screen and test a possible gravitational interpretation.

## ES-19 · Which operation has failed to close?

The EMK algebra closes under multiplication. Failure of a path to return, failure of two operations to commute, failure of a projected state description to predict the next observation and ordinary measurement errors are distinct statements. For invertible moves a group commutator equals the identity precisely when the moves commute. A projected scalar may conceal that difference.

Let $P=(I+K)/2$, $N=I-P$, $A=PRN$ and $B=NRP$. The certified identities $A^2=B^2=0$, $AB=-P$, $BA=-N$ give **exact** exponentials $H=\exp(aA)=I+aA$ and $G=\exp(bB)=I+bB$. Set $z=ab$. Apply the rightmost factor first. Multiplication in the ordered visible and complementary basis gives

$$
C=GHG^{-1}H^{-1}=
\begin{pmatrix}1+z&az\\bz&1-z+z^2\end{pmatrix},
\qquad \det C=1,\quad \operatorname{tr} C=2+z^2 .
$$

On the fixed unit input and receiver $e_1$, the readings of $C$ and $C^{-1}$ are $1+z$ and $1-z+z^2$. Their mean differs from the identity by $z^2/2$. Their half-difference is $z-z^2/2$. At $z=2$ the readings agree although the loop is nontrivial. At $z=1/4$ they are $5/4$ and $13/16$. A calculation that identifies the half-difference with $z$ would mistake a finite correction for an experimental discrepancy.

### A sharp cost of omitting a term

Run all eight settings $(o,i,j)\in\{-1,1\}^3$. The signs $i,j$ multiply $a,b$, while $o=+1$ selects the loop and $o=-1$ its inverse. Input, cut and calibration stay fixed. Define

$$
D(Y)=\tfrac18\sum_{o,i,j}oij\,Y_{oij}.
$$

The exact table is $Y_{oij}=1+z^2/2+o(ijz-z^2/2)$, so $D(Y)=z$. Constant offsets, each single sign effect and every pair of signs cancel, including the finite correction just found.

For **any** scalar table, let $\mathcal L$ contain all sums of a constant, single sign terms and pairwise products. Then

$$
\min_{L\in\mathcal L}\max_{o,i,j}|Y_{oij}-L_{oij}|=|D(Y)|.
$$

The lower bound follows from $D(L)=0$ and the triangle inequality. Subtract $oijD(Y)$ from the table. The remainder lies in $\mathcal L$ because the eight products of subsets of the three signs are an orthogonal basis on the cube. This attains the bound. It is a conventional full factorial contrast with a specific EMK interpretation. It is the smallest uniform discrepancy for this reduced model class, with no instrument noise assumed.

## ES-20 · A quantitative acceptance rule

For a real receiver write $D_{\rm obs}=g S+d+\sum oij\,e_{oij}/8$, where $S$ is the target contrast in calibrated units. Supply an independently justified positive gain interval $[g_-,g_+]$, a bound $|d|\le d_0$ for residual drift in this contrast and hard bounds $|e_{oij}|\le\epsilon_{oij}$. Then

$$
\nu=d_0+\tfrac18\sum\epsilon_{oij},\qquad
\boxed{\frac{(|D_{\rm obs}|-\nu)_+}{g_+}
\le |S|\le \frac{|D_{\rm obs}|+\nu}{g_-}.}
$$

For the signed interval take the extreme endpoint ratios of $[D_{\rm obs}-\nu,D_{\rm obs}+\nu]/[g_-,g_+]$. The bounds are sharp given this contrast alone and independent interval constraints. Oppositely signed endpoint errors aligned with $oij$ attain the extremes. A common offset cancels. An unbounded systematic error proportional to $oij$ can exactly imitate the effect. Repetitions alone cannot remove that ambiguity. Correlated errors or further constraints can narrow the interval.

Given an application tolerance $\tau$ on the omitted contrast, keep the reduced approximation only if the upper bound is at most $\tau$. If the lower bound exceeds $\tau$, the omitted effect matters. Otherwise report unresolved. This controls only the tested term. For a specified predictor, its other discrepancies still require an independent budget. If the downstream response is known to be $L$-Lipschitz in this term, the propagated contribution is at most $L$ times the upper bound.

**Runnable synthetic record.** With $z=1/4$, sign reversal produces the other two readings $3/4,21/16$. [The labelled eight runs](synthetic_loop.json) have error bounds $1/100$ each, $d_0=1/200$, $g\in[49/50,51/50]$. Thus $\nu=3/200$ and $S\in[47/204,53/196]$.

| Omission tolerance | Decision on the same data |
|---|---|
| $1/5$ | Exceeds tolerance |
| $1/4$ | Unresolved |
| $3/10$ | Within tolerance |

The sign is positive in all three cases. Randomize acquisition order, reset the starting state, repeat with one control disabled and inject a calibrated known contrast. Test for gain changes when a port is reversed. Record failures. A positive contrast identifies an interaction in this protocol and by itself cannot locate its physical source.

These are deterministic bounds. A metrological standard uncertainty cannot simply be substituted for a worst-case bound. Compare [NIST Technical Note 1297](https://www.nist.gov/pml/nist-technical-note-1297) and the [NIST uncertainty glossary](https://www.nist.gov/glossary-term/39291).

## ES-21 · Can a vanishingly small residue drive a finite change?

The larger eigenvalue of $C$ and the logarithmic gain per loop are

$$
\lambda_+=\left(\sqrt{1+z^2/4}+|z|/2\right)^2,\qquad
\log\lambda_+=2\operatorname{arsinh}(|z|/2).
$$

The other eigenvalue is its reciprocal. A desired gain $G_*>1$ on the expanding eigenline after $N$ copies requires and suffices that

$$
|z|\ge G_*^{1/(2N)}-G_*^{-1/(2N)}.
$$

For example a fourfold eigenmode gain in one loop needs $|z|\ge3/2$. This minimum depends on the gain, the horizon and the preparation. It is not a universal unit of motion.

**Fixed input, with no preparation of an eigenvector.** For integers $n\ge1$ choose $a=1/n$, $b=(2n^2+1)/(n(n^2+1))$, $N=n^2$, and $t=1+1/N$. Then $z=t-1/t$ is positive and less than $2/N$. The eigenvalues are $t^2,t^{-2}$. For $Y_m=e_1^\top C^m e_1$, Cayley–Hamilton and the two initial readings give

$$
Y_m=c\,t^{2m}+(1-c)t^{-2m},\qquad c=(t+1)/(t^2+1).
$$

Here $0<c<1$. All entries of $C$ are nonnegative, so the contribution that stays in the first channel gives $Y_N\ge(1+z)^N\ge1+Nz\ge5/2$. The upper bound is $Y_N\le t^{2N}<9$ by the binomial expansion and $\sum_{j\ge0}1/j!<3$. For any specified positive cutoff, a finite $n$ therefore places the single-loop residue below it while the repeated visible reading is at least $5/2$ times its initial value. As a classical check, $Y_N$ tends to $e^2$. Taking a limit is unnecessary for the finite claim.

### An acceptance rule for a duration

Write $\Delta_m=Y_m-Y_{m-1}$. Cayley–Hamilton gives $\Delta_1=z$, $Y_0=1$ and $\Delta_{m+1}=\Delta_m+z^2Y_m$. Thus for $z\ge0$ both $Y_m$ and its forward increments are polynomials with nonnegative coefficients. If the calibrated interval is $[l,u]\subset[0,\infty)$ then the sharp range of the departure from the identity after $m$ copies is $[Y_m(l)-1,Y_m(u)-1]$. Compare these endpoints with the allowed error on that forecast. This assumes the same loop throughout, no intermediate reset and no additional process noise. The extra CLI option applies only to that model.

For $n=10$, $z=201/10100$ is below a two-percent single-loop tolerance in normalized units. Exact rational powers give $7.2<Y_{100}<7.3$ starting from one. The same omission is inadmissible after 100 loops. The eight acquisition settings used to calibrate $z$ are reset between trials. The repeated trajectory is a separate prediction.

**Controls.** Commuting shears $H(a),H(b)$ can move a vector. At $a=b=1$, $H$ and $G$ fail to commute yet $(HG)^3=-I$, so the open product is periodic. The growing loop can be undone by the inverse loop. The shears exchange amplitude with the controls and do not conserve the positive Euclidean norm. Repetition increases the operation count and the total control variation. No claim of cost-free growth, entropy production or a clock follows.

### Minimum scale and interpretation

There is no positive lower floor on this bracket signal when arbitrarily weak real controls are admitted. A discrete control alphabet, fixed resource budget or physical clock could change that conclusion and must be stated. The Planck length $\ell_P=\sqrt{\hbar G/c^3}$ is a dimensional combination of independently supplied constants. A minimal measurable length is a further physical hypothesis. These dimensionless controls provide no conversion to metres. See [CODATA via NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) and [Hossenfelder, Minimal Length Scale Scenarios for Quantum Gravity](https://arxiv.org/abs/1203.6191).

The example makes the role of the exponential precise through repeated composition. Neither an infinite series nor an irregular prime gap by itself specifies two operations, an observer and a failed return. Such an application would need its own testable protocol.
