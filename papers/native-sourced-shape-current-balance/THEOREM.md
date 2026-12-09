# QG-H194 — Sourced shape-current balance and the orientation gate

10 December 2026. The already admitted H170 Einstein–Maxwell block
metric has a transverse area and two determinant-one shape modes.
H187 identifies the selected transverse spin curvature with half the
oriented hyperbolic shape area. Here the transverse Einstein equation
is written as an exact **sourced shape-current balance**, and the
associated two null shape-energy balances are derived. They make
precise which Maxwell cross term drives shape and why instantaneous
symmetric shape-energy data cannot select the sign of spin. This is a
re-expression of symmetry-reduced Einstein–Maxwell dynamics, not a
native cut-to-action law or a new field equation.

## 1. Current and source on the full transverse sector

Use H170's marked orthogonally transitive block metric and transverse
Maxwell potential, locally on a Lorentzian two-dimensional base:
\[
 g=h_{ij}dz^i dz^j+G_{ab}dX^a dX^b,\qquad
 \mathcal A=a_a(z)dX^a,\qquad
 \rho=\sqrt{\det G},\quad S=\rho^{-1}G,\quad
 J_i=S^{-1}\partial_iS .
                                                        \tag{H194.1}
\]
The transverse Killing basis and orientation are fixed. Thus
\(J_i\) is tracefree and self-adjoint for the positive \(G\)-inner
product. Write \(\operatorname{tf}B=B-\frac12\operatorname{tr}(B)I\)
for an endomorphism of the transverse plane. Keep H170's normalization
\(R_{\mu\nu}=(\kappa/e^2)T_{\mu\nu}[F]\) for tracefree Maxwell
stress, with \(\kappa,e^2>0\). Put
\[
 \mathcal Q=-\frac{2\kappa\rho}{e^2}
  \operatorname{tf}\!\left[
     G^{-1}h^{ij}(\partial_i a)(\partial_j a)^{\mathsf T}
  \right].
                                                        \tag{H194.2}
\]
Here the two base indices are summed, so the source is the symmetric
base contraction; \(\mathcal Q\) is tracefree and \(G\)-self-adjoint.

**H194-T1 (exact sourced current).** On any smooth solution of the
admitted reduced Einstein–Maxwell equations,
\[
 \boxed{\qquad \nabla_i(\rho J^i)=\mathcal Q .\qquad}
                                                        \tag{H194.3}
\]
The covariant divergence acts on the base index only. This is a
consequence of the transverse tracefree Einstein equation and is not
a separately proposed dynamics. The area mode obeys a separate trace
equation and does not disappear from (H194.3).

**Proof.** H182's block Ricci identity, valid for arbitrary base
coordinates, is
\[
 R^a{}_b=-\frac1{2\rho}\nabla_i
       [\rho(G^{-1}\partial^iG)^a{}_b].
                                                        \tag{H194.4}
\]
Since \(G^{-1}dG=d\log\rho\,I+J\), its tracefree part is
\(-\nabla_i(\rho J^i)/(2\rho)\). For this purely transverse
Maxwell potential,
\[
 (F^a{}_{\lambda}F_b{}^{\lambda})^{\rm tf}
 =\operatorname{tf}\![
   G^{-1}h^{ij}(\partial_i a)(\partial_j a)^{\mathsf T}
 ]^a{}_b .
\]
The \(-\delta^a_bF^2/4\) term has zero tracefree part. Substitution
in the H170 normalization proves (H194.3). \(\square\)

In an oriented null chart \(h=-2e^{-M}du\,dv\), let
\(f=a_u\), \(k=a_v\). The name \(k\) avoids confusion with the
spin coefficient below. Then (H194.3) becomes
\[
 \boxed{\quad
 \partial_u(\rho J_v)+\partial_v(\rho J_u)=Q,\qquad
 Q=-\frac{2\kappa\rho}{e^2}
      \operatorname{tf}[G^{-1}(fk^{\mathsf T}+kf^{\mathsf T})].
 \quad}                                                  \tag{H194.5}
\]
The base conformal factor cancels. H155 uses \(\kappa/e^2=2\);
then its corner values \(G=I,\rho=1,f=p(1,0)^T,k=r(1,0)^T\)
give \(Q=-4prK\), equal to twice H155's
\((G_{uv})^{\rm tf}=-2prK\) at that corner. This fixes the
normalization and sign independently of a formal matrix reduction.

