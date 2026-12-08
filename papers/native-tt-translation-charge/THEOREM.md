# QG-H62 — The torus translation charge in a two-phase TT/volume sector

8 December 2026. H61's cosine standing wave fixed a spatial origin. Keeping the sine partner exposes the spatial translation Killing charge of the compact flat background. A zero integrated Hamiltonian is insufficient when that charge is nonzero. This packet gives the order-two local repair when *both* charges vanish, and then jointly represents the two corresponding **global quadratic constraints** on a positive volume-clock quantum space. The compact-background obstruction and oscillator methods are established; this is a programme-normalized interface, not full quantum gravity.

## 1. H62-T1: both phases and two integrated obstructions

On H59's marked unit \(T^3\) with \(\kappa_g>0\), \(\Lambda=0\), take \(k=2\pi n\ne0\), \(c=\cos(kx)\), \(d=\sin(kx)\), \(f=a_c c+a_s d\), \(g=b_c c+b_s d\). The first-order data, including a constant homogeneous tangent, are

\[
 q=I+\epsilon[\sigma I+\operatorname{diag}(0,f,-f)]+O(\epsilon^2),
 \quad \pi=\epsilon\operatorname{diag}(s,s+g,s-g)+O(\epsilon^2).
                                                               \tag{H62.1}
\]

Every first-order Hamiltonian and momentum constraint vanishes. Orthogonality of the two Fourier phases gives the rescaled tangent symplectic one-form \(3s\,d\sigma+b_c\,da_c+b_s\,da_s\) after factoring out \(\epsilon^2\). Let \(Q_0=\sqrt6\sigma\), \(P_0=3s/\sqrt6\), \(\mathbf a=(a_c,a_s)\), \(\mathbf b=(b_c,b_s)\), \(\Omega=|k|/(4\kappa_g)\). The integrated unit-lapse coefficient is

\[
 H_2=-3\kappa_gs^2+2\kappa_g|\mathbf b|^2
                 +\frac{k^2}{8\kappa_g}|\mathbf a|^2
       =2\kappa_g C,\quad
 \boxed{C=-P_0^2+|\mathbf b|^2+\Omega^2|\mathbf a|^2}.
                                                               \tag{H62.2}
\]

Now retain the constant spatial shift \(\xi=\partial_x\), a Killing vector of the background. From \(D[\xi]=\int\pi^{ij}\mathcal L_\xi q_{ij}d^3x\), its first nonzero coefficient is

\[
 D_x^{\rm glob}=2\int_0^1g f' dx
       =\boxed{k(a_s b_c-a_c b_s)=-kL},
 \quad L=a_cb_s-a_sb_c.
                                                               \tag{H62.3}
\]

The sign matches the H59 convention: \(D_x^{\rm glob}\) generates \(a_c\mapsto a_c+k t a_s\), \(a_s\mapsto a_s-k t a_c\), the active translation \(f(x)\mapsto f(x+t)\). A periodic second-order metric cannot change the integrated \(H_2\) because its linear Hamiltonian contribution is a total derivative. A periodic second-order momentum cannot change (H62.3) because its linear momentum contribution integrates to zero. Thus \(C=0\) and \(L=0\) are **necessary** order-two integrability conditions for this two-phase tangent datum. The new \(L\) obstruction is invisible if the cosine phase is imposed at the start.

## 2. H62-T2: reducing the local order-two constraints to both charges

There is an explicit repair formula that does not require choosing a cosine origin. Write \(\langle u\rangle=\int_0^1u(x)dx\) and set

\[
 \psi=\frac7{32}(f^2-\langle f^2\rangle)
       +\frac{\kappa_g^2}{2k^2}(g^2-\langle g^2\rangle),
 \qquad t=\frac12(fg-\langle fg\rangle),
                                                               \tag{H62.4}
\]
\[
 q=\operatorname{diag}(1,1+\epsilon f,1-\epsilon f)
               +\epsilon\sigma I+2\epsilon^2\psi I,\quad
 \pi=\epsilon\operatorname{diag}(s,s+g,s-g)
               +\epsilon^2\operatorname{diag}(t,0,0).
                                                               \tag{H62.5}
\]

The metric is positive for sufficiently small \(\epsilon\). Since \(f''=-k^2f\) and \(g''=-k^2g\), the oscillating part of the uncorrected order-two Hamiltonian is \((7k^2/(4\kappa_g))(f^2-\langle f^2\rangle)+4\kappa_g(g^2-\langle g^2\rangle)\). The linear curvature contribution \(2\psi''/\kappa_g\) cancels it. The remaining constant is precisely \(2\kappa_g C\). For the density-covariant momentum equation \(\mathcal D_x=\pi^{ij}\partial_xq_{ij}-2\partial_j(q_{xk}\pi^{jk})\), (H62.4) gives

\[
 \mathcal D_x^{(2)}=2gf'-2t'=gf'-fg'
     =k(a_sb_c-a_cb_s)=-kL,\quad
 \mathcal D_y^{(2)}=\mathcal D_z^{(2)}=0.
                                                               \tag{H62.6}
\]

