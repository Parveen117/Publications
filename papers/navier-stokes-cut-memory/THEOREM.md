# NS-1 — Exact cut memory and the first regularity gate

8 December 2026. Written derivation; no new Millennium-problem claim.
Ordinary Fourier projection and energy identities are established PDE
tools. The contribution of this stage is their source-preserving
organization for this programme, an explicit distinguishing pair, and
an auditable boundary between a monitored cut and an all-scale claim.

## 1. Native target and admitted chart

The native problem is the incompressible three-dimensional equation

\[
 \partial_tu+(u\cdot\nabla)u+\nabla p=\nu\Delta u,
 \qquad\nabla\cdot u=0,\qquad\nu>0.                 \tag{1}
\]

We work first on the unit torus `T³`, with smooth real divergence-free
data and no force. This is Clay's periodic zero-force setting for a
global-smoothness question, not a restriction of its forced breakdown
alternatives. The `L²` pairing, Fourier characters and clock `t` are
**admitted physical-chart structures**. This adapter does not derive
them from the Recognition Kernel's primitive cut algebra.

Let `P` be the Leray projector onto divergence-free fields, `P_N` the
orthogonal Fourier projector onto integer modes `|k|<=N` in that
sector, and `Q_N=I-P_N`. Put

\[
 B(v,w)=P[(v\cdot\nabla)w],\quad
 u_N=P_Nu,\quad h_N=Q_Nu,\quad
 R_N=P_N\{B(u_N,h_N)+B(h_N,u_N)+B(h_N,h_N)\}.        \tag{2}
\]

`N>=1` is a **resolution label**. An all-resolution source record
contains `(u_N,h_N,R_N)` for every `N`, the ordering of the physical
evolution events, the viscosity and the original full datum. Projection
to a selected cut is an observer operation; it is not an identification
of resolution with time, TVSP `lambda`, or a curvature coordinate.

## 2. NS-T1 — exact equation and flux at every finite cut

For every smooth solution of (1),

\[
 \boxed{\partial_tu_N-\nu\Delta u_N
      +P_NB(u_N,u_N)+R_N=0.}                        \tag{3}
\]

The exact kinetic-energy equation is

\[
 \boxed{\frac12\frac{d}{dt}\|u_N\|_2^2
      +\nu\|\nabla u_N\|_2^2=-\Pi_N,
      \qquad\Pi_N=\langle u_N,R_N\rangle.}         \tag{4}
\]

**Proof.** Apply `P_N` to the Leray form of (1), substitute
`u=u_N+h_N`, and expand the bilinear term without dropping mixed or
hidden/hidden terms. `P_N` commutes with `Delta`. Pair (3) with `u_N`.
Orthogonality and incompressibility give
`<u_N,P_N B(u_N,u_N)>=0`; the pressure component is orthogonal.
This proves (3)–(4). QED.

The exact specialization statement is

\[
 P_N(\nu\Delta u-B(u,u))
 =\nu\Delta u_N-P_NB(u_N,u_N)-R_N.           \tag{5}
\]

Thus the **paired** visible record `(u_N,R_N)` has the correct
instantaneous classical evolution. Dropping `R_N` breaks (5).
Moreover (5) is not an autonomous evolution for `(u_N,R_N)`:
advancing `R_N` generally requires additional hidden information.
No finite-order closure or compatibility with the full TVSP/compass
operator tower has been proved.

**Complete triad source.** In the unit-torus Fourier chart write
`u(x)=sum_k û(k) exp(2*pi*i*k.x)`, with `k.û(k)=0` and
`û(-k)=conjugate(û(k))`. For `k!=0` let
`P_k=I-k*k^T/|k|²`; for `k=0` take `P_0=I`. Then (2) has the exact
coefficient form

\[
 \boxed{\widehat{R_N}(k)
 =2\pi i\,\mathbf1_{|k|\le N}P_k
  \sum_{\substack{p+q=k\\|p|>N\ \mathrm{or}\ |q|>N}}
  (\widehat u(p)\cdot q)\widehat u(q).}             \tag{5a}
\]

This is coefficient multiplication of the actual advective term.
Smoothness justifies the sums at the stated times. The exclusion in
the sum removes only the low/low interactions already present in
`P_NB(u_N,u_N)`. In particular, a high/high pair can return at a
low difference frequency. An upper bound for a selected finite sum
cannot omit the remaining triads when asserting an all-scale sign.

## 3. NS-T2 — a smooth pair defeats source-free finite observation

Fix an integer cutoff `N>=1` and an integer `M>=N+2`. On `T³`, let
`X=2*pi*x_1`, `Y=2*pi*x_2`, `b=M*X+Y`, `c=(M+1)*X+Y`, and define

\[
 \begin{aligned}
 w&=A(0,1,0)\sin X,\\
 v&=B(1,-M,0)\cos b,\\
 z&=C(1,-M-1,0)\cos c,\\
 u^{\sigma}(0)&=w+v+\sigma z,\qquad\sigma\in\{+1,-1\}.
 \end{aligned}                                     \tag{6}
\]

Here `A,B,C` are nonzero real constants. Each vector amplitude is
perpendicular to its own wavevector; both data are real analytic,
divergence-free and finite energy. Standard local smooth theory gives
solutions for a short time, and the following statements concern their
initial derivatives only. Since all frequencies of `v,z` exceed `N`,

