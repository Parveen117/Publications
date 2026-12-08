# QG-H86 — A regular thermo-to-ADM cotangent chart and its moving-frame term

8 December 2026. MG-5 already constructs a stable sixteen-channel thermodynamic **coframe representation** of its selected Einstein action. H85 left a more specific quantum-gravity interface open: what that representation does to the local ADM canonical momenta, spatial-shift action and moving response layers. This packet restricts MG-5 to H68/H70's x-dependent diagonal sector and computes an exact local cotangent lift. The classical \(H\)-\(H\) and \(D\)-\(H\) identities survive this invertible chart; a frozen thermo coordinate frame needs a compensating shift term. The same prototype gives an explicit pressure-to-metric response tower and a finite prime-sampled higher-layer control. This is a conditional coordinate realization of an **already admitted** Einstein sector, not a selection of gravity from thermodynamics.

## 1. Stable source chart and diagonal spatial reduction

Use CP-5/MG-5's selected dimensionless potential on the stable patch:
\[
U(s,v)=10s-v+s^2+sv+\tfrac52v^2+\tfrac12s^2v,\quad
\Delta=5(2+v)-(1+s)^2>0,
\]
\[
\zeta(s,v)=\tfrac16-\frac1{2\sqrt\Delta},\qquad
\zeta_v=\frac5{4\Delta^{3/2}}>0.                     \tag{H86.1}
\]
The thermo extraction declares \(Q_{a\mu}=x^\mu\) and \(e^a{}_\mu=\delta^a_\mu+\zeta_{a\mu}\) on its regular local gauge-fixed chart. It has full rank sixteen in coframe variations and rank ten in metric variations under MG-5's hypotheses. Here keep the \(x\)-dependent spatial diagonal, \(y,z\)-symmetric subfamily and hold the relevant entropy displacements \(s=0\). Let \(v_x(x)\) and \(v_\perp(x)\) be independent selected thermo state channels (the two transverse copies share one value). Define
\[
f(v)=1+\zeta(0,v)=\tfrac76-\frac1{2\sqrt{9+5v}},\quad
a(v)=f(v)^2,\quad
A(x)=a(v_x(x)),\quad B(x)=a(v_\perp(x)),
\]
\[
q=\operatorname{diag}(A,B,B),\qquad
a_v(v)=2f(v)\zeta_v(0,v)>0.                           \tag{H86.2}
\]
All assertions are local around \(v_x=v_\perp=0\), where \(A=B=1\). Lapse and shift remain independent ADM multipliers; the two thermo channels do not select a physical clock, stress tensor or lapse catalogue. The symbols \(\zeta\), thermo pressure \(P_{\rm th}\), ADM momentum \(\Pi\), and H85's cut projection are different types.

## 2. H86-T1: exact canonical momentum and constraint pullback

Take H68/H70's already admitted diagonal ADM momentum \(\pi^{ij}=\operatorname{diag}(\Pi,\mathcal R,\mathcal R)\), with exact restricted one-form
\(\Theta=\langle\Pi\,\delta A+2\mathcal R\,\delta B\rangle\).
At the regular source chart, its **cotangent lift** is
\[
\boxed{p_x=a_v(v_x)\Pi,\qquad
p_\perp=2a_v(v_\perp)\mathcal R,\qquad
\Theta=\langle p_x\,\delta v_x+p_\perp\,\delta v_\perp\rangle.}
                                                            \tag{H86.3}
\]
Therefore \((v_x,p_x)\) and \((v_\perp,p_\perp)\) are standard canonical pairs on the smooth selected chart. In particular,
\(\{A,\Pi\}=1\) and \(\{B,\mathcal R\}=1/2\), with the appropriate continuous delta kernels. No momentum is manufactured from the equilibrium potential \(U\): (H86.3) changes coordinates on the **independently admitted** Einstein ADM phase space. At the flat thermo datum,
\[
\zeta_v(0,0)=5/108,\quad a_v(0)=5/54,\quad
p_x=(5/54)\Pi,\quad p_\perp=(5/27)\mathcal R.        \tag{H86.4}
\]

