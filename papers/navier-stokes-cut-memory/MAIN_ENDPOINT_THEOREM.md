# The finite-observer endpoint theorem: exact statement and proof chain

9 December 2026. This is a concise entry point to the written
proofs NS-32–43, with signed-ledger supplements NS-44–48. The result is about the limits of a finite
Fourier observer and of an energy-only strain allowance for
**actual, unforced, globally smooth** three-dimensional
periodic Navier–Stokes flows. It is **not** a solution of
the all-data existence/smoothness problem. The complete
derivations, including the periodic semigroup audit, are
linked below; independent mathematical review is pending.

## Main theorem

Let `nu,E,T>0` and let `P_N` retain the Fourier modes
`|k|<=N` on `T^3`, with any prescribed finite integer
`N>=1`. There are two sequences of smooth, mean-zero,
divergence-free initial data `f_n,g_n`, all with exact
energy `||f_n||_2^2=||g_n||_2^2=E`, whose **unforced
three-dimensional Navier–Stokes** solutions `u_n,v_n`
exist smoothly for every `t>=0` and satisfy:

\[
 P_Nu_n(t)=P_Nv_n(t)=0
 \quad\text{for every }t\ge0.                       \tag{A}
\]

The complete projected nonlinear return to those retained
velocity modes is also zero at every time. The reference
is a pure vertical heat flow with
`lambda_2^+(S(v_n))=0` at every point and time. Each
`u_n` depends on all three spatial coordinates and has
a **nonzero Leray-projected cross-plane nonlinear Fourier
coefficient** at its initial time. Yet, for constants
`c>0,C<infinity` that may depend on `N,E,nu,T` but not
`n`,

\[
 \int_0^T
  \|\lambda_2^+(S(u_n(t)))\|_\infty dt
 \ge c\log n-C\longrightarrow\infty,
 \qquad
 \int_0^T
  \|\lambda_2^+(S(v_n(t)))\|_\infty dt=0.
                                                        \tag{B}
\]

Here `S(a)=(grad a+grad a^T)/2` and `lambda_2` is
the ordered middle eigenvalue. The data and full hidden
states vary with `n`. Thus there is no finite-valued
upper bound for the endpoint in (B) that reads only
`E,nu,T` and one fixed cut's **entire** velocity and
projected-source histories. In particular the
energy-only fixed-high-pass `q=infinity,p=1` allowance
fails: (A) makes `Q_Nu_n=u_n`.

This does **not** negate the conditional regularity
criterion that asks for a finite endpoint integral
along one smooth solution. Every individual integral
in (B) is finite.

## Proof, with the exact dependencies exposed

**1. Positive packet and fixed-energy planar family.**
Let `h_s` be the periodic heat kernel. Set
`K_s(x,y)=h_s(x)h_s(y)`,
`omega_s=partial_x partial_y K_s`,
`psi_s=(-Delta_h)^(-1)omega_s`,
`v_s=(partial_y psi_s,-partial_x psi_s)`, and
`theta_s=2 partial_y K_s`. The three-component packet
is `F_s=s(v_s,theta_s)`. Its origin Stokes strain has
the signed matrix

\[
 S(e^{\nu t\Delta}F_s)(0)=
 \begin{pmatrix}sA_{s+\nu t}&0&0\\
 0&-sA_{s+\nu t}&sB_{s+\nu t}\\
 0&sB_{s+\nu t}&0\end{pmatrix},
 \quad A_r\asymp r^{-2}>0,\quad B_r<0,
 \quad |B_r|\ge A_r                              \tag{C}
\]

for small `r`. Therefore each packet contributes the
**same sign** to a positive middle eigenvalue. The
Fourier Gram pairings are nonnegative and obey
`<F_s,F_r><=C*s*r/(s+r)^2`.
[Exact lattice and sign proof: NS-32](NS32_NONLINEAR_QUADRANT_SIGN.md).

Take `s_j=4^(-j)`, weights `a_j=1/j`, and
`H_n=sum_(j=j0)^(j0+n-1) a_j F_(s_j)`. Let
`b=(0,0,cos(2*pi*x)cos(2*pi*y))`. Exact parity gives
`<H_n,b>=0` and `||b||_2^2=1/4`. For sufficiently
small fixed `rho>0`, put

\[
 f_n^{\rm pl}=\rho H_n
   +2\sqrt{E-\rho^2\|H_n\|_2^2}\,b.
                                                        \tag{D}
\]

This has exactly energy `E` for every `n`. The vertical
scalar does not feed the horizontal velocity, so the
resulting 2D-plus-scalar solution is globally smooth.
[Energy and parity: NS-35](NS35_NONLINEAR_LOG_ENDPOINT_RESERVOIR.md).

