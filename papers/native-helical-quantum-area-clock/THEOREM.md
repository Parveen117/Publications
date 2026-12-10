# H234. A unitary area clock for the coupled helical Einstein–Maxwell sector

H233's periodic rotation ties the spatial dependence of the transverse metric to that of the Maxwell field. Its reduced Hamiltonian still evolves the shape and both matter polarizations. Quantization of this sector gives global unitary evolution in the logarithmic area at nonzero longitudinal momentum. The remaining spatial constraint is imposed as a compact group symmetry. Without an external rotational charge its physical state space has even matter occupation. The first excited allowed sector already has a genuinely coupled matrix equation for the quantum shape.

## 1. The two reduced constraints and normalization

Use H233's positive longitudinal metric \(A\), area \(\rho\), unimodular positive metric \(S\), matter coordinates \(c,d\in\mathbb R^2\), and integer winding \(k\ne0\) on the marked circle of length \(2\pi\). Thus the spatial fields are obtained by rotating the matter vectors by \(R(kx)\) and the transverse tensor \(\rho S\) by congruence. Only symmetry-preserving lapse and shift are retained. The original canonical one-form is \(2\pi\) times the one-form in the coefficient *densities*. We quantize these densities with \(\eta=\hbar/(2\pi)\); in particular \(d=-i\eta\nabla_c\).

Introduce \(X=\log A,\ u=\log\rho\), with density momenta \(p_X=A\Pi_A\), \(p_u=\operatorname{tr}(\rho SP)\). The shape metric is H180's \(g_{\mathrm H}(dS,dS)=\operatorname{tr}[(S^{-1}dS)^2]/2\). Write
\[
 S=R(\phi/2)\operatorname{diag}(e^r,e^{-r})R(\phi/2)^{\mathsf T},
 \qquad g_{\mathrm H}=dr^2+\sinh^2 r\,d\phi^2,
 \quad r\ge0.
\]
Here \(r\) is the hyperbolic distance from the isotropic shape \(I\); the orientation \(\phi\) is used only off that pole. A positive rescaling by \(\rho/(2\kappa)\) of H233's densitized constraint gives
\[
 \begin{split}
 C'=\tfrac12p_X^2-p_Xp_u+B_{\rm cl}(u),\qquad
 B_{\rm cl}(u)=\tfrac12 |p_S|_{\mathrm H}^2
 +{e^u\over4\kappa}\left[e^2 d^{\mathsf T}S d+
                   k^2e^{-2}c^{\mathsf T}S c\right]
 +{k^2 e^{2u}\over2\kappa^2}\sinh^2 r .                       \tag{1}
 \end{split}
\]
The residual shift constraint is \(k\mathcal J=0\), where \(\mathcal J\) generates \((S,c)\mapsto(R_\theta S R_\theta^{\mathsf T},R_\theta c)\). In polar coordinates \(\mathcal J=2p_\phi+d^{\mathsf T}Jc\), \(J_{21}=1, J_{12}=-1\). Both constraints are invariant under this rotation. For the sign of the spatial potential, H170 gives \(R^{(3)}=-2k^2\sinh^2r/A\) since the spatial area is constant and the tracefree shape varies by rotation. The densitized curvature term is therefore positive. The electric and magnetic quadratic forms in (1) use the **same** \(S\), because \(J^{\mathsf T}S^{-1}J=S\) in dimension two at determinant one. This distinguishes the helical magnetic gradient from a fixed externally varying shape multiplying independent Fourier oscillators. All factors in (1) use the density normalization above.

