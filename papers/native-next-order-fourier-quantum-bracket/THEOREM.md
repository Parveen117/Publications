# QG-H70 — A next-order local bracket obstruction in a finite Fourier chart

8 December 2026. H68 proved the first nonzero quantum normal–normal bracket coefficient for **all** lapse pairs in one finite band. The next coefficient has field-dependent structure functions and products of modes. We compute it for the same x-dependent diagonal 3+1 Einstein chart. The result locates an exact finite-band failure and the modes that repair two examples; it is not a claim about the complete quantum theory.

## 1. H70-T1: the next ADM coefficient

Keep H68's marked unit \(T^3\), \(\Lambda=0\), \(\kappa_g>0\), \(J\ge2\), real Fourier space \(\mathcal E_J\), and

\[
q=\operatorname{diag}(A,B,B),\quad A=1+\epsilon u,\quad B=1+\epsilon t,\quad
\pi^{ij}=\epsilon\operatorname{diag}(P,R,R),\qquad u,t,P,R\in\mathcal E_J.
                                                               \tag{H70.1}
\]

Use \(\langle f\rangle=\int_0^1 f(x)\,dx\). H68's \(H_1[N]\), \(H_2[N]\) are unchanged. The exact kinetic density is \(\kappa_g\epsilon^2[A^{3/2}P^2/B-4\sqrt A PR]\). Expanding it and H68's exact curvature density one order further, then integrating the curvature terms by parts, gives

