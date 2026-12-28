# QG-H184 — A conserved electric flux changes the homogeneous shape clock

10 December 2026. H180's positive-frequency Hilbert space comes from a
homogeneous **vacuum** reduction of H170. This chapter retains the
already admitted two transverse Maxwell components, in a homogeneous
purely electric sector with nonzero conserved momentum. The exact
densitized constraint acquires a positive, volume-dependent shape
potential. The fixed positive-frequency group of H180 no longer solves
this equation. This is a same-sector matter-coupling test, not a claim
that no relational quantum evolution can be constructed.

## 1. An invariant homogeneous electric sector

On a marked compact homogeneous cell, take the spatially constant
H170 variables \(A,G,\Pi,P,a_a,\pi^a\), with \(A>0\),
\(G=G^{\mathsf T}>0\), and constant lapse and zero shift. Set the
spatial Maxwell gradient \(w_a=a'_a=0\) and longitudinal components
as in H170. The x-independent ansatz is preserved: the reduced Maxwell
equations give
\[
 \dot a_a=\frac{Ne^2G_{ab}\pi^b}{\sqrt A\,\rho},\qquad
 \dot\pi^a=0,\qquad \rho=\sqrt{\det G},                 \tag{H184.1}
\]
and all remaining homogeneous equations keep spatial derivatives
zero. The reduced momentum and Gauss constraints vanish. Spatially
constant \(a_a\) may be Wilson-line coordinates on a transverse torus;
they are cyclic, not assumed gauge-trivial. A nonzero electric
momentum \(\pi=(\pi^1,\pi^2)^{\mathsf T}\) is an exactly conserved
parameter of a chosen classical flux sector.

The H170 Hamiltonian density in this sector is
\[
 h=\frac{2\kappa}{\sqrt A\,\rho}K+
       \frac{e^2}{2\sqrt A\,\rho}\pi^{\mathsf T}G\pi,\qquad
 K=A^2\Pi^2+\operatorname{tr}[(GP)^2]
       -\frac12(A\Pi+\operatorname{tr}GP)^2.            \tag{H184.2}
\]
The magnetic term and spatial scalar curvature vanish. Multiplication
by the positive factor \(\sqrt A\rho/(2\kappa)\), followed by H180's
positive factor \(8/3\), is a **classical densitization** selected
before quantization. Its ordering is an additional choice.

## 2. H184-T1: exact electric shape potential

Use H180's canonical coordinates
\[
 G=\rho S,\quad\det S=1,\quad
 \alpha=\tfrac12\log A+\log\rho,\quad
 \beta=\log A-\log\rho,\quad
 \log\rho=\frac{2\alpha-\beta}{3}.
 \]
H180.5 gives the exact constraint
\[
 \boxed{C_\pi=-p_\alpha^2+4p_\beta^2+
       \frac43|p_S|^2+
       \frac{2e^2}{3\kappa}\,
       e^{(2\alpha-\beta)/3}\pi^{\mathsf T}S\pi=0.}
                                                        \tag{H184.3}
\]
For \(\pi\ne0\), the last term is strictly positive at every finite
configuration, because \(S>0\). It is not a fixed mass term: it
depends on the volume clock, longitudinal anisotropy and transverse
shape. For example, at \(S=I\), \(\beta=0\), \(\alpha=0\), the flux
\(\pi=(1,0)\) contributes \(2e^2/(3\kappa)\).

The matter stress is anisotropic at generic \(S,\pi\); consequently
the diagonal \(G=B I_2\) restriction is not an invariant replacement
for this full-SPD2 calculation. The electric source survives precisely
in the shape modes H170 and H178 retained.

## 3. H184-T2: time-dependent constraint and stationary-group boundary

Fix a nonzero classical flux value \(\pi\) and quantize the
gravitational variables on H180's *marked* auxiliary space
\(\mathcal K=L^2(\mathbb R_\beta\times\mathbb H^2_S,
d\beta\,d\mathrm{vol}_{\mathbb H^2})\). Use exactly H180's
Laplace–Beltrami kinetic ordering and multiplication ordering
for the new potential. After dividing by \(\hbar^2\), the
constraint equation is
\[
  \partial_\alpha^2\Psi+H_\pi(\alpha)\Psi=0,\quad
  H_\pi(\alpha)=H_0+e^{2\alpha/3}W_\pi,\quad
  H_0=-4\partial_\beta^2-\frac43\Delta_{\mathbb H^2},
                                                        \tag{H184.4}
\]
\[
  W_\pi=\frac{2e^2}{3\kappa\hbar^2}
     e^{-\beta/3}\,\pi^{\mathsf T}S\pi.                \tag{H184.5}
\]
The \(W_\pi\) multiplication operator is positive and injective:
it is strictly positive almost everywhere. On \(C_c^\infty\) the
form sum
\[
 q_{\pi,\alpha}[\psi]=q_0[\psi]+
                 e^{2\alpha/3}\int W_\pi|\psi|^2
\]
has a dense, closed Friedrichs extension on the intersection of the
two form domains. It specifies a positive self-adjoint operator
\(H_\pi(\alpha)\ge\frac13 I\) for each finite \(\alpha\).
The form derivative is
\[
 \boxed{\partial_\alpha q_{\pi,\alpha}[\psi]
        =\frac23 e^{2\alpha/3}\int W_\pi|\psi|^2>0
        \quad(\pi\ne0,\ \psi\ne0).}                  \tag{H184.6}
\]
This derivative statement is on the common form domain, not a
claim of a common operator domain.

H180's stationary vacuum ansatz
\(e^{-i(\alpha-\alpha_0)\sqrt{H_0}}\psi\) has residual
\(e^{2\alpha/3}W_\pi\Psi\) in H184.4. It fails already at
\(\alpha=\alpha_0\) for any nonzero
\(\psi\in D(H_0)\cap D(W_\pi)\). Even if one chooses the
time-independent generator \(K=\sqrt{H_\pi(\alpha_0)}\), any
nonzero twice-strongly-differentiable wave of the form
\(e^{-i(\alpha-\alpha_0)K}\psi\) that stays in the common
operator domain cannot solve H184.4 on an interval containing
another \(\alpha\): subtracting \(K^2=H_\pi(\alpha_0)\)
requires
\[
 (e^{2\alpha/3}-e^{2\alpha_0/3})W_\pi\Psi(\alpha)=0,
                                                        \tag{H184.7}
\]
contrary to injectivity and unitarity. This does **not**
exclude time-dependent propagators, other internal clocks,
distributional solutions or an independently defined physical
inner product. It identifies the precise place where importing
H180's stationary positive-frequency construction would be invalid.

## 4. H184-T3: a fixed flux cannot be silently modular-identified

If the marked transverse torus basis is changed by
\(R\in SL(2,\mathbb Z)\), its metric and contravariant electric
flux transform together:
\[
 S\mapsto R^{\mathsf T}SR,\qquad
 \pi\mapsto R^{-1}\pi,\qquad
 (R^{-1}\pi)^{\mathsf T}(R^{\mathsf T}SR)(R^{-1}\pi)
     =\pi^{\mathsf T}S\pi.                           \tag{H184.8}
\]
A generic re-marking changes a fixed nonzero flux vector. Therefore
the shape-only modular quotient of H180.10–11 does not itself define
H184.4 at a frozen \(\pi\): one must transform the flux jointly,
or restrict to its stabilizer and analyze that different quotient.
No coupled modular spectrum is asserted here.

H184 is a homogeneous fixed-flux gate in the already admitted
Einstein–Maxwell action. It neither supplies a native cut-to-action
map nor a field-theoretic coupled quantum constraint, and its
strictly positive instantaneously ordered operator is not a
physical gravity mass gap. [Sources and exact controls](SOURCE_MAP.md).
