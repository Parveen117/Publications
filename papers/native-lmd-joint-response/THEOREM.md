# QG-H2 — Joint shape–label response on the selected LMD detector

7 December 2026. Written analytic continuation of [QG-H1](../native-lmd-harmonic-readout/THEOREM.md).
No inherited source, operator engine, certificate or numerical result is changed.

## 1. The question, types and fixed carrier

The inherited physical LMD state space is \(H_h=L^2(\mu_h)\) with
\(0<h<1/2\). Its physical positive source is the configuration
multiplication measure \(M_h(s,dz)\). Its selected countable common-parent
POVM has outcome \((u,v)\) and isometry \(W\), with configuration marginal

\[
 u=s+\xi,\quad s,\xi\ {\rm independent}\ N(0,hC)
 \quad\hbox{in the vacuum}.                              \tag{H2.1}
\]

The parent also reads the conjugate zero label \(v_0\). QG-H1 constructed
from the *same* \(u\) outcome the bounded normalized harmonic
\(Z_{\rm raw}(u)=\widehat L(u)/\widehat J(u)\), where
\(\widehat M_h(u,dz)\) is the detector's Wick measure.
We retain that existing readout and the physical nonuniform source

\[
 J_e(s)=M_h(s,w_{e,\beta}),\qquad
 w_{e,\beta}(z)=1+e\cos(2\pi z-\beta),\quad |e|<1,\qquad
 U_t=\exp[-itJ_e/h].                                      \tag{H2.2}
\]

Here \(t\) is an externally prescribed pulse area, not a derived physical
clock. The full native \(\lambda\)-carrier, its history and its typed
zero-specialization remain external obligations. This paper works within
the already admitted LMD/POVM representation. Its new output is a joint
reading of one bounded shape function of \(u\) and \(e^{ikv_0}\) on one
POVM outcome, plus a first mixed moment where it exists. It does not
postulate simultaneous sharp configuration and momentum operators.

## 2. H2-T1: the physical-source posterior is a third, distinct law

The two Gaussian conditionings of (H2.1) have different directions.
QG-H1 reused the *detector calibration*
\(\mathbb E_\xi[\widehat M_h(s+\xi,w)\mid s]=M_h(s,w)\).
For the **vacuum configuration law** we now condition in reverse:
\(s\mid u\) has mean \(u/2\) and covariance \(hC/2\).

Let \(K_N(z,z)=1+\sum_{n=1}^N 1/n\) as in the parent, with \(P_Nu=u_N\).
At a finite Fourier cutoff the physical source and its posterior are

\[
 M_{h,N}(s,dz)=\exp[s_N(z)-hK_N(z,z)/2]\,dz,
 \quad
 M_{*,N}(u,dz)=\exp[u_N(z)/2-hK_N(z,z)/4]\,dz.             \tag{H2.3}
\]

The Gaussian conditional exponential formula gives, for any bounded
window \(w\),

\[
 \mathbb E_s[M_{h,N}(s,w)\mid u]=M_{*,N}(u,w).
                                                                    \tag{H2.4}
\]

For the admitted \(h\), both sides converge in \(L^2\) for bounded
windows: the physical source has covariance \(hK\), while \(u/2\)
has covariance \((h/2)K\). Conditional expectation is an \(L^2\)
contraction, so (H2.4) passes to the full measures:

\[
 \mathbb E[J_e(s)\mid u]=J_{*,e}(u):=M_*(u,w_{e,\beta}).
                                                                    \tag{H2.5}
\]

The positive measure \(M_*\) is the Wick chaos of \(u/2\), with
covariance parameter \(r=h/2\). Put
\(J_*=\int M_*\), \(L_*=\int e^{2\pi iz}M_*(dz)\) and
\(Z_*=L_*/J_*\). It is finite, of full support and strictly positive
in mass almost surely. Hence \(|Z_*|<1\).
The outcome function \(Z_*\) is an **estimator from the same selected
POVM**, using the specified vacuum preparation and known \(h\).
It is not another physical source, a second detector, or the conditional
expectation of the physical *ratio* \(L/J\). The separate quantities
\(J_*,L_*\) are the unique least-squares estimators of \(J,L\)
from \(u\), respectively.

