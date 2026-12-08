# QG-H58 — Finite LR scale, information-shape deceleration and an exact constrained quantum sector

8 December 2026. QG-H56 mapped MG's Einstein kinetic to H25's positive spatial information shape and a negative log-volume direction. QG-H57 constructed a positive *homogeneous* physical sector after selecting `Lambda=0`. LR already supplies a different, finite-scale branch; BI already develops positive-`Lambda` anisotropic cosmology and shear decay with native matter. This packet keeps LR's nonzero cosmological term in a **vacuum diagonal submodel**, computes the resulting quantum constraint, and compares two quantization orders without identifying them. The new bridge is the programme-specific coefficient and information-chart audit, not a new Bianchi-I or de Sitter solution. No Yang–Mills input is used.

## 1. H58-T1: exact positive-LR potential and classical constraint

Retain H57's torsion-free MG action, marked flat unit-coordinate-volume torus, diagonal metric `q=e^sigma diag(e^(2u),e^(2v),e^(-2u-2v))`, lapse `N>0`, zero shift/matter and positive `kappa_g`. Select LR's `sigma_C=-1` extra-factor branch, `beta>0`, so `Lambda=3/ell²>0` with `ell>0`; this native-sign/scale selection is **additional input**. Use the H57 chart

\[
 Q_0=\sqrt6\,\sigma,\quad Q_1=\sqrt2(u-v),\quad Q_2=\sqrt6(u+v),
 \quad F(Q_0)=\frac{e^{3Q_0/(2\sqrt6)}}{4\kappa_g}.
\]

Since `sqrt(det q)=4 kappa_g F`, the cosmological term in the ADM Lagrangian is `−4 Lambda N F`. Thus

\[
 L=\frac F{2N}(-\dot Q_0^2+|\dot{\mathbf Q}|^2)-4\Lambda NF,
 \quad H=\frac N{2F}\left[-P_0^2+|\mathbf k|^2+8\Lambda F^2\right],
 \quad\mathbf k=(P_1,P_2).
                                                               \tag{H58.1}
\]

Set `tau=Q_0`, `a=3/sqrt(6)=sqrt(3/2)`, and `v=Lambda/(2 kappa_g²)=3/(2 kappa_g² ell²)>0`. Variation of `N`, **before clock fixing**, gives

\[
 \boxed{C_\Lambda=-P_0^2+|\mathbf k|^2+v e^{a\tau}=0.}
                                                               \tag{H58.2}
\]

The multiplier change `n=N/(2F)>0` is invertible. On the expanding branch `P_0=-h(\tau,k)`, `h=sqrt(|k|²+v e^(a tau))>0`, `dot tau=-NP_0/F>0`. The isotropic `k=0` branch remains a valid classical clock. For `N=1`, `q(t)=e^(2t/ell) I` solves (H58.2), as in H56. The opposite LR sign has `Lambda<0`, a turning-point problem **not** included here.

## 2. H58-T2: exact information-shape relation in the finite-scale branch

The shape momenta are constant. On any expanding solution,

\[
 \frac{d\mathbf Q}{d\tau}=\frac{\mathbf k}{h(\tau,k)},\qquad
 \boxed{G_{\rm ren}\!\left(\frac{d\widetilde q}{d\tau},
   \frac{d\widetilde q}{d\tau}\right)
 =\frac\pi5\frac{|k|^2}{|k|^2+v e^{a\tau}}.}
                                                               \tag{H58.3}
\]

For `k≠0` this dimensionless shape rate strictly decreases from the H57 null value `pi/5` in the asymptotic `tau→−infinity` regime to zero as `tau→+infinity`. The *logarithmic shape coordinates* approach finite late-`tau` limits: for any finite `tau_0`, `∫_(tau_0)^infinity |k|/h(t,k) dt<infinity`. For `k=0` the shape rate is identically zero. This is the vacuum diagonal information-chart counterpart of the existing BI positive-`Lambda` shear-decay analysis, which also treats nondiagonal spin/matter couplings that this packet omits. It is **not** an information signal speed, a new cosmological solution, or a measured effect.

## 3. H58-T3: exact direct-constraint quantum modes and positive in-sector

Select the product-order representation of the densitized constraint (H58.2), with `P=-i partial` and action unit `hbar=1`. For Fourier shape momentum `k`, the Wheeler–DeWitt equation is

\[
 \widehat C_\Lambda\Psi=0,\qquad
 \chi_k''(\tau)+\bigl(|k|^2+v e^{a\tau}\bigr)\chi_k(\tau)=0.
                                                               \tag{H58.4}
\]

For `K=|k|>0`, define `z=(2 sqrt(v)/a)e^(a tau/2)` and `nu=2K/a`. Then (H58.4) is `z² chi_zz+z chi_z+(z²+nu²)chi=0`. An **exact** mode selected by past positive frequency is

