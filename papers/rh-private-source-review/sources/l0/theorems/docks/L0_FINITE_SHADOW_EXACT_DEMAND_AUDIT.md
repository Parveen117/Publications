# L0 Finite-Shadow Exact Rank-One Demand Audit

## Classification

`PROVED`

Scope: the pinned six-node real-symmetric D04 shadow only. This capsule does
not identify the completed-target seam jet and does not promote the endpoint.

## 1. Subject and provenance

The audit consumes the exact bytes of the Fable/Claude six-node D04 ladder:

```text
origin branch   claude/t01d-adapter-lab
origin commit   d4e4d5ccb0f45cccc3e5abaed8f0ec95a2479459
origin path     claude_lab/d04_groundwork/d04_ladder_arrays.json
origin blob     bbf024f9f788529d27af6098a4644807108b49c4
operator pin    b9891991781606945df8a6f404c72972240eeb53
state pin       f9e2f71c2d0ef7db239d7e12b18394eff8e83a1e
local path      provenance/d04/D04_LADDER_ARRAYS_FABLE_PIN.json
```

The ladder nodes are

```text
0.01, 0.005, 0.002, 0.001, 0.0005, 0.0001.
```

## 2. Exact critical-mass formula

At each node let

\[
B_\eta=\operatorname{ReSym}(K_\eta-\eta I)
\]

be the declared real-symmetric finite shadow. Its exact inertia is

\[
\operatorname{In}(B_\eta)=(1,0,4).
\]

An exact negative congruence witness \(v_\eta\) is extracted at the declared
lower wall. For the rank-one update

\[
B_\eta+tP_{v_\eta},
\qquad
P_v=\frac{vv^T}{v^Tv},
\]

the matrix determinant lemma gives the unique critical mass

\[
\boxed{
 t_*(\eta)
 =-\frac{v_\eta^Tv_\eta}
 {v_\eta^TB_\eta^{-1}v_\eta}.
}
\]

This is evaluated with exact `Fraction` arithmetic. Bisection remains only a
negative control and is not used as the certificate value.

For every node the audit proves exactly:

```text
B_eta has one negative direction;
t < t_* remains adverse;
t = t_* has one-dimensional kernel;
t > t_* is strictly positive;
the determinant-lemma factor vanishes exactly at t_*;
the old bisection bracket contains t_*;
a wrong boundary-axis line does not heal the defect.
```

The guarded positive matrix is then fed into the independent route-(e) engine,
which reconstructs the original adverse shadow exactly and reports the expected
supercritical rank-one Schur scalar.

## 3. Two exact embeddings

The original Fable witness loads real entries using

```python
Fraction(float(c["re"]))
```

so this audit preserves that **binary exact** embedding. It also performs an
independent **decimal exact** embedding directly from the committed JSON
strings. The two results are reported separately rather than silently treating
binary floats and decimal literals as the same mathematical object.

## 4. New result: the ratio is nearly, but not exactly, constant

The earlier G5 report displayed one limited-denominator value for
\(t_*/\eta_c\). Exact determinant-lemma evaluation proves that the six ratios
are **not identical**.

| eta | binary-exact `t_*/eta_c` | decimal-exact `t_*/eta_c` |
|---:|---:|---:|
| 0.01 | 1.0000000017579590 | 1.0000000017574273 |
| 0.005 | 1.0000000017937616 | 1.0000000017936375 |
| 0.002 | 1.0000000018541580 | 1.0000000018551870 |
| 0.001 | 1.0000000018296265 | 1.0000000018293849 |
| 0.0005 | 1.0000000018586340 | 1.0000000018594300 |
| 0.0001 | 1.0000000018527593 | 1.0000000018530957 |

Thus

\[
\boxed{
 t_*(\eta)=\eta_c\bigl(1+\varepsilon_\eta\bigr),
 \qquad
 \varepsilon_\eta\approx1.8\times10^{-9},
}
\]

with a small but exact node-dependent drift. The observed common rational was a
rounding/limited-denominator shadow, not an exact invariant.

This correction strengthens the program: the one-line structure is exact, while
the scalar price is allowed to vary honestly with the node.

## 5. Hosted verification

```text
Python             3.12.13
GitHub Actions run 31648003606
structural tests   14/14 PASS
shadow tests       8/8 PASS
route-e certificate
  4059a83a4194cab35d1049adcfffb7b9fc50e4f40c7c1be152b64fcccb463f09
shadow certificate
  f943d89c08d8c3112564fb87c3592afb6175e8d4ab1efc0033e8aad9d2079711
status
  PASS_L0_FINITE_SHADOW_EXACT_RANK_ONE_DEMAND_AUDIT
```

## 6. What this establishes

On the pinned real-symmetric finite shadow, the endpoint defect is exactly a
rank-one Schur obstruction. Its critical supply is computable without an
eigensolver or tolerance:

\[
\boxed{
\text{one adverse line}
\longleftrightarrow
\text{one exact scalar threshold }t_*(\eta).
}
\]

This is a strong finite realization of endpoint route (e).

## 7. Claim boundary

This capsule does not identify the shadow line with the completed-target
\(J_\Sigma\). It does not construct the actual completed objects
\(A_{\rm reg},\tau,J_\Sigma\), and it does not control the discarded complex
packet or continuum transfer errors.

Therefore the following remain open:

```text
actual route-(e) source binding;
D04 completed endpoint;
K0 >= 0;
Riemann Hypothesis.
```

The next load-bearing task is no longer algebraic. It is the source-binding map

\[
(A_{\rm reg},\tau,J_\Sigma)
\longmapsto
\tau J_\Sigma A_{\rm reg}^{-1}J_\Sigma^\dagger,
\]

with outward normalization and continuum errors. Once those inputs are lawfully
bound, the already-certified scalar engine decides the endpoint sign.
