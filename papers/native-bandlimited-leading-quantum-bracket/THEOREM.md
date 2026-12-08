# QG-H68 — An all-pair leading local quantum bracket in a finite Fourier band

8 December 2026. H63 checked one strictly nonzero normal–normal quantum commutator coefficient in MG/H59's conditional Einstein 3+1 sector. H64/H67 showed that the next nonlinear mode product cannot be ignored. Here we enlarge the *leading-order* calculation from one lapse pair to **every pair** in a fixed real Fourier band, on a single dense invariant domain. This is a benchmark for a future local regulator, not a representation of exact spatially varying constraints.

## 1. H68-T1: polarized x-dependent chart and ADM coefficients

On the marked unit \(T^3\), let \(x=x_1\), \(\kappa_g>0\), \(\Lambda=0\). Fix an integer \(J\ge2\) and the real subspace

\[
 \mathcal E_J=\operatorname{span}_{\mathbb R}
   \{1,\cos(2\pi nx),\sin(2\pi nx):1\le n\le J\},
 \qquad d=\dim\mathcal E_J=2J+1.
                                                               \tag{H68.1}
\]

Take real \(u,t,P,R\in\mathcal E_J\), and for sufficiently small \(\epsilon\) set

\[
 q=\operatorname{diag}(1+\epsilon u,1+\epsilon t,1+\epsilon t),
 \qquad \pi^{ij}=\epsilon\operatorname{diag}(P,R,R).
                                                               \tag{H68.2}
\]

The fields are **off shell** and retain a longitudinal plus transverse-trace pair, rather than a physical scalar graviton. With \(\langle f\rangle=\int_0^1f(x)dx\), the pulled-back ADM one-form is

\[
 \Theta=\epsilon^2\langle P\,\delta u+2R\,\delta t\rangle.
                                                               \tag{H68.3}
\]

Choose any real orthonormal basis \(e_a\) of \(\mathcal E_J\). After declaring division by the common \(\epsilon^2\) tangent-action factor, the coefficient brackets are \(\{u_a,P_b\}=\delta_{ab}\) and \(\{t_a,R_b\}=\delta_{ab}/2\). The unrescaled physical action instead has \(\hbar_{\rm eff}=\hbar_{\rm phys}/\epsilon^2\); setting an effective \(\hbar\) below is a *selected perturbative model*, not a physical Planck-scale derivation.

Let \(H[N]\) be H59's full ADM generator for a smooth lapse depending on \(x\). For \(A=1+\epsilon u\), \(B=1+\epsilon t\), its exact curvature density is

