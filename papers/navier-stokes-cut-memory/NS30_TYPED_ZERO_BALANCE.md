# NS-30 — Four distinct zero readings of a fluid cut

9 December 2026. The framework's balance language is useful
only if a zero reading names its **operator and retained source**.
For a smooth unforced periodic 3D flow, one Fourier cut has
several inequivalent zeros. This note formalizes them using
the exact NS-20/26 source ledger. The classical fluid clock,
viscosity and Fourier space remain admitted coordinates;
this is not a native TVSP identification.

## 1. Typed readings

Fix `N>=1` and set `w=Q_Nu`, `V_w=||Delta w||_2^2`.
Since `w` is divergence free and has zero mean, define

\[
 \begin{split}
 L(w)&=\mathbb P[(\nabla\times w)\times w],\\
 M(w)&=-\langle-\Delta w,L(w)\rangle
       =-4\int\det S(w),\\
 \Gamma_N&=M(w)-\nu V_w.
 \end{split}                                           \tag{1}
\]

| Reading at one time | Exact condition | What it implies |
| --- | --- | --- |
| No unresolved field | `w=0` | `L=M=V_w=Gamma_N=0` |
| No projected self-driver | `L(w)=0` | `M(w)=0`, `Gamma_N=-nu*V_w<=0` |
| Zero scalar self-source | `M(w)=0` | `Gamma_N=-nu*V_w<=0`; `L(w)` may be nonzero |
| Zero net self-balance | `Gamma_N=0` | `M(w)=nu*V_w`; neither `w` nor `L(w)` must vanish |

The implications run down from a stronger record to some
weaker scalar records, not backward. These are *instantaneous*
readings. The full high-pass evolution still includes mixed
forcing and low returned interactions from NS-26 (2).
In fact, positive viscosity and the high-pass mean-zero
condition give the exact intersection rule

\[
 \boxed{M(w)=0\ \hbox{and}\ \Gamma_N=0
        \quad\Longleftrightarrow\quad w=0.}          \tag{1a}
\]

Indeed subtraction gives `nu*||Delta w||_2^2=0`, and
the only high-pass harmonic field is zero. A nontrivial
zero of the net balance therefore has **positive** source;
a nontrivial zero of the scalar source has **negative** net.

## 2. NS30-L1 — nontrivial net zero with an active driver

Let `v_0` be the smooth mean-zero finite-Fourier field of
NS-4/10 with `m=M(v_0)>0` and `v=V(v_0)>0`.
For a chosen finite `N`, take an integer `ell>N` and put
`g_ell(x)=v_0(ell*x)`. Every nonzero Fourier mode of
`g_ell` lies above `N`, so `Q_Ng_ell=g_ell` and

\[
 M(g_\ell)=\ell^3m>0,
 \qquad V(g_\ell)=\ell^4v>0.               \tag{2}
\]

Set the positive amplitude

\[
 a_\ell={\nu V(g_\ell)\over M(g_\ell)}
            ={\nu\ell v\over m},
 \qquad u_0=a_\ell g_\ell.                \tag{3}
\]

The source is cubic in amplitude and the viscous
quantity is quadratic. Consequently the **actual**
high-pass net source of this smooth, nonzero datum is

\[
 \Gamma_N(0)
  =a_\ell^3 M(g_\ell)
      -\nu a_\ell^2 V(g_\ell)=0,
 \quad M(u_0)=\nu V(u_0)>0.                \tag{4}
\]

Moreover `L(u_0)` cannot vanish, because its pairing
with `-Delta u_0` is nonzero in (4). Standard local
smooth theory supplies a genuine unforced solution
through this initial reading. The integer Fourier sublattice
`ell*Z^3` is invariant under convolution and viscosity;
uniqueness of the smooth evolution keeps `P_Nu(t)=0`
for as long as this solution is smooth. Thus `w=u` and
`W'(t)=Gamma_N(t)` on that whole interval. In particular
its **full enstrophy derivative** is exactly zero initially,
`W'(0)=Gamma_N(0)=0`. Yet the kinetic-energy law gives
`E'(0)=-2nu*||grad u_0||_2^2<0`; the field is evolving.
Thus a *balanced net zero* can be an active relation of
production to dissipation, not an empty or inactive state.
The construction does
not say that (4) persists for a positive time or that
its flow is globally smooth.

There is also a **globally smooth calibration** of the same
instantaneous active balance: in NS-4 (6), set its third-
direction wave amplitude `D=0` while keeping
`A=B=1,C=-1`. The positive source in NS-4 (8) is
unchanged. Repeat (2)–(4) with this planar-wavevector
seed. Its horizontal velocity is a two-dimensional
shear and its vertical component is an advected-diffused
scalar, so the exact invariant reduction is smooth for
all finite times. This planar variant has the same
active net zero at `t=0`; it is not a rank-three
global-regularity theorem. The rank-three seed above
establishes the zero reading with genuine coupled 3D
initial support but only local smoothness is asserted.

## 3. Existing counter-readings and the continuation boundary

