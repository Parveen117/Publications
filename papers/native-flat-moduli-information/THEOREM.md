# QG-H25 — A spectral Fisher metric on flat three-torus moduli

8 December 2026. H23's fixed Fourier cube exposes a resolution-dependent anisotropic Fisher divergence. H24 makes the spatial reference frame explicit. For unit-volume flat metrics, a cutoff in the **base metric's own Laplace spectrum** yields a finite Fisher form that is exactly covariant under integral torus shears. Its divergence has a finite normalized limit: the familiar affine-invariant positive metric on flat-torus shape space, with a coefficient fixed by the selected critical Gaussian covariance and spherical spectral cutoff. This identifies a kinematic information geometry, not a gravitational kinetic law.

## 1. H25-T1: exact finite shear covariance and normalized limit

Let q be a constant symmetric positive 3-by-3 matrix with det q=1. A tangent H=H^T satisfies tr(q^{-1}H)=0. The selected H12 covariance is

\[
\lambda_q(k)=(1+4\pi^2 k^Tq^{-1}k)^{-3/2}.
                                                        \tag{H25.1}
\]

At the base q, hold fixed the real Fourier coordinates in the spectral ball

\[
S_N(q)=\{k\in\mathbb Z^3:k^Tq^{-1}k\le N^2\}.
                                                        \tag{H25.2}
\]

As in H23, counting each k and -k once each is exactly the count of two real sine/cosine coordinates. The zero-mode score is zero. The score of one coordinate under q_t=q+tH+O(t^2) is

\[
d_{q,H}(k)=\left.\frac d{dt}\log\lambda_{q_t}(k)\right|_{0}
=\frac32\frac{4\pi^2 k^Tq^{-1}Hq^{-1}k}
                 {1+4\pi^2 k^Tq^{-1}k}.
                                                        \tag{H25.3}
\]

The finite classical Fisher form is

\[
G_N^q(H,K)=\frac12\sum_{k\in S_N(q)}
                     d_{q,H}(k)d_{q,K}(k).        \tag{H25.4}
\]