\[
 \sqrt q R=-\frac{2B''}{\sqrt A}
      +\frac{(B')^2}{2\sqrt A B}
      +\frac{A'B'}{A^{3/2}}
 =-2\epsilon t''+\epsilon^2\left[(u t')'
                                     +\frac12(t')^2\right]+O(\epsilon^3).
                                                               \tag{H68.4}
\]

The exact ADM kinetic density similarly starts with \(\kappa_g\epsilon^2(P^2-4PR)\). Thus

\[
 H[N]=\epsilon H_1[N]+\epsilon^2H_2[N]+O(\epsilon^3),\qquad
 H_1[N]=\frac1{\kappa_g}\langle t N''\rangle,
                                                               \tag{H68.5}
\]
\[
 \boxed{H_2[N]=\kappa_g\langle N(P^2-4PR)\rangle
       +\frac1{2\kappa_g}\langle N' u t'\rangle
       -\frac1{4\kappa_g}\langle N(t')^2\rangle.}
                                                               \tag{H68.6}
\]

The integrations by parts use the closed torus. At the flat base, the leading spatial generator for a shift \(v(x)\partial_x\) is

\[
 D_1[v]=2\langle P v'\rangle.
                                                               \tag{H68.7}
\]

## 2. H68-T2: all-pair exact coefficient commutator on one domain

Set \(\mathcal K_J=L^2(\mathbb R^{2d},du_a\,dt_a)\). On its common dense invariant Schwartz domain \(\mathcal S(\mathbb R^{2d})\), put

\[
 \hat u_a=u_a,\quad\hat t_a=t_a,\quad
 \hat P_a=-i\hbar_{\rm eff}\partial_{u_a},\quad
 \hat R_a=-\frac{i\hbar_{\rm eff}}2\partial_{t_a}.
                                                               \tag{H68.8}
\]

Use (H68.5)–(H68.7) as polynomial coefficient operators with the displayed product ordering. \(\hat P\) commutes with \(\hat R\), and the potential in \(\hat H_2\) is real multiplication, so these operators preserve Schwartz for every smooth real \(N\). Write \(\Pi_J\) for the orthogonal Fourier projector onto \(\mathcal E_J\). The only nonzero commutator needed is \([\hat t(x),\hat R(y)]=i\hbar_{\rm eff}\Pi_J(x,y)/2\). For **every real \(N,M\in\mathcal E_J\)**, \(N'',M''\in\mathcal E_J\), hence the projector acts as the identity on their second derivatives and

\[
 [\hat H_2[N],\hat H_1[M]]
       =2i\hbar_{\rm eff}\langle N\hat P M''\rangle.
                                                               \tag{H68.9}
\]

Its antisymmetrization is the **common-domain all-pair identity**

\[
 \boxed{[\hat H_1[N],\hat H_2[M]]
       +[\hat H_2[N],\hat H_1[M]]
       =i\hbar_{\rm eff}\hat D_1[NM'-MN']}
       \quad(N,M\in\mathcal E_J),
                                                               \tag{H68.10}
\]

since \((NM'-MN')'=NM''-MN''\). Also \([\hat H_1[N],\hat H_1[M]]=0\). The identity is *exact for these perturbative coefficient operators* on Schwartz; it tests the first nonzero order of the full normal–normal bracket. In the unrescaled action, the left full-constraint commutator starts at \(\epsilon^3\) and \(\hbar_{\rm phys}=\epsilon^2\hbar_{\rm eff}\), so this is not an unsuppressed finite-\(\epsilon\) anomaly statement.

## 3. H68-T3: two nonzero pairs and an outside-band failure

Let \(k=2\pi\), \(c_1=\cos(kx)\), \(c_2=\cos(2kx)\), and evaluate the right side on \(P=p c_1\), \(p\ne0\). First \(N=1,M=c_1\) yields

\[
 D_1[NM'-MN']=-k^2p,
                                                               \tag{H68.11}
\]

recovering H63. Second \(N=c_1,M=c_2\) yields

\[
 D_1[NM'-MN']=-\frac32k^2p,
                                                               \tag{H68.12}
\]

because \(\langle c_1^2c_2\rangle=1/4\). These are two strictly nonzero checks with distinct spatial lapse data. If the mixed DeWitt term \(-4\kappa_g PR\) is removed from \(H_2\), the left side of (H68.10) becomes zero for both, while the right side stays nonzero.

The lapse-band condition is real. In the smaller \(\mathcal E_1\), keep \(P=pc_1\) but choose **outside-band** \(N=c_2\), \(M=c_1\). Here \(\Pi_1N''=0\); the projected coefficient commutator gives \(-k^2p/2\), whereas the full leading \(D_1[NM'-MN']\) gives \(+3k^2p/2\). This \(2k^2p\) mismatch is an exact countercontrol. Equation (H68.10) does not extend to arbitrary smooth lapses at a fixed finite cutoff.

More generally, for smooth \(N,M\) the projected coefficient minus the full leading right side, divided by \(i\hbar_{\rm eff}\), is exactly
\[
 \mathcal A_J(N,M)
 =2\left\langle P\left[
       N(\Pi_J-I)M''-M(\Pi_J-I)N''\right]\right\rangle.
                                                               \tag{H68.13}
\]
It vanishes throughout the admitted lapse band, while the above outside-band pair gives \(-2k^2p\). This is a finite-band projection defect, not an anomaly statement about a completed quantum theory.

## 4. Remaining quantum and native gate

H68 supplies one common-domain identity for all lapse pairs in a band at the **leading field order** of an x-dependent diagonal 3+1 ADM subfamily. It does not test \([\hat H_2,\hat H_2]\), the \(q^{xx}(x)\) structure function away from the flat base, other polarizations and spatial directions, all diffeomorphism brackets, exact nonlinear constraint domains, a physical quotient or a cutoff/continuum limit. H64/H67 already demonstrate why nonlinear products demand a mode-preserving regulator or a proved alternative bracket.

The EMK/coframe route is still a legitimate alternative mathematical carrier. Its typed transport and cut/return data cannot be replaced by this ADM Fourier chart; a native map to a spatial metric *and signed normal momentum*, with calibrated clock and local algebra, remains to be constructed and tested. [Source map](SOURCE_MAP.md).