The already credited circular joint-measure law applies separately at
parameters \(h/2\), \(h\) and \(2h\), not with shared auxiliary
samples. For the posterior estimator, physical source and raw detector,
respectively, it yields

| Typed object | Covariance parameter \(r\) | Vacuum law of squared normalized first harmonic |
|---|---:|---:|
| posterior source \(Z_*\) | \(h/2\) | \(\mathrm{Beta}(1,4/h)\) |
| physical source \(L/J\) | \(h\) | \(\mathrm{Beta}(1,2/h)\) |
| raw detector \(Z_{\rm raw}\) | \(2h\) | \(\mathrm{Beta}(1,1/h)\) |

Their mass second moments obey the strict ordering

\[
 \mathbb E J_*^2=I(h/2)<\mathbb E J^2=I(h)
                       <\mathbb E\widehat J^2=I(2h),
 \quad I(r)=e^r\frac{\Gamma(1-r)}{\Gamma(1-r/2)^2}.
                                                                    \tag{H2.6}
\]

The first inequality is a loss of source fluctuation under conditional
prediction; the second is the detector's extra noise. All three masses
have mean one. Do not identify a posterior sample, a physical source
sample and a measured outcome by using the same auxiliary \(V\).

*Proof.* For each coordinate, two independent Gaussian variables of
variance \(h\lambda_j\), given their sum, have conditional mean
\(u_j/2\) and residual variance \(h\lambda_j/2\). Averaging
\(\exp(s_N-hK_N/2)\) yields (H2.3). The \(L^2\) limits and
conditional-expectation contraction prove (H2.5). Positivity/full
support and the three marginal laws follow from the pinned LMD and
measure-valued theorem with \(r=h/2,h,2h<1\).
The two-point kernel \(e^{rK(z-y)}\), with
\(K=1-\log(2|\sin\pi(z-y)|)>0\), makes \(I(r)\) strictly
increasing over this range. \(\square\)

## 3. H2-T2: full bounded joint characteristic after a source pulse

For any bounded Borel \(g(u)\) define its physical-space
configuration-smearing operator as multiplication by

\[
 A_g(s)=\mathbb E_\xi[g(s+\xi)\mid s].
\]

The zero-mode physical conjugate generator in the inherited convention is

\[
 D_0=i h\partial_{s_0}-i s_0/2,\quad
 (e^{ikD_0}f)(s)
     =e^{ks_0/2-hk^2/4}f(s-hk\,e_0).                     \tag{H2.7}
\]

For the *one-mode* Gaussian marginal of the parent, its joint
operator Fourier transform is, directly from its coherent isometry,

\[
 \int e^{i\tau u_0+ikv_0} E(du,dv)
 =e^{-h\tau^2/2-hk^2/8}\,e^{i(\tau S_0+kD_0)}.
                                                                    \tag{H2.8}
\]

To check the sign and width in (H2.8), write
\(\zeta=u_0/(2\sqrt h)+iv_0/\sqrt h\) in the coherent
reference law. There \(u_0\sim N(0,2h)\) and
\(v_0\sim N(0,h/2)\) independently, and \(WH_n=\zeta^n/\sqrt{n!}\)
for the normalized zero-mode Hermite basis. Its entire Gaussian
generating function is
\[
 \mathbb E_\kappa
 e^{i\tau u_0+ikv_0+a\zeta+b\bar\zeta}
 =e^{-h\tau^2-hk^2/4}
   e^{ab+a(i\sqrt h\tau-\sqrt h k/2)
       +b(i\sqrt h\tau+\sqrt h k/2)}.                \tag{H2.8a}
\]
Comparing its coefficients in \(a,b\) with the physical
Hermite matrix elements proves (H2.8), including the sign of the
\(v_0\) shift, without importing a generic phase-space convention.

The other \(u\)-coordinates commute with \(D_0\). Fourier
superposition first for bounded smooth cylinder functions, then a
bounded monotone-class extension, gives the same-parent identity