\[
 \boxed{\chi_k^{\rm in}(\tau)
 =\frac{\Gamma(1-i\nu)}{\sqrt{2K}}
  \left(\frac{\sqrt v}{a}\right)^{i\nu}
  J_{-i\nu}(z).}
                                                               \tag{H58.5}
\]

The small-`z` Bessel expansion gives `chi_k^in ~ e^(-i K tau)/sqrt(2K)` as `tau→−infinity`. Its conserved current

\[
 j_k=i\left(\overline\chi_k\,\chi_k'-\overline{\chi_k'}\,\chi_k\right)=1
                                                               \tag{H58.6}
\]

follows by evaluating the real-potential Wronskian in that limit. On test coefficients `b(k)` smooth and compactly supported away from `K=0`, set `Psi=(2pi)^(-1)∫d²k b(k) exp(i k·Q) chi_k^in(tau)`. The conserved Klein–Gordon flux through a constant-`tau` shape plane equals `∫d²k |b(k)|²`; its completion defines a **selected positive in-sector** isometric to `L²(R²,d²k)`. It is a chosen complex structure/boundary condition on direct constraint solutions, rather than a proof of a unique cosmological vacuum or a group-averaging construction for the LR potential. The `K=0` in-frequency endpoint and operator self-adjoint extensions beyond this solution sector are not settled here. The `v→0` pointwise mode limit for fixed `K>0,tau` agrees with H57's plane wave after the displayed normalization; this is a mathematical model limit, not a finite-scale LR branch with `Lambda=0`.

## 4. H58-T4: reduced clock quantization is unitary but not the direct constraint

Alternatively fix `tau=Q_0` **classically**, solve the negative-momentum branch of (H58.2), and quantize the reduced Hamiltonian `h(tau,k)`. For instance keep H57's weighted momentum space `L²(d²k/(2K))` on `K>0` as an explicitly selected comparison representation. For each finite `tau`, `h(tau,k)` is positive self-adjoint on the common maximal multiplication domain `D(K)`; the commuting generators give

\[
 [U(\tau,\tau_0)A](k)
 =\exp\left[-i\int_{\tau_0}^\tau\sqrt{K^2+v e^{at}}\,dt\right]A(k),
 \quad\|UA\|=\|A\|.
                                                               \tag{H58.7}
\]

The phase is explicit. With `w(t)=sqrt(K²+v e^(at))`, `K>0`,

\[
 \int_{\tau_0}^\tau h(t,k)dt=
 \left[\frac2a w+\frac Ka\log\frac{w-K}{w+K}\right]_{\tau_0}^{\tau};
                                                               \tag{H58.8}
\]

at `K=0` take `(2 sqrt(v)/a)(e^(a tau/2)-e^(a tau_0/2))`. The H57 transported shape-position domain survives finite-time evolution since `|partial_(k_i)∫h dt|≤|tau−tau_0|`. Its Heisenberg coordinate changes by `∫_(tau_0)^tau k_i/h(t,k)dt`, matching (H58.3).

**Crucial ordering gate.** If `A_tau=U(tau,tau_0)A` is viewed as a `tau`-dependent mode amplitude, then

\[
 \boxed{(\partial_\tau^2+h^2)A_\tau=-i(\partial_\tau h)A_\tau,
 \qquad\partial_\tau h=\frac{a v e^{a\tau}}{2h}>0.}
                                                               \tag{H58.9}
\]

Therefore the unitary square-root reduced evolution is **not an exact solution** of the product-ordered direct Wheeler–DeWitt constraint (H58.4) for `v>0`. Equality at `v=0` explains why H57 could identify a free-frequency branch with the group-averaged physical sector. One may select a different order or clock representation, but its operator, physical inner product and equivalence must then be proved; none is silently assumed. The positive in-sector (H58.5) and unitary reduced model (H58.7) are two distinct, explicit quantization choices.

## 5. Boundary and next gate

The result ties LR's finite native sign/scale to the H25 information chart and derives an exact positive-current **homogeneous** direct-constraint sector. It also exposes the precise noncommutation of deparametrization and the declared Wheeler–DeWitt ordering. It does not construct an inhomogeneous 3+1 Einstein constraint algebra, a local quantum metric observable, a unique quantum clock, singularity resolution, a native lambda-carrier intertwiner or an empirical value of `ell`. The already developed BI classical coframe and shear results, established Bianchi-I solutions, and Bessel methods are credited in [the source map](SOURCE_MAP.md). Next test: include a nonconstant coframe perturbation, retain its spatial diffeomorphism constraint, and compute the normal–normal bracket on a common domain before promoting any local metric readout to physical gravity.
