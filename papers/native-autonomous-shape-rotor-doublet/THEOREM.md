# QG-H232 — An autonomous quantized shape angle transports the polarization doublet

H227 drives a polarization oscillator through a shape loop by prescribing its principal-axis angle as a function of time. Here the angle is a quantum rotor coupled to the same oscillator through a time-independent Hamiltonian. A localized angular wavepacket completes a controlled half-turn and approximately resets while its matter doublet acquires the signed shape-area rotation. The estimates apply to the joint quantum state throughout a growing traversal time and allow a product preparation in the laboratory coordinates.

## 1. A finite autonomous model and its exact momentum sectors

Choose an oscillator frequency \(n>0\) (a positive marked Maxwell harmonic in H226 units), \(e,\hbar>0\), a fixed shape parameter \(s\ne0\), and a positive rotor inertia \(\mathcal I\). Let \(D=\operatorname{diag}(e^{2s},e^{-2s})\), \(J_{21}=1,J_{12}=-1\), \(R(\theta)=e^{\theta J}\), and \(S(\theta)=R(\theta)D R(\theta)^{\mathsf T}\). The principal axis is unoriented, so \(\theta\in\mathbb R/\pi\mathbb Z\). The laboratory wavefunctions are periodic in \(\theta\), valued in the two-polarization oscillator space \(L^2(\mathbb R^2,d^2a)\). Define
\[
 H_{\rm aut}=\frac{P_\theta^2}{2\mathcal I}+H_n(S(\theta)),\qquad
 P_\theta=-i\hbar\partial_\theta,\qquad
 H_n(S)=\tfrac12(e^2\pi_a^{\mathsf T}S\pi_a+
                 n^2e^{-2}a^{\mathsf T}S^{-1}a).                    \tag{1}
\]
Use the self-adjoint Hamiltonian of the closed nonnegative form obtained by summing rotor kinetic and oscillator energy forms. At fixed \(s\), the eigenvalues of \(S,S^{-1}\) lie in \([e^{-2|s|},e^{2|s|}]\). The form norm is therefore equivalent to that for the periodic rotor plus the isotropic oscillator, proving closedness on their common form domain. Smooth periodic Schwartz-valued test functions are dense there. Angular inertia and the restriction to a fixed shape radius are model inputs. Ordinary Schrödinger time remains the evolution parameter.

Write \(L_z=\pi_a^{\mathsf T}Ja\), \(U_R(\theta)=e^{-i\theta L_z/\hbar}\), \(H_D=H_n(D)\) and pass to \(\phi(\theta)=U_R(\theta)^\dagger\Psi(\theta)\). Then
\[
 H_{\rm rot}=H_D+\frac{(P_\theta-L_z)^2}{2\mathcal I},\qquad
 \phi(\theta+\pi)=\mathcal P\phi(\theta),\quad
 \mathcal P=U_R(\pi)=(-1)^{N_{\rm osc}} .                         \tag{2}
\]
The derivative in (2) follows by differentiating \(U_R(\theta)\) in the laboratory rotor kinetic term. The lab total angular generator \(P_\theta+L_z\) becomes \(P_\theta\) in this gauge. The parity operator is the same in the initial squeezed oscillator basis because inversion reverses both canonical coordinates. For an angular exponential \(e^{im\theta}\), the allowed \(m\) are odd on the odd oscillator sector and even on the even sector. The first-excited doublet and its subsequent evolution remain odd. On such a sector the positive self-adjoint operator is the form sum \(H_D+(\hbar m-L_z)^2/(2\mathcal I)\). The parity twist is a boundary condition of the moving frame. No external torque or time dependence appears in (1).

## 2. Exact doublet compression and the recoil term

Let \(c=\cosh(2s), d=\sinh(2s)\). In H227's normalized circular annihilators \(a_\sigma\), \(J e_\sigma=i\sigma e_\sigma\), and \(N_\sigma=a_\sigma^\dagger a_\sigma\), the angular generator is
\[
 \ell_z=L_z/\hbar
 =-c(N_+-N_-)-\frac d2\sum_{\sigma=\pm1}
                         \sigma (a_\sigma^2+a_\sigma^{\dagger 2}).   \tag{3}
\]
This follows from H227's rotating-frame Heisenberg equations or substitution of the whitened quadratures in \(L_z\). Write \(P_1\) for the initial doublet projector at \(D\), with columns \(|1_\sigma\rangle\). Then \(P_1\ell_z P_1\) has eigenvalues \(-\sigma c\). On \(|1_\sigma\rangle\) the creation part in (3) generates two orthogonal three-quanta states with squared coefficients \(6d^2/4\) and \(2d^2/4\). The two circular inputs have disjoint outside occupations. Consequently
\[
 P_1\ell_z(1-P_1)\ell_zP_1=2d^2P_1,\qquad
 P_1H_{\rm rot}(m)P_1|1_\sigma\rangle
 =\left[2\hbar n+\frac{\hbar^2}{2\mathcal I}
                  \big((m+\sigma c)^2+2d^2\big)\right]|1_\sigma\rangle .
                                                                      \tag{4}
\]
These are exact matrix entries of the compressed Hamiltonian. Evolution is computed from the full operator below; the odd doublet can leak. The scalar \(2d^2\) records the component of the geometric derivative outside the doublet.

