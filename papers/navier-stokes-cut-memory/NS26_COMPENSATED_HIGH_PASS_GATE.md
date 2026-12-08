# NS-26 — The compensated high-pass balance gate

9 December 2026. NS-23 isolates the high-pass self-stretching
source behind a finite observer. This stage subtracts the
*same high-pass field's actual viscous enstrophy loss* before
taking a positive part. The resulting signed excess is a
sharper continuation gate than positive stretching alone.
It still has no known all-data bound; the fixed-energy
concentration family rules out an energy-only shortcut.

## 1. Exact net balance at a finite observer

Use NS-23's mean-zero unforced notation at one fixed N>=1:
v=P_Nu, w=Q_Nu, W=||grad u||_2²/2,
V_v=||Delta v||_2², V_w=||Delta w||_2².
The two V terms sum to the full V by Fourier
orthogonality. Define the scalar high-pass net balance

\[
 \Gamma_N(t)=\mathcal M(w(t))-\nu V_w(t)
 =-4\int_{\mathbb T^3}\det S(w(t))\,dx
    -\nu\|\Delta w(t)\|_2^2.                 \tag{1}
\]

This is not a separate high-pass evolution equation:
w feels mixed forcing from v. It is a typed part of
the **full** enstrophy ledger. NS-23 (1),(8a) give

\[
 \boxed{W'+\nu V_v
  =\Gamma_N+H_N^{\rm low}+C_N.}             \tag{2}
\]

The low-return source has the finite absolute time budget
NS-23 (5). The mixed/low part satisfies the sharpened
transport bound |C_N|<=A_N W with
A_N=C(1+N)^(5/2)*sqrt(E).

## 2. NS26-T1 — a fixed-cut compensated continuation criterion

From (2),

\[
 \boxed{W'+\nu V_v
 \le(\Gamma_N)_++|H_N^{\rm low}|+A_NW.}     \tag{3}
\]

If T_*<infinity and for **one fixed finite** N

\[
 \boxed{\int_0^{T_*}(\Gamma_N(t))_+dt<\infty,} \tag{4}
\]

Gronwall and the paid low-return budget bound W through
T_*. Standard H1 continuation extends the smooth flow.
Hence a hypothetical finite maximal time requires

\[
 \boxed{\int_0^{T_*}
   [\mathcal M(Q_Nu(t))
      -\nu\|\Delta Q_Nu(t)\|_2^2]_+dt
       =\infty\quad\text{for every fixed }N\ge1.} \tag{5}
\]

This condition is *weaker* than requiring a finite
integral of (M(Q_Nu))_+, because subtracting
nu*V_w can neutralize arbitrarily large positive
stretching at an instant. It explicitly keeps the
signed dynamic balance that the energy-only tests
cannot establish.

The critical-tail bound of NS-12, applied to w as an
instantaneous divergence-free field, gives
|M(w)|<=C||w||_{Hdot^(1/2)}V_w. Thus NS-16's
uniformly small high tail is a sufficient way to
make Gamma_N<=0. Criterion (4) permits a much more
general time history, including positive excess on
a finite total budget. Neither criterion has been
certified for all large data.

## 3. NS26-T2 — concentration still defeats energy-only payment

For the fixed-energy NS-15 family on
0<=t<=t_ell=delta*ell^(-5/2), the complete source
integral is at least c*ell² and the full dissipation
integral at most C*ell^(3/2). At a fixed N,
NS-23's low-return integral is bounded independently
of ell, and the mixed-source integral is at most
A_N*integral W<=C_N*ell^(-1/2).
Therefore (2) or the direct source split gives

\[
 \begin{split}
 \int_0^{t_\ell}(\Gamma_N)_+dt
 &\ge \int_0^{t_\ell}\Gamma_N\,dt\\
 &\ge c\ell^2-\nu C\ell^{3/2}
       -C_N'-C_N''\ell^{-1/2}
       \longrightarrow\infty.
 \end{split}                                          \tag{6}
\]

This holds for each fixed N while the initial kinetic
energy stays exactly E_U. Thus no finite bound on (4)
from only E_U, nu and a fixed time horizon can be
uniform across all smooth initial data. The datum's
complete scale profile, or a genuinely new dynamic
signed cancellation, remains available as a route.
Every member of the family is smooth on its stated
interval; (6) proves no singular trajectory.