The nonzero shear in NS-1 and Beltrami base in NS-25
have zero projected driver, hence zero scalar source,
with negative net high-pass balance whenever their
selected high-pass field is nonzero. NS-18 supplies
a globally smooth zero scalar source with a **nonzero**
driver and positive first source derivative. The NS-21
matched pair can also share an initial zero source and
opposite later source responses. None permits the
inference that a scalar zero reading stays zero.
For the sublattice example (2)–(4), the particular low
observer remains exactly `P_Nu(t)=0` and `R_N(t)=0`
throughout its smooth interval, even though the hidden
field evolves. This is a special invariant frequency
class; NS-1's high/high pair shows that generic hidden
states can return to the low cut.

If one fixed cut satisfies `Gamma_N(t)<=0` for every
time up to a finite proposed maximal endpoint, the
NS-26 complete low-return and mixed-source estimates
bound full enstrophy and continue the solution. An
instantaneous equality (4) supplies no such history.
For a universal all-data theorem one must control the
ordered future balance at one fixed cut, including its
actual hidden/hidden and mixed source channels.

## 4. NS30-L2 — a balance zero needs more than one shell

Decompose a smooth high-pass field into its orthogonal
Laplacian shells, `w=sum_rho w_rho`, where
`-Delta w_rho=lambda_rho*w_rho` and the positive
`lambda_rho` are distinct. Set
`T_rho=<w_rho,L(w)>`. The standard energy orthogonality
of incompressible advection gives `sum_rho T_rho=0`.
For any reference shell weight `lambda_*`, the **exact**
relative source identity is

\[
 \boxed{M(w)=-\sum_\rho\lambda_\rho T_\rho
       =-\sum_\rho(\lambda_\rho-\lambda_*)T_\rho.}
                                                        \tag{5}
\]

For a smooth field all sums converge absolutely by
`sum lambda_rho*|T_rho|<=||Delta w||_2*||L(w)||_2`.
If only
one shell is occupied, its transfer `T_rho` vanishes,
so `M(w)=0` and `Gamma_N=-nu*V_w<0` whenever `w!=0`.
Hence the **active** net zero constructed in (4) must
involve at least two distinct Laplacian shell radii.
Its exact condition is

\[
 -\sum_\rho(\lambda_\rho-\lambda_*)T_\rho
 =\nu\sum_\rho\lambda_\rho^2\|w_\rho\|_2^2>0.
                                                        \tag{6}
\]

This is a relative weighting of energy-neutral exchange,
not positivity of every `T_rho`. It connects the typed
zero to NS-4's signed all-cut moment and NS-11's
one-shell cancellation. It gives a **necessary** minimal
structure for an instantaneous active balance, not a
bound on its future time history.

For an instantaneous field occupying finitely many shells,
let `lambda_min<lambda_max` be the extreme shell weights
and `T_abs=sum_rho |T_rho|`. Choosing the midpoint as
`lambda_*` in (5) yields the quantitative necessary cost

\[
 |M(w)|\le{\lambda_{\max}-\lambda_{\min}\over2}T_{\rm abs},
 \qquad \Gamma_N=0,\ w\ne0
 \Longrightarrow
 T_{\rm abs}\ge
 {2\nu V_w\over\lambda_{\max}-\lambda_{\min}}.
                                                        \tag{7}
\]

The strict shell span is essential; its transfer cost is
measured on the **complete** projected nonlinear field.
At later times a finite Fourier support can generate more
shells, so (7) is not a uniform global band assumption.
In the special **two-shell** case, with
`lambda_low<lambda_high`, energy orthogonality gives
`T_high=-T_low`, and (5) reduces to

\[
 M(w)=(\lambda_{\rm high}-\lambda_{\rm low})T_{\rm low}.
 \quad \Gamma_N=0, w\ne0
 \Longrightarrow
 T_{\rm low}={\nu V_w\over
       \lambda_{\rm high}-\lambda_{\rm low}}>0.       \tag{8}
\]

The self-advection contribution to the low-shell
kinetic-energy derivative is `-T_low`; it loses energy
while the high shell gains the same amount before
viscosity. This is a statement about the **self-source
component**, not an autonomous high-pass evolution or
a theorem that a two-shell net-zero example exists.

| Claim | Status |
| --- | --- |
| Typed implications in (1) | Exact projected Lamb and enstrophy identities |
| Zero-intersection rule (1a) | Positive viscosity and high-pass Poincare |
| Active net-zero state (2)–(4) | Exact frequency and amplitude scaling |
| Globally smooth active net-zero variant | NS-4 positive planar triad and 2D/passive-scalar reduction |
| Relative shell source (5)–(6) | Energy orthogonality and Laplacian spectral decomposition |
| Finite-band necessary transfer (7) | Midpoint choice in the exact relative-shell identity |
| Two-shell direction if active net zero (8) | Energy orthogonality and distinct shell weights |
| Zero scalar reading can have an active next event | NS-18/21 exact witnesses |
| Persistence of zero net balance or all-data source budget | Not established |
