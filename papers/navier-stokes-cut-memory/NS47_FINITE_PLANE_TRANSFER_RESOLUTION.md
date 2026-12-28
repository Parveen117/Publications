# NS-47 — Every fixed plane observer is paid; the signed burst escapes its cut

9 December 2026. NS-45 proves that whole-plane kinetic exchange is
energy-paid but leaves whole-plane **enstrophy** exchange as a signed
derivative-sensitive transfer. NS-46 constructs actual smooth
fixed-energy flows on which its positive time integral grows as
`c ell`. Here the transfer to **any fixed finite horizontal Fourier
observer** is paid absolutely from energy. The NS-46 burst must
therefore pass above every preassigned finite cut; a quantitative
lower bound on a cut that captures it follows. These are different
smooth data on shrinking certified intervals, not one cascade
or a global regularity theorem.

## 1. A finite-cut plane-transfer identity

Use NS-45's smooth unforced solution `u`, vertical average `U=P_0u`,
off-plane field `z=(I-P_0)u`, Reynolds tensor `R=P_0(z tensor z)`,
plane force `F=P_0B(z,z)` and energy `E=||u(0)||_2²`.
Let `P_K^h` retain horizontal Fourier frequencies `|k_h|<=K`
on the unit two-torus, where `K>=1`, and define the signed
plane enstrophy transfer *into this readout* by

\[
 \mathcal T_{W,K}(t)
 :=\langle\Delta_h P_K^hU,P_K^hF\rangle
 =-\int_{\mathbb T^2}
     R:\nabla_h\Delta_h P_K^hU\,dx_h.
                                                        \tag{1}
\]

Both equalities are exact. The first projection on `F`
is redundant when paired with `P_K^hU`; the full Leray
projection disappears against the solenoidal test
`Delta P_K^h U`. Integration by parts turns the
projected divergence into the second expression.
For a smooth solution at fixed time,
`T_(W,K)->T_W` as `K->infinity`, but the time-integrated
limit near a putative singular endpoint is **not** claimed
uniform in `K`.

## 2. NS47-T1 — an absolute bound for each finite readout

Bernstein's elementary Fourier estimate gives

\[
 \|\nabla_h\Delta_hP_K^hU(t)\|_2
 \le (2\pi K)^2\|\nabla_hU(t)\|_2.
                                                        \tag{2}
\]

Use NS-42 (9), the full energy law and Cauchy–Schwarz
in time in (1). For every smooth interval `[0,T]`,

\[
 \begin{aligned}
 \int_0^T|\mathcal T_{W,K}(t)|dt
 &\le (2\pi K)^2
   \left(\int_0^T\|R\|_2^2dt\right)^{1/2}
   \left(\int_0^T\|\nabla U\|_2^2dt\right)^{1/2}\\
 &\le C K^2\frac{E^{3/2}}{\nu}.
 \end{aligned}                                        \tag{3}
\]

The same constant works for all `T` within smoothness,
all smooth initial profiles of the displayed energy,
and every cut `K`; the **factor `K²`** is essential
to the statement. This result pays the whole plane's
kinetic exchange when no derivatives are added (NS-45),
and pays the enstrophy transfer after fixing a finite
horizontal resolution. It does not bound the supremum
over all `K` or the complete transfer.

## 3. NS47-T2 — the NS-46 burst is necessarily above the cut

Take NS-46's fixed-energy smooth family `u_ell` and
its certified interval `0<=t<=t_ell`. Its full signed
transfer is positive throughout that interval and
obeys `int T_W dt>=c_0 ell` by NS-46 (15)–(16).
Subtract (3) **before** taking a positive part:

\[
 \begin{aligned}
 \int_0^{t_\ell}
  [\mathcal T_W[u_\ell](t)-
        \mathcal T_{W,K}[u_\ell](t)]dt
 &\ge c_0\ell-C K^2E^{3/2}/\nu,\\
 \int_0^{t_\ell}
  [\mathcal T_W[u_\ell](t)-
        \mathcal T_{W,K}[u_\ell](t)]_+dt
 &\ge c_0\ell-C K^2E^{3/2}/\nu.
 \end{aligned}                                        \tag{4}
\]

Thus for each fixed `K` the positive unresolved
plane-transfer time integral grows at least linearly
along this smooth family. More generally the leading
growth persists whenever `K=K_ell=o(sqrt(ell))`.
If a cut is claimed to capture at least half the
full signed burst in the sense that

\[
 \int_0^{t_\ell}\mathcal T_{W,K_\ell}(t)dt
 \ge \tfrac12 c_0\ell,
                                                        \tag{5}
\]

then the absolute upper bound (3) forces

\[
 K_\ell\ge c\left(\frac{\nu}{E^{3/2}}\right)^{1/2}
                 \ell^{1/2}.                       \tag{6}
\]

The constant `c>0` can depend on the fixed compact
NS-46 seed and the normalization of `c_0`; (6) is a
**necessary lower resolution**, not a matching cut
construction. It does not say the actual active scale
is only `sqrt(ell)`; the seed is spatially concentrated
at scale `1/ell`.

At any fixed smooth time the decomposition
`T_W=T_(W,K)+(T_W-T_(W,K))` is exact. NS-47 proves
the first term is absolutely energy-paid over time
for each `K` and exhibits a genuine dynamic family
where the second has large positive time integral.
It does not show that one trajectory forces the
required resolution to infinity near a finite time.

| Claim | Status |
| --- | --- |
| Fixed-plane observer transfer (1) | Fourier projection, Leray pairing and integration by parts |
| Energy-paid fixed-resolution budget (2)–(3) | NS-42 plane stress, kinetic energy and Bernstein |
| Unresolved signed burst and minimum cut (4)–(6) | NS-46 dynamic lower bound and (3) |
| Complete-datum all-scale continuation | Not established |
