# QG-H193 — Which cut and rate data determine constrained transverse momentum?

10 December 2026. R36 derives a metric on native phase-probe directions.
A fixed identification with transverse directions cannot generate H170's
variable shape by changing the prepared native coefficient. If a separate
source does supply calibrated spatial Gram values, normal scalar rates
and signed spin, the undeformed H170 constraints give an explicit inverse
for the missing gravitational momentum wherever the spatial shape changes.
At vanishing spatial shear, even a nonzero electric source can leave an
entire circle of canonical data unobserved.

## 1. A precise failure of the fixed-probe protocol

R36.1 defines, for a nonzero prepared sixteen-role coefficient \(v\),
the squared relative response to a phase probe \(q\). Its exact law is
\[
 {\cal I}(q;v)=2(r+s)-rs,\qquad
 r=(1-\operatorname{Cos}_\Sigma q_x)/2,\quad
 s=(1-\operatorname{Cos}_\Sigma q_y)/2,\qquad
 \gamma(b,c)=\tfrac12 b\cdot c.                              \tag{H193.1}
\]
Thus varying \(v\) arbitrarily over spacetime changes none of the
values for any fixed list of phase probes. Every deterministic readout
using only those fixed-probe response values has the same output for
all such preparations. In particular, for fixed independent marked
probe columns \(B_0=(b_1,b_2)\), the pulled-back quadratic Gram matrix
is \(G_0=B_0^{\mathsf T}B_0/2\). Even allowing a common positive
calibration and a rotation of the target response frame in the quadratic
Gram protocol gives
\[
 B(z)=\lambda(z)O(z) B_0,\quad O^{\mathsf T}O=I,\qquad
 G(z)=B(z)^{\mathsf T}B(z)/2=\lambda(z)^2G_0.                 \tag{H193.2}
\]
Its unimodular shape is constant; both tracefree metric rates and
H187's spin curvature vanish. H170.13 has opposite signed spin
\(\pm1/8\) on two exactly constrained positive-energy seeds. This
excludes (H193.1–2) as a universal reconstruction protocol for that
sector. R36's full native operations, other probe base points,
source-dependent directional maps and extra measured quantities are
outside this exclusion. The rotation statement is about the quadratic
Gram form; no rotational invariance of the finite-phase cost is needed.

Following H168, a calibrated marked bilinear response at each point,
if supplied, gives \(G_{11}=r_1,\ G_{22}=r_2,\
G_{12}=(r_3-r_1-r_2)/2\) from its squared values on
\(e_1,e_2,e_1+e_2\). The positivity check is \(r_1>0,\det G>0\).
A source construction of these direction-dependent responses remains
an explicit hypothesis below.

## 2. A constrained inverse on an oriented spatial slice

Fix H170's block chart, the marked transverse orientation, couplings
\(\kappa,e^2>0\) and its undeformed Einstein–Maxwell Hamiltonian. The
input consists of the positive \(A\) and calibrated \(G\) as spatial
fields, the two Maxwell canonical components \(a_a,\pi^a\) in H170's
representative, and three real signed rate/curvature readings:
\[
 c=n(\log\rho),\qquad
 u=\frac{\partial_t A-\xi A'-2A\xi'}{N A},\qquad
 f=\widehat f,\qquad \rho=\sqrt{\det G},\quad V=\sqrt A\,\rho.
                                                               \tag{H193.3}
\]
Here \(N>0,\xi\) define the future slice normal. The shift derivative
in \(u\) is required because \(A\) is a metric component. For
infinitesimal oriented disks on the supplied base, H147's continuously
lifted parallel-vector angle gives \(f=-\lim\Theta/\mathrm{Area}\)
when the proper base area is calibrated. No detector or calibration of
that area follows from a bare phase. The theorem uses smooth field
profiles, including the derivatives in the constraints; isolated
numeric samples of \(G\) and \(c\) do not suffice.

