# QG-H110 — The matched Hamiltonian shift has a nonzero H–H cross bracket

8 December 2026. H109 found a matched projective term that cancels the **mixed spatial–Hamiltonian transformation inhomogeneity** at the flat marked frame in a declared two-current convention. That is only one bracket. Here the same proposed Hamiltonian term is tested against H86/H87's admitted canonical ADM dynamics. Its value vanishes at a flat spatial metric, but its derivative with respect to that metric does not. The resulting H–H cross bracket is generally nonzero, including on an explicit smooth classical constraint datum. Thus the projective term **alone**, with otherwise unchanged classical ADM brackets, is not a completed first-class Hamiltonian. A full quantum ordering could supply other compensating terms; this is a leading canonical consistency gate, not a no-go theorem for quantum gravity.

## 1. H110-T1: exact first-order cross term at the marked geometry

On H104's selected **joint periodic kinematic chart** of length \(2\pi\), take H86/H87's full classical reduced constraints \(H_0[N]\), \(D_0[f]\), and positive metric \(A,B\). Their admitted off-shell classical bracket is
\[
\{H_0[N],H_0[M]\}
=D_0[(NM'-MN')/A].                                 \tag{H110.1}
\]
At the flat metric \(A=B=1\), write the ADM gravitational momenta as \(\Pi=P(x)\), \(\mathcal R=R(x)\). H86's kinetic term gives, for any lapse \(N(x)\),
\[
\boxed{\delta_N A:=\{A,H_0[N]\}
=N\gamma(x),\qquad
\gamma(x)=\kappa_g(2P-4R).}                          \tag{H110.2}
\]
The Maxwell Hamiltonian has no conjugate to \(A\). The symbol \(\gamma\) is a normal metric rate, **not** the thermo variable \(v_x\).

Let \(\mathfrak S[A]\) be H104's normalized-length projective connection. Consider the direct H109-style candidate with the proper flat lapse weight:
\[
\widetilde H[N]
=H_0[N]-a\int_0^{2\pi}N\,A^{-1/2}\mathfrak S[A]\,dx,
\qquad a\ne0.                                      \tag{H110.3}
\]
Here \(a\) is a formal quantum correction coefficient in physical units; H109 has not derived it from a joint regulator. At \(A=1\), \(\mathfrak S[A]=0\), while for any metric variation \(\delta A\),
\[
\delta\mathfrak S\big|_{A=1}
=\frac12\bigl[(\delta A)''+\delta A
-\langle\delta A\rangle\bigr],
\quad \langle F\rangle=\frac1{2\pi}\int_0^{2\pi}Fdx. \tag{H110.4}
\]
The derivative of \(A^{-1/2}\mathfrak S[A]\) is the same there because \(\mathfrak S[1]=0\). Since two functionals of \(A\) alone Poisson commute, the **exact** cross term at the flat marked geometry is
\[
\boxed{
\{\widetilde H[N],\widetilde H[M]\}
-D_0[NM'-MN']
=a\,\mathcal E_\gamma(N,M),}                        \tag{H110.5}
\]
\[
\boxed{
\mathcal E_\gamma(N,M)
=\frac12\int_0^{2\pi}\gamma(NM''-MN'')dx
-\frac12\left[
(\int M)\langle N\gamma\rangle
-(\int N)\langle M\gamma\rangle\right].}           \tag{H110.6}
\]
This functional is antisymmetric in \(N,M\). It need not vanish for nonconstant \(\gamma\). The nonlocal mean term is fixed by the normalized-length observation frame; dropping it would silently change H104's projective definition.

**Proof.** Differentiate H104.3 at \(A=1\) and use \(\delta\bar r=\langle\delta A\rangle/2\) to get (H110.4). Insert (H110.2) for \(\delta_NA\). Expanding (H110.3) gives
\(a\int[M\delta_N\mathfrak S-N\delta_M\mathfrak S]dx\).
The undifferentiated \(MN\gamma\) terms cancel, and two periodic integrations by parts give (H110.6). The correction–correction Poisson bracket vanishes because it depends only on \(A\). \(\square\)

## 2. H110-T2: a smooth constraint-satisfying witness

Choose constants \(P_*>0\), \(\kappa_g,e^2>0\), a number \(\gamma_0\), and \(0<|\epsilon|\) such that
\[
\gamma(x)=\gamma_0+\epsilon\cos2x,\qquad
\gamma_0+|\epsilon|<\kappa_gP_*.
\]
On the flat periodic slice set
\[
P(x)=P_*,\quad
R(x)=\frac{2P_*-\gamma(x)/\kappa_g}{4},\quad
u=\alpha'=0,\quad
\pi^y(x)=
\sqrt{\frac{2P_*(\kappa_gP_*-\gamma(x))}{e^2}}.     \tag{H110.7}
\]
All data are smooth, real and periodic; \(A=B=1\) is positive. H87's transverse Gauss law is trivial in the selected y-independent polarization. The classical momentum constraint is \(d_g+d_m=-2P'+\pi u=0\). The Hamiltonian density also vanishes **pointwise**:
\[
h_g+h_m
=\kappa_g(P_*^2-4P_*R)+\frac{e^2(\pi^y)^2}{2}
=P_*(\gamma-\kappa_gP_*)+P_*(\kappa_gP_*-\gamma)=0. \tag{H110.8}
\]
At this datum \(\mathfrak S[A]=0\), so the proposed corrected constraints have the same zero values. Yet for the smooth lapses \(N=1\), \(M=\cos2x\), (H110.6) gives
\[
\boxed{\mathcal E_\gamma(1,\cos2x)
=-\frac{3\pi}{2}\epsilon\ne0.}                     \tag{H110.9}
\]
Also \(D_0[NM'-MN']=0\) on the datum. The simple matched Hamiltonian shift therefore creates an unmatched bracket term even **on this classical constraint surface**. The witness is an electric-momentum profile, not H93's null radiation wave; it tests the general ADM constraint candidate on another legitimate selected datum.

**Proof.** The strict inequality makes the square root smooth and positive. At flat \(A=B=1\), H87/H86's density formulae reduce to those in (H110.8); \(P'=0,u=0\) proves momentum balance. In (H110.6), the derivative term is \(-2\int\gamma\cos2x=-2\pi\epsilon\); the mean term is \(+\pi\epsilon/2\). \(\square\)

## 3. What the gate asks for

H109's matched projective term is a useful **mixed transformation response**, but H110 shows it cannot be the only new contribution if the canonical H–H algebra is to remain first class. A joint quantum construction could contain metric-momentum counterterms, mixed matter–geometry ordering terms, or additional anomalous contributions from the uncorrected operators that cancel (H110.6). Such terms must be derived and tested on one domain with fixed \(\hbar_{\rm phys}\), both Maxwell chiralities, Gauss and boundaries. This calculation uses a periodic kinematic chart and does not periodize H93's exact two-end spacetime. It does not rule out a consistent completed theory; it gives a concrete functional that any proposed completion must confront. [Sources and verification](SOURCE_MAP.md).
