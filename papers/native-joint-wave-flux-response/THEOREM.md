# QG-H122 — Energy and directed-flux relations jointly repair two first-order reduced curls

8 December 2026. H121 exposed a local wave-gradient H–H curl on the *evolving exact H93 classical null solution*. H120 separately repaired the linear nonnull transverse family, but its transverse curvature term alone contributes zero to H121's first-time curl. Here two smooth **matter-relational** densities use the distinction between energy and directed flux: they agree on H87's balanced null branch, while the flux itself vanishes on H120's nonnull electric branch. A joint branch coefficient passes both selected first-order **reduced** tests for arbitrary local wave profile and arbitrary transverse smears. The result is a formal response candidate, not a full four-dimensional off-shell constraint algebra or an operator quantum-gravity theory.

## 1. H122-T1: two regular matter readings on a positive spatial chart

Use the H86/H87 x-oriented reduced canonical chart, \(A,B>0\), Maxwell \(u=\alpha'\), momentum \(\pi\), and positive gauge coupling \(e^2\). Define the spatial *scalars*
\[
Q_m=\frac{e^2\pi^2+e^{-2}u^2}{2},\qquad
q=\frac{Q_m}{A},\qquad j=-\frac{\pi u}{A}.             \tag{H122.1}
\]
The density weights of \(\pi,u\) are one and (A) has weight two; thus (q,j) are scalars for orientation-preserving x-diffeomorphisms. On the \(\sigma=-1\) null-balance branch \(e^2\pi=-u\),
\[
q=j=\frac{u^2}{e^2A}>0\quad\text{where }u\ne0.
\]
Both vanish smoothly where the compact wave vanishes; no division by wave energy occurs. On H120's *purely electric*, nonnull family \(u=0,Q_m>0\), \(q>0,j=0\). The latter remains true for the background data, though a normal canonical variation need not preserve \(u=0\).

Let \(g>0\) be the held-fixed branch rate: H118 supplies the conserved left boundary invariant \(g=\kappa_gP_-\) on H93, while H120 selects \(g=\kappa_g(2p_0-4r_0)\) for its homogeneous reduced test. With \(\kappa_g>0\), put
\[
\boxed{K_E=\sqrt A(B-1)q,\qquad
K_J=(B-1)j',\qquad
c_E(g)=-\frac{\kappa_g(4g+27)}{24},\qquad
c_J(g)=-\frac{\kappa_g}{6g}.}                         \tag{H122.2}
\]
Here \(B=1\) is the **selected transverse reference**, not a generally invariant numerical value under arbitrary changes of transverse physical coordinates. Under the allowed x-diffeomorphisms, \(K_E\) and \(K_J\) are weight-one densities, with \(K_J=\sqrt A(B-1)(j'/\sqrt A)\) explicitly displaying the oriented proper-length derivative. At \(B=1\) both densities vanish; their first normal variations are proportional pointwise to the lapse because \(\delta_NB=-2\kappa_gN\sqrt A P\). Hence their antisymmetric H–H cross is zero on *every* flat \(B=1\) datum, preserving H117's first-order flat gate. Their mixed spatial-shift variation has the standard density form \(\delta_fK=(fK)'\), so they introduce no new **reduced** D–H inhomogeneity. The projective part's own mixed bracket remains a separate gate.

## 2. H122-T2: exact general-branch first-time null cancellation

Let \(P_0>0\) denote H93's zeroth-order left momentum, \(\kappa=\kappa_g\), and use H121's smooth local wave \(u_0^2/e^2=2\eta v(x)\), \(P=P_0+\eta p(x)\), \(p'=-v\). The fixed end rate is \(g=\kappa P_0+O(\eta)\). Set \(N=1\) near \(\operatorname{supp}M\). In the notation of H121.4, the exact symbolic coefficients of \(\eta t\), after integrating by parts and using \(p'=-v\), are
\[
\begin{array}{rl}
K_{117}:&-\dfrac{\kappa}{3}
 \big[(4P_0^2\kappa^2+29P_0\kappa)v'+2v''\big],\\[2pt]
K_E:&-8\kappa P_0v',\\
K_J:&-4\kappa P_0(\kappa P_0v'+v''),\\
K_\perp:&0.
\end{array}                                              \tag{H122.3}
\]
Each row is integrated against (M(x)dx). On the null branch \(j=q\), *including its canonical normal response*, because the Maxwell normal flow preserves \(e^2\pi+u=0\). The first row reduces to H121.5 for \(\kappa=P_0=1\); the end-rate shift \(g=\kappa P_0+\eta\kappa d\) cancels from this coefficient.

Substituting the two branch coefficients in (H122.2) gives
\[
\boxed{[\eta t]\,\mathcal F_{117+c_EK_E+c_JK_J+\lambda K_\perp}(N,M)=0}
\quad\text{for every smooth local }v,M,
\quad\lambda\text{ fixed and finite}.                 \tag{H122.4}
\]
Indeed the (v'') equation fixes \(c_J=-1/(6P_0)\), and the (v') equation then fixes \(c_E=-\kappa(4\kappa P_0+27)/24\). This is a *selected two-channel ansatz*, not a uniqueness statement over all possible local densities. H117's \(O(a\eta t)\) defect becomes \(O(a\eta^2t)+O(a\eta t^2)+O(a^2)\) on the H93 patch. H121's local perturbative solution of \(H_a=D_0=0\) extends to the new smooth correction by replacing its (K) in the same first-order ODE.

**Exact reproduction.** [branch_check.py](branch_check.py) uses independent square-free formal variables for wave intensity, physical time and normal variation, with arbitrary symbolic \(v,p,M,\kappa,P_0\) and end shift (d). It asserts every row and (H122.4), rather than fitting sample waveforms. [wave_response.py](wave_response.py) builds the three additional responses; its `wave1` variable is (q) because \(j=q\) and \(\delta_Nj=\delta_Nq\) exactly on the null branch. A separate global compact-wave grid check using the unmodified H93 classical solution gives the repaired defect divided by H121's original \(-11\eta t\int M\) as (0.02116,0.00959,0.00390) for \(t=0.01,0.005,0.0025\) at \(\eta=0.001\) and 4096 points; the original ratios are (1.01099,1.00396,1.00053). The analytic cancellation is the result; these finite readings test its scaling.

## 3. H122-T3: preserve H120's arbitrary-smear transverse gate

On H120's exact positive-electric constrained family, let \(A=1,B=1+\epsilon c,P=p_0+r_0\epsilon c,R=r_0,u=0\), with \(p_0/4<r_0<p_0/2\). Its homogeneous values are
\[
Q_0=\kappa(4p_0r_0-p_0^2)>0,
\qquad g=\kappa(2p_0-4r_0)>0.                         \tag{H122.5}
\]
For every smooth periodic (c,N,M), \(K_E\) has **zero antisymmetric normal response** here, even beyond the first shape order: \(\delta_NQ_m=0\) at \(u=0\), while all of \(\delta_NA,\delta_NB\) enter \(K_E\) without lapse derivatives. The flux does respond to a normal variation:
\[
\delta_Nj\big|_{A=1,u=0}=-2Q_mN'-NQ_m'.              \tag{H122.6}
\]
At first transverse order, \(j=0\) and \(B-1=\epsilon c\), so the **pointwise antisymmetric** responses are
\[
[\epsilon]\mathcal F_E=0,\quad
[\epsilon]\mathcal F_J=-2Q_0\int c(NM''-MN'')dx,\quad
[\epsilon]\mathcal F_\perp=-2\kappa p_0\int c(NM''-MN'')dx. \tag{H122.7}
\]
The original H117 response is \(-C\int c(NM''-MN'')\), with (C) from H120.4. Thus the **joint** transverse coefficient must be
\[
\boxed{\lambda_{\rm joint}
=-\frac{C+2Q_0c_J(g)}{2\kappa p_0}
=-\frac{\kappa p_0^2+7p_0-8r_0}{12(p_0-2r_0)}.}   \tag{H122.8}
\]
The combined first-order H–H defect is \(O(a\epsilon^2)+O(a^2)\) on the entire family for *arbitrary smears*. [joint_transverse_check.py](joint_transverse_check.py) independently differentiates the new densities with arbitrary symbolic \(c,N,M,\kappa,p_0,r_0\) and asserts their pointwise response and (H122.8). For \(\kappa=1/10,p_0=2\), \(r_0=3/4\) gives \(\lambda_{\rm joint}=-7/5\), whereas \(r_0=3/5\) gives (-1): there is no universal constant under this restricted ansatz. A corrected positive-electric constraint surface still exists. Denote H120's uncorrected positive matter energy by \(Q_{\rm target}(x)\) and the original H117 density by \(K_{117}\). Since \(u=0\) makes \(K_J=0\) but \(K_E=(B-1)Q_m\) at \(A=1\), solve its **matter-dependent** Hamiltonian constraint exactly as
\[
Q_a=\frac{Q_{\rm target}-a(K_{117}+\lambda_{\rm joint}K_\perp)}
           {1+a c_E(B-1)},\qquad
\pi_a=\sqrt{2Q_a/e^2}.                              \tag{H122.9}
\]
For small (|a|), \(Q_a>0\), while \(u=0\) keeps \(D_0=0\). Its (O(a)) datum adjustment changes the displayed first-order curl only at \(O(a^2)\).

## 4. Meaning and open gate

H87's active null balance \(q=j\) now has a calculational role: it selects the response that cancels the wave's first nonflat time curl. Its directed flux derivative also supplies precisely the second-smear-derivative channel needed to adjust H120's transverse repair. This is a **joint compatibility result for two first-order reduced perturbative gates**. It does not prove closure at \(O(a\eta^2t)\), \(O(a\eta t^2)\), \(O(a\epsilon^2)\), \(O(a^2)\), nor on arbitrary nonflat data. There is no selected covariant four-dimensional action, no full ADM off-shell extension of the oriented flux-gradient term, and no demonstrated positive operator domain or nonzero Dirac state. A meaningful next calculation tests the exact nonflat H93 bracket at finite small (t), the mixed projective (D)–(H) response and the dependence of \(c_E,c_J,\lambda\) on physical boundary conditions. [Source and verification map](SOURCE_MAP.md).