Write \(\mathcal C(A,B)=-2B''/\sqrt A+(B')^2/(2\sqrt A B)+A'B'/A^{3/2}\), where primes on \(A,B\) now mean **spatial x derivatives**. Inserting (H86.3) into H59/H82's exact \(\Lambda_{\rm cosmo}=0\) ADM Hamiltonian gives the fully specified thermodynamic-coordinate functional
\[
\boxed{
\begin{split}
H_{\rm T}[N]=\Big\langle N\Big[
 \kappa_g\Big(
 \frac{A^{3/2}p_x^2}{B\,a_v(v_x)^2}
 -\frac{2\sqrt A\,p_xp_\perp}{a_v(v_x)a_v(v_\perp)}
 \Big)-\frac{\mathcal C(A,B)}{2\kappa_g}
\Big]\Big\rangle .
\end{split}}                                                \tag{H86.5}
\]
The signs are inherited from the DeWitt kinetic term; the spatial derivatives in \(\mathcal C\) include the chain-rule derivatives of \(v_x,v_\perp\). For an x-shift \(\xi(x)\partial_x\), the exact restricted diffeomorphism generator becomes
\[
\boxed{D_{\rm T}[\xi]
=\left\langle
\xi(p_xv_x'+p_\perp v_\perp')
+\frac{2a(v_x)}{a_v(v_x)}p_x\xi'
\right\rangle .}                                           \tag{H86.6}
\]

**Proof.** Apply \(\delta A=a_v(v_x)\delta v_x\), \(\delta B=a_v(v_\perp)\delta v_\perp\) to the restricted one-form. Since \(a_v>0\), the source-coordinate change and its cotangent lift are locally invertible. Substitute \(\Pi=p_x/a_v(v_x)\) and \(\mathcal R=p_\perp/[2a_v(v_\perp)]\) into the exact ADM density to obtain (H86.5). Substitute them in
\(D[\xi]=\langle\xi(\Pi A'+2\mathcal R B')+2\Pi A\xi'\rangle\)
to obtain (H86.6). These are exact substitutions, not small-\(\epsilon\) assertions. \(\square\)

## 3. H86-T2: classical shift closure and the frame compensator

The x-dependent diagonal/y-z-symmetric data form the invariant subchart used in H68/H82. A local symplectomorphism preserves its unrestricted Poisson brackets. Consequently the pulled-back functionals obey H59's **off-shell classical** identities for every smooth admitted x-dependent lapse and shift:
\[
\boxed{\{H_{\rm T}[N],H_{\rm T}[M]\}
=D_{\rm T}\!\left[\frac{NM'-MN'}{A}\right],\qquad
\{D_{\rm T}[\xi],H_{\rm T}[N]\}
=H_{\rm T}[\xi N'].}                                  \tag{H86.7}
\]
This is inherited standard ADM closure, not a new gravitational field equation or a quantum operator statement.

The source coordinates have a crucial **moving-frame** transformation. (H86.6) gives
\[
\boxed{\{v_x,D_{\rm T}[\xi]\}
=\xi v_x'+\frac{2a(v_x)}{a_v(v_x)}\xi',\qquad
\{v_\perp,D_{\rm T}[\xi]\}=\xi v_\perp'.}              \tag{H86.8}
\]
The first term is advection; the second is the compensator required because \(A=q_{xx}\) has two x-indices. Indeed \(a_v\delta_\xi v_x=\xi A'+2A\xi'\), while \(a_v\delta_\xi v_\perp=\xi B'\). At the flat reference \(2a(0)/a_v(0)=108/5\). Treating **both** \(v\)'s as scalar fields while freezing \(Q_{a\mu}=x^\mu\) would incorrectly give \(\delta_\xi A=0\) for \(v_x=0\) even though a metric requires \(2\xi'\). Full state-map covariance can instead retain the \(Q\)-variation; (H86.8) is its gauge-fixed compensating action. This is the concrete source/frame term that an unqualified identification of lambda depth with a moving observation point misses.

## 4. H86-T3: pressure response, prime sampling and Fourier memory

Along this **fixed-entropy** source subchart, the constitutive pressure is
\[
P_{\rm th}=-U_v(0,v)=1-5v,\qquad
\frac{d}{dP_{\rm th}}=-\frac15\frac{d}{dv}.           \tag{H86.9}
\]
Thus \(a(P_{\rm th})=a((1-P_{\rm th})/5)\) is an explicit selected pressure-to-**metric-coordinate** response. At the reference,
\[
\boxed{a(0)=1,\quad a_v(0)=\frac5{54},\quad
a_{vv}(0)=-\frac{425}{5832},\quad
\left.\frac{da}{dP_{\rm th}}\right|_0=-\frac1{54},\quad
\left.\frac{d^2a}{dP_{\rm th}^2}\right|_0=-\frac{17}{5832}.}
                                                            \tag{H86.10}
\]
The higher source-response layers here follow the exact chain rule
\(d^r a/dP_{\rm th}^r=(-1/5)^r a^{(r)}(v)\). This is a specific constitutive coordinate susceptibility. The pressure variable has **not** been shown to provide a perfect-fluid stress tensor \(T_{\mu\nu}\), so (H86.10) must not be inserted as an Einstein source law.

For prime-labelled *controlled source points* \(p=3,5,7\), choose \(v_p=\eta(p-5)\), with nonzero \(\eta\) small enough to stay on the stable patch. Their exact separated contrast is
\[
\boxed{\frac{a(v_7)-a(v_3)}{4\eta}
=\frac{f(2\eta)^2-f(-2\eta)^2}{4\eta}
=\frac5{54}+\frac{125}{1944}\eta^2+O(\eta^4).}       \tag{H86.11}
\]
The middle local first response is \(a_v(0)=5/54\). Unlike H85's exactly harmonic cut response, this **finite** contrast contains the third and higher odd response layers; setting it equal to the first layer at nonzero \(\eta\) discards a source-generated term. The closed radical expression, not the series or a primitive limit, defines the observation relation. Prime labels specify the scan; equally spaced composite labels obey the same constitutive calculation.

For a spatial moving source \(v_x(x)=\delta\cos(2\pi Kx)\), the exact source map has the local amplitude expansion
\[
A(x)=1+\frac5{54}\delta\cos(2\pi Kx)
-\frac{425}{11664}\delta^2\cos^2(2\pi Kx)+O(\delta^3).
\]
The **nonzero** \(2K\) Fourier coefficient at quadratic order is
\[
\boxed{[A]_{2K}=-\frac{425}{23328}\delta^2+O(\delta^4).}
                                                            \tag{H86.12}
\]
At each fixed amplitude order \(r\), a source field in \(\mathcal E_K\) contributes only up to spatial band \(rK\), but the exact nonlinear image generally exceeds every finite band. Hence H82's \(j+\lfloor n/2\rfloor K\) theorem applies to a base already specified in **ADM** Fourier coordinates; a thermo-band cutoff must be converted and padded before that theorem is invoked. Response derivative depth, observation location and ADM Fourier band are three distinct indices linked here by a source-specific chain rule.

## 5. Status and next gate

MG-5 supplies the conditional thermo coframe adapter; H86 adds its selected **canonical** cotangent and shift pullback, a frame-compensator test and explicit higher response/Fourier controls. The classical \(H\)-\(H\), \(D\)-\(H\) identities survive because the map is a local symplectomorphism of the admitted smooth Einstein chart. The selected chart does not derive matter stress from \(P_{\rm th}\), choose the native gravitational action, make a nonlinear canonical rechart preserve bare Weyl ordering, repair H84's noncovariant counterterm, produce a physical Dirac state or prove a full quantum-gravity theory. A next test must retain the state-map \(Q\) motion, define a stress/action interface if pressure is to gravitate, and evaluate the quantum constraints with that chosen ordering on one common domain. [Sources and checks](SOURCE_MAP.md).