It is unchanged by a common h or H20's selected vacuum-noise factor two. For B in SL(3,Z), set q'=B^TqB and H'=B^THB. The exact mode bijection k'=B^Tk maps S_N(q) to S_N(q') and preserves each score. Hence

\[
\boxed{G_N^{B^TqB}(B^THB,B^TKB)=G_N^q(H,K)}
\quad\text{for every }N.                         \tag{H25.5}
\]

The normalized limit exists and is strictly positive on nonzero tangents:

\[
\boxed{G_{\rm ren}^q(H,K)
:=\lim_{N\to\infty}N^{-3}G_N^q(H,K)
=\frac{\pi}{5}\operatorname{tr}(q^{-1}Hq^{-1}K).}
                                                        \tag{H25.6}
\]

This is a well-defined positive Riemannian metric on the space of unit-volume constant flat metrics and descends under the integral-shear congruence action to the oriented flat-torus moduli orbifold. It is a renormalized **per-resolution-volume** Fisher form; the unnormalized full-field anisotropic Fisher form diverges, as in H21/H23.

*Proof.* Differentiate q_t^{-1} at zero to get -q^{-1}Hq^{-1}; a centered normal variance score has Fisher d^2/2. For the shear, q'^{-1}=B^{-1}q^{-1}B^{-T}; substituting k'=B^Tk into the cutoff and numerator proves (H25.5) term by term. Set p=q^{-1/2}k and A=q^{-1/2}Hq^{-1/2}. Because det q=1, the change of variables has unit Jacobian. The Riemann sum divided by N^3 tends to

\[
\frac98\int_{|p|\le1}
       \frac{(p^TAp)(p^TCp)}{|p|^4}\,dp,\qquad
C=q^{-1/2}Kq^{-1/2}.                             \tag{H25.7}
\]

The integrand is bounded away from its irrelevant value at the origin. The angular fourth moment is

\[
\int_{S^2}(\omega^TA\omega)(\omega^TC\omega)\,d\omega
=\frac{4\pi}{15}\big[\operatorname{tr}A\operatorname{tr}C
                       +2\operatorname{tr}(AC)\big].
                                                        \tag{H25.8}
\]

Radial integration contributes 1/3. Both traces of A and C vanish by the unit-volume tangent condition, so (9/8)(4 pi/45)(2 tr AC)=pi tr AC/5. Cyclicity gives tr AC=tr(q^{-1}Hq^{-1}K). This is positive for K=H nonzero because A is real symmetric. \(\square\)

The number of counted real coordinates is asymptotic to (4 pi/3) N^3. Thus the Fisher form per real coordinate tends to (3/20) tr(q^{-1}Hq^{-1}H), another way to state the normalization. The finite cutoff itself can jump as q changes; (H25.4) is a tangent calculation with S_N(q) held fixed at its base q.

## 2. H25-T2: familiar flat-moduli geometry and a control example

The tensor in (H25.6) is the standard affine-invariant positive-definite-matrix metric up to pi/5; its geodesic formula is established matrix geometry, not a novel gravity equation. For two marked unit-volume flat metrics q_0,q_1, the corresponding length-minimizing path in the positive-matrix space is

\[
q_t=q_0^{1/2}
 \left(q_0^{-1/2}q_1q_0^{-1/2}\right)^t q_0^{1/2},
\quad
d_{\rm ren}(q_0,q_1)=\sqrt{\frac\pi5}
 \left\|\log(q_0^{-1/2}q_1q_0^{-1/2})\right\|_F.
                                                        \tag{H25.9}
\]

For q_t=diag(e^t,1,e^{-t}) at I, the tangent is H=diag(1,0,-1), and G_ren^I(H,H)=2 pi/5. H24's distinct flat torus q_D=diag(2,1,1/2) lies on this marked geodesic at t=log 2, giving marked distance sqrt(2 pi/5) log 2. Distances after quotienting by SL(3,Z) also minimize over integral-shear representatives; the displayed value is the marked-frame distance.

If the metric and rod field from H24 are simultaneously pulled back, their relational flat metric is unchanged; (H25.6) therefore has the same value in the rod frame. For a pure integral re-marking, (H25.5) is already exact at finite N. This is a geometry of selected *spatial shape comparisons*, not a time evolution.

## 3. Cutoff and physical boundaries

The coefficient pi/5 depends on the covariance exponent 3/2, the three spatial dimensions and the base-spectral-ball normalization. H23's fixed coordinate cube has a different, direction-dependent angular tensor. The normalized limit is not the full Gaussian Fisher information of a single infinite-dimensional probability law: nonconformal fixed-field laws are singular. Dividing by N^3 selects a finite **density of information per resolution volume**. H22's metric-dependent dual reference detector would double this selected classical outcome form, still without a fixed-apparatus quantum Fisher interpretation.

Nothing in the matrix metric selects a physical action, time variable, DeWitt supermetric, Hamiltonian constraint, stress-energy coupling or 3+1 gravitational dynamics. The rods in H24 are external. Assigning a kinetic energy proportional to (H25.6) would be an additional model choice.

- [H12](../native-3d-metric-gaussian-fibers/THEOREM.md): flat spectral covariance and shear orientation.
- [H21](../native-conformal-information-metric/THEOREM.md), [H23](../native-metric-resolution-rate/THEOREM.md): Gaussian Fisher convention and anisotropic divergence.
- [H24](../native-relational-rod-observables/THEOREM.md): rod-frame spatial orbit adapter.
- Bhatia and Holbrook, [*Riemannian geometry and matrix geometric means*](https://www.sciencedirect.com/science/article/pii/S0024379505004350): credited affine-invariant SPD geodesic geometry.

Review the real Fourier count, finite shear cutoff, trace-free condition, angular fourth moment and distinction between a normalized statistical density and a physical gravitational action. Written analytic result with finite checks.
