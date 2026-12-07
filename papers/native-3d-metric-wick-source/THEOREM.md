# QG-H13 — Positive Wick source across flat 3D metric fibers

8 December 2026. A source extension of QG-H12 on constant unit-volume flat metrics. Gaussian multiplicative chaos and its \(L^2\) method are established mathematics, credited to Kahane. The work here checks the logarithmic **three-dimensional spectral normalization** and exact shear transport of the resulting positive source. It does not derive a tensor metric, a Hamiltonian constraint or physical 3+1 gravity.

## 1. Heat-regularized source

Keep H12's \(q>0\), \(\det q=1\), \(C_q=(1-\Delta_q)^{-3/2}\), \(s\sim\mu_{q,h}\), and select \(0<h<1/2\). Let
\[
s_\epsilon=e^{\epsilon\Delta_q/2}s,\quad
K_{q,\epsilon}(x-y)=
 [e^{\epsilon\Delta_q}C_q](x,y),\quad \epsilon>0.
\]
Every \(s_\epsilon\) is smooth. Define positive random measures
\[
M_{q,h,\epsilon}(dx)
 =\exp\!\left[s_\epsilon(x)
       -\frac h2K_{q,\epsilon}(0)\right]dV_q(x),
\qquad dV_q=dx.                                   \tag{H13.1}
\]
The diagonal is constant by flat translation invariance. The subtraction uses the **field covariance \(hC_q\)**; replacing it with the detector's doubled covariance would define another measure.

## 2. H13-T1: a nonzero finite positive source

For every bounded continuous real \(w\), \(M_{q,h,\epsilon}(w)\) converges in \(L^2(\mu_{q,h})\) to \(M_{q,h}(w)\). These limits define a finite positive random Borel measure \(M_{q,h}\), with
\[
\mathbb E M_{q,h}(w)=\int w\,dV_q,
\qquad
\mathbb E[M_{q,h}(w)M_{q,h}(v)]
 =\iint w(x)v(y)e^{hK_q(x-y)}dV_q(x)dV_q(y),       \tag{H13.2}
\]
where \(K_q\) is the off-diagonal kernel of \(C_q\). In particular its total mass is finite almost surely, has mean one and is not identically zero. For \(w\ge0\), \(J_{q,h}(w)\) is the positive multiplication operator by \(M_{q,h}(w)\) on \(\mathcal H_{q,h}=L^2(\mu_{q,h})\), with its maximal multiplication/form domain.

*Proof of the ultraviolet bound.* The spectral Gamma integral and flat heat kernel give, away from the diagonal,
\[
K_{q,\epsilon}(r)=\frac1{\Gamma(3/2)}
 \int_0^\infty t^{1/2}e^{-t}H^q_{t+\epsilon}(r)dt,
\quad H_t^q(r)=(4\pi t)^{-3/2}
 \sum_{m\in\mathbb Z^3}e^{-|r+m|_q^2/(4t)}.       \tag{H13.3}
\]
The volume determinant is one. Let \(d_q(r,0)=\min_m|r+m|_q\). On a small metric ball, the nearest lattice image supplies the only singular term; the other images and the complement of that ball are uniformly bounded. For \(0<\epsilon\le1\), split its \(t\)-integral into \((0,\epsilon)\), \((\epsilon,1)\), and \((1,\infty)\). The first and last pieces are uniformly bounded. On the middle piece,
\(t^{1/2}(t+\epsilon)^{-3/2}\le t^{-1}\) and
\(e^{-d^2/[4(t+\epsilon)]}\le e^{-d^2/(8t)}\).
Since \([(4\pi)^{3/2}\Gamma(3/2)]^{-1}=1/(4\pi^2)\), this proves the uniform bound
\[
K_{q,\epsilon}(r)
 \le C_q+\frac1{2\pi^2}\log_+\frac1{d_q(r,0)}.
                                                        \tag{H13.4}
\]
The same bound holds for \(K_q\), and the regularized kernels converge pointwise off the diagonal. Consequently \(e^{hK_{q,\epsilon}}\) is dominated by a constant times \(1+d_q(r,0)^{-h/(2\pi^2)}\), integrable in three dimensions for \(h<6\pi^2\), in particular in the selected \(0<h<1/2\) interval.

