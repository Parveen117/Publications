# L0 Rank-One Seam-Jet Schur Exact Core

## Classification

`PROVED`

Scope: exact structural algebra on rational cut-scalar packets. The actual
completed-Weil source binding and endpoint promotion remain open.

This capsule implements the exact finite algebra of the rank-one seam-jet
endpoint route stated in MP 07l1, equations EC10--EC12. It is an endpoint
**engine**, not an endpoint promotion.

Pinned source:

```text
repository  Parveen117/MP
commit      b8dff4583952723a84b639fd91758d9e41c4f628
path        papers/rh_initial_journey/sections/
            07l1_equivalent_endpoint_closures.tex
blob        b66ad96fe532cfee80882c8d960ef556eb0627a1
```

## 1. Exact packet

Let

```text
A_reg  exact real-rational symmetric positive-definite n x n matrix
J      one exact cut-scalar row, shape 1 x n
tau    exact positive rational scalar
```

and define

\[
K_0=A_{\rm reg}-\tau J^\dagger J.
\]

The strict positivity of \(A_{\rm reg}\) is checked by exact rational
\(LDL^T\) factorization. The dagger is the native orientation reversal of
`NativeCutScalar`; transpose is not accepted as a substitute.

## 2. Scalar obstruction

Put

\[
\sigma_J=\tau J A_{\rm reg}^{-1}J^\dagger.
\]

Because the threshold fibre is scalar, \(\sigma_J\) is a nonnegative exact
rational. Exact congruence gives

\[
K_0
=A_{\rm reg}^{1/2}
 \left(I-\tau A_{\rm reg}^{-1/2}J^\dagger J
 A_{\rm reg}^{-1/2}\right)
 A_{\rm reg}^{1/2}.
\]

The middle rank-one operator has exactly one possible nonzero eigenvalue,
namely \(\sigma_J\). Therefore

\[
\boxed{K_0\ge0\iff \sigma_J\le1.}
\]

The exact inertia trichotomy is

```text
sigma_J < 1  -> inertia(K0) = (0, 0, n)
sigma_J = 1  -> inertia(K0) = (0, 1, n-1), if J != 0
sigma_J > 1  -> inertia(K0) = (1, 0, n-1)
```

At threshold, the engine constructs

\[
x=A_{\rm reg}^{-1}J^\dagger
\]

and verifies exactly that \(K_0x=0\).

## 3. Native invariances

The verifier checks two invariances without floating eigensolvers:

1. Global quarter-turn rotation \(J\mapsto\iota J\) leaves both
   \(J^\dagger J\) and \(\sigma_J\) unchanged.
2. An exact invertible rational chart
   \(A\mapsto U^TAU,\ J\mapsto JU\) preserves the scalar obstruction and
   the inertia of \(K_0\).

A planted oriented packet also verifies that replacing dagger by transpose
produces a non-Hermitian update and is rejected.

## 4. Executable calibration

The five-label fixture uses

\[
A_{\rm reg}=\operatorname{diag}(2,3,5,7,11),
\qquad
J=(1+\iota,1,0,0,0).
\]

Since

\[
J A_{\rm reg}^{-1}J^\dagger
=\frac{|1+\iota|^2}{2}+\frac13
=\frac43,
\]

the three exact choices

```text
tau = 3/8  -> sigma_J = 1/2
tau = 3/4  -> sigma_J = 1
tau = 9/8  -> sigma_J = 3/2
```

exercise the positive, threshold and supercritical regimes.

## 5. Adversarial controls

The focused suite rejects:

```text
nonpositive tau;
semidefinite or indefinite A_reg;
nonsymmetric A_reg;
rank-two data disguised as a scalar seam jet;
dimension mismatch;
transpose substituted for dagger;
orientation-dependent scalar output;
chart-dependent inertia;
more than one negative direction from a rank-one update;
floating eigensolvers and tolerance-based theorem decisions.
```

## 6. What this closes

This branch closes the exact algebraic implication

\[
\boxed{
A_{\rm reg}>0
\quad\Longrightarrow\quad
K_0\ge0
\iff
\tau J A_{\rm reg}^{-1}J^\dagger\le1
}
\]

for exact rational cut-scalar packets.

This is the theorem-sized engine needed by endpoint route (e). It avoids the
currently ambiguous local-coercivity calibration in route (d).

## 7. What remains open

The following actual completed-Weil objects are not supplied by this capsule:

```text
actual A_reg;
actual tau;
actual full five-label J_Sigma;
pipeline-to-07l1 normalization;
outward error bounds for those bindings.
```

Consequently this capsule does **not** establish

```text
K0 >= 0;
D04 endpoint promotion;
Riemann Hypothesis.
```

The next source-binding task is precise: construct the actual normalized
five-label packet, prove `A_reg > 0`, and feed its exact/outward values to this
unchanged scalar engine.
