# T10 Adaptive E5 Numerical Refinement

## Purpose

The diagonal T03 theorem assigns the E5 numerical block the budget

\[
\|E5_k\|\le \frac{\eta_k}{6}.
\]

One fixed floating-point configuration cannot satisfy this as
\(\eta_k\downarrow0\) unless its error is exactly zero. T10 replaces the fixed
configuration by a validated adaptive schedule.

## Certified numerical moduli

Assume the native implementation supplies uniform outward bounds

\[
\begin{aligned}
E_{\rm solve}(r)&\le C_s r,\\
E_{\rm quad}(h)&\le C_q h^p,\\
E_{\rm win}(R)&\le C_w e^{-aR},\\
E_{\rm round}(b)&\le C_r2^{-b},
\end{aligned}
\]

where all constants are independent of the positive shift in the endpoint
range under consideration.

These are theorem inputs, not numbers fitted from the resulting FH15 residual.

## Adaptive schedule

Set

\[
\tau_k=\frac{\eta_k}{48}.
\]

Choose

\[
\begin{aligned}
r_k&=\frac{\tau_k}{C_s},\\
h_k&=\left(\frac{\tau_k}{C_q}\right)^{1/p},\\
R_k&=\max\left\{0,\frac{1}{a}\log\frac{C_w}{\tau_k}\right\},\\
b_k&=\max\left\{2,\left\lceil\log_2\frac{C_r}{\tau_k}\right\rceil\right\}.
\end{aligned}
\]

Then each of the four numerical errors is at most \(\tau_k\). Therefore

\[
\boxed{
E_{\rm solve}+E_{\rm quad}+E_{\rm win}+E_{\rm round}
\le 4\tau_k
=\frac{\eta_k}{12}
<\frac{\eta_k}{6}.
}
\]

The unused half of the E5 budget is retained as an outward-enclosure reserve.

## Resource behaviour

As \(\eta_k\) decreases:

```text
solve tolerance          decreases;
quadrature mesh          decreases;
window radius            increases;
working precision        increases;
grid size                increases.
```

Thus the numerical family is genuinely adaptive and its error tends to zero.

## Fixed-configuration no-go theorem

Let a fixed numerical configuration have positive total error \(e>0\). Since
E5 is allotted \(\eta/6\), the configuration necessarily fails whenever

\[
\eta<6e.
\]

Consequently a fixed double-precision calculation, however accurate at one
positive shift, cannot by itself certify the endpoint sequence.

## Promotion rule

T10 returns `PROVED_T10_ADAPTIVE_E5_NUMERICAL_REFINEMENT` only when all four
native error moduli are separately marked `PROVED`:

```text
solve residual to FH15/operator error;
quadrature error in the native event norm;
real-line window tail;
validated-arithmetic rounding enclosure.
```

If even one modulus remains open, the schedule is still constructed but the
classification remains

```text
OPEN_T10_ADAPTIVE_E5_NUMERICAL_REFINEMENT.
```

This prevents a chosen tolerance from being mistaken for a proved error bound,
a surprisingly durable human tradition.

## Relation to T09

Once the four native moduli are pinned, T10 supplies a vanishing E5 family for
the T09 diagonal selector:

\[
\varepsilon_5(n_k)\le\frac{\eta_k}{6}.
\]

The remaining T03 source obligations are E1, E2, E3, E4 and E6. T10 alone does
not prove the endpoint projection defect or RH.