*Proof of the measure limit.* Gaussian Wick multiplication gives
\[
\mathbb E[M_\epsilon(w)M_\eta(v)]
 =\iint w(x)v(y)
   e^{hK_{q,(\epsilon+\eta)/2}(x-y)}dV_q(x)dV_q(y).
                                                        \tag{H13.5}
\]
The bound above and dominated convergence show that every term in the \(L^2\) Cauchy difference has the same finite limit, proving the stated convergence and (H13.2). Positivity, a countable dense family of continuous tests and \(L^2\) convergence of the total mass yield a finite positive weak measure limit in probability; its test integrals have the unique \(L^2\) limits. The mean-one total mass excludes identically zero. The multiplication operator is defined by this random measure, with self-adjointness and positivity on its maximal domain. \(\square\)

## 3. H13-T2: exact source transport and operator intertwining

For \(B\in SL(3,\mathbb Z)\), put \(q'=B^TqB\), \(s'=P_Bs=s\circ f_B\) as in H12, and couple the two field laws by this equality. The flat metric pullback intertwines the Laplacians and heat smoothing. Thus at every \(\epsilon\), and then in the \(L^2\) limit,
\[
\boxed{M_{q',h}(w;s')
       =M_{q,h}(w\circ f_B^{-1};s).}              \tag{H13.6}
\]
Equivalently \(M_{q',h}=(f_B^{-1})_*M_{q,h}\) as random measures under the coupling. For the H12 fiber unitary \(\mathcal U_B^q\),
\[
\boxed{\mathcal U_B^q J_{q,h}(w)(\mathcal U_B^q)^*
       =J_{q',h}(w\circ f_B)}                       \tag{H13.7}
\]
for bounded nonnegative windows, as equality of positive multiplication operators and their transported domains.

*Proof.* The isometry \(f_B:(\mathbb T^3,q')\to(\mathbb T^3,q)\) gives \(e^{\epsilon\Delta_{q'}/2}P_B=P_Be^{\epsilon\Delta_q/2}\). Its diagonal covariance and volume form pull back identically. Change variables \(y=Bx\) in (H13.1) to get (H13.6) at finite \(\epsilon\); \(L^2\) convergence preserves it. Apply (H12.4) to the multiplication operator and use (H13.6) with window \(w\circ f_B\) for (H13.7). \(\square\)

## 4. Boundary and next obligation

This source is a positive *scalar density measure* in a metric-indexed flat three-dimensional Gaussian family. It is not a physical stress-energy tensor, curvature operator, dynamical metric, local quantum detector or a solution of 3+1 constraints. The metric label remains external; no measure over metrics or gravitational backreaction has been constructed. H12's fixed-fiber singularity remains true even though this source transports exactly across fibers.

Next: derive a canonical metric/field source chart and actual gravitational constraints, or exhibit a precisely controlled joint metric–field measure. An independent apparatus must specify how this source couples and how its outcome noise is calibrated.

## Dependencies and credit

- [QG-H12](../native-3d-metric-gaussian-fibers/THEOREM.md): Gaussian metric fibers and exact shear/unitary orientation.
- [LMD-1](../native-logarithmic-material-density/THEOREM.md): one-dimensional Wick-source precedent, not a transferred 3D source theorem.
- Jean-Pierre Kahane, [*Sur le chaos multiplicatif*](https://www.labmath.uqam.ca/~annales/volumes/09-2/PDF/105-150.pdf), Ann. Sci. Math. Québec 9 (1985), 105–150: original multiplicative-chaos and \(L^2\) framework. H13 supplies its own flat 3D heat-kernel bound and shear intertwiner.

Review the factor \(1/(2\pi^2)\), mixed cutoff \((\epsilon+\eta)/2\), source-window orientation in (H13.6)–(H13.7), and absence of a dynamical metric. Written analytic construction, not a hardware or 3+1 gravity certification.