## 4. NS26-L1 — exact dyadic balance with a top-cut boundary

For a dyadic observer N_j=2^j, let
a_j=(P_{2^(j+1)}-P_{2^j})u and w_j=Q_{2^j}u.
Then w_j=a_j+w_(j+1). Define the trilinear signed
source \(\mathfrak T(f,g,h)=-\langle-\Delta f,B(g,h)\rangle\)
and the rung
increment

\[
 D_j=\mathcal M(w_j)-\mathcal M(w_{j+1})
    =\sum_{\substack{\alpha,\beta,\gamma\in
             \{a_j,w_{j+1}\}\\
             (\alpha,\beta,\gamma)\ne
              (w_{j+1},w_{j+1},w_{j+1})}}
       \mathfrak T(\alpha,\beta,\gamma).
                                                        \tag{7}
\]

The seven displayed trilinear choices include every
band/high combination; B is not assumed symmetric.
Orthogonality also gives
V(w_j)=V(a_j)+V(w_(j+1)).
Therefore every finite dyadic tower has the **exact**
compensated identity

\[
 \boxed{\Gamma_{2^J}
  =\sum_{j=J}^{K-1}
       \bigl[D_j-\nu\|\Delta a_j\|_2^2\bigr]
       +\Gamma_{2^K}\qquad(K>J).}            \tag{8}
\]

The last term is the top-cut boundary and cannot be
silently omitted at finite K. At a smooth time, high
Fourier tails decay rapidly; it tends to zero, and
the infinite sum is absolutely convergent. This is a
resolution ledger, not a TVSP lambda identification.
The increments D_j have no universal sign and need not
be individually bounded by their rung's dissipation.
The positive part of the **complete signed sum** in
(8), with its ordered time history, is the gate (4).

## 5. Source amplitude and signed balance are distinct readings

At any smooth time with V_w>0 define

\[
 \eta_N=\frac{\|\mathbb P((\nabla\times w)\times w)\|_2}
                 {\nu\sqrt{V_w}},
 \qquad
 \sigma_N=\frac{\mathcal M(w)}{\nu V_w}.
                                                        \tag{9}
\]

Set both to zero if V_w=0 (then w=0 for the high-pass
mean-zero field). NS-20's projected driver identity and
the NS-12 Sobolev interpolation give

\[
 \boxed{|\sigma_N|\le\eta_N
   \le\frac{C}{\nu}\|w\|_{\dot H^{1/2}},
 \qquad
 \Gamma_N=\nu V_w(\sigma_N-1).}              \tag{10}
\]

The amplitude eta sees whether a nonlinear driver exists;
the signed sigma sees its alignment with -Delta w.
The ratios are dimensionless under the corresponding
local whole-space Navier–Stokes scaling. If sigma_N<=1
throughout a finite smooth interval at one fixed cut,
Gamma_N<=0 there and (4) closes across that interval;
eta_N<=1 throughout is a stronger sufficient condition.
The critical-tail condition of NS-16 implies a bound
on eta_N, but the reverse need not hold for a
projected-gradient shear or a Beltrami field.

At N=1, the two NS-21 higher-shell data have identical
initial V_w, the same ||B(w,w)||_2, and M(w)=0. Hence
they have identical initial (eta_N,sigma_N), while their
first stretching-source derivatives have opposite signs.
Even these two scalar balance readings do not determine
the next event; their mode/polarization relation matters.

## 6. Exact open task

Prove (4) for each smooth datum and each finite
horizon by a new source-specific estimate, or find a
single admissible datum where (5)'s divergence and
the required PDE breakdown are rigorously certified.
For the universal data class this is equivalent in
difficulty to global continuation; (1)–(10) isolate
the unresolved **net high-pass source** without
claiming that it has been bounded.

| Claim | Status |
| --- | --- |
| Net high-pass ledger (1)–(3) | Exact NS-23 decomposition and Fourier orthogonality |
| Conditional continuation (4)–(5) | Fixed-cut Gronwall plus H1 continuation |
| Energy-only obstruction (6) | NS-15 concentration with paid low/mixed channels |
| Dyadic ledger and top boundary (7)–(8) | Trilinear expansion and orthogonal viscosity split |
| Balance readings (9)–(10) | Projected Lamb identity and critical interpolation |
| Universal signed estimate or singularity | Open |
