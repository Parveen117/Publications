# QG-H180 — A homogeneous shape constraint and a marking-sensitive spectrum

10 December 2026. H170 gives a full positive transverse metric and its ADM
momentum, and H178 gives a centerless finite-cell kinematic representation.
Here a **spatially homogeneous, vacuum** restriction of H170 is quantized with
an explicit densitization and Laplace–Beltrami ordering. It has a nonzero
relational solution space. Its transverse shape is a hyperbolic plane, but a
seemingly universal spectral threshold disappears if the transverse torus
marking is forgotten. This identifies a precise global-identification gate
between kinematics and the interpretation of a quantum constraint. The
calculation is an exact Bianchi-I minisuperspace control, not a construction
of the spatially varying quantum Einstein–Maxwell constraints.

## 1. Homogeneous classical reduction

Take the x-independent vacuum subfamily of H170.1 on a marked compact
spatial cell, with constant lapse and zero shift. There is no Maxwell field,
the three-curvature and momentum constraint vanish, and the sole remaining
constraint, up to the positive factor \(2\kappa/(\sqrt A\rho)\), is
\[
 K=A^2\Pi^2+\operatorname{tr}[(GP)^2]
       -\tfrac12(A\Pi+\operatorname{tr}(GP))^2=0,
 \qquad \rho=\sqrt{\det G}.                         \tag{H180.1}
\]
The homogeneous truncation retains only the **constant-lapse** Hamiltonian;
it does not test H170.6 for arbitrary spatial smearings.

Put \(u=\log A\), \(v=\log\rho\), \(S=G/\rho\),
\(\det S=1\), \(p_u=A\Pi\), \(p_v=T=\operatorname{tr}(GP)\), and
\(L=GP-\tfrac12 T I\). Then
\[
 \Theta=p_u\,du+p_v\,dv+\operatorname{tr}(L\,dS\,S^{-1}),
 \qquad K=\tfrac12 p_u^2-p_u p_v+\operatorname{tr}L^2.
                                                        \tag{H180.2}
\]
For \(\alpha=u/2+v=\log(\sqrt A\rho)\) and
\(\beta=u-v\), the canonical momenta satisfy
\(p_u=p_\alpha/2+p_\beta\) and \(p_v=p_\alpha-p_\beta\).
Consequently the indefinite kinetic form diagonalizes exactly:
\[
 \boxed{K=-\tfrac38 p_\alpha^2+\tfrac32 p_\beta^2
                  +\operatorname{tr}L^2.}             \tag{H180.3}
\]
The volume logarithm \(\alpha\) is the timelike direction of this
classical minisuperspace metric. Its sign has not been inferred from a
metaphor about time.

The unit-determinant positive matrices \(S\) have the complete metric
\[
 g_{\rm sh}(dS,dS)=\tfrac12\operatorname{tr}
                    [(S^{-1}dS)^2].                    \tag{H180.4}
\]
Writing \(S=R_\theta^{\mathsf T}
 \operatorname{diag}(e^q,e^{-q})R_\theta\) with \(q\ge0\),
and \(\phi=2\theta\), gives
\(g_{\rm sh}=dq^2+\sinh^2q\,d\phi^2\), the hyperbolic
plane \(\mathbb H^2\) of curvature \(-1\). Explicitly,
\(S=y^{-1}\begin{psmallmatrix}1&x\\x&x^2+y^2\end{psmallmatrix}\)
for \(y>0\) turns H180.4 into \((dx^2+dy^2)/y^2\).
At \(S=I\), the canonical
shape covector and H180.4 show
\(\operatorname{tr}L^2=\tfrac12|p_S|^2_{g_{\rm sh}^{-1}}\);
congruence invariance extends this equality to every \(S\). Thus a
positive rescaling of H180.3 yields the equivalent **classical** constraint
\[
 \boxed{C=\tfrac83 K=-p_\alpha^2+4p_\beta^2
                       +\tfrac43|p_S|^2=0.}           \tag{H180.5}
\]
The positive lapse/conformal factor multiplying \(K\) is removed *before*
quantization. This is a stated ordering choice; different densitizations
need not be quantum equivalent.

## 2. H180-T1: exact relational quantum constraint on the marked space

