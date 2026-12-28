# CGR-1 — The cut-Gram cone and its transport obstruction

9 December 2026. This note continues the actual retained source of [R35](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md) and its [R36 complete observer](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md). It asks whether the two-reading cone can become physical relativity or rest mass. The selected leading source equation has a formal \(2+1\) Clifford/boost covariance. The **local** cone deficit fails conservation under admitted source evolution, and the exact finite source has a nonlinear dispersion. No laboratory energy, momentum, mass, gravity or speed is identified.

## 1. Source and types

R36's sixteen-role coefficient has a derived cut \(P\), anti-dagger quarter turn \(J\), and a bijective complete observer onto two copies of an eight-role positive-pairing target \(V\):

\[
a=Pu,\qquad b=-PJu,\qquad u=a+Jb,\qquad
\|u\|^2=\|a\|^2+\|b\|^2.
\tag{CGR.1}
\]

This \(J\) is R36's quarter turn, distinct from CC3's binary-cut grading. The source coefficient and its ordered transport remain those of R35/R36. Arbitrarily mixing \(a,b\) without also transporting the source law is an algebraic action, not automatically a moving physical observer.

R36.1 separately supplies \(\gamma(q,q)=(q_x^2+q_y^2)/2\) and the dual **count** length \(\mathscr L(d)^2=2(d_x^2+d_y^2)\). This is not a material rod or spacetime metric. [DSL-1](../information-invariance-corrected/DIAGONAL_SHADOW_LIFT.md)'s balanced graph norm is another typed \(\sqrt2\) and must not be counted twice.

## 2. CGR-T1: exact real cut-Gram cone

Write \(r_a=\|a\|^2\), \(r_b=\|b\|^2\), \(h=\operatorname{Re}\langle a,b\rangle\). R36.13 gives

\[
\rho=r_a+r_b,\qquad
j_x=\frac{r_a-r_b+2h}{2},\qquad
j_y=\frac{r_a-r_b-2h}{2}.
\tag{CGR.2}
\]

Put \(s=j_x+j_y=r_a-r_b\), \(t=j_x-j_y=2h\), and
\[
G_R(a,b)=\begin{pmatrix}r_a&h\\h&r_b\end{pmatrix}.
\tag{CGR.3}
\]

**Theorem.** Every admitted pair obeys
\[
\boxed{\mu_R^2:=\rho^2-s^2-t^2
=\rho^2-2(j_x^2+j_y^2)
=4\det G_R=4(r_ar_b-h^2)\geq0.}
\tag{CGR.4}
\]
The future cone is \(\rho\geq\sqrt{s^2+t^2}\). Equality holds exactly when \(a,b\) are **real-linearly** dependent, including a zero channel. Thus the balanced \(b=a\) is one null case, not the whole null set. For equal nonzero norms \(r_a=r_b=r\) with \(h=r\cos\theta\), \(\mu_R/\rho=|\sin\theta|\) and \(\sqrt2|j|/\rho=|\cos\theta|\). Equal orthogonal readings have \(j=0,\mu_R=\rho\); equal aligned readings have \(\mu_R=0,\rho>0\).

**Proof.** Expand \((r_a+r_b)^2-(r_a-r_b)^2-4h^2\). Positivity follows from \(\|b-(h/r_a)a\|^2=r_b-h^2/r_a\geq0\) for \(a\neq0\), with the zero case immediate. This is R36.14 rewritten as a real Gram determinant. \(\square\)

Here \(\mu_R\) is a **local information-current mismatch**, not measured rest mass. The same positive \(\rho\) allows different \(\mu_R\), and a cone-shaped equation is not a conservation law.

## 3. CGR-T2: algebraic boosts on the completed source pair