The variable \(X\) is cyclic in (1); on a classical branch of \(C'=0\) with \(p_X=\lambda\ne0\), \(\{u,C'\}=-p_X\) in the density-normalized bracket. The physical integrated action gives the same value with the generator \(2\pi C'\). The area is a monotone clock for either sign of \(\lambda\) and a positive lapse as long as a classical trajectory exists. Quantum evolution below uses the rescaled constraint and a specified ordering.

## 2. The matter occupation is exactly conserved with a dynamical shape

On \(L^2(\mathbb H^2,d\mathrm{vol}_{\mathrm H})\otimes L^2(\mathbb R^2,d^2 c)\) choose the hyperbolic Laplace–Beltrami ordering for the shape and the usual Schrödinger oscillator ordering for matter. Define a shape-independent pair of annihilation operators
\[
 b={\sqrt{|k|}\,c/e+i e d/\sqrt{|k|}\over\sqrt{2\eta}},
 \quad [b_i,b_j^\dagger]=\delta_{ij},
 \quad \mathcal N=b^\dagger b .
\]
For any symmetric multiplication matrix \(S\) the two pair-creation terms cancel:
\[
 e^2 d^{\mathsf T}S d+k^2e^{-2}c^{\mathsf T}S c
 =2\eta |k|\left(b^\dagger S b+\tfrac12\operatorname{tr}S\right).
                                                                    \tag{2}
\]
The trace term here is the zero-point term of this chosen ordering. It varies with shape and with the multiplier \(e^u\) in (1); subtracting it changes the gravitational dynamics of this quantization. Since \(b\) is independent of \(S\), the shape kinetic operator commutes with \(\mathcal N\) as well. The number-\(n\) block is \(L^2(\mathbb H^2;\operatorname{Sym}^n\mathbb C^2)\), with the positive operator associated to
\[
 B_n(u)=-{\eta^2\over2}\Delta_{\rm H}
 +{e^u\eta |k|\over2\kappa}
     \left[d\Gamma_n(S)+\cosh r\right]
 +{k^2e^{2u}\over2\kappa^2}\sinh^2r .                              \tag{3}
\]
Here \(d\Gamma_n(S)\) is the sum of the single-particle matrix \(S\) over the \(n\) tensor factors, vanishing for \(n=0\). Pointwise it is bounded below by \(ne^{-r}\). Using H180's marked-plane bound \(-\Delta_{\rm H}\ge1/4\) and minimizing \(ne^{-r}+\cosh r\) over \(r\ge0\), we obtain
\[
 B_n(u)\ge \eta^2/8 + {e^u\eta |k|\over2\kappa}\sqrt{2n+1}.     \tag{4}
\]
This gives a lower bound on the instantaneous matter-and-shape operator, expressed in the reduced constraint units.

For each fixed \(n\), the positive closed form of (3) has domain
\[
 \mathcal V_n=H^1(\mathbb H^2;\operatorname{Sym}^n\mathbb C^2)
                  \cap D(\sinh r),
\]
where the last condition means \(\sinh r\,\psi\in L^2\). The strictly positive coefficient of \(\sinh^2r\) supplies the indicated weight; the matter matrix norm grows no faster than \((n+1)e^r\), bounded by a constant times \(1+\sinh^2r\). Thus compact smooth sections form a form core by radial cutoff with bounded gradient followed by local smoothing. The Friedrichs operator has compact resolvent: bounded form balls have uniformly small mass outside \(r\le R\) by the growing weight, and Rellich compactness applies locally inside the disk. For fixed \(u\), even the direct sum over all \(n\) has compact resolvent because its blockwise lower bounds (4) tend to infinity. These facts concern the marked plane and \(k\ne0\).

## 3. Imposing the compact shift constraint

The residual constraint is represented by the generator of the strongly continuous simultaneous rotation action on the marked shape and the matter wavefunction. It is self-adjoint by the unitary group construction. Both the form and measure in (3) are invariant. The Haar average over the rotation group is therefore an orthogonal projection that reduces every \(B_n(u)\) and the evolution below. This implements the entire remaining spatial constraint.

A rotation by \(\pi\) fixes every shape and acts on the matter number-\(n\) sector by \((-1)^n\). Thus **odd number sectors have no scalar zero-charge Dirac states**. For every even \(n\) the invariant sector is infinite dimensional: away from \(r=0\), choose any compactly supported smooth radial vector and extend it equivariantly. This argument assumes scalar states with no extra charged reference system or character in the residual constraint.

More explicitly put \(L=-i(b_1^\dagger b_2-b_2^\dagger b_1)\), the dimensionless matter rotation generator. Rotation-invariant number-\(n\) sections have the form
\[
 \Psi(r,\phi)=e^{-i\phi L/2} f(r),\qquad
 f\in L^2(\mathbb R_+,2\pi\sinh r\,dr;\operatorname{Sym}^n\mathbb C^2)
\]
for \(n\) even. The polar radial operator acting on \(f\) is
\[
 \begin{split}
 -{\eta^2\over2}(\partial_r^2+\coth r\,\partial_r)
 +{\eta^2 L^2\over8\sinh^2r}
 +{e^u\eta |k|\over2\kappa}
   [(n+1)\cosh r+(n_1-n_2)\sinh r]
 +{k^2e^{2u}\over2\kappa^2}\sinh^2r ,                             \tag{5}
 \end{split}
\]
with \(n_j=b_j^\dagger b_j\) in the principal-axis basis at \(\phi=0\). Its self-adjoint realization at the polar origin is the invariant part of the global Friedrichs form in section 2, with smooth averaged sections as core. No additional radial boundary parameter is introduced. Equation (5) follows from \(\partial_\phi^2=-L^2/4\) on equivariant sections and from diagonalizing \(S\) in the rotated frame. For \(n=2\),
\(\langle2,0|L^2|0,2\rangle=-2\), whereas \(n_1-n_2\) has respective eigenvalues \(2,-2\) there. The two terms have a nonzero commutator. Thus the shape-dependent polarization interaction and the angular term survive the shift reduction on a common quantum space. At vacuum \(n=0\) the oscillator zero-point potential proportional to \(e^u\cosh r\) still acts on the shape.

## 4. A unitary clock and physical packets

Let \(\mathscr K_{\rm inv}\) be the orthogonal direct sum of these invariant even-number spaces. Fourier transform in \(X\) with kernel \(e^{i\lambda X/\eta}\), so \(p_X=\lambda\). The rescaled quantum constraint on compact tests is
\[
 [-\tfrac12\eta^2\partial_X^2+\eta^2\partial_X\partial_u+B(u)]\Psi=0 .
\]
For every \(\lambda\ne0\), it gives the weak clock equation
\[
 \boxed{\qquad
 i\eta\,\partial_u\psi_\lambda=
       \big[-\lambda I/2-B(u)/\lambda\big]\psi_\lambda .
 \qquad}                                                            \tag{6}
\]
For \(\lambda<0\) this generator is positive. At \(\lambda=0\) the form equation has no nonzero form-domain solution by (4); unrestricted distributions supported at that point are outside the claimed packet space.

On compact clock intervals the form norms of (3) are uniformly equivalent and smooth in \(u\) as forms on \(\mathcal V_n\): coefficients of the two potential terms are constant multiples of \(e^u,e^{2u}\). Kisyński's common-form-domain theorem yields a unique strongly continuous unitary propagator on each block. The scalar \(-\lambda/2\) adds a phase, and time reversal treats the sign for \(\lambda>0\). The propagator preserves the form domain and gives the weak equation in its dual; the smooth form dependence also gives strong propagation between operator domains for initial data in that domain. Uniqueness patches compact clock intervals across the real line. Rotation invariance and the occupation block construction immediately give unitary propagation on \(\mathscr K_{\rm inv}\).

As in H186, the propagator is strongly continuous in \(\lambda\) away from zero. For data in the initial operator domain on one block use variation of constants between \(\lambda\) and a fixed \(\lambda_0\): the norm difference is bounded by the integrated norm of the difference of the two generators applied to the \(\lambda_0\) solution. The factors \(\lambda-\lambda_0\) and \(1/\lambda-1/\lambda_0\) tend to zero, and the strong solution has continuous \(B(u)\psi_{\lambda_0}(u)\). Density and unitarity extend continuity to all states, then to the direct sum. Consequently the direct integral over \(\lambda<0\) gives unitary evolution of physical packets. One may use the measure \(d\lambda\), or \((-2\lambda)d\lambda\) for the positive oriented null flux. Indeed for smooth packets of sufficient decay
\[
 i\eta\int dX\,[\langle\Psi,\partial_X\Phi\rangle-
                    \langle\partial_X\Psi,\Phi\rangle]
 =-2\int\lambda\langle\widehat\Psi_\lambda,\widehat\Phi_\lambda\rangle\,d\lambda .
\]
Both measures define conserved packet norms on their respective completions. In the unweighted space the reconstructed packets obey the original differential constraint distributionally by Fourier transformation, first away from \(\lambda=0\) on a finite number of blocks with form-smooth data, then by density and testing with compact smooth, finite-occupation vectors. In the weighted space the flux completion is defined by this conserved norm. No equivalence to a chosen positive-frequency volume-clock space is assumed.

This construction quantizes a classical spatially equivariant sector with both shape and Maxwell degrees of freedom. Its rotation constraint is imposed exactly and its area-clock evolution uses the same coupled Hamiltonian as its observables. The reduction fixes the spatial profile and allows the symmetry-preserving multipliers. Local constraints with arbitrary spatial smearings, a native derivation of the Einstein–Maxwell action, and the relation to a full nonreduced physical state space remain open.

[Source map and exact checks](SOURCE_MAP.md)
