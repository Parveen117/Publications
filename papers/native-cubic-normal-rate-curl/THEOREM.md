# QG-H113 — A cubic normal-rate relation closes the first H–H bracket on one constrained family

8 December 2026. H112's momentum-sourced projective response canceled H110's \(H\)-\(H\) cross term for the constant/cosine Fourier pair at every \(m\ge2\). Testing **different** lapse pairs exposes a quadratic shape residual, so that result was not an arbitrary-smear closure. Here the residual is derived as an exact functional on H110's entire smooth flat constrained electric family. A cubic homogeneous tensor made from the **normal metric-rate deviation** cancels it for all smooth periodic lapse pairs to first order in a formal correction coefficient. This is a concrete branch-local integrability result, not an action-derived quantum Hamiltonian, a universal coupling, or closure on the full ADM phase space.

## 1. H113-T1: the precise cross-mode failure of H112

Fix \(\gamma_0\ne0\), \(P_*>0\), and any smooth periodic \(\gamma(x)\) with spatial mean \(\langle\gamma\rangle=\gamma_0\) and \(\gamma(x)<\kappa_gP_*\) everywhere. H110's flat constraint data are
\[
A=B=1,\quad \Pi=P_*,\quad
\mathcal R=\frac{2P_*-\gamma/\kappa_g}{4},\quad
u=0,\quad
\frac{e^2(\pi^y)^2}{2}=P_*(\kappa_gP_*-\gamma).       \tag{H113.1}
\]
They satisfy reduced classical \(H_0=D_0=\mathrm{Gauss}=0\).
For arbitrary smooth periodic lapses \(N,M\), set
\[
\mathcal W_{N,M}:=NM'-MN',\quad
\mathcal E_S(N,M):=\int[M\delta_N\mathfrak S
                         -N\delta_M\mathfrak S]dx,
\quad
\mathcal E_1(N,M):=\int[M\delta_NW_1-N\delta_MW_1]dx.
\]
The first is H110's projective H–H cross functional; the second is H112's momentum-frame one. H112 used the fixed branch coefficient \(b=-2/(3\gamma_0)\).
The **exact arbitrary-smear identity on (H113.1)** is
\[
\boxed{\mathcal E_1
=-\frac{3\gamma_0}{2}\mathcal E_S
+\frac34\int_0^{2\pi}
(\gamma-\gamma_0)\gamma'\mathcal W_{N,M}\,dx.}       \tag{H113.2}
\]
Consequently the remaining first-order bracket response after H112's two terms is
\[
\boxed{\mathcal E_S-b\mathcal E_1
=\frac1{2\gamma_0}\int_0^{2\pi}
(\gamma-\gamma_0)\gamma'\mathcal W_{N,M}\,dx.}       \tag{H113.3}
\]
For the concrete cross-mode test
\[
\gamma=\gamma_0+\epsilon\cos2x,\quad
N=\cos x,\quad M=\cos3x,
\]
direct integration gives
\[
\mathcal E_S=-2\pi\epsilon,\quad
\mathcal E_1=\frac{3\pi\epsilon}{4}(\epsilon+4\gamma_0),
\quad
\boxed{\mathcal E_S-b\mathcal E_1
=\frac{\pi\epsilon^2}{2\gamma_0}\ne0.}             \tag{H113.4}
\]
Thus H112's selected Fourier family did not establish full arbitrary-smear closure, even on this one constraint family.

**Proof of (H113.2).** On the flat constrained datum, H112 gives
\[
\delta_NA=N\gamma,\qquad
\delta_N\Gamma=2N''+N(\gamma^2/2+2\kappa_g^2P_*^2).
\]
Write \(L[z]=\tfrac12(z''+z-\langle z\rangle)\).
Then \(\delta_N\mathfrak S=L[N\gamma]\) and
\(\delta_NW_1=D^2\mathfrak S_1[N\gamma,\gamma]
+L[\delta_N\Gamma]\), with H112.9's explicit second variation.
In the antisymmetric \(N,M\) pairing, the constant \(2\kappa_g^2P_*^2\) and \(2N''\) pieces cancel by self-adjointness of \(L\). Integrate the derivative terms by parts and combine the global mean terms. The result is (H113.2); the remaining shape term is quadratic in \(\gamma-\gamma_0\). \(\square\)

## 2. H113-T2: one explicit cubic completion of this branch test

The ratio \(q:=\Gamma/A\) is a scalar under x-diffeomorphisms because \(\Gamma\) and \(A\) both have weight two. With the **fixed** nonzero branch label \(\gamma_0\), define the homogeneous weight-two tensor
\[
\boxed{
T_3[A,\Gamma]
=\frac{A}{24\gamma_0}
\left(\frac{\Gamma}{A}-\gamma_0\right)^3.}          \tag{H113.5}
\]
Its product \(A^{-1/2}T_3\) is a weight-one Hamiltonian density. It vanishes when the normal rate equals the reference, and its first nonzero value on \(\gamma=\gamma_0+\epsilon\cos mx\) is cubic in \(\epsilon\). It contains ADM momentum through \(\Gamma\), so H111's intrinsic-only obstruction does not apply.

On the exact family (H113.1), write \(F(q)=(q-\gamma_0)^3/(24\gamma_0)\). H112.4 and \(\delta_NA=N\gamma\) give
\[
\delta_Nq\big|_{A=1}
=\delta_N\Gamma-\gamma\delta_NA
=2N''+N\big(2\kappa_g^2P_*^2-\gamma^2/2\big).
\]
In \(\int[M\delta_N T_3-N\delta_M T_3]\), every term proportional to \(NM\) cancels; the two derivative terms yield, by periodic integration by parts,
\[
\boxed{\mathcal E_3(N,M)
:=\int[M\delta_NT_3-N\delta_MT_3]dx
=2\int F''(\gamma)\gamma'\mathcal W_{N,M}dx
=\frac1{2\gamma_0}\int
(\gamma-\gamma_0)\gamma'\mathcal W_{N,M}dx.}        \tag{H113.6}
\]
It is **exactly** (H113.3), for every smooth \(N,M\) on the displayed constraint family.

Therefore the formal branch trial
\[
\boxed{
H_{\rm branch}[N]=H_0[N]
-a\int N A^{-1/2}\mathfrak S[A]dx
+ab\int N A^{-1/2}W_1[A,\Gamma]dx
+a\int N A^{-1/2}T_3[A,\Gamma]dx,\quad
b=-\frac2{3\gamma_0},}                            \tag{H113.7}
\]
has a vanishing **first-order \(a\)** H–H cross residual for **all smooth periodic lapse pairs** when evaluated on (H113.1). Since \(W_1,T_3\) transform homogeneously, they do not add a new inhomogeneous spatial transformation to H109's declared mixed test. The correction–correction brackets enter at \(a^2\) and are not set to zero.

**Proof.** The tensor rules follow from H104/H112. At flat \(A=1\), \(\delta_NT_3=N\gamma F(\gamma)+F'(\gamma)\delta_Nq\). The undifferentiated terms are symmetric in \(N,M\); only \(2F'(\gamma)N''\) survives. Integrating the antisymmetric pairing gives \(2\int F''(\gamma)\gamma'\mathcal W_{N,M}\), and \(F''=(\gamma-\gamma_0)/(4\gamma_0)\). Combine (H113.3) and (H113.6). \(\square\)

## 3. Constraint adjustment and remaining physical gates

At \(A=B=1\), \(\mathfrak S=0\), but \(W_1\) and \(T_3\) generally have nonzero values. For sufficiently small \(|a|\), replace the electric momentum in (H113.1) by the smooth positive choice
\[
\frac{e^2(\pi^y_a)^2}{2}
=P_*(\kappa_gP_*-\gamma)
-a\bigl(bW_1[1,\gamma]+T_3[1,\gamma]\bigr).         \tag{H113.8}
\]
Then \(H_{\rm branch}=D_0=\mathrm{Gauss}=0\) pointwise. The \(O(a)\) shift in the datum changes the bracket calculation only at \(O(a^2)\). This is an explicit **perturbative classical constraint-surface consistency check**, not a physical quantum state.

The coefficient \(\gamma_0\) is a fixed nonzero **branch label**. Promoting it to an evolving field or state-dependent average adds variation terms and requires a fresh algebra test. The cubic term is one mathematical solution of the restricted curl equation; it is neither uniquely selected nor derived from a quantum action. The identities do not prove closure away from this flat electric family, at higher \(a\)-order, on H93's nonperiodic null wave, or for full \(D,H,\mathrm{Gauss}\) operator constraints. A complete quantum-gravity theory still needs a regulator and ordering on one positive-metric domain, fixed physical \(\hbar\), all brackets, refoliation independence and nonzero physical states. [Sources and verification](SOURCE_MAP.md).