\[
 \int g(u)e^{ikv_0}E(du,dv)
 =e^{-hk^2/8}\,e^{ikD_0/2}\,A_g(S)\,e^{ikD_0/2}.
                                                                    \tag{H2.9}
\]

Both sides are bounded for every real \(k\).
The Gaussian factor comes from the \(h/4\) added variance of \(v_0\).
Equation (H2.9) is *not* the product of the two POVM effects for
\(g(u)\) and \(e^{ikv_0}\); their outcome functions are multiplied
before the single POVM is integrated.

Take the normalized physical vacuum \(1\), pulse it by (H2.2), and
write \(\mathcal C_{t,g}(k)=
\mathbb E_{U_t1}[g(u)e^{ikv_0}]\).
Use (H2.7) twice in (H2.9). Before tilting the zero-mode Gaussian,
the resulting integral has multiplier

\[
 e^{-3hk^2/8}\,e^{ks_0/2}\,
 A_g(s-hk\,e_0/2)\,
 \exp\!\left[\frac{it}{h}(1-e^{-hk})J_e(s)\right].
\]

The tilt \(e^{ks_0/2}\) shifts \(s_0\) by \(hk/2\) and contributes
\(e^{hk^2/8}\). Since \(J_e(s+c e_0)=e^cJ_e(s)\), this gives

\[
 \boxed{\mathcal C_{t,g}(k)
  =e^{-hk^2/4}
     \mathbb E_{s,\xi}\!\left[
       g(s+\xi)\exp\{i a_t(k)J_e(s)\}\right],
 \quad a_t(k)=\frac{2t}{h}\sinh(hk/2).}                   \tag{H2.10}
\]

This is an exact joint *detector characteristic* for every bounded
\(g(u)\): in particular for \(Z_{\rm raw}\), its real and imaginary
parts, \(Z_*\), and their bounded functions. Setting \(g=1\)
recovers the predecessor's actual pulse marginal. Setting \(t=0\)
does not generally factor \(g(u)\) and \(e^{ikv_0}\) in arbitrary
states, but in the vacuum the centred Gaussian \(u,v\) are independent.
The factor \(\mathbb E_\eta
e^{iaJ_e(u/2+\eta)}\) conditioned on \(u\) cannot generally be
replaced by \(e^{iaJ_{*,e}(u)}\). H2-T1 fixes the first conditional
moment, not this entire conditional characteristic.

*Continuum justification.* The coherent zero-mode identity (H2.8) is
a finite-mode Gaussian calculation, not a physical clock assumption.
For \(|e|<1\), \(J_e\in L^2(\mu_h)\); its Wick cutoff is an \(L^2\)
martingale and \(U_{t,N}1\to U_t1\) strongly. Bounded \(g\) and
bounded unitary factors permit the limit in (H2.9)–(H2.10).
No product of singular limiting density fields is used.

## 4. H2-T3: a nonzero closed mixed reading