**2. Nonlinear scale persistence.** On the disjoint
windows `I_j=[s_j/2,s_j]`, rescale length by
`ell_j=sqrt(s_j)` and time by `s_j`. The heat signal
from (C) is at least `c_nu*rho/j` in rescaled strain.
Separate lower scales from the tail. Their rescaled
smooth background and `L²` tail obey

\[
 \|g_{n,j}\|_{C^3}\le C(\sqrt{s_j}+\rho/j),
 \quad\|h_{n,j}\|_2^2\le C\rho^2/j.
                                                        \tag{E}
\]

The period-uniform 2D Oseen perturbation lemma gives an
actual-minus-heat strain error
`C_nu*(||g||_(C^3)+||h||_2)^2<=C_nu*rho^2/j`
on rescaled times `[1/2,1]`, for sufficiently large `j`.
The lemma uses a weighted `L^8` contraction, positive-time
derivative restarts, and a separated early/late Duhamel
integral; it needs no high derivative of the tail.
Choose `rho` so this error is less than half the
heat signal. Then every included large scale contributes
at least `c*rho/j` to the **actual nonlinear** endpoint.
The harmonic sum gives `c log n-O(1)` at fixed energy.
[Full lemma and kernel audit: NS-34](NS34_NONLINEAR_ENDPOINT_LACUNARY.md);
[logarithmic lift: NS-35](NS35_NONLINEAR_LOG_ENDPOINT_RESERVOIR.md).

**3. Genuine 3D coupling and global continuation.** Add
`epsilon_n h`, where
`h=(0,sin(2*pi*(x_1+x_3)),0)`, and reduce the
vertical reservoir coefficient by its exact
`epsilon_n^2/2` energy contribution. At the output
`(1,1,1)`, one horizontal-zero packet coefficient
and `h` produce a nonzero projected vector
`(-2/3,1/3,1/3)` times a nonzero scalar and
`epsilon_n`. Thus the transverse wave is dynamically
coupled, not an inert spectator.
[Isolated Fourier calculation: NS-39](NS39_RANK_THREE_ENDPOINT_ROBUSTNESS.md).

For each fixed `n`, the planar base decays in `H^1`
because its horizontal vorticity balance is unforced
and its passive scalar-gradient equation has an
energy-paid 2D coefficient. Choose a late time when
its `H^1` norm is below the standard 3D small-data
threshold. Smooth finite-interval dependence permits a
strictly positive, possibly `n`-dependent `epsilon_n`
that preserves (B) through `T` and keeps the 3D
solution close until that late time. Small-`H^1`
continuation then makes it globally smooth.
[Decay, perturbation radius and handoff: NS-41](NS41_GLOBAL_RANK_THREE_HANDOFF.md).

**4. Hide the full history behind the chosen cut.**
Choose integer `M>N`, perform Steps 1–3 at energy
`E/M^2` and horizon `M^2T`, and use the exact covering

\[
 (\mathcal C_Mu)(x,t)=M u(Mx,M^2t).             \tag{F}
\]

It preserves viscosity and global smoothness, scales
initial energy by `M²`, and **preserves** the endpoint
integral after the time change. All nonzero Fourier
wavevectors of the covered, mean-zero solutions lie in
`M*Z³` forever. Both covered flows have `P_N=0` for
all times. Their projected low nonlinear source is zero
by the exact projected equation. A pure vertical reference
at base energy `E/M²` has zero middle eigenvalue. This
proves (A)–(B).
[Covering identity and reference: NS-38](NS38_ALL_TIME_BLIND_SUBLATTICE.md);
[global rank-three corollary: NS-41](NS41_GLOBAL_RANK_THREE_HANDOFF.md).

## The signed balance that is still open

For a single smooth planar datum, NS-40 proves a
**global-time, cut-uniform** bound on the positive
complete high-pass net source
`Gamma_N=M(Q_Nu)-nu*||Delta Q_Nu||_2²`, proportional to

\[
 \frac{E_v\|\nabla\theta(0)\|_2^2}{\nu^2}
  \exp\!\left(\frac{C E_v}{\nu^2}\right).
                                                        \tag{G}
\]

Each globally smooth 3D member constructed above also
has a finite net-source integral **uniform in the cut**:
after its small-data handoff every `Gamma_N<=0`, and
before then smoothness pays the compact interval. These
allowances depend on the full datum and can vary with `n`.
For the covered fields the exact rule is
`Gamma_N(C_Mu)(t)=M^6*Gamma_(N/M)(u)(M^2t)`;
the time integral scales by `M^4`, so the same per-datum
finiteness holds for the all-time invisible pair.
[Planar identity: NS-40](NS40_PLANAR_COMPENSATED_SOURCE.md);
[3D handoff budget: NS-41](NS41_GLOBAL_RANK_THREE_HANDOFF.md).