**H194-T1a (polarization product).** At an event choose an oriented
\(G\)-orthonormal transverse frame and write the components of
\(f,k\) as \((f_1,f_2),(k_1,k_2)\). Let
\(F=f_1+if_2\), \(K_c=k_1+ik_2\), and
\(\mathsf K=\operatorname{diag}(1,-1)\),
\(\mathsf L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
Then
\[
 \boxed{\quad Q^{\rm orth}=-\frac{2\kappa\rho}{e^2}
       \bigl(\operatorname{Re}(FK_c)\mathsf K+
             \operatorname{Im}(FK_c)\mathsf L\bigr),\qquad
 \frac12\operatorname{tr}(Q^2)=
   \left(\frac{2\kappa\rho}{e^2}\right)^2
   (f^{\mathsf T}G^{-1}f)(k^{\mathsf T}G^{-1}k).\quad}
                                                        \tag{H194.5a}
\]
The source magnitude is proportional to the product of the two null Maxwell
norms, so it cannot vanish when both null covectors are nonzero;
its orientation depends on the sum of their polarization
angles. Under an oriented frame rotation by \(\theta\), \(FK_c\)
changes by \(e^{-2i\theta}\), matching the two shape shear
coordinates. The product is a classical polarization identity; it
is not a two-photon process or a claim of quantized spin.

## 2. H194-T2: two exact null shape-energy balances

Define the nonnegative null shape-energy densities
\[
 \mathcal E_u=\frac\rho4\operatorname{tr}(J_u^2),\qquad
 \mathcal E_v=\frac\rho4\operatorname{tr}(J_v^2),\qquad
 m_{uv}=\operatorname{tr}(J_uJ_v).
                                                        \tag{H194.6}
\]
For smooth fields satisfying (H194.5), the Maurer–Cartan identity
\(\partial_uJ_v-\partial_vJ_u+[J_u,J_v]=0\) gives
\[
 \boxed{\begin{aligned}
 \partial_v\mathcal E_u
  &=\frac14\operatorname{tr}(J_uQ)
      -\frac{\rho_u}{4}\,m_{uv},\\
 \partial_u\mathcal E_v
  &=\frac14\operatorname{tr}(J_vQ)
      -\frac{\rho_v}{4}\,m_{uv}.
 \end{aligned}}                                          \tag{H194.7}
\]
In particular, when \(\rho\) is constant and the transverse
Maxwell cross-source vanishes, each null energy is constant along
the opposite null direction. This local statement does not assert
that arbitrarily prescribed \(\rho,J\) satisfy the other Einstein
constraints.

**Proof.** Combining (H194.5) and Maurer–Cartan,
\[
 2\rho\partial_vJ_u
   =Q-\rho_uJ_v-\rho_vJ_u+\rho[J_u,J_v].
\]
Differentiate \(\rho\operatorname{tr}(J_u^2)/4\).
Cyclicity gives \(\operatorname{tr}(J_u[J_u,J_v])=0\);
the \(\rho_v\) terms cancel. Interchanging \(u,v\) gives the
second equation. Positivity follows because \(J_i\) is similar
to a real symmetric matrix in an orthonormal transverse frame.
\(\square\)

## 3. What the balance determines

The same currents have the independent antisymmetric reading
\[
 \boxed{\quad d\omega=\frac12 S^*\Omega_{\mathbb H},\qquad
 (d\omega)_{uv}
   =\frac12\Omega_{\mathbb H}(dS(\partial_u),dS(\partial_v)).
 \quad}                                                   \tag{H194.8}
\]
This is H187, not a new identity. Equation (H194.7) contracts a
current with the source and the *symmetric* current pairing. At one
event the values \(\mathcal E_u,\mathcal E_v,m_{uv}\) do not determine
the sign of the antisymmetric wedge (H194.8); a specified source
projection or later scalar history can carry more information.
H170's exactly constrained
opposite-spin pair is an explicit witness: identical instantaneous
\(G\) and Maxwell data, equal normal and spatial shear strengths,
and equal symmetric pairing produce opposite signed spin curvature.
At its \(x=0\) seed point, \(\rho=A=1\) and
\(J_n=\pm\mathsf K,\ J_s=\eta\mathsf L\) with \(\eta=1/4\).
For \(u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2\),
\[
 \mathcal E_u=\mathcal E_v=\frac{1+\eta^2}{4}=\frac{17}{64},
 \qquad m_{uv}=1-\eta^2=\frac{15}{16},\qquad
 (d\omega)_{uv}=\pm\frac\eta2=\pm\frac18 .       \tag{H194.9}
\]
The current equation is consistent with both because their normal
shear momenta differ. Later energy derivatives need not agree.

The source \(Q\) in (H194.5) involves both null Maxwell derivatives.
An incoming chiral wave with one of \(f,k\) zero has \(Q=0\)
although its null Maxwell stress need not vanish. Interaction and
shear initial data remain essential to a nonzero spin loop.

This chapter specifies a **classical same-sector balance**, without
constructing a quantum constraint or relational Dirac observable.
The native cut-to-\(G\) action law, full spatial regulator closure,
physical-state spin operator and operational detector remain open.
[Sources and exact checks](SOURCE_MAP.md).