## 3. Uniform comparison to a moving localized pointer

Fix a positive odd integer \(k>2D_0\) and an integer bandwidth \(D_0\ge1\). Define the comparison rate, duration, width and constants
\[
 \Omega=\hbar k/\mathcal I,\quad T=\pi/\Omega,\quad W=2D_0,\quad
 K_* =8(c+|d|),\quad
 \eta_{D_0}=\frac\pi2\sin\frac{\pi}{4(D_0+1)} .
\]
Assume \(\Omega e^{2|s|}\le n/2\). Let \(v\) be any normalized first-excited oscillator vector. The moving-frame trial preparation is \(g(\theta)v\), where
\[
 g(\theta)=\pi^{-1/2}\sum_{j=-D_0}^{D_0} w_j e^{i(k+2j)\theta},
 \quad
 w_j=(D_0+1)^{-1/2}
       \sin\frac{\pi(j+D_0+1)}{2(D_0+1)} .                           \tag{5}
\]
It has the odd antiperiodicity required in (2). For a product **lab** preparation use the normalized periodic pointer \(p(\theta)=e^{i\theta}g(\theta)\) and matter vector \(v\). Their conversion below controls the difference from the trial state. The phase multiplier ensures that the laboratory rotor has only even Fourier indices. In the idealized trajectory the energy scale of the rotor rate is set by \(\hbar k\); the exact mean lab momentum for \(p\) is \(\hbar(k+1)\).

Let \(U_\Omega(t)=\exp[-it(H_D-\Omega L_z)/\hbar]\), and write \(u_d(t)=U_R(\Omega t)U_\Omega(t)v\) for the **comparison** driven oscillator. For the actual evolution \(\Psi(t)=e^{-itH_{\rm aut}/\hbar}(p\otimes v)\) of the laboratory product, for all \(0\le t\le T\) one has
\[
 \boxed{\inf_\varphi
 \|\Psi(t)-e^{i\varphi}p(\theta-\Omega t)u_d(t)\|
 \le \epsilon_{\rm rot}:=
 \frac\pi k\left(\frac{W^2}{2}+3K_*W+\frac{15}{2}K_*^2\right)
                +2(1+3K_*)\eta_{D_0}.}                             \tag{6}
\]
The translation of \(p\) describes a prediction for the wavepacket of the autonomous pointer. No prescribed classical motion enters its Hamiltonian.

**Recoil estimate.** On total oscillator occupations at most \(M\), each \(a_\sigma\) and \(a_\sigma^\dagger\) has norm at most \(\sqrt{M+1}\) as a map from that subspace. H227.6 gives \(|\beta_\sigma|\le2\Omega |d|/n\le1/2\), \(|\alpha_\sigma|+|\beta_\sigma|\le2\) for all times under the chosen slow bound. Substituting the exact Heisenberg evolution of each annihilator into (3) shows
\[
 \|U_\Omega^\dagger\ell_z U_\Omega w\|
 \le K_*(M+2)\|w\|
\]
on that finite-occupation subspace, with output occupation at most \(M+2\). Each quadratic monomial contributes at most \(4\sqrt{(M+1)(M+2)}\), multiplied by the sum of absolute prefactors \(2c+2|d|\). Applying the bound twice yields
\[
 \sup_t\|L_z U_\Omega(t)v\|\le3\hbar K_*,\qquad
 \sup_t\|L_z^2 U_\Omega(t)v\|\le15\hbar^2 K_*^2 .                 \tag{7}
\]
Thus the unbounded generators are controlled on the **evolved** states used by the comparison.

Remove the scalar rotor energy \(\hbar^2m^2/(2\mathcal I)\) from (2). Relative to \(H_D-\Omega L_z\), the remaining terms are \(-\hbar(m-k)L_z/\mathcal I+L_z^2/(2\mathcal I)\). Duhamel's integral on \(v\), (7), and \(t\le\pi\mathcal I/(\hbar k)\) bound the norm error by \(\pi[3K_*|m-k|+15K_*^2/2]/k\). The comparison metaplectic evolution sends this oscillator Schwartz state to Schwartz and is continuous there on compact time intervals. These functions belong to the operator domains of the sector form sums: the differential expressions applied to them are square-integrable and their form identities follow by integration by parts against the form domain. This justifies differentiating the Duhamel product, without postulating bounded \(L_z\) on the full Hilbert space.

Superpose the sectors \(m=k+2j\) with weights (5). The exact removed phase factors as
\[
 e^{im\theta-i\hbar m^2t/(2\mathcal I)}
 =e^{i\hbar k^2t/(2\mathcal I)} e^{im(\theta-\Omega t)}
                              e^{-i\hbar(m-k)^2t/(2\mathcal I)} .
\]
The last factor differs from one by at most \(\pi W^2/(2k)\). Orthogonality of the odd angular modes and \(\sum_j w_j^2=1\) give the first term of (6) for the moving-frame trial.

