# QG-H108 — Two Maxwell chiralities locate the mixed quantum return

8 December 2026. H97 computed the \(c=1\) Virasoro return of the **silent** Maxwell current on H93's balanced wave. H107 then warned that a toy generator containing only that chirality is not the actual ADM spatial constraint. Here both commuting Maxwell currents are kept on the same flat periodic regulator. Their equal central returns cancel in the pure matter spatial–spatial and Hamiltonian–Hamiltonian brackets, but **add** in the mixed spatial–Hamiltonian bracket. This gives a more precise quantum target for the coupled ADM algebra. It is a standard two-chiral free-field mechanism calculated with H87/H89's Maxwell normalization, not a new gravity anomaly or a proof of full Einstein–Maxwell constraint failure.

## 1. H108-T1: the sourced flat-slice stress splits into two currents

On H87's selected flat \(A=B=1\) Maxwell slice, set \(u=\alpha'\), let \(\pi=\pi^y\), and fix the matter zero modes as in H97. The matter Hamiltonian and x-momentum densities are
\[
h_m=\frac12\left(e^2\pi^2+\frac{u^2}{e^2}\right),
\qquad d_m=\pi u.                                   \tag{H108.1}
\]
Define \(j_+=e^2\pi+u\) and \(j_-=e^2\pi-u\). Then **exactly**
\[
\boxed{h_m+d_m=\frac{j_+^2}{2e^2}=:\lambda_+,\quad
h_m-d_m=\frac{j_-^2}{2e^2}=:\lambda_-,\quad
h_m=\frac{\lambda_++\lambda_-}{2},\quad
d_m=\frac{\lambda_+-\lambda_-}{2}.}                 \tag{H108.2}
\]
H93's \(\sigma=-1\) exact wave has \(j_+=0\) classically and \(j_-\ne0\). The first current is H97's silent one; the second is its **active opposite chirality**. From H89's canonical bracket,
\[
[j_+(x),j_+(y)]=+2i\hbar_*e^2\partial_x\delta_L(x-y),
\quad
[j_-(x),j_-(y)]=-2i\hbar_*e^2\partial_x\delta_L(x-y),
\quad [j_+(x),j_-(y)]=0.                            \tag{H108.3}
\]
The opposite signs are essential: dropping the active current changes the algebra of the physical matter \(H,D\).

## 2. H108-T2: exact full-Fock mode algebra and the mixed return

Choose the same positive-energy oscillator vacuum and current normalization as H97, but Fourier-orient the two chiralities oppositely:
\[
J^+_n=\frac{\int_0^L e^{+ik_nx}j_+(x)\,dx}
          {\sqrt{4\pi\hbar_*e^2}},\qquad
J^-_n=\frac{\int_0^L e^{-ik_nx}j_-(x)\,dx}
          {\sqrt{4\pi\hbar_*e^2}},\qquad
k_n=\frac{2\pi n}{L}.                               \tag{H108.4}
\]
Thus \([J^\pm_m,J^\pm_n]=m\delta_{m+n,0}\), the plus and minus systems commute, and \(J^\pm_n|0\rangle=0\) for \(n>0\). Their normal-ordered Sugawara modes
\[
L^\pm_n=\frac12\sum_r:J^\pm_{n-r}J^\pm_r:
\]
each obey, on the dense finite-particle domain of the **full** positive-energy current Fock space,
\[
[L^\pm_m,L^\pm_n]=(m-n)L^\pm_{m+n}
+K_m\delta_{m+n,0}I,\qquad
K_m=\frac{m^3-m}{12}.                               \tag{H108.5}
\]
This is H97.7 applied to the opposite orientation. It is **not** an exact Virasoro claim for a sharp finite mode cutoff.

To use one common spatial Fourier orientation, set
\[
A_n=L^+_n,\qquad B_n=L^-_{-n}.
\]
Then \([A_m,A_n]=(m-n)A_{m+n}+K_m\delta I\),
\([B_m,B_n]=-(m-n)B_{m+n}-K_m\delta I\), and \([A_m,B_n]=0\).
The rescaled matter Hamiltonian and spatial modes are
\[
\mathsf H_n=A_n+B_n,\qquad
\mathsf D_n=A_n-B_n.                                \tag{H108.6}
\]
They are twice the H97-normalized Fourier modes of the physical flat-slice densities \(h_m,d_m\) in (H108.2). Direct substitution gives
\[
\boxed{
[\mathsf D_m,\mathsf D_n]=(m-n)\mathsf D_{m+n},\qquad
[\mathsf H_m,\mathsf H_n]=(m-n)\mathsf D_{m+n},}
                                                        \tag{H108.7}
\]
\[
\boxed{
[\mathsf D_m,\mathsf H_n]
=(m-n)\mathsf H_{m+n}
+\frac{m^3-m}{6}\delta_{m+n,0}I.}                   \tag{H108.8}
\]
The two \(c=1\) central terms **cancel** in (H108.7) and **add** in (H108.8). This distribution is specific to the flat periodic matter representation and the displayed stress normalization. It does not decide the full coupled \(H\)-\(H\), \(D\)-\(H\), \(D\)-\(D\), and Gauss algebra on curved operator geometry.

**Proof.** Eq. (H108.3) with the opposite Fourier exponents gives two independent positive-level Heisenberg current algebras. H97.5–H97.8 give (H108.5). Replacing \(n\) by \(-n\) in the minus copy reverses both its Witt coefficient and its central sign in the common x-orientation. Expand the sums and differences in (H108.6); cross brackets vanish. \(\square\)

## 3. H108-T3: minimal two-step witness and what a coherent wave changes

For \(m=2\), H97's two-creation calculation gives
\(\|L^\pm_{-2}|0\rangle\|^2=1/2\). In the common orientation the central coefficient of (H108.8) is
\[
\boxed{\frac{2^3-2}{6}=1,}                          \tag{H108.9}
\]
the sum of the two \(1/2\) returns. This number can be witnessed using only the \(\pm1\) current pair in **each** chirality on the vacuum, although the full operator Virasoro identities require the full regulator. H95's active coherent displacement changes state-dependent stress expectations; it does not change the c-number coefficient in the operator algebra.

The positive lesson is precise: H97's silent local obstruction survives as a chiral reading, while **the correct coupled constraint test must retain both currents**. A simple projective correction to a single chirality was the wrong target for the ADM \(D\)-\(D\) bracket. The next calculation must insert H86/H87's field-dependent metric coefficients and gravitational momenta, choose a joint operator ordering and common boundary regulator, and test especially the mixed \(D\)-\(H\) term. H84's gravitational finite-Weyl covariance problem is independent until such an ordering is supplied. Neither a quantum metric nor a nonzero physical Dirac state follows from the present flat matter algebra. [Sources and verification](SOURCE_MAP.md).