H178.5 on \(G\), multiplied by \(dA/A\), becomes a positive constant
multiple of
\(d\alpha\,d\beta\,d\mathrm{vol}_{\mathbb H^2}\).
On \(L^2(\mathbb R_\alpha\times\mathbb R_\beta\times\mathbb H^2)\)
choose the Laplace–Beltrami ordering of H180.5:
\[
 \widehat C=\hbar^2(\partial_\alpha^2+H),\qquad
 H=-4\partial_\beta^2-\tfrac43\Delta_{\mathbb H^2}
 \quad\text{on }\mathcal K=L^2(\mathbb R_\beta\times\mathbb H^2).
                                                        \tag{H180.6}
\]
The negative Laplacian is nonnegative and essentially self-adjoint on
\(C_c^\infty(\mathbb H^2)\); the full shape manifold is complete.
The positive tensor-sum closure uniquely specifies \(H\) from the
compact-support core. The hyperbolic-plane spectral identity is
\(\sigma(-\Delta_{\mathbb H^2})=[1/4,\infty)\), with no square-integrable
constant mode. One lower-bound proof uses the upper-half-plane metric
\((dx^2+dy^2)/y^2\): for compactly supported \(f\),
\[
 \langle f,-\Delta f\rangle
 =\int_{\mathbb R\times(0,\infty)}(|f_x|^2+|f_y|^2)dx\,dy
 \ge\tfrac14\int|f|^2\,{dx\,dy\over y^2}.       \tag{H180.7}
\]
Indeed, the last inequality follows by integrating
\(\int|f_y-f/(2y)|^2\,dy\ge0\). Localization near increasingly
long logarithmic y intervals, with increasingly broad x support,
shows sharpness. Therefore
\[
 \boxed{\sigma(H)=[1/3,\infty),\qquad H\ge\tfrac13 I.}
                                                        \tag{H180.8}
\]
For any \(\psi\in\mathcal K\), the spectral calculus gives a weak
positive-frequency solution and unitary relational evolution,
\[
 \Psi_\psi(\alpha)=e^{-i(\alpha-\alpha_0)\sqrt H}\psi,
 \qquad \|\Psi_\psi(\alpha)\|_{\mathcal K}=\|\psi\|_{\mathcal K}.
                                                        \tag{H180.9}
\]
For \(\psi\in D(H)\) this is a strong twice-differentiable solution of
\(\widehat C\Psi=0\). The map \(\psi\mapsto\Psi_\psi\) defines a
nonzero complete positive-frequency relational Hilbert space with
the initial-data inner product. The Klein–Gordon flux gives the
alternative weighted form \(2\langle\psi,\sqrt H\psi\rangle\) on its
form domain; H180.8 keeps its frequency denominator away from zero.

No nonzero solution of H180.6 is square-integrable in the full
\(\alpha\) coordinate: a nonzero H180.9 has constant slice norm and
infinite \(\alpha\)-integrated norm. In fact the ordinary
\(L^2(d\alpha\,d\beta\,d\mathrm{vol})\) kernel of \(\widehat C\) is zero;
\(H\) has no point spectrum because the free \(\beta\) Fourier variable
is continuous. Hence H180.9 is a **relational/generalized constraint
solution space**, not an embedded subspace of H178's kinematic Hilbert
space. The number \(1/3\) is a dimensionless spectral threshold set by
the shape metric and the chosen ordering; it is not a particle mass or
a measured gravity gap.

## 3. H180-T2: removing the marking removes the threshold

The preceding space keeps the transverse basis marked. For a compact
transverse torus, an alternative is to identify shapes under its large
orientation-preserving re-markings \(SL(2,\mathbb Z)\). The resulting
hyperbolic orbifold \(SL(2,\mathbb Z)\backslash\mathbb H^2\) has finite
area: in upper-half-plane coordinates the usual fundamental domain has
\(|x|\le1/2\), \(x^2+y^2\ge1\), and
\[
 \operatorname{area}=\int_{-1/2}^{1/2}\int_{\sqrt{1-x^2}}^\infty
 {dy\,dx\over y^2}
 =\int_{-1/2}^{1/2}{dx\over\sqrt{1-x^2}}={\pi\over3}.
                                                        \tag{H180.10}
\]
Its constant shape function is square-integrable and satisfies
\(-\Delta_{\rm mod}1=0\). With the same specified Laplacian ordering,
\[
 H_{\rm mod}=-4\partial_\beta^2-\tfrac43\Delta_{\rm mod},
 \qquad \inf\sigma(H_{\rm mod})=0.                \tag{H180.11}
\]
Take normalized shape constant and \(\beta\) packets whose Fourier
support approaches zero; their frequency-squared approaches zero.
There is no normalizable exact zero-frequency state on the unbounded
\(\beta\) line, but the strictly positive uniform bound H180.8 has
disappeared. The local classical kinetic form H180.5 and local
curvature \(-1\) are identical in both choices. The change is the
**global identification of configurations** and the associated
normalizability condition.

The individual H178 \(\mathfrak{gl}(2)\) congruence generators do not
all descend to the modular quotient: a generic continuous congruence
does not preserve the discrete equivalence classes. The shape
Laplacian does descend. Which marking convention is physically
appropriate must be fixed before declaring any universal quantum
cut cost or spectral gap. Neither version derives spacetime from a
recognition operation, reproduces H155's sourced loop, implements
spatially varying H170.6 as operators, or solves full quantum gravity.
[Sources and exact controls](SOURCE_MAP.md).