Both residuals are **spatial constants**. Hence \(\mathcal H=\mathcal D_i=O(\epsilon^3)\) pointwise exactly when \(C=L=0\) for this repaired family. Conversely their integrated values prove necessity for *any* periodic order-two repair of the same first-order data. This establishes sufficiency for a second-order constraint *jet*, not convergence to an exact vacuum solution or a claim about other modes. In the special aligned cosine chart, (H62.4) reduces exactly to H61's coefficients.

## 3. H62-T3: commuting global quantum constraints

As in H61, declare division by the common tangent-action \(\epsilon^2\) and choose \(\hbar_{\rm eff}=1\). The kinematic Hilbert space is \(L^2(\mathbb R_{Q_0}\times\mathbb R^2_{\mathbf a})\). With \(\mathbf b=-i\nabla_{\mathbf a}\), product ordering gives

\[
 \widehat C=-P_0^2+h_2,\qquad
 h_2=-\Delta_{\mathbf a}+\Omega^2|\mathbf a|^2,\qquad
 \widehat D_x^{\rm glob}
 =k(a_s\hat b_c-a_c\hat b_s)=ik\partial_\theta,
                                                               \tag{H62.7}
\]

where \((a_c,a_s)=r(\cos\theta,\sin\theta)\). The oscillator is self-adjoint on its spectral domain; the translation group is unitary and periodic in \(t\in[0,1]\) since \(k=2\pi n\). Its generator is self-adjoint with eigenvalues \(-km\) on \(e^{im\theta}\), \(m\in\mathbb Z\). The radial oscillator and angular generator **strongly commute**: the compact translation average

\[
 \Pi_0=\int_0^1 e^{it\widehat D_x^{\rm glob}}dt
                                                               \tag{H62.8}
\]

is the orthogonal projection onto \(m=0\) and commutes with \(\widehat C\). No anomalous commutator arises for *these two global generators*. This does not represent \(D[\xi(x)]\) or \(H[N(x)]\) with nonconstant smearings.

In the projected radial space the normalized functions

\[
 \phi_j(r,\theta)=\sqrt{\frac{\Omega}{\pi}}\,
        e^{-\Omega r^2/2}L_j(\Omega r^2),\qquad
 h_2\phi_j=\lambda_j\phi_j,\quad
 \lambda_j=2\Omega(2j+1)>0,\quad j\in\mathbb N_0
                                                               \tag{H62.9}
\]

form an orthonormal basis; \(L_j\) are ordinary Laguerre polynomials. The positive floor \(2\Omega\) belongs to the chosen finite-mode ordering and is not a measured graviton vacuum energy.

## 4. H62-T4: joint positive physical space and clock

Use finite radial sums with smooth compact \(p_0\)-space coefficients away from zero. On their product with the compact translation average, the oscillatory noncompact constraint average has the same delta-shell identity as H61:

\[
 \mathcal B(f,g)
 =\sum_{j\ge0}
 \frac{\overline{\tilde f_j(-\sqrt{\lambda_j})}
                     \tilde g_j(-\sqrt{\lambda_j})
       +\overline{\tilde f_j(+\sqrt{\lambda_j})}
                     \tilde g_j(+\sqrt{\lambda_j})}
             {2\sqrt{\lambda_j}}.
                                                               \tag{H62.10}
\]

The order of averaging the commuting compact translation and integrated quadratic Hamiltonian does not matter on this test space. Quotienting the null vectors and completing yields two weighted \(\ell^2\) branches. Since \(\dot Q_0=-4\kappa_gP_0\) for positive lapse, the expanding branch is \(p_0=-\sqrt{\lambda_j}\) with norm and evolution

\[
 \|A\|_{\rm exp}^2=\sum_j\frac{|A_j|^2}{2\sqrt{\lambda_j}},
 \qquad [U(\tau)A]_j=e^{-i\tau\sqrt{\lambda_j}}A_j.
                                                               \tag{H62.11}
\]

Its positive self-adjoint generator has maximal domain \(\sum_j\sqrt{\lambda_j}|A_j|^2/2<\infty\); the unitary map to ordinary \(\ell^2\) divides coefficients by \(\sqrt{2\sqrt{\lambda_j}}\) before interpreting radial position probabilities. In the quantum theory \(m=0\) is an operator constraint on states; it need not mean sharp simultaneous classical values of \(\mathbf a,\mathbf b\).

## 5. Remaining gate and native geometry

H62 makes a previously hidden compact spatial charge explicit and removes the arbitrary fixed cosine phase by projection. It still keeps one wave vector, one polarization family and only two *global* quadratic generators. It has no common-domain representation or anomaly check of H59's spatially varying normal–normal bracket, no nonlinear Killing-charge analysis beyond this jet, no full mode cutoff/continuum limit and no physical clock calibration.

The EMK tensor/geometry route may change which variables should be primitive. Its carrier, cut and sheet/return information have no derived typed map into \((Q_0,P_0,\mathbf a,\mathbf b)\) or this radial physical probability law. H21's selected fixed-field Gaussian TT information tangent remains singular, while H24 rods do not read conjugate normal momentum. These precise interface gaps motivate a native measurement/dynamics adapter; they do not make the selected ADM torus an exclusive ontology. See the [source map](SOURCE_MAP.md).