Since the observer in (CGR.1) is onto \(V\oplus V\), every \(S\in SL(2,\mathbb R)\) acts on a completed coefficient by
\[
\binom{a'}{b'}=S\binom ab,\qquad
T_S=\mathcal D\circ(S\otimes I_V)\circ\mathcal O,\qquad
\mathcal D(a,b)=a+Jb.
\tag{CGR.5}
\]
These maps satisfy \(T_{S_1}T_{S_2}=T_{S_1S_2}\). The Gram tensor transforms as \(G_R'=SG_RS^{\mathsf T}\), preserving its determinant and the future cone. For \(S_\eta=\operatorname{diag}(e^{\eta/2},e^{-\eta/2})\),
\[
\rho'=\cosh\eta\,\rho+\sinh\eta\,s,\quad
s'=\sinh\eta\,\rho+\cosh\eta\,s,\quad t'=t.
\tag{CGR.6}
\]
For the rational matrix \(S=\operatorname{diag}(2,1/2)\), the coefficients are \(\cosh\eta=17/8\), \(\sinh\eta=15/8\). The standard \(SL(2,\mathbb R)\) congruence action on positive symmetric \(2\times2\) matrices induces \(SO^+(1,2)\), with kernel \(\{\pm I\}\). A generic \(T_S\) changes \(\|u\|\); it has not been proved to commute with the **finite** R35 step \(Z\). The action is not yet physical observer transport.

The rational \(S=\operatorname{diag}(2,1/2)\) acts within the exact rational coefficient adapter. The entire continuous \(SL(2,\mathbb R)\) and rapidity family requires the real completed smooth adapter; this algebraic extension does not assert that every transformation is an operation on the original discrete word/count ledger.

## 4. CGR-T3: the actual leading source has a 2+1 Clifford equation

On the R36 paired target define
\[
H(a,b)=(a,-b),\quad K(a,b)=(b,a),\quad J=KH,\quad
A_x=(H+K)/2,\quad A_y=(H-K)/2.
\tag{CGR.7}
\]
R36.17 derives \(\partial_\tau\psi+A_x\partial_x\psi+A_y\partial_y\psi=0\) on its admitted finite sums of native completed phase modes. Put \(u=x+y,\ v=x-y\); then \(du^2+dv^2=2(dx^2+dy^2)=\mathscr L(dx,dy)^2\), and the equation becomes
\[
(I\partial_\tau+H\partial_u+K\partial_v)\psi=0.
\tag{CGR.8}
\]
Multiplying by \(J\) produces \(\Gamma^\mu\partial_\mu\psi=0\) with
\[
\Gamma^0=J,\quad\Gamma^u=JH=K,\quad\Gamma^v=JK=-H,\qquad
\{\Gamma^\mu,\Gamma^\nu\}
=2\operatorname{diag}(-1,1,1)^{\mu\nu}I.
\tag{CGR.9}
\]
Thus the selected **leading count/phase adapter** is a massless \(2+1\) Clifford equation. With \(C=-J\), the identity \(S^{\mathsf T}CS=C\) for \(S\in SL(2,\mathbb R)\) gives \(C\Gamma^0=I,\ C\Gamma^u=H,\ C\Gamma^v=K\). Its bilinear current is precisely
\[
\mathcal J^\mu=\operatorname{Re}\langle\psi,C\Gamma^\mu\psi\rangle
=(\rho,s,t),\qquad
\partial_\tau\rho+\partial_u s+\partial_v t=0,\qquad
\mathcal J_\mu\mathcal J^\mu=-\mu_R^2.
\tag{CGR.10}
\]
The continuity equation is R36.17 in the new count coordinates.

**Leading boost covariance.** The same \(S_\eta\) obeys
\[
S_\eta^{-1}\Gamma^0S_\eta
=\cosh\eta\,\Gamma^0+\sinh\eta\,\Gamma^u,\qquad
S_\eta^{-1}\Gamma^uS_\eta
=\sinh\eta\,\Gamma^0+\cosh\eta\,\Gamma^u,\qquad
S_\eta^{-1}\Gamma^vS_\eta=\Gamma^v.
\tag{CGR.11}
\]
Set \((\tau',u',v')=(\cosh\eta\,\tau+\sinh\eta\,u,\ \sinh\eta\,\tau+\cosh\eta\,u,\ v)\), and \(\psi'(x')=S_\eta\psi(\Lambda_\eta^{-1}x')\). Direct substitution yields \(\Gamma^\mu\partial'_\mu\psi'=S_\eta(\Gamma^\mu\partial_\mu\psi)\circ\Lambda_\eta^{-1}=0\). Pair rotations and conjugate boosts give the connected formal \(SO^+(1,2)\) action. This is a covariance of the **leading smooth phase equation and current**, beyond a static cone-shaped plot.

The linear coordinate substitution belongs to the completed phase adapter. It does not map the underlying integer address lattice to itself, prove that finite \(Z\) is boost covariant, or identify \((\tau,u,v)\) as laboratory spacetime. The count-cone speed is one in \((u,v)\), equivalent to \(1/\sqrt2\) in R35/R36's component axes. Rods, clocks and physical \(c\) remain uncalibrated.

## 5. CGR-T4: transport defeats the local rest-mass reading

The leading Clifford equation has **zero mass parameter**. Its bilinear current may be timelike without inserting a rest term into the generator. An explicit R36-admitted leading mode also disproves conservation of its local real Gram deficit.

Choose \(k=(7/5,1/5)\), so \(A(k)=\tfrac45H+\tfrac35K\) and \(A(k)^2=I\). In the selected complex realization of R16's derived central \(\iota\), take a unit internal vector \(e\) and initial \((a,b)=(e,0)\). At \(\tau_0=\arctan(4/3)\), the allowed evolution \(\exp(i\tau_0 A(k))=(3/5)I+(4i/5)A(k)\) gives, at an address of zero phase,
\[
a'=(3/5+16i/25)e,\qquad b'=(12i/25)e.
\tag{CGR.12}
\]
Initially \(\rho=1,\mu_R^2=0\). Afterwards \(r_a=481/625,\ r_b=144/625,\ h=192/625,\ \rho=1\), yet
\[
\boxed{\mu_R^2=5184/15625>0.}
\tag{CGR.13}
\]
This selected leading-flow counterexample has constant density.

There is also a first-jet obstruction for the **actual finite phase step**. R35.2 gives \(Z(\epsilon k)=I+i\epsilon A(k)+O(\epsilon^2)\). Applied to the same initial pair, \(b'=i\epsilon(3/5)e+O(\epsilon^2)\), \(r_b'=\epsilon^2(3/5)^2+O(\epsilon^3)\), and \(h'=O(\epsilon^2)\). Thus \(\mu_R^2=4\epsilon^2(3/5)^2+O(\epsilon^3)>0\) for sufficiently small nonzero \(\epsilon\). The rational time fixture (CGR.12) belongs to the leading flow; this first-jet argument is the stated finite-\(Z\) result.

R35's **exact** phase dispersion is nonlinear. On \(q_y=0\), its (35.7) yields \(\cos\omega=(1+\cos q_x)/2=1-q_x^2/4+q_x^4/48+O(q_x^6)\), while an ordinary massless linear Lorentz shell in that same phase chart would give \(\cos(q_x/\sqrt2)=1-q_x^2/4+q_x^4/96+O(q_x^6)\). The quartic mismatch excludes exact ordinary linear boosts for all finite source phases. A separately derived nonlinear boost remains logically possible.

There is **no selected rest gap** in R35/R36: R35.2 has \(Z(1,1)=I\), and its two exact phase roots both equal 1 at zero wave number. Adding an anti-dagger rest turn \(gJ\) to the leading generator would formally give \(\omega^2=k_u^2+k_v^2+g^2\), but \(g\) would be a new operation/rate, not a consequence of (CGR.4). [CCL-1](../native-common-cone-limit/THEOREM.tex) already has a separately supplied rest turn in its \(1+1\) model.

## 6. CGR-T5: conditional 3+1 Gram completion also fails local conservation

Suppose a **separately constructed faithful Hermitian refinement** of R36's plus-cut matching is available, with \(c=\langle a,b\rangle_{\mathbb C}\), \(\operatorname{Re}c=h\), and the same norms. Define
\[
G_{\mathbb C}=\begin{pmatrix}r_a&c\\c^*&r_b\end{pmatrix},\qquad
X^0=r_a+r_b,\quad X^1=r_a-r_b,\quad
X^2=2\operatorname{Re}c,\quad X^3=2\operatorname{Im}c.
\tag{CGR.14}
\]
Then
\[
\boxed{(X^0)^2-(X^1)^2-(X^2)^2-(X^3)^2
=4\det G_{\mathbb C}\geq0,\qquad
\mu_R^2=4\det G_{\mathbb C}+(X^3)^2.}
\tag{CGR.15}
\]
The standard congruence \(G_{\mathbb C}\mapsto S G_{\mathbb C}S^\dagger\) for \(S\in SL(2,\mathbb C)\) has a formal \(3+1\) Lorentz image. Here \(X^3\) is a missing **phase quadrature of a reading matrix**, not a derived third physical spatial dimension. For (CGR.12), \(a',b'\) remain complex-collinear, so \(\det G_{\mathbb C}=0\) while the real \(\mu_R^2\) rises: an omitted phase quadrature can look like a rest deficit.

The complex completion still cannot provide a universal **local** rest invariant. Superpose one allowed stationary mode \((e_1,0)\) with a leading mode starting \((0,e_2)\) at the same \(k,\tau_0\), where \(e_1\perp e_2\) are unit internal directions. At address zero, initially \(a=e_1,b=e_2,\rho=2\) and \(4\det G_{\mathbb C}=4\). Afterwards
\[
a=e_1+(12i/25)e_2,\quad
b=(3/5-16i/25)e_2,\quad
\rho=2,\quad
\boxed{4\det G_{\mathbb C}=1924/625\ne4.}
\tag{CGR.16}
\]
This is an admitted finite-mode leading field. When a complex Hilbert adapter is available, \(G_{\mathbb C}\) is the reduced channel Gram tensor of a **globally pure** pair-and-internal vector. Its positive determinant can reflect cut/internal entanglement: \(a=e_1,b=e_2\) gives determinant 1, while \(a=b=e_1\) gives zero. It is therefore not generally mixedness of the full source or particle mass.

## 7. Existing lineage and novelty boundary

- [IN1](../native-common-cone-limit/sources/IN1.md) already proves a formal \(3+1\) cut-complex reading-tensor determinant and calls rest mass a **reading**. [CCL-1](../native-common-cone-limit/THEOREM.tex) §2/§5 explicitly separates that density determinant from its free translation-generator dispersion \(\Omega^2=q^2+g^2\), and keeps physical calibration open. [PR1](../native-common-cone-limit/sources/PR1.md) has a separate \(1+1\) boost and supplied rest-turn rate; [PR2](../native-common-cone-limit/sources/PR2.md) gives its two-sheet reading. This note's distinct input is R36's actual retained sixteen-role source and **leading \(2+1\) equation plus transport counterexamples**.
- Positive symmetric \(2\times2\) matrices under \(SL(2,\mathbb R)\), Hermitian \(2\times2\) matrices under \(SL(2,\mathbb C)\), and their Lorentz cones are established mathematics. The Lorentz/Stokes optical analogy, including a mass-like determinant, has prior art: [Han, Kim and Noz](https://arxiv.org/abs/physics/9707016) and [Stenflo](https://arxiv.org/abs/1912.08614). No first-discovery or experimental claim is made for those correspondences.

## 8. Physical gates

**Retained mathematical result:** R36's selected leading finite-phase source has a massless \(2+1\) Clifford equation and a boost-covariant future current in normalized count coordinates. Its **finite** source has only a bounded leading approximation and nonlinear phase dispersion. Neither real nor conditional complex *local Gram determinant* is a general conserved rest mass.

A physical theory would need one source-to-apparatus map from count addresses to rods, ordered events to clocks, source observables to **independently measured** energy–momentum, and algebraic \(SL(2,\mathbb R)\) to moving observers. It must intertwine source evolution, detector readings and other sectors, and either survive the finite-step correction or predict it at a calibrated scale. A stable physical mass belongs to a separately constructed particle/translation-generator spectrum. Adjoining an imaginary overlap does not by itself derive \(3+1\) spacetime.

A sharp eventual falsifier is an independently calibrated source prediction of energy, momentum and inertial response across multiple preparations without fitting a fresh scale to each one. A genuinely new gravity effect further requires a conserved covariant coupling and a gravity-sensitive protocol with ordinary quantum, electromagnetic, geometric and process-memory contributions controlled. None follows from renaming (CGR.4).

The accompanying CG1 exact-rational certificate checks selected cone, rational Clifford/boost symbol covariance and leading-mode negative controls. The general Clifford covariance and finite-\(Z\) first-jet obstruction have written proofs here; a fixture does not establish physical observer access.