**Angular localization and the lab coordinates.** The sine weights are the unit top eigenvector of the symmetric nearest-neighbor matrix with off-diagonals \(1/2\) and zero boundary values. Hence \(\sum_jw_jw_{j+1}=\cos[\pi/(2(D_0+1))]\). This gives the exact spread
\[
 \int_0^\pi |g(\theta)|^2\sin^2\theta\,d\theta
    =\sin^2\frac{\pi}{4(D_0+1)}.                                   \tag{8}
\]
The root mean square of the signed shortest angular distance from zero is at most \(\eta_{D_0}\), since \(|\theta|\le(\pi/2)|\sin\theta|\) on \([-\pi/2,\pi/2]\). For an odd oscillator state \(w\), the operator \(e^{-i\delta}U_R(\delta)\) is periodic in \(\delta\) with period \(\pi\) on that sector. Its difference from identity applied to normalized \(w\) has norm at most \(|\delta|(1+\|\ell_z w\|)\) on the shortest angular representative, by the unitary generator bound. Taking \(w=U_\Omega(t)v\) and using (7) compares the lab transform of \(g(\theta-\Omega t)w\) to \(p(\theta-\Omega t)U_R(\Omega t)w\) within \((1+3K_*)\eta_{D_0}\). The same estimate at time zero compares the exact lab product input to the lab transform of the trial preparation. Unitarity carries the initial norm error unchanged through evolution. These two comparisons complete (6).

For \(0<\delta\le\pi/2\), the probability that the rotor lies at angular distance at least \(\delta\) from \(\Omega t\) is bounded by \(\sin^2[\pi/(4(D_0+1))]/\sin^2\delta+\epsilon_{\rm rot}\). This follows from (8) and the pure-state trace distance bound by the phase-adjusted joint norm. The latter also controls any bounded measurement event on either reduced subsystem. The true state can be entangled; no norm bound on an arbitrary unbounded observable or entropy continuity in infinite dimension is asserted.

## 4. Reset, polarization and scales

At \(T\), the periodic pointer \(p(\theta-\pi)=p(\theta)\) returns to its input. Let \(\mathscr R(\Theta)\) be the two-dimensional rotation in the initial H226 orthonormal doublet frame, acting on \(|1_\sigma\rangle\) by \(e^{i\sigma\Theta}\). Define \(b_*=2\Omega|d|/n\), \(E=2\Omega^2 d^2/n^2+\pi\Omega d^2/n\). Then
\[
 \boxed{\inf_\varphi\|\Psi(T)-e^{i\varphi}\,p\otimes
           \mathscr R[-\pi(c-1)]v\|
  \le \epsilon_{\rm rot}+ E+\tfrac12 b_*^2+\sqrt2\,b_* .}          \tag{9}
\]
Indeed H227.2–6 yield \(1- |\gamma|\le b_*^2/2\), \(|1/\bar\alpha_\sigma-e^{-i(n+\sigma\Omega c)T}|\le E\), and out-of-doublet norm at most \(\sqrt2 b_*\). The laboratory minus sign in H227.3 turns the phases into \(e^{i\sigma[-\pi(c-1)]}\) times a common scalar phase. The resulting error bound on \(u_d(T)\), added to (6), gives (9). Thus a doublet survival measurement and a two-polarization measurement with a marked basis test the predicted joint return. Linear polarization by itself reads an axis modulo \(\pi\). The signed geometric angle uses H187's orientation and equals minus one half of the area of this prescribed-radius shape circle.

For a dimensionless inertia scale \(B=\mathcal I n/\hbar\), the slow condition requires \(ke^{2|s|}/B\le1/2\). At fixed \(s,n,\hbar\), choose positive odd \(k\asymp B^{3/4}\) and \(D_0\asymp k^{1/3}\) with integer rounding. For sufficiently large \(B\) the hypotheses hold and the total bound (9) is \(O_s(B^{-1/4})\). Here \(nT=\pi B/k\asymp B^{1/4}\) really grows. This choice balances the displayed error bounds; it is not an optimality claim. The rotor kinetic energy of the prepared pointer is \(\hbar^2[(k+1)^2+4\sum j^2 w_j^2]/(2\mathcal I)\), of order \(\hbar n B^{1/2}\) under this choice. Alternatively choose \(k\asymp B^{1/2}\), \(D_0\asymp k^{1/3}\). The input rotor kinetic energy stays bounded in units of \(\hbar n\), the bound is \(O_s(B^{-1/6})\), and \(nT\asymp B^{1/2}\).

The inertia, fixed radius, fixed marked oscillator and readout are specified in a quantum-mechanical model. It quantizes one angular geometry degree of freedom with recoil and treats the reduced doublet as a measured subsystem. H170's gravitational Hamiltonian, its unfrozen transverse radius and its local constraints have not been derived from (1). A physical source selection, a detector realization and the coupled field theory remain open.

[Sources and verification](SOURCE_MAP.md)