\[
 P_Nu^+(0)=P_Nu^-(0)=w.                         \tag{7}
\]

The nonlinear projected source and flux are **exactly**

\[
 \boxed{R_N(u^\sigma(0))
 =\sigma\pi(2M+1)BC\sin X\,(0,1,0),\qquad
 \Pi_N(u^\sigma(0))
 =\sigma\frac{\pi(2M+1)}2 ABC.}             \tag{8}
\]

Consequently,

\[
 \boxed{P_N\partial_tu^\sigma(0)
 =-4\pi^2\nu w
  -\sigma\pi(2M+1)BC\sin X\,(0,1,0).}       \tag{9}
\]

**Proof of the coefficient.** The `w–v` and `w–z` frequencies have
length larger than `N` since `M-1>=N+1`; self-interactions of the
individual single waves vanish. The only low-frequency nonlinear
interactions are `v–z` and `z–v`, with difference wavevector `(1,0,0)`.
Before Leray projection their `sin X` second-component coefficients
are respectively `pi*(M+1)*B*C` and `pi*M*B*C`. The first component
at this wavevector is a gradient; the Leray projection retains the
second component. This proves the source formula in (8). On the unit
torus, `integral sin²X=1/2`, proving the flux. Finally
`Delta w=-4*pi²*w` and (3) give (9). QED.

There can therefore be no deterministic evolution map of the form
`partial_t u_N = F_N(t,nu,u_N)` which agrees with the actual projected
Navier–Stokes flow for **every** smooth datum: the two inputs in (7)
are identical, while the outputs in (9) differ. This is an instance
of the exact observer-factorization criterion of the cut-record
programme. It does not rule out an effective or approximate closure
under additional hypotheses, or a closure with sufficient hidden
memory. The sign change in (8) shows why an assumed nonnegative
inter-cut energy flux is invalid even for smooth unforced solutions.

**Independent check.** `check_triad.py` integrates the unprojected
nonlinearity against the divergence-free low test wave on a uniform
grid; for `N=1, M=3, A=B=1, C=+/-1` it obtains `+/-7*pi/2` to
about `3e-14`. This tests the algebra's sign and factor, not its
all-data quantifier.

## 4. NS-T3 — exact vorticity source and a conditional all-scale gate

Let `omega=curl u` and `omega_N=P_N omega`; here `P_N` can act as the
ordinary Fourier cut because vorticity is divergence free. For a smooth
unforced solution set

\[
 G_N(t)=\langle\omega_N,
 P_N[(\omega\cdot\nabla)u-(u\cdot\nabla)\omega]\rangle.
                                                        \tag{10}
\]

Taking the curl of (1) and pairing the cut equation yields

\[
 \frac12\frac{d}{dt}\|\omega_N\|_2^2
 +\nu\|\nabla\omega_N\|_2^2=G_N(t).           \tag{11}
\]

For the **full smooth field** the transport contribution cancels,
so `lim_(N->infinity) G_N` at each smooth time equals

\[
 \int_{T^3}\omega^{\mathsf T}S\omega\,dx,
 \qquad S=\tfrac12(\nabla u+\nabla u^{\mathsf T}).     \tag{12}
\]

Neither `G_N` nor the full stretching integral has a fixed sign.
The geometric alignment and the complementary transport must be
controlled on their **actual** source; no YM gap or RH margin can be
substituted for them.

**Conditional continuation gate.** Suppose that for each finite
`T>0` there exists a finite `C(T,nu,u_0)` such that, for every smooth
solution with datum `u_0`, every integer `N>=1`, and every
`t<min(T,T_max)`,

\[
 \int_0^t (G_N(s))_+\,ds\le C(T,\nu,u_0).
                                                        \tag{13}
\]

Then the smooth unforced periodic solution continues past any finite
`T_max`. Indeed (11) implies
`||omega_N(t)||² <= ||omega_0||²+2*C` uniformly in `N,t`; completeness
of Fourier cuts gives a uniform `H¹` bound for `u`, using the conserved
mean and the standard periodic divergence-free identity. Standard
local `H¹` continuation then excludes a finite maximal smooth time.
This is an elementary **conditional implication**. Inequality (13)
has not been proved; obtaining it uniformly at all scales and for all
data is the hard global problem, and announced unforced blowup work
must be audited before treating such a universal estimate as plausible.

## 5. A separate finite-readout negative control

For any fixed `N` and `K>N`, the smooth shear
`s_K=(sin(2*pi*K*x_2),0,0)` has `P_N s_K=0`, while
`||s_K||²=1/2` and `||curl s_K||²=2*pi²*K²`. Its exact unforced
evolution is `exp[-4*pi²*nu*K²*t]*s_K`, which is smooth for all time.
Hence neither a finite collection of low Fourier readings nor an
energy bound gives a uniform high-frequency gradient bound. This is
a **blindness control**, not a blowup example.

## Claim ledger

| Statement | Status |
| --- | --- |
| Equations (3)–(5), (8)–(12) on smooth solutions | Written analytic identities |
| Two-source nonclosure for every fixed finite cut | Written exact example |
| Uniform source budget (13) | Open hypothesis |
| Full native lambda/TVSP lift and physical observer calibration | Open |
| Smooth unforced blowup or universal regularity | Not established here |
| Clay Navier–Stokes alternative | Not established here |
