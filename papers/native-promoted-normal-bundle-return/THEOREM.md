# QG-H74 — Operator-valued normal-bundle return and a nested Fourier control

8 December 2026. H72 recovered H70's omitted next coefficient as a high-mode CCR commutator **fibrewise**, with low data frozen. H73 exhibited one mixed commutator when low coefficients become canonical operators. Here the decomposition is exact for every lapse pair in the declared finite chart; a separate triple-mode control checks what happens after the added high modes are allowed to vary.

## 1. H74-T1: exact promoted all-pair identity

Take H68's real finite Fourier space \(\mathcal E_J\), \(N,M,z=(u,t,P,R)\in\mathcal E_J\), and its canonical tangent coefficient brackets \(\{u,P\}_J=\Pi_J\), \(\{t,R\}_J=\Pi_J/2\). Let \(\mathcal F_J=\mathcal E_{2J}\ominus\mathcal E_J\) be the high canonical block, with field \(\xi=(u_\perp,t_\perp,P_\perp,R_\perp)\). H72.8–9 define the bilinear polynomial

\[
L_N^\perp(z,\xi)=dH_2[N]_z\cdot\xi
 =\sum_\alpha G_{N,\alpha}(z)\xi_\alpha,\qquad
G_{N,\alpha}(z)\text{ linear in }z .
                                                               \tag{H74.1}
\]

Quantize **both** low and high canonical blocks on their finite-mode tensor-product Schwartz core \(\mathcal S_{\rm low}\otimes_{\rm alg}\mathcal S_{\rm high}\), with \(\hbar_{\rm eff}>0\), and use Weyl ordering. Low and high generators commute with each other. There is no ordering choice inside an individual \(G_{N,\alpha}\xi_\alpha\), because its factors belong to distinct blocks. For \(A,B\) in the low algebra and \(Z,W\) in the high algebra, direct expansion gives

\[
[A\otimes Z,B\otimes W]
 =\tfrac12\{A,B\}_+\otimes[Z,W]
  +\tfrac12[A,B]\otimes\{Z,W\}_+ .
                                                               \tag{H74.2}
\]

Use H72.10 for the first term, and define the second classical contraction
\[
\mathcal B_J(N,M;\xi)
 :=\{L_N^\perp,L_M^\perp\}_{\rm low}
 =\sum_{\alpha,\beta}
   \{G_{N,\alpha},G_{M,\beta}\}_J\,\xi_\alpha\xi_\beta .
                                                               \tag{H74.3}
\]
It is homogeneous quadratic in high variables and antisymmetric in the lapse pair after summation. Since \(L_N^\perp,L_M^\perp\) are quadratic polynomials on the **combined** finite phase space, their Weyl commutator has no higher Moyal correction. Consequently, on the stated common core, for **every** real \(N,M\in\mathcal E_J\),

\[
\boxed{\frac{[\widehat L_N^\perp,\widehat L_M^\perp]}
                  {i\hbar_{\rm eff}}
 =\operatorname{Op}_{\rm W}^{\rm low}
       [-\mathcal A_J^{(2)}(N,M;z)]
  +\operatorname{Op}_{\rm W}^{\rm high}
       [\mathcal B_J(N,M;\xi)] .}
                                                               \tag{H74.4}
\]

The Weyl notation in (H74.4) includes the identity on the other tensor factor. H70.7 defines \(\mathcal A_J^{(2)}\) as **projected minus unrestricted**; hence the high return has the minus sign. This identity is about the high-linear piece \(L^\perp\) of the quadratic coefficient. The complete \(H_2\) also contains low-low and high-high terms and their commutators. It is not legitimate to identify (H74.4) with the full \([H_2[N],H_2[M]]\). H73.5 is a specific term in \(\mathcal B_J\); retaining the other pieces can change its coefficient or cancel it.

## 2. H74-T2: a doubled-to-triple mode control

