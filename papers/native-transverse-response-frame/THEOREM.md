# QG-H114 — A transverse response frame completes the first H–H curl on the flat constraint family

8 December 2026. H113 canceled the first-order Hamiltonian cross bracket for all lapses on a flat constrained family with **constant** longitudinal momentum \(P_*\). Moving to smooth periodic constrained Maxwell data with \(P(x)\) nonconstant exposes a new curl proportional to \(P(x)^2\). The admitted transverse metric \(B\) has a normal response \(\delta_NB=-2\kappa_gNP\) at the flat frame. This packet uses that already sourced response to construct a second positive metric-like frame whose projective contrast cancels the remaining curl. The resulting formal trial passes the **first-order \(H\)-\(H\) cross test for all smooth lapse pairs on every flat constrained datum within one fixed nonzero-rate branch**. It still does not establish an action-selected quantum correction or full off-shell operator closure.

## 1. H114-T1: broaden the flat constraint data without losing balance

On H86/H87's selected periodic x-chart, take \(A=B=1\), \(P(x)=\Pi(x)>0\), \(u=\alpha'\), \(\pi=\pi^y\), and define
\[
Q_m(x)=\frac{e^2\pi^2+e^{-2}u^2}{2},\qquad
\mathcal R(x)=\frac{P^2+Q_m/\kappa_g}{4P}.
\]
The Hamiltonian density is then zero pointwise. Impose the momentum constraint \(-2P'+\pi u=0\); transverse Gauss is automatic in the y-independent polarization. This is an infinite-dimensional smooth flat **reduced-constraint** family with both \(P\) and Maxwell data allowed to vary. Away from the null Maxwell branch the equality of the two transverse metric components need not be preserved by the full four-dimensional evolution (H87.14); the bracket below is a test of the declared reduced canonical system.

An explicit periodic nonconstant example is
\[
\alpha(x)=\epsilon\sin(2x),\qquad
P(x)=P_0+c\alpha(x)>0,\qquad
\pi(x)=2c,\qquad u=\alpha'(x),                       \tag{H114.1}
\]
with \(|c\epsilon|<P_0\). It has \(-2P'+\pi u=0\), while the displayed \(\mathcal R\) makes \(H_0=0\).

On any such datum, H112's normal rate and its next Hamiltonian response are
\[
\gamma=\Gamma|_{A=B=1}
=\kappa_g P-\frac{Q_m}{P},\qquad
\boxed{\delta_N\Gamma
=2N''+N\left(\frac{\gamma^2}{2}
+2\kappa_g^2P(x)^2\right).}                         \tag{H114.2}
\]
The algebraic constraint again gives \(\delta_N\Pi=-NP\gamma\), but now \(q_0(x):=2\kappa_g^2P(x)^2\) is a **spatial function**, not H113's constant. Fix a chosen branch label \(\gamma_0=\langle\gamma\rangle\ne0\), held constant under variations in the bracket test.

## 2. H114-T2: locate the new arbitrary-smear curl

Retain H113's \(\mathcal E_S,\mathcal E_1,\mathcal E_3\) for the projective metric term, the normal-frame \(W_1\), and the cubic \(T_3\). Let \(L[z]=\tfrac12(z''+z-\langle z\rangle)\) and define
\[
\mathcal E_{q_0}(N,M)
:=\int_0^{2\pi}
\bigl(M L[Nq_0]-N L[Mq_0]\bigr)dx.                  \tag{H114.3}
\]
H113's exact identity extends on the flat constrained family to
\[
\boxed{\mathcal E_1
=-\frac{3\gamma_0}{2}\mathcal E_S
+\frac34\int(\gamma-\gamma_0)\gamma'
                    (NM'-MN')dx
+\mathcal E_{q_0}.}                                 \tag{H114.4}
\]
The new term comes solely from the spatially varying \(2\kappa_g^2P^2\) in \(\delta_N\Gamma\). With H113's \(b=-2/(3\gamma_0)\) and cubic \(\mathcal E_3\), the residual is
\[
\boxed{\mathcal E_S-b\mathcal E_1-\mathcal E_3
=\frac{2}{3\gamma_0}\mathcal E_{q_0}.}             \tag{H114.5}
\]
For the nonconstant example (H114.1), the right side is generally nonzero. H113 therefore passed its stated constant-\(P\) family but did not yet cover all flat constraint data.

**Proof.** H112.8 remains valid after replacing its constant \(2\kappa_g^2P_*^2\) by \(q_0(x)\). Linearity and self-adjointness of \(L\) leave H113's calculation intact and add precisely (H114.3). Apply H113.6 for the cubic term. \(\square\)

## 3. H114-T3: a positive frame sourced by transverse metric response

On the selected dimensionless regulator chart, \(\Pi\sqrt A\) is an x-scalar (the momentum \(\Pi\) has weight minus one and \(\sqrt A\) weight one); \(B\) is also an x-scalar. Choose the marked transverse reference \(B=1\) and define
\[
\boxed{C_{\rm tr}
=A\exp[-\kappa_g(\Pi\sqrt A)(B-1)]>0,\qquad
W_{\rm tr}
=\mathfrak S[C_{\rm tr}]-\mathfrak S[A].}           \tag{H114.6}
\]
A fixed units factor can be inserted in the exponential if the regulator coordinates carry dimensions; its value is part of this **chosen** normalization. \(C_{\rm tr}\) has spatial weight two and is positive for positive \(A\). Therefore \(W_{\rm tr}\) is a homogeneous weight-two tensor: the same projective inhomogeneity cancels between the two frames. It is not a new metric degree of freedom.

At any flat \(A=B=1\), \(C_{\rm tr}=A=1\) and \(W_{\rm tr}=0\), even if \(P(x)\) varies. But the H86 Hamiltonian flow gives
\[
\delta_NB=-2\kappa_gNP,\qquad
\delta_N C_{\rm tr}-\delta_NA
=-\kappa_gP\,\delta_NB
=Nq_0(x).                                          \tag{H114.7}
\]
The projective linear response at the common marked frame is \(L\), hence
\[
\boxed{\delta_NW_{\rm tr}=L[Nq_0],\qquad
\mathcal E_{\rm tr}(N,M)
=\mathcal E_{q_0}(N,M).}                            \tag{H114.8}
\]
With the fixed branch coefficient \(c_{\rm tr}=2/(3\gamma_0)\), the formal trial
\[
\boxed{\begin{aligned}
H_{\rm flat\ branch}[N]=H_0[N]
&-a\int N A^{-1/2}\mathfrak S[A]dx
+ab\int N A^{-1/2}W_1[A,\Gamma]dx\\
&+a\int N A^{-1/2}T_3[A,\Gamma]dx
+a c_{\rm tr}\int N A^{-1/2}W_{\rm tr}dx,
\quad b=-\frac2{3\gamma_0}
\end{aligned}}                                     \tag{H114.9}
\]
has **zero first-order \(a\)** H–H cross residual for arbitrary smooth periodic \(N,M\) on every displayed flat constrained datum with the same fixed \(\gamma_0\):
\[
\mathcal E_S-b\mathcal E_1-\mathcal E_3
-c_{\rm tr}\mathcal E_{\rm tr}=0.                   \tag{H114.10}
\]
Both added frame contrasts transform homogeneously under the admitted spatial diffeomorphisms; the transport frame is **zero in value but nonzero in normal response** on the marked slice.

**Proof.** Spatial weights make \(C_{\rm tr}\) metric-like, so H104's finite projective composition law proves the tensor property. At \(B=1\), variation of the exponential's factor \(\Pi\sqrt A\) is multiplied by \(B-1=0\); only \(-\kappa_gP\,\delta B\) remains. Apply \(L\) and combine (H114.5)–(H114.8). \(\square\)

## 4. Limits of the branch result

The datum in Section 1 has the reduced \(H_0=D_0=\mathrm{Gauss}=0\), but \(W_1,T_3\) may shift the trial Hamiltonian value by \(O(a)\); \(W_{\rm tr}=0\) there. The explicit adjustment
\[
\mathcal R_a=\mathcal R+
\frac{a\{bW_1[1,\gamma]+T_3[1,\gamma]\}}{4\kappa_gP}
\]
restores the Hamiltonian constraint **through first order**, while the flat momentum constraint does not depend on \(\mathcal R\). This does not prove an exact finite-\(a\) physical constraint surface or a quantum state.

The construction retains chosen references \(B=1\), \(\gamma_0\ne0\), the circle regulator and an undetermined formal coefficient \(a\). The exponential frame is one explicit mathematical realization of the required normal response, not a uniquely selected or experimentally verified law. For the explicit nonconstant \(P\) example, Maxwell data are generally nonnull, so H87's transverse-symmetry caveat applies: these reduced constraints are not a proof of a preserved full four-dimensional sector. On a periodic flat slice, a smooth nonzero null wave cannot simultaneously have periodic \(P\) and satisfy \(-2P'+\pi u=0\), since \(\pi=\sigma u/e^2\) makes \(P'=\sigma u^2/(2e^2)\) and its integral around the circle forces \(u=0\). First-order \(H\)-\(H\) cancellation **on the reduced flat constraint data** is weaker than off-shell closure: nonflat geometry, arbitrary ADM phase-space points, the full gravitational quantum anomaly, higher orders, \(D\)-\(H\), \(D\)-\(D\), Gauss, positive operator metric, nonperiodic H93 spacetime and physical states remain to be proved on a common domain. [Sources and verification](SOURCE_MAP.md).