Put \(X=A\Pi,\ T=\operatorname{tr}(PG)\), write \({}^{\rm tf}\) for
removing half the trace, and define
\[
 V_s=G^{-1}G'/\sqrt A,\quad W_s=V_s^{\rm tf},\quad
 W_n=(G^{-1}n(G))^{\rm tf},\quad
 \sigma_i^2=\tfrac12\operatorname{tr}(W_i^2)\quad(i=n,s).
\]
Let \(J_G\) be the positive quarter-turn in the oriented transverse
metric. The following quantities are computable from the stated inputs:
\[
 \begin{aligned}
 X&=-Vc/(2\kappa), &\Pi&=X/A, &T&=X-Vu/(2\kappa),\\
 C_x&=(2A\Pi)'-\Pi A'-\pi^a a'_a,\qquad
 &m&=\frac{2\kappa}{V}\left(\frac{C_x}{\sqrt A}
                      -\frac T2\operatorname{tr}V_s\right),\\
 B_H&=2R^{(3)}-\frac{4\kappa}{V}h_{\rm EM}
               -\frac{8\kappa^2}{V^2}(\tfrac12 X^2-XT).
 \end{aligned}                                                  \tag{H193.4}
\]
Here \(R^{(3)}\) is computed from \(A,G\), and \(h_{\rm EM}\) from
\(A,G,\pi,a'\) by H170.3–5. The reduced Maxwell Gauss constraint
vanishes in the chosen sector. The electromagnetic canonical data,
including any allowed transverse cyclic coordinates, are supplied
independently of the cut.

**H193-T1.** On any open region where \(\sigma_s^2>0\) a compatible
H170 constrained momentum exists exactly when
\[
             m^2+4f^2=\sigma_s^2 B_H.                          \tag{H193.5}
\]
It is unique in this marked chart and is given by
\[
 \boxed{\quad
 W_n=\frac{mW_s+2fW_sJ_G}{\sigma_s^2},\qquad
 P=\left(\tfrac T2 I+\frac{V}{4\kappa}W_n\right)G^{-1},
 \quad\Pi=X/A .\quad}                                          \tag{H193.6}
\]
**Proof.** H170's Hamiltonian velocities give
\(c=-2\kappa X/V,\ u=2\kappa(X-T)/V,\ W_n=4\kappa(PG)^{\rm tf}/V\).
The local momentum constraint gives
\(\operatorname{tr}(PG')=C_x\), hence \(m=\operatorname{tr}(W_nW_s)/2\).
In an oriented \(G\)-orthonormal frame write the two tracefree
symmetric matrices as \(W_n=aK+bL,\ W_s=dK+eL\) with
\(K=\operatorname{diag}(1,-1)\) and
\(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
H176's spin is \(2f=ae-bd\), while \(m=ad+be\).
The coefficients of \(W_sJ_G\) are \((e,-d)\). The two scalar equations
therefore give (H193.6), including its sign, in any such frame.
\(W_n\) is \(G\)-selfadjoint and tracefree, so the reconstructed \(P\)
is symmetric. Its squared strength is
\(\sigma_n^2=(m^2+4f^2)/\sigma_s^2\).

Finally \(\operatorname{tr}[(PG)^2]=T^2/2+
V^2\sigma_n^2/(8\kappa^2)\). The Hamiltonian density reads
\[
 h=\frac{2\kappa}{V}(\tfrac12X^2-XT)
      +\frac{V}{4\kappa}\sigma_n^2-\frac{V}{2\kappa}R^{(3)}
      +h_{\rm EM}.
\]
Thus \(h=0\) says precisely \(\sigma_n^2=B_H\). This proves necessity
and sufficiency, with no evolution outside the input slice assumed.
Where \(\sigma_s^2B_H>m^2\), omitting the sign of \(f\) leaves the
two distinct solutions given by (H193.6) with the two signs.
H170 realizes this on its constrained seeds away from \(\cos x=0\).
For fixed \(W_s\) the inverse also gives the exact error amplification
\(\|\delta W_n\|=\sqrt{(\delta m)^2+4(\delta f)^2}/\sigma_s\), with
\(\|Z\|^2=\operatorname{tr}(Z^2)/2\).

A periodic sourced control exercises both terms of the inverse. Put
\(A=\kappa=e^2=1,\ \sigma=\sin x/4,\ G=e^{\sigma L},\
H=G^{1/2},\ M=(3K+4L)/5\), and set
\[
 P=H^{-1}(I+M/4)H^{-1},\quad
 \Pi=3+\sigma/5,\quad a'=0,\quad
 \pi=\sqrt{2E}\,H^{-1}(1,0)^{\mathsf T},\quad
 E=4\Pi-\Pi^2-\tfrac14-\tfrac14(\sigma')^2 .
                                                               \tag{H193.6a}
\]
Here \(T=2,\ R^{(3)}=-(\sigma')^2/2\) and
\(\operatorname{tr}(PG')=2\sigma'/5=2\Pi'\), giving the momentum
constraint. The Hamiltonian vanishes by the displayed electric
choice and \(E\ge4211/1600>0\), using
\(|\Pi-2|\le21/20,\ |\sigma'|\le1/4\). In the symmetric-root
frame \(W_n=M,\ W_s=\sigma'L\); hence \(m=4\sigma'/5,\
f=3\sigma'/10\). At \(x=0\) the pair is
\((m,f)=(1/5,3/40)\). Substituting either both readings or the
opposite signed \(f\) in (H193.6) recovers
\((3K+4L)/5\) or \((-3K+4L)/5\), respectively. Both choices have
the same prescribed metric, Maxwell data and scalar rates on the
whole circle and satisfy all three reduced constraints.

## 3. Rank loss with identical sourced data

At a point with \(W_s=0\), compatibility requires \(m=0,\ f=0\)
and \(B_H\ge0\). If \(B_H=0\), then \(W_n=0\) is unique. If \(B_H>0\),
the pointwise candidates form the circle \(\|W_n\|=\sqrt{B_H}\).
Continuity from regular neighboring points can determine the value
at an isolated zero. The following example realizes a full circle
over a region, so it does not rely on assigning arbitrary values at
one point.

Take constant H170 fields on the marked periodic slice,
\(A=1,\ G=I,\ \kappa=e^2=1,\ \Pi=3,\ a=0\), and
\[
 \pi=(\sqrt{11/2},0)^{\mathsf T},\qquad
 P_\theta=I+\tfrac14(\cos\theta\,K+\sin\theta\,L).
                                                               \tag{H193.7}
\]
For every \(\theta\), \(T=2,\ c=-6,\ u=2,\ W_s=0\),
\(W_n=\cos\theta\,K+\sin\theta\,L,\ \sigma_n^2=1,\ f=m=0\).
The gravitational kinetic polynomial in H170.4 is \(-11/8\);
\(h_G=-11/4,\ h_{\rm EM}=11/4\), so \(h=D=\mathrm{Gauss}=0\).
All spatial Gram probes, both scalar rates and all instantaneous
Maxwell canonical inputs agree. The homogeneous Einstein–Maxwell
developments retain \(G=G(t)\) in a homogeneous slicing. Thus the
spin two-form vanishes throughout each such development and all its
contractible spin loops have unit phase.

These momenta can produce distinct geometric source responses on the
marked solution germs. Let \(S_F=F_{\mu\nu}F^{\mu\nu}\), and orient
the unit timelike area-gradient vector
\(n_\rho=\nabla\rho/\sqrt{-g(\nabla\rho,\nabla\rho)}\) to the
future here, so \(n_\rho=n\) on the seed. Then
\[
 S_F=-11,\qquad
 \left.\frac{n_\rho S_F}{S_F}\right|_{\rho=1}=4+\cos\theta.
                                                               \tag{H193.8}
\]
Indeed the homogeneous magnetic gradient and electric momentum
derivative vanish, and \(S_F=-2e^4\pi^{\mathsf T}G\pi/(A\rho^2)\).
Its logarithmic rate is the contraction of \(G^{-1}n(G)\) with the
unit electric direction, minus \(u+2c\). The contraction is
\(-6+\cos\theta\). Consequently \(\theta=0,\pi\) give \(5,3\) at
the same local area level, for identical initial Maxwell inputs.
The full circle parametrizes distinct marked canonical momenta;
(H193.8) distinguishes at least two of their local physical responses.

This result uses H170's Einstein–Maxwell dynamics to invert conditional
measurement data. The fixed-probe R36 obstruction and the constrained
rank-loss example specify which information their respective protocols
lose. They do not derive variable physical Gram probes, proper-time
calibration, the action, an inhomogeneous quantum constraint, or a
native observer implementing the stated readings.

[Sources and exact verification](SOURCE_MAP.md)