\[
\begin{split}
H[N]&=\epsilon H_1[N]+\epsilon^2H_2[N]+\epsilon^3H_3[N]+O(\epsilon^4),\\
H_3[N]&=\kappa_g\left\langle N\left[
   \left(\frac32u-t\right)P^2-2uPR\right]\right\rangle
 -\frac{3}{8\kappa_g}\langle N'u^2t'\rangle
 +\frac1{8\kappa_g}\langle Nu(t')^2\rangle
 +\frac1{4\kappa_g}\langle Nt(t')^2\rangle.
\end{split}                                                       \tag{H70.2}
\]

No field equation or constraint surface is imposed. The pulled-back one-form is \(\epsilon^2\langle P\delta u+2R\delta t\rangle\). Write \(\{\cdot,\cdot\}_J\) for its **coefficient** bracket after dividing by \(\epsilon^2\): \(\{u(x),P(y)\}_J=\Pi_J(x,y)\), \(\{t(x),R(y)\}_J=\Pi_J(x,y)/2\). The physical bracket consequently has the compensating \(\epsilon^{-2}\) factor.

## 2. H70-T2: continuum coefficient and exact projector defect

For lapses \(N,M\in\mathcal E_J\), set \(V=NM'-MN'\), and abbreviate

\[
A_N=N't',\quad B_N=N(2P-4R),\quad
C_N=(Nt')'-(N'u)',\quad D_N=NP.
                                                               \tag{H70.3}
\]

Directly differentiating H68's \(H_2\) gives the finite-band bracket

\[
\begin{split}
\{H_2[N],H_2[M]\}_J={}&\tfrac12\langle\Pi_JA_N,\Pi_JB_M\rangle
 -\tfrac12\langle\Pi_JA_M,\Pi_JB_N\rangle\\
 &-\langle\Pi_JC_N,\Pi_JD_M\rangle
 +\langle\Pi_JC_M,\Pi_JD_N\rangle.
\end{split}                                                       \tag{H70.4}
\]

Here the two-argument notation means \(\langle f,g\rangle=\int_0^1fg\). The unrestricted expression replaces each \(\Pi_J\) by \(I\) and integrates to \(\langle2VRt'-P(Vu)'\rangle\). In the other next-order contraction, the fact that \(H_1\) is linear in \(t\) and \(N''\in\mathcal E_J\) makes its projector harmless:

\[
\{H_1[N],H_3[M]\}_J+\{H_3[N],H_1[M]\}_J
       =\langle V'uP\rangle.
                                                               \tag{H70.5}
\]

Thus the unrestricted sum is \(\langle V(-Pu'+2Rt')\rangle\). Indeed the exact spatial generator \(D[v]=\langle\pi^{ij}\mathcal L_vq_{ij}\rangle\), with \(q^{xx}=1-\epsilon u+O(\epsilon^2)\), has

\[
[\epsilon^2]D[q^{xx}V]
     =\boxed{\langle V(-Pu'+2Rt')\rangle}.
                                                               \tag{H70.6}
\]

At fixed \(J\), however, \(Q_J=I-\Pi_J\) leaves an **exact** next-coefficient defect, the projected left side minus (H70.6):

\[
\boxed{\mathcal A_J^{(2)}(N,M)=
 -\tfrac12\langle Q_JA_N,Q_JB_M\rangle
 +\tfrac12\langle Q_JA_M,Q_JB_N\rangle
 +\langle Q_JC_N,Q_JD_M\rangle
 -\langle Q_JC_M,Q_JD_N\rangle.}
                                                               \tag{H70.7}
\]

This follows from orthogonality, \(\langle\Pi f,\Pi g\rangle-\langle f,g\rangle=-\langle Qf,Qg\rangle\). It measures an omitted canonical contraction, not a new physical force.

## 3. H70-T3: two in-band nonzero controls

First let \(k=2\pi\), \(J=2\), \(\ell=2k\), \(N=u=\cos(\ell x)\), \(M=P=\sin(\ell x)\), and \(t=R=0\). Both lapses and all fields lie **inside** \(\mathcal E_2\). Here \(V=\ell\) is constant, so (H70.5) vanishes, while

\[
[\epsilon^2]D[q^{xx}V]=-\ell\langle P u'\rangle
      =\frac{\ell^2}{2}=2k^2.
                                                               \tag{H70.8}
\]

The nonzero potential derivative \(C_N=\ell^2\cos(2\ell x)\), \(C_M=\ell^2\sin(2\ell x)\) lies entirely outside \(\mathcal E_2\). Equation (H70.4) therefore gives **zero**. The defect is \(-\ell^2/2\), despite H68's all-pair leading identity remaining true. Enlarging to \(\mathcal E_4\) retains the double-frequency canonical directions and restores this one datum.

For a distinct nonconstant-\(V\) control at the same \(J=2\), take \(N=\cos(2kx)\), \(M=\cos(kx)\), \(t=a\cos(kx)\), \(P=p\cos(2kx)\), \(u=R=0\), with \(ap\ne0\). The unrestricted coefficient (H70.6) and (H70.5) are zero. Products discarded by \(\Pi_2\) leave

\[
\boxed{\mathcal A_2^{(2)}=-\frac18ap k^2\ne0.}
                                                               \tag{H70.9}
\]

Equivalently, at these data (H70.4) reduces to \(\langle t''[M\Pi_2(NP)-N\Pi_2(MP)]\rangle\). Its \(3k\) component gives (H70.9); retaining that component in \(\mathcal E_3\) restores this **single** control. Neither enlargement closes all products at a fixed finite band.

## 4. H70-T4: common-domain quantum meaning and limits

Use H68's \(L^2(\mathbb R^{2d})\), \(\mathcal S(\mathbb R^{2d})\) and \(\hbar_{\rm eff}\). Weyl order the polynomial coefficient operators \(H_2,H_3,D_2\). Their Schwartz domain is common and invariant. A commutator of two quadratic Weyl polynomials is **exactly** \(i\hbar_{\rm eff}\) times the Weyl quantization of their coefficient Poisson bracket; so is a commutator of a linear and a cubic polynomial. No \(\hbar_{\rm eff}^3\) Moyal term can hide (H70.7). Therefore the next formal coefficient operator obeys

\[
\frac{[\widehat H_1[N],\widehat H_3[M]]
      +[\widehat H_2[N],\widehat H_2[M]]
      +[\widehat H_3[N],\widehat H_1[M]]}{i\hbar_{\rm eff}}
 =\operatorname{Op}_{\rm W}\!\left(
       \langle V(-Pu'+2Rt')\rangle+\mathcal A_J^{(2)}(N,M)\right).
                                                               \tag{H70.10}
\]

The nonzero polynomial symbol at (H70.8) or (H70.9) implies a nonzero operator defect on Schwartz. Equation (H70.10) is the **formal coefficient in the rescaled tangent-action model**, not an identity for the full finite-\(\epsilon\) quantum constraint. This is a specific regulator failure at the next field order, not a universal quantum anomaly or a proof that native EMK cannot close a different algebra. The chosen tangent-action normalization still has H68's \(\hbar_{\rm phys}=\epsilon^2\hbar_{\rm eff}\) caveat. We have neither an all-order local representation and physical Dirac quotient nor a continuum limit. Products of smooth modes at increasing cutoff, other polarizations and directions, the EMK clock/action map and a calibrated local detector remain open. [Source map](SOURCE_MAP.md).