Set \(\ell=2\pi J\ne0\), \(c_m=\cos(m\ell x)\), \(s_m=\sin(m\ell x)\), and choose
\[
N=c_1,\quad M=s_1,\quad u=R=0,\quad
t=t_c c_2,\quad P=p_s s_2 .
                                                               \tag{H74.5}
\]
The fields at \(2\ell\) are genuine phase-space variables in \(\mathcal E_{2J}\). H70.3 gives, with \(A_N=N't'\), \(B_N=N(2P-4R)\), \(C_N=(Nt')'-(N'u)'\), \(D_N=NP\),
\[
\begin{array}{c|rrrr}
 & A & B & C & D\\
N & \ell^2t_c(c_1-c_3)&p_s(s_1+s_3)&-\ell^2t_c(c_1+3c_3)&
   \frac{p_s}{2}(s_1+s_3)\\
M &-\ell^2t_c(s_1+s_3)&p_s(c_1-c_3)&\ell^2t_c(s_1-3s_3)&
   \frac{p_s}{2}(c_1-c_3).
\end{array}                                                     \tag{H74.6}
\]

In H70.4, \(\Pi_{2J}\) retains the \(\ell\) terms and discards \(3\ell\). Four low-frequency contractions each give \(+\ell^2t_cp_s/4\). The omitted \(3\ell\) contractions together give \(-\ell^2t_cp_s\). Thus the exact finite coefficient brackets, with the datum (H74.5) evaluated **after** taking the brackets, are
\[
\boxed{\{H_2[N],H_2[M]\}_{2J}=\ell^2t_cp_s,\qquad
       \{H_2[N],H_2[M]\}_{3J}=0 .}
                                                               \tag{H74.7}
\]
Here \(V=NM'-MN'=\ell\) is constant, and H70.5 and the unrestricted next coefficient H70.6 both vanish at (H74.5). The two brackets in (H74.7) are computed with different canonical phase spaces; merely setting the \(3\ell\) coordinates to zero **before** taking the second bracket would miss their paired derivatives. The new mode cancels this control, while no fixed finite band is claimed to close every product.

The executable full-\(H_2\) check goes beyond this one-variable-pair control. If the base also includes \(u=a c_1\), \(P=b c_1\), and arbitrary \(2\ell\) variables \(u_c,u_s,t_c,t_s,p_c,p_s,r_c,r_s\), it differentiates **all** zero, cosine and sine canonical modes before setting the other coordinates to zero. For \(N=c_1,M=s_1\) its resulting symbols are
\[
\begin{split}
\{H_2[N],H_2[M]\}_{2J}
 &=\ell^2\big[(p_st_c-p_ct_s)
      +(p_su_c-p_cu_s)/4+(r_ct_s-r_st_c)\big],\\
\{H_2[N],H_2[M]\}_{3J}
 &=\ell^2\big[(p_su_c-p_cu_s)+2(r_ct_s-r_st_c)\big].
\end{split}                                                     \tag{H74.8}
\]
The second line equals H70.6 at this restricted datum: \(V=\ell\), so it is \(\langle \ell(-Pu'+2Rt')\rangle\). The \(t_cp_s\) term in H73's selected mixed piece therefore does **not** have its standalone coefficient in the complete \(H_2\) bracket. This explicitly accounts for the other canonical contractions instead of calling the H73 term a gravitational anomaly.

By H70-T4, Weyl-ordered quadratic coefficient operators have exactly \(i\hbar_{\rm eff}\) times these Poisson symbols on the common finite-mode Schwartz core. In the \(2J\) chart at (H74.5), \(t_c\) and \(p_s\) belong to different canonical pairs and commute, so the nonzero operator is \(i\hbar_{\rm eff}\ell^2\hat t_c\hat p_s\). On a centered high Gaussian, it produces a nonzero vector proportional to \(t_cu_s\phi_0\), while its expectation is zero. This is a regulator-sensitive operator control, **not** a physical anomaly verdict.

## 3. Gates

The general identity (H74.4) supplies the operator-valued term omitted by H72's frozen-coefficient reading; (H74.7) shows a new return channel after doubling. Neither gives an all-order, all-polarization representation of gravitational constraints. The source-derived lambda-to-coframe/clock/action map, complete \(H_1\)–\(H_3\) and higher-order brackets on an all-mode invariant domain, the Dirac state quotient, continuum limit, and a calibrated readout remain open. The RKF Pāṇinian compiler checks supplied algebraic relations and proof replay; it cannot choose Einstein dynamics from grammar alone. [Source map](SOURCE_MAP.md).
