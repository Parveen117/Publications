# QG-H123 — A co-moving projective reference closes the reduced mixed gate and preserves two first-order H–H gates

8 December 2026. H122 canceled two selected first-order Hamiltonian–Hamiltonian curls, yet its inherited H117 line Schwarzian fails the mixed spatial-shift/Hamiltonian bracket already at flat metric. The missing relation is a **co-moving projective reference**: a positive frame constructed from the ratio of the longitudinal and transverse normal rates. Its Schwarzian cancels the mixed inhomogeneity, while the frame is exactly normal-stationary on every \(B=1\) datum. Retuning the matter-energy and transverse coefficients preserves both selected H–H cancellations. All statements are on H86/H87's **reduced oriented x-chart**, at the classical formal \(O(a)\) bracket level; the construction is not a full quantum-gravity theory.

## 1. H123-T1: the precise mixed obstruction

Let \(\kappa=\kappa_g>0\), \(H_a=H_0+a\int NK\), \(D_0\) the unchanged classical reduced spatial generator, and \(f,N\) smooth compact x-smears. H117's four-term correction \(K_{117}\) uses the unnormalized line Schwarzian \(\mathfrak S[A]=A''/(2A)-5(A')^2/(8A^2)\). Its \(W_1\), cubic \(T_3\), and transverse Schwarzian *difference* are homogeneous weight-two tensors; only \(-\mathfrak S[A]\) has a projective inhomogeneity. Consequently
\[
\boxed{\delta_f K_{117}=(fK_{117})'-\frac{f'''}{\sqrt A},\qquad
\{D_0[f],H_a[N]\}-H_a[fN']
=a\int\frac{Nf'''}{\sqrt A}\,dx.}                 \tag{H123.1}
\]
Every added H122 energy, flux and H120 transverse curvature density transforms as \((fK)'\), so none changes (H123.1). On H93's flat null datum, H117's local \(R\mapsto R+a\delta R\) adjustment makes \(H_a=D_0=0\) through \(O(a)\) and leaves \(A=B=1\). Choosing any nonzero compact \(f\) with \(f'''\ne0\) and \(N=f'''\) yields the **weak** mixed anomaly \(a\int(f''')^2dx+O(a^2)\ne0\). Thus H122's two H–H successes alone did not make the trial first class. [mixed_bracket_check.py](mixed_bracket_check.py) asserts the projective and homogeneous variation identities with arbitrary symbolic fields.

## 2. H123-T2: a positive frame whose flat normal response is zero

The H119.8 canonical normal flow gives two local rates
\[
\frac{\delta_NA}{NA}=\frac{\Gamma}{A}=:\rho,
\qquad -\frac{\delta_NB}{N}=2\kappa\sqrt A P=:\beta,
\quad
\Gamma=\kappa\left(\frac{2A^{3/2}P}{B}-4\sqrt A R\right).  \tag{H123.2}
\]
Here \(P>0\), \(A,B>0\), and \(\rho,\beta\) are spatial scalars for orientation-preserving x-diffeomorphisms; \(P\sqrt A\) is a scalar under H86's \(D_0\). Define the **co-moving reference metric**
\[
\boxed{C_{\rm ref}
=A\exp\!\left[(B-1)\frac{\rho}{\beta}\right]
=A\exp\!\left[\frac{(B-1)\Gamma}
                         {2\kappa A^{3/2}P}\right]>0.}      \tag{H123.3}
\]
It transforms just like a positive longitudinal metric \(A\). At \(B=1\), \(C_{\rm ref}=A\), but its **normal response**, unlike \(A\)'s, vanishes *for arbitrary smooth \(A,P,R,N\)*:
\[
\delta_N\log C_{\rm ref}\big|_{B=1}
=N\rho+(\delta_NB)\frac{\rho}{\beta}
=N\rho-N\beta\frac{\rho}{\beta}=0.          \tag{H123.4}
\]
This uses the moving rate relation, with no limit and no division by the Maxwell wave amplitude. Positivity and \(P>0\) delimit the smooth chart. [compensator_check.py](compensator_check.py) verifies its exact shift covariance and (H123.4) symbolically.

The **compensated density**
\[
\boxed{K_{\rm cov}^{(0)}=K_{117}+\frac{\mathfrak S[C_{\rm ref}]}{\sqrt A}}   \tag{H123.5}
\]
is a spatial density: \(\delta_f\mathfrak S[C_{\rm ref}]=f\mathfrak S[C_{\rm ref}]'+2f'\mathfrak S[C_{\rm ref}]+f'''\) cancels (H123.1) exactly. At \(B=1\), \(\delta_NC_{\rm ref}=0\), so the only normal change of the added term is the **ultralocal lapse-proportional** change of \(A^{-1/2}\); its antisymmetric H–H cross vanishes. The H117 flat first-order weak H–H identity therefore survives, including H93's active null datum.

## 3. H123-T3: retune the null-wave first-time gate

Use H122's smooth energy and flux densities \(K_E=\sqrt A(B-1)q\), \(K_J=(B-1)j'\), with \(q=Q_m/A\), \(j=-\pi u/A\). Let \(u_0^2/e^2=2\eta v(x)\), \(P=P_0+\eta p\), \(p'=-v\), and \(g=\kappa P_-\) be the fixed H118 boundary invariant. On H93's **exact full classical null-wave solution**, the new reference's first wave-intensity/physical-time H–H curl is
\[
\boxed{[\eta t]\mathcal F_{\rm ref}(N,M)
=-2P_0\kappa^2\int Mv'\,dx,\qquad
N=1\text{ near }\operatorname{supp}M.}            \tag{H123.6}
\]
H122's \(K_E\) response is \(-8\kappa P_0\int Mv'\), its \(K_J\) response is \(-4\kappa P_0\int M(\kappa P_0v'+v'')\), and \(K_\perp\)'s response is zero. Thus the branch choice
\[
\boxed{c_E^{\rm cov}(g)=-\frac{\kappa(4g+33)}{24},\qquad
c_J(g)=-\frac{\kappa}{6g}}                          \tag{H123.7}
\]
gives **zero** \(O(a\eta t)\) H–H curl for arbitrary smooth local (v,M). The shift \(g=\kappa P_0+\eta\kappa d\) does not enter this coefficient. [reference_wave_check.py](reference_wave_check.py) asserts the general symbolic identity with arbitrary \(\kappa,P_0,d,p,v,M\), including every derivative and the whole H119 canonical normal flow. A separate compact-wave finite probe, with \(\kappa=e^2=P_0=1\), \(\eta=.001\), and \(\lambda=0\), gives compensated residual divided by H121's original leading term as (0.03239,0.01511,0.00664) at \(t=.01,.005,.0025\); the ratio tends toward zero with (t). These finite readings are independent scaling checks, not proofs of finite-time closure.

## 4. H123-T4: preserve the nonnull all-smear transverse gate

On H120's positive-electric reduced family \(A=1,B=1+\epsilon c,P=p_0+r_0\epsilon c,R=r_0,u=0\), the new reference contributes, **for arbitrary smooth periodic (c,N,M)**,
\[
\boxed{[\epsilon]\mathcal F_{\rm ref}
=-\frac{\kappa p_0}{2}\int c(NM''-MN'')dx.}    \tag{H123.8}
\]
The exact symbolic Euler derivative of its first shape variation proves this all-smear identity; [transverse_reference.py](transverse_reference.py) asserts it with symbolic \(\kappa,p_0,r_0,c,N,M\). Combining H120's (-C), H122's flux \(-2Q_0c_J\), H123.8, and H120's curvature \(-2\kappa p_0\lambda\) gives
\[
\boxed{\lambda_{\rm cov}(p_0,r_0,\kappa)
=-\frac{\kappa p_0^2+10p_0-14r_0}{12(p_0-2r_0)},\quad
\frac{p_0}{4}<r_0<\frac{p_0}{2}.}                 \tag{H123.9}
\]
The joint \(O(a\epsilon)\) H–H curl is then zero for all smooth smears and profiles on the selected positive branch. The first-order flat gate remains untouched because \(K_E,K_J\) have only symmetric lapse response there and \(K_\perp\) is flat-silent. On H120's corrected positive-electric constraint data, \(K_E\) is matter-dependent; H122.9's algebraic positive-\(Q_a\) adjustment applies with \(K_{117}\) replaced by \(K_{\rm cov}^{(0)}\), preserving \(D_0=0\). For \(\kappa=1/10,p_0=2\), the two branches \(r_0=3/4,3/5\) require \(\lambda_{\rm cov}=-33/20,-5/4\), respectively.

Putting the pieces together, for fixed positive branch readings \(g,p_0,r_0\), the **formal** candidate is
\[
\boxed{H_a[N]=H_0[N]+a\int N\left(
K_{\rm cov}^{(0)}+c_E^{\rm cov}K_E+c_JK_J+
\lambda_{\rm cov}K_\perp\right)dx.}               \tag{H123.10}
\]
It has the exact reduced classical mixed identity \(\{D_0[f],H_a[N]\}=H_a[fN']\), the H117 flat first-order H–H identity, and the two stated selected first-order H–H cancellations. The H–H checks were made on **different branch families**; (H123.9) is a branch-selection rule, not a proof of one all-data, finite-time closure. H121's local momentum-adjustment ODE still supplies corrected null constraint data through \(O(a)\) with the new smooth \(K\). On the physical H93 null branch, the first-time identity is independent of any finite held-fixed \(\lambda\); (H123.9) is selected by the separate positive-electric test.

## 5. Status

The new mathematical mechanism is the relation (H123.4): a reference can move under spatial changes and yet be instantaneously balanced under normal evolution on the selected flat slice. This supplies a concrete role for the user's moving observer and dynamic zero in a *candidate* canonical response. The calculation has **not** derived this correction from a four-dimensional covariant action or a regulator; there is no off-shell full ADM algebra, no general nonflat H–H closure, no \(O(a^2)\) check, no boundary-charge completion, and no quantum operator representation or physical Dirac state. In particular, a first-order reduced compatibility result does not establish quantum gravity. [Source and verification map](SOURCE_MAP.md).