For an arbitrary 3D solution, vertical averaging makes
the plane return **quadratic** in the off-plane field.
The Reynolds tensor is energy-paid in `L²_t L²_h`;
its divergence loses one spatial derivative. Mixed
stretching can be absorbed at half the off-plane
viscous cost with an energy-paid Gronwall coefficient.
NS-42 initially splits the conditional test into forced
planar and pure off-plane sources. NS-48 absorbs the
planar self-source as an energy-integrable Gronwall
coefficient, leaving the **single** pure off-plane
half-viscosity compensated source as a sufficient
fixed-cut continuation gate.
The NS-15 short-time family inserted into this split
forces the **pure off-plane positive net-source integral**
to grow at least `c*ell^2-O(ell^(3/2))` at fixed full
initial energy: the planar and mixed contributions cost
only `O(ell^(3/2))` on that interval. This defeats an
energy-only allowance **at every preassigned finite
Fourier cut** after paying the mixed term; removing
finitely many low off-plane modes changes the time
integral only by a lower-order amount. A
complete-profile dynamic bound remains open.
An additional covering puts these short-time active
bursts behind an identically zero low-velocity and
low-source record, paired with a zero-off-plane
vertical reference of equal energy. Smoothness of the
active burst is certified only on its short interval;
this is distinct from the globally smooth endpoint
pair in the main theorem.
[Exact split and stress tests: NS-42](NS42_VERTICAL_PLANE_DEFECT.md).

The plane-force derivative loss is dynamic: NS-44 constructs
fixed-energy actual smooth 3D solutions for which the
squared `L²_tL²_h` norm of the projected quadratic return
is at least `c ell^(3/2)` on shrinking intervals. The
stress itself remains energy-paid in `L²_tL²_h`, and the
return is energy-paid only in `L²_tH^-1_h`. The same
family also has pure off-plane positive net-source integral
at least `c ell²-O_N(ell^(3/2))` after every fixed cut.
Thus an energy-only forced-planar gradient estimate cannot follow
by silently gaining a spatial derivative; a profile-aware
mechanism remains possible.
[Dynamic plane-return witness: NS-44](NS44_DYNAMIC_PLANE_RETURN_DERIVATIVE_LOSS.md).

The plane force is an **internal exchange**. NS-45 proves an
absolute whole-plane kinetic-transfer budget `C E^(3/2)/nu`.
Its enstrophy transfer occurs with opposite signs in the
planar and off-plane balances and cancels when they are
summed. A finite positive signed transfer into the plane
bounds only its H1 component; an all-data bound on this
transfer and on the coupled off-plane source is open.
[Paired exchange ledger: NS-45](NS45_PLANE_OFFPLANE_EXCHANGE_LEDGER.md).

NS-46 closes one negative-control question about that signed
plane transfer. An explicit compact two-profile initial field,
continued on a common rescaled smooth interval, yields
`int_0^(t_ell)(T_W)_+dt>=c ell` at exactly fixed energy.
Thus an energy-only payment for the separate planar H1 dock
fails across data. This does not rule out a bound depending
on the complete profile and the *joint* signed plane/off-plane
history.
[Dynamic signed-transfer witness: NS-46](NS46_DYNAMIC_SIGNED_PLANE_TRANSFER.md).

At any fixed horizontal cut `K`, NS-47 pays the absolute
plane transfer by `C K² E^(3/2)/nu`. Subtracting that
payment from NS-46's positive short burst leaves at
least `c ell-C K² E^(3/2)/nu` above the cut; capturing
half requires `K>=c sqrt(ell)` along this family. The
resolution moves across data, not along one certified
singular trajectory.
[Finite plane-transfer payment: NS-47](NS47_FINITE_PLANE_TRANSFER_RESOLUTION.md).

The sharpened all-data obligation is NS-48's one-channel
criterion: if the positive time integral of
`M(Q_N(I-P_0)u)-(nu/2)||Delta Q_N(I-P_0)u||²`
is finite toward a proposed maximal time at one fixed
cut, full H1 continuation follows. The planar and mixed
terms have energy-paid coefficients; the remaining
integral has no known complete-profile all-data bound.
The direct whole-plane version needs no radial cut:
`int [M((I-P_0)u)-(nu/2)||Delta(I-P_0)u||²]_+dt`
finite toward a proposed maximal time also suffices
for full H1 continuation.
[One-channel continuation proof: NS-48](NS48_ONE_CHANNEL_OFFPLANE_GATE.md).

Finally, the infinite packet sum produces one `L²` datum
outside `H¹` with infinite endpoint integral at its
rough **initial** trace; its flow is smooth for `t>0`.
It does not supply positive-time blowup from smooth data.
[Exact limit: NS-43](NS43_SINGLE_ROUGH_ENDPOINT_TRACE.md).

The all-data periodic unforced Clay alternative would
require a uniform complete-datum continuation mechanism
for every smooth initial field, or one rigorously
admissible singular trajectory. Neither follows from
(A)–(G). The 2026 external blowup claims are tracked
separately in [sources and gates](SOURCES_AND_GATES.md).
