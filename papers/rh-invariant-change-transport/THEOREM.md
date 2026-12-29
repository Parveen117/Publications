# ICT — Invariant-change transport of the actual Riemann source

28 December 2026. Recognition Kernel / Lambda tower continuation.

## Result and source lineage

The stationary cut generator in [SGC](https://github.com/Parveen117/Publications/blob/3c458a84c4bdc8a0abf5132248b724d09fea22b4/papers/layered-shunya/GENERATOR_CLOSURE.md) motivates treating the law carrying readings as the retained object, rather than a particular reading. Here we derive a specific constant generator on the *actual* completed Riemann source, with exact finite-depth flux, and prove what that generator can and cannot force. It is not an identification of the cut-path parameter in SGC with a physical time or with the logarithmic dilation parameter below.

Retained antecedents, pinned at Publications `ea5c6c7673d9d951d16ac41cece9cb32ef8ea4ad`:

- [ILC](https://github.com/Parveen117/Publications/blob/ea5c6c7673d9d951d16ac41cece9cb32ef8ea4ad/papers/native-infinite-layer-cut/THEOREM.md): actual moment functional, compression, all-order positivity equivalence.
- [LAT](https://github.com/Parveen117/Publications/blob/ea5c6c7673d9d951d16ac41cece9cb32ef8ea4ad/papers/native-layer-anchor-transport/THEOREM.md): exact moment transport, not autonomous at finite depth.
- [CWR-T2/T3](https://github.com/Parveen117/Publications/blob/ea5c6c7673d9d951d16ac41cece9cb32ef8ea4ad/RH_CUT_WAVE_RETURN.md): actual Chebyshev return generating function, uncancelled poles and exponential limsup detector.
- [NIF-T1](https://github.com/Parveen117/Publications/blob/ea5c6c7673d9d951d16ac41cece9cb32ef8ea4ad/RH_INFINITY_CUT_FIXED_POINT.md): actual infinite-anchor normalized germ and moment limit.

The coefficients below are the generalized Li coefficients already present in classical mathematics (at b=1/2, the ordinary Li coefficients). See S. K. Sekatskii, [Generating functions for the generalized Li's sums](https://arxiv.org/abs/1411.6209), and [Generalized Bombieri–Lagarias theorem](https://umj.imath.kiev.ua/index.php/umj/article/view/2139). We do not claim priority for the criterion, generating function, or CWR growth law. This continuation establishes the exact integrated native return / Li transport, its finite boundary balance and a quantitative two-sided bounded-block sign obstruction. No literature-wide originality claim is made.

## ICT-T1. Integrated integer returns are precisely the generalized Li sequence

Let X(t) be the retained entire source X(w²)=ξ(1/2+w), q=X'/X, a=b², b≥57/2. Put L(w)=ξ'(1/2+w)/ξ(1/2+w)=2w q(w²), C(b)=2bL(b)=4a q(a)>0. The ILC moments are
```
c_j(b)=(-a)^j q^(j)(a)/(j! q(a)),    c_0=1.
r_k(b)=ℒ_a[T_k(2y−1)],                r_0=1.
```
T_k is the kth Chebyshev polynomial. CWR-T2 gives the germ identity
```
F_b(z)=1+2 Σ_(k≥1) r_k(b) z^k
      = L(b(1−z)/(1+z))/L(b).
```
Define λ_n(b) without assuming positivity or RH by the locally analytic logarithm
```
log(ξ(1/2+b(1+t)/(1−t))/ξ(1/2+b))
    = Σ_(n≥1) λ_n(b) t^n/n,       λ_0=0.
```
The logarithm takes value zero at t=0; the derivative is a single-valued meromorphic function. Set ℓ_n=λ_n/C, ℓ_0=0. Then exactly
```
ℓ_n = n + 2 Σ_(k=1)^(n−1) (n−k)(−1)^k r_k,
ℓ_(n+1)−2ℓ_n+ℓ_(n−1) = 2(−1)^n r_n,   n≥1.
```

**Proof.** Differentiate the logarithm:
```
D_b(t) := Σ_(n≥1) λ_n(b)t^(n−1)
        = 2b/(1−t)^2 L(b(1+t)/(1−t))
        = C(b) F_b(−t)/(1−t)^2.
```
The series of (1−t)^−2 gives the first identity by coefficient comparison, and taking a second difference gives the second, including n=1. Thus one linear integrated return sequence and the entire native integer-wave germ determine each other. The normalization C is retained; it is not free data.

Under RH, CWR gives a positive probability measure on the unit circle with real moments r_k. At angle θ, the expression on the right for ℓ_n is the integral of
```
n+2 Σ_(k=1)^(n−1) (n−k)cos(k(θ+π))
  = |Σ_(j=0)^(n−1) exp(ij(θ+π))|².
```
This is nonnegative and its zero set on the circle is finite. The actual source has infinitely many distinct support points, so λ_n>0 for every n. We prove the converse quantitatively in T3. This proof uses the *actual* infinite source, not a fitted finite matrix.

## ICT-T2. A constant generator and exact seam flux

Write τ=log b, an anchor coordinate (not physical time), w=b(1+t)/(1−t). Differentiating shows ∂_τ w=w=(1−t²)∂_t w/2. For the unnormalized logarithm germ g_b(t)=log ξ(1/2+w), the change law is
```
∂_τ g = A g,     A=(1−t²)/2 ∂_t.
```
On changing b to be^u, the argument of the old germ undergoes the exact translation
```
t ↦ (t+h)/(1+ht),   h=tanh(u/2).
```
This follows by setting b(1+φ)/(1−φ)=be^u(1+t)/(1−t). The transformations compose by addition in u. For the derivative germ D_b=∂_t g_b, differentiation of the first transport law gives the anchor-independent generator
```
∂_τ D = K D,
K D = ((1−t²)D'−2tD)/2.
```
The exact coefficient form, valid unconditionally, is
```
∂_τ λ_n = n/2 (λ_(n+1)−λ_(n−1)), n≥1.
```
In particular the complete sequence is carried by a single generator, rather than one arbitrarily chosen motion at each depth. It is a germ identity: finite prefixes need a boundary input, and no existence of a bounded or self-adjoint operator on an infinite sequence Hilbert space is assumed. The branch of the logarithm when writing g is local; D and all coefficient identities are branch-independent.

For any N≥1, put E_N(b)=Σ_(n=1)^N λ_n(b)^2/n. Then
```
∂_τ E_N = Σ_(n=1)^N λ_n(λ_(n+1)−λ_(n−1))
        = λ_N λ_(N+1).
```
Every interior term cancels by index exchange; λ_0=0 removes the lower boundary. The change of finite energy is exactly its single boundary seam flux. This is a quadratic *mathematical* balance, not an asserted physical energy. Formally K is skew with respect to weights 1/n on finite support, but E_infinity need not be finite; do not infer an infinite norm conservation law by summing.

The native moments give an independent identity check. LAT-T1 with log b rather than log a gives
```
∂_τ c_j=2[(j+c_1)c_j−(j+1)c_(j+1)], ∂_τ c_0=0,
∂_τ C=2(1−c_1)C,
∂_τ ℓ_n = n/2 (ℓ_(n+1)−ℓ_(n−1))−2(1−c_1)ℓ_n.
```
The replay proves these coefficient and flux identities as exact polynomials in the c_j, rather than comparing floating-point slopes.

**Limit.** The generator is not positive-cone preserving on arbitrary sequences: λ=(1,0,0,...) gives ∂_τ λ_2=−1. A proof of constant change therefore cannot by itself close RH. The *source-specific* sign of its flux remains to be proved.

## ICT-T3. An off-critical zero forces both signs in bounded blocks

Fix b≥57/2. Assume an off-line zero exists. By the functional equation and conjugation there is a zero ρ=1/2+w with Re w>0. In the t-plane, each such zero gives a pole
```
t_j=(w_j−b)/(w_j+b),  |t_j|<1.
```
For D_b(t)=∂_t log ξ(1/2+b(1+t)/(1−t)) the residue at t_j is exactly m_j, the positive multiplicity of that zero: a local factor (t−t_j)^m_j has logarithmic derivative m_j/(t−t_j). The Cayley map has nonzero derivative, so distinct zeros yield distinct poles and no cancellation occurs. No pole lies on positive real t inside the unit disk, since that maps to real s>1. Because zeros have bounded Re w and discrete heights, |t_j|→1 for unbounded height. The minimum pole radius R<1 is attained by finitely many poles. Take this full nearest set, write t_j=R exp(iθ_j), and choose R' between R and the next larger pole radius (or 1 if none). The subtracted function H(t)=D_b(t)−Σ_j m_j/(t−t_j) is holomorphic on a neighborhood of |t|≤R'. Cauchy's estimate yields
```
R^n λ_n = −S_n + e_n,
S_n=Σ_j m_j exp(−inθ_j)∈R,
|e_n| ≤ sup_(|t|=R') |H(t)| R' (R/R')^n.
```
Reality follows from conjugate pairing. This controls contributions from all other zeros, not just an isolated single pair.

Let M=Σ m_j and Q=Σ m_j². For any consecutive length-K block of integer indices, finite geometric sums give
```
|avg S_n| ≤ (2/K) Σ_j m_j/|1−exp(−iθ_j)|,
|avg |S_n|²−Q| ≤ (2/K) Σ_(i≠j) m_i m_j/|1−exp(i(θ_i−θ_j))|.
```
Every denominator is nonzero, since no t_j lies on the positive real axis and the nearest poles are distinct. Choose K large enough that these bounds are at most Q/(4M) and Q/2, respectively. Such a K depends on the actual nearest-pole set, not on the block's starting index. Since |S_n|≤M, avg |S_n|≥avg S_n²/M≥Q/(2M). The positive and negative parts (|S_n|±S_n)/2 both have average at least Q/(8M). Therefore each block contains one S_n≥Q/(8M) and one S_n≤−Q/(8M).

Choose n_0 so that the bound on |e_n| is ≤Q/(16M) for all n≥n_0. Then **every** block of K consecutive indices starting at n≥n_0 contains a p and a q with
```
λ_p ≤ −Q/(16M) R^(−p),
λ_q ≥  Q/(16M) R^(−q).
```
This is a two-sided quantitative sign obstruction, not merely a limsup or a single unspecified negative coefficient. It proves the converse of T1: positivity of every λ_n at any one fixed anchor is equivalent to RH. The constants depend on the hypothetical actual poles and analytic remainder; we do not claim an unconditional numerical witness depth for a hypothetical off-line zero.

For a particular off-line zero w=δ+iγ with δ>0, the individual exponential gain is R_w(b)^−1=|(w+b)/(w−b)|. Its logarithm equals
```
artanh(2bδ/(b²+|w|²)).
```
The argument increases up to b=|w| and decreases afterwards, so the best anchor in b≥57/2 is b=max(57/2,|w|). If |w|≥57/2 its peak log gain is artanh(δ/|w|). This is an exact visibility optimization for a specified hypothetical defect, not proof that such a defect exists or a bound on the optimal unknown global witness.

## ICT-T4. RH is equivalent to local nonnegative boundary flux at every depth

On the actual anchor interval b>57/2, the following are equivalent:
1. RH.
2. At every depth N and every anchor in some nonempty open subinterval I, ∂_τ E_N(b)≥0.
3. At a fixed allowed anchor every λ_n(b)>0.

T1 and T3 give 1⇔3, and 1⇒2 by T2. For 2⇒3 at some anchor, note that λ_n as a function of b is real analytic throughout b>57/2 (the defining center lies in the zero-free Euler half-plane). No λ_n is identically zero there: NIF-T1 gives c_j(b)→binom(2j,j)/4^j, the moments of the arcsine measure on (0,1). For every fixed k≥1, its Chebyshev mean T_k(2y−1) is zero, by y=(1+cos θ)/2 and uniform θ on [0,π]. Thus r_k→0 and T1 gives ℓ_n→n>0 for each fixed n. Each analytic zero set is discrete in the interval; their countable union cannot cover I. Select b in I avoiding this union. At this b all λ_n are nonzero, λ_1=C>0, and T2 plus assumption 2 imply λ_N λ_(N+1)>0 for all N. Induction gives λ_n>0 for every n, and T3 gives RH. This completes the proof. The criterion requires every depth on an open interval; a finite number of positive flux values, or a single anchor with possible zero separators, is not a substitute.

## ICT-T5. Exact replay, negative control and scope

The verifier reads the archived actual ILC certificate at `papers/native-infinite-layer-cut/CERTIFICATE.json`, pinned SHA256 `1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d` (recorded at `07dc290add2577dd9f95d27d352f4cf00e0c8f70`). It checks the raw hash, source flags and s=29, b=57/2, a=3249/4 before consuming the 16 exact rational moment intervals. This transfers archived source evidence; no new arithmetic ζ evaluation or independent source verification is asserted. It proves 15 second-difference identities, 15 generator rows, 15 normalized polynomial flux identities; it encloses 16 strictly positive normalized Li coefficients and 15 strictly positive actual finite energy derivatives at that anchor. See `CERTIFICATE.json`.

The even real polynomial control with zeros ±w, ±conjugate(w) uses b=1, w=21/89−176i/89 and t-pole inverses (11/10)(3/5+4i/5), its conjugate, and their reciprocals. This is separate from actual ζ and uses a synthetic anchor. Its coefficients are λ_n=4−Σ_j t_j^(−n) by explicit rational logarithmic derivative, with no complex floating point or fitted model. It satisfies precisely the same generator and flux law, λ_1>0, but first λ_n<0 at n=7 and first negative seam flux at N=6. The matching on-line control has all 160 tested λ_n positive. With R=10/11, K=20, n_0=44, the proof guarantees both signs in every length-20 block from n≥44, with scaled absolute margin 1/16; 98 finite blocks are explicitly replayed (see exact count in certificate). This demonstrates why generator stationarity alone does not force critical-line positivity. The derivation of T3, rather than the finite checks, establishes the infinite conditional conclusion.

Replay from this directory:
```sh
python3.12 -IB verify.py --output CERTIFICATE.json
```
For a separately archived copy, provide the same raw source file via `--source PATH`.

**Closure decision.** The change-as-object ontology has now yielded an actual constant dilation generator, an exact integrated native return, a finite seam-flux law, and a sharper two-sided hypothetical instability witness. The missing RH theorem is nonnegative boundary flux for every N on any open anchor interval (or an equivalent all-order actual source inequality). The new balance law identifies the boundary at which that proof must work. Neither the generator identity nor the finite replay settles this sign; the negative control rules out a source-free argument. Existing frozen RH/SGC results remain unchanged.