For real bounded \(g\), differentiating (H2.10) at \(k=0\)
is legitimate because \(v_0\) has finite second moment in the
pulsed vacuum and \(J_e\in L^2\). As \(a_t'(0)=t\),

\[
 \mathbb E_{U_t1}[g(u)v_0]
       =t\,\mathbb E_u[g(u)J_{*,e}(u)].                 \tag{H2.11}
\]

This response remains invisible in any configuration-only marginal:
\(U_t\) is a configuration multiplier, so the \(u\) law and any
bounded shape reading alone are unchanged.

Now choose the outcome reading
\(g_\beta(u)=\operatorname{Re}(e^{-i\beta}Z_*(u))\).
Rotational invariance gives \(\mathbb E g_\beta=0\) and
\(\mathbb E[g_\beta J_*]=0\). By (H2.5),
\(J_{*,e}=J_*[1+e\operatorname{Re}(e^{-i\beta}Z_*)]\).
The joint-law representation at \(r=h/2\), \(\alpha=h/4\),
has \(Z_*=\sqrt{1-V^\alpha}e^{i\Phi}\) and the *same*
\(V\) in \(J_*\). Its uniform phase gives

\[
 \mathbb E[J_*g_\beta^2]
 =\tfrac12\mathbb E[J_*(1-V^\alpha)]
 =\frac{\alpha}{2}=\frac{h}{8}.                         \tag{H2.12}
\]

The second equality follows by integrating
\(J_*=e^{q-r/2}(GV)^{-\alpha}/\Gamma(1-\alpha)\):
the mass-weighted \(V\) density is \((1-\alpha)v^{-\alpha}\),
whose mean \(1-v^\alpha\) is \(\alpha\).
Because \(\mathbb E_t v_0=t\) while \(\mathbb E_t g_\beta=0\),
(H2.11) gives the exact dimensionless prediction

\[
 \boxed{\operatorname{Cov}_{U_t1}
       (g_\beta(u),v_0)=\frac{t e h}{8}.}                \tag{H2.13}
\]

It changes sign with source modulation \(e\) or pulse area \(t\),
vanishes when either is zero, and is unchanged by a common rigid
rotation of the source profile and reading axis. No fitting
parameter enters after \(h,e,t,\beta\) and the vacuum preparation
have been declared. For the exact model setting
\(h=1/4,e=1/2,t=1\), (H2.13) is \(1/64\). No measured
experimental value is asserted.

For the **raw H1 shape** instead, (H2.11) is still exact:
with \(g=\operatorname{Re}(e^{-i\beta}Z_{\rm raw})\),

\[
 \operatorname{Cov}_t(g,v_0)
  =t e\,\mathbb E_u[
     \operatorname{Re}(e^{-i\beta}Z_{\rm raw})
     \operatorname{Re}(e^{-i\beta}L_*)].                \tag{H2.14}
\]

Rotational symmetry removes the uniform-source term and makes the
coefficient independent of \(\beta\); it does **not** evaluate that
mixed-exponent chaos coefficient or prove its sign. Formula
(H2.13) is the closed response for the posterior source-shape
reading; it must not be relabelled as the raw detector's coefficient.

## 5. H2-T4: a finite-mode error contract without a detection threshold

For either positive Wick measure used for a bounded ratio \(Z_r=L_r/J_r\)
with \(r=2h\) (raw) or \(r=h/2\) (posterior), let \(J_{r,N},L_{r,N}\)
be its finite Fourier martingale readings, \(Z_{r,N}=L_{r,N}/J_{r,N}\),
and set
\(\epsilon_J=\mathbb E|J_{r,N}-J_r|\),
\(\epsilon_L=\mathbb E|L_{r,N}-L_r|\).
For every splitting parameter \(d>0\),

\[
 \mathbb E|Z_{r,N}-Z_r|
 \le\frac{\epsilon_L+3\epsilon_J}{d}
                    +4d\,\mathbb E[J_r^{-1}].           \tag{H2.15}
\]

Indeed on \(J_{r,N}\ge d\) the ratio difference is at most
\((|L_{r,N}-L_r|+|J_{r,N}-J_r|)/d\); on its complement
it is at most two. The event \(J_{r,N}<d\) is contained in
\(\{J_r<2d\}\cup\{|J_{r,N}-J_r|>d\}\).
Markov's inequality applied to \(J_r^{-1}\) and the two
\(L^1\) errors proves (H2.15). The exact imported joint law gives

\[
 \mathbb E[J_r^{-1}]
 =e^r\Gamma(1-r/2)\Gamma(1+r/2)<\infty.                \tag{H2.16}
\]

Optimizing \(d\), and retaining the elementary upper bound two, yields

\[
 \mathbb E|Z_{r,N}-Z_r|
 \le\min\!\left\{2,\,
 4\sqrt{\,\mathbb E[J_r^{-1}]
                   (\epsilon_L+3\epsilon_J)}\right\}. \tag{H2.17}
\]

The proof parameter \(d\) is never a detector acceptance threshold:
all outcomes remain counted. The two epsilon terms can be bounded
by the square roots of actual finite-mode second-moment deficits
because Wick cutoff is an \(L^2\) martingale, including the
first Fourier harmonic. Specifically, for \(m=0,1\),

\[
 \|J_r-J_{r,N}\|_2^2=I_r^{(0)}-I_{r,N}^{(0)},\quad
 \|L_r-L_{r,N}\|_2^2=I_r^{(1)}-I_{r,N}^{(1)},
 \quad I_r^{(0)}=I(r),\
 I_r^{(1)}=I(r)\frac{r}{2-r}.                            \tag{H2.18}
\]

The finite \(I_{r,N}^{(m)}\) are the \(m\)-th Fourier integrals of
\(e^{rK_N}\); their monotonicity as martingale second moments does
not require pointwise monotonicity of \(K_N\).

For \(|g|\le1\), \(g_N\) a finite-outcome approximation with \(|g_N|\le1\)
and \(J_{e,N}\) the physical source cutoff, the exact characteristic
has the additional fully separated bound

\[
 |\mathcal C_{t,g}(k)-e^{-hk^2/4}
     \mathbb E[g_N(u)e^{ia_t(k)J_{e,N}(s)}]|
 \le e^{-hk^2/4}
   \left(\mathbb E|g-g_N|+
         |a_t(k)|\,\|J_e-J_{e,N}\|_2\right).             \tag{H2.19}
\]

For the raw or posterior harmonic take \(g_N=Z_{r,N}\) or its real
part and apply (H2.17). The last source term is the inherited
positive \(L^2\) martingale deficit for \(w_{e,\beta}\).
This is a proof-level finite-mode/continuum error contract.
No interval evaluation, tolerance certification or NRQC run is
being reported.

## 6. Interpretation, refusal controls and remaining gates

H2 provides an exact one-outcome bounded joint characteristic
(H2.10), a nonzero shape/conjugate-label covariance (H2.13) for
the source-posterior reading, and a ratio cutoff bound that keeps
all outcome mass. It distinguishes two directions of conditioning:
calibrating detector noise given the source and predicting the
source given a noisy readout. The two directions cannot be swapped
when inferring dynamics.

The specified \(h,e,t\) are model parameters; the common-parent
POVM is selected, not an apparatus built from gravitational constraints.
The source-posterior function depends on the declared vacuum prior.
No physical time, spacetime metric/curvature, SU(2) gauge field,
matter-mediated gravity or 3+1 law is derived. The uncomputed
mixed-exponent coefficient (H2.14), non-rigid material-flow
covariance, nonlinear coframe/length domain, autonomous dynamics
and full native \(\lambda\)-carrier lift remain open.
The Yang–Mills finite lattice gap and its 4D continuum obligation
retain their separate status.

The next exact model gate is to bound or evaluate the raw H1 coefficient
(H2.14) under its common Gaussian coupling, then give a source-independent
physical calibration of the shape and conjugate label before attaching
a gravity interpretation. A numerical implementation should preregister
\(h,e,t,\beta\), check \(e=0,t=0\), rotate the profile and axis together,
retain every outcome and compare (H2.13) with the complete cutoff
bound, rather than treating this written model identity as data.

## Dependency and review record

- [LMD common parent](../native-lmd-common-parent/THEOREM.md),
  sections 1, 2, 4 and 5: coherent isometry, marginal noises,
  physical pulse and zero-mode source-domain argument.
- [QG-H1](../native-lmd-harmonic-readout/THEOREM.md):
  raw harmonic reading, source/detector law and exact joint-law map.
- [Uniform pulse characteristic](../native-lmd-pulse-characteristic/THEOREM.md):
  original \(g=1\) formula and \(L^2\) source-cutoff theorem.
- [Nonuniform source pulse](../native-lmd-nonuniform-pulse-solver/THEOREM.md):
  physical \(J_e\), its second moments and detector variance.
- [Exact mass–first-harmonic source law](../native-lmd-nonuniform-pulse-solver/EXACT_JOINT_LAW.md):
  credited Chhaibi–Najnudel external measure theorem and the
  same-\(V\) mass/shape dependence.
- [Source map](SOURCE_MAP.md) pins inspected file blobs and the
  established Gaussian phase-space reference. These are **written
  analytic deductions**, not formal-assistant, external review,
  new scientific computation or experimental certification.
