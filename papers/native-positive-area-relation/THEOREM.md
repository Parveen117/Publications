# QG-H135 — A positive readout and its exact boundary-area relation on the balanced wave

9 December 2026. H134 finds a nonzero coordinate-current reading of the classical normal–normal square on H93's exact active null wave. A physical observation should not mistake a spatial relabelling of that current for a new signal. Here a finite integral, localized by an actual field-strength ratio, is positive on the same balanced wave and exactly insensitive to H87's spatial shift. Its two-normal commutator therefore vanishes even with a field-dependent ADM shift. Yet its single normal response is generically nonzero on the exact solution. On H93's selected classical trajectory, this active energy can be expressed **exactly against a changing boundary transverse area**, eliminating the coordinate time from the final relation. Passing a gauge square and eliminating a clock label are useful filters, not a construction of a full Dirac observable, native gravitational arrow, or quantum theory.

## 1. Source-selected relational window

Work in H86/H87's admitted reduced classical Einstein–Maxwell chart on the x-line. Let \(A>0\), \(u=\alpha'\), \(\pi\) be smooth source-free Maxwell data, with compact matter support for the integrals below, and \(e^2>0\). Define the spatial scalar and weight-one energy density

\[
r=\frac{u}{\sqrt A},\qquad
h=\frac{e^2\pi^2+e^{-2}u^2}{2\sqrt A}=\sqrt A\,q,
\qquad
\mathcal E_g=\int_{\mathbb R}g(r)h\,dx,
\tag{H135.1}
\]

for any fixed smooth bounded \(g\). A nonnegative \(g\), positive at a value reached by a nonzero source, supplies a nonnegative and sometimes strictly positive readout. The argument of \(g\) is a field-strength ratio, not a label attached to a frozen x-coordinate. The selection is relative to the **reduced x-diffeomorphism**; no claim of invariance under arbitrary four-dimensional frame changes or a general Maxwell gauge/dressing prescription is made.

## 2. H135-T1: exact spatial and normal-square response

For every compactly supported smooth x-shift \(\xi\), the H87 rules give \(\delta_\xi u=(\xi u)'\), \(\delta_\xi\pi=(\xi\pi)'\), and \(\delta_\xi\sqrt A=(\xi\sqrt A)'\). Hence

\[
\delta_\xi r=\xi r',\qquad
\delta_\xi h=(\xi h)',\qquad
\boxed{\delta_\xi\mathcal E_g
=\int_{\mathbb R}(\xi g(r)h)'dx=0.}
\tag{H135.2}
\]

This is an active, finite integrated readout with no fixed spatial anchor. Under H87's coupled classical normal generators \(\delta_NF=\{F,H_0[N]\}\), H87.13 yields the exact functional statement

\[
\boxed{[\delta_N,\delta_M]\mathcal E_g
=-\{\mathcal E_g,D_0[\beta(A)]\}=0,\qquad
\beta(A)=\frac{NM'-MN'}{A}.}
\tag{H135.3}
\]

**Proof.** Jacobi converts the two normal actions to minus the H87.13 diffeomorphism generator. Its smearing depends on the metric, but \(\mathcal E_g\) involves only configuration \(A\) and Maxwell \((\alpha,\pi)\), with no momentum conjugate to \(A\). Therefore \(\{\mathcal E_g,A(x)\}=0\) and \(\{\mathcal E_g,\beta(A)(x)\}=0\). The possible field-dependent-smearing extra term vanishes exactly, without imposing constraints. The remaining fixed-smearing action vanishes by (H135.2). \(\square\)

This is a theorem in the selected reduced classical chart, including the stated compact-boundary assumption. It does not promote every invariant of a spatial shift to a full spacetime or quantum observable.

## 3. H135-T2: an explicit balanced source is positive and normal-sensitive

Take H93's nonzero smooth compact null-wave datum with \(\sigma=-1\), \(A=N=B=1\) initially, \(\pi_0=-u_0/e^2\), and \(P(x)=P_0-(2e^2)^{-1}\int_{-\infty}^x u_0^2\). It has \(s_-=e^2\pi_0+u_0=0\), while \(h_0=u_0^2/e^2\). For \(g=1\),

\[
\boxed{\mathcal E_1(0)=\frac1{e^2}\int u_0^2dx>0,
\qquad [\delta_N,\delta_M]\mathcal E_1=0.}
\tag{H135.4}
\]

The energy is not frozen by its vanishing square. Along H93's **exact** classical development in its displayed \(t,x\) gauge, \(N(0)=1\), \(\dot u(0)=-u_0'\), and H93.10 gives \(\dot A(0)=\Gamma_0=\kappa_gP-u_0^2/(e^2P)\). Differentiating \(h=u^2/(e^2\sqrt A)\) on the preserved null branch, integrating the compact advection term, gives

\[
\boxed{\left.\frac{d\mathcal E_1}{dt}\right|_{t=0}
=-\frac1{2e^2}\int_{\mathbb R}u_0^2
\left(\kappa_gP-\frac{u_0^2}{e^2P}\right)dx.}
\tag{H135.5}
\]

Choose \(P_0\) sufficiently large that \(P_{\min}>0\) and \(\kappa_gP_{\min}^2>\|u_0\|_\infty^2/e^2\). Then \(\Gamma_0>0\) wherever the wave is present, so (H135.5) is strictly negative. Such \(P_0\) also satisfies H93's existence condition. Thus the same datum has **zero chiral defect, positive relational energy, zero classical two-normal commutator, and nonzero single-normal change**. The latter is a concrete failure of \(\{\mathcal E_1,H_0[N]\}=0\) for all \(N\), so \(\mathcal E_1\) is not a full Dirac observable.

## 4. H135-T3: finite source energy as a relation to moving boundary area

H93.2–4 give more than the initial derivative. Write \(P(x)\) for H93.1's smooth positive initial momentum profile. Substituting \(W'(U)=-\sqrt2\kappa_gP(-\sqrt2U)\) into H93.4, with \(U=(t-x)/\sqrt2\), \(V=(t+x)/\sqrt2\), yields **exactly** on the positive short-time slab

\[
u(t,x)=u_0(x-t),\quad
B(t,x)=1-\kappa_g\int_{x-t}^{x+t}P(z)\,dz,\quad
A(t,x)=\frac{P(x+t)}{P(x-t)\sqrt{B(t,x)}}.
\tag{H135.6}
\]

The y/z translation symmetry permits a fixed unit-period torus identification of the transverse directions. In those coordinates the far-left transverse area factor is \(b=B_-(t)=1-2\kappa_gP_0t\). Define the signed boundary-area difference \(\Delta(b)=(1-b)/(\kappa_gP_0)\), which equals \(2t\) in this **selected** H93 chart. The finite matter energy has the exact relational graph

\[
\boxed{\mathcal E_1(b)=\frac1{e^2}\int_{\mathbb R}u_0(a)^2
\sqrt{\frac{P(a)}{P(a+\Delta(b))}}
\left[1-\kappa_g\int_a^{a+\Delta(b)}P(z)\,dz\right]^{1/4}da.}
\tag{H135.7}
\]

**Proof.** On the null branch \(h=u^2/(e^2\sqrt A)\). Substitute (H135.6) in \(\mathcal E_1=\int hdx\), change variable \(a=x-t\), and replace \(2t\) by the measured boundary-area difference \(\Delta(b)\). Compact support of \(u_0\) and H93's uniform positive slab justify the finite integral. Differentiating at \(b=1\) and using \(P'=-u_0^2/(2e^2)\) reproduces (H135.5) after \(db/dt=-2\kappa_gP_0\); this independently checks the orientation and fractional power. \(\square\)

No time coordinate appears in (H135.7): it relates two changing classical readings on one known family. The derivation **uses** H93's chosen time gauge, asymptotic boundary normalization, initial profile and fixed torus coordinates; the formula is not invariant under arbitrary refoliations merely because the parameter was eliminated. The boundary metric value is a candidate reference, not an established universal native clock or full four-dimensional observable.

## 5. What this tells the native measurement programme

H134's coordinate current detects the spatial shift created by swapping two normal deformations. H135's field-windowed energy treats that shift as a relabelling and retains positive nonempty source activity; its finite graph against transverse boundary area makes the changing reference explicit. The results are consistent because a coordinate density and an integrated spatial invariant answer different questions. A native clock-free measurement construction needs a source-selected gravitational event lift, a rule identifying gauge-equivalent routes, and a readout invariant under the **individual** physical gauge moves or a fully specified relational completion. Zero commutator of two normal moves and one selected relational graph alone do not supply those missing rules. H70/H108's quantum operator obstructions and H131's transverse observer blindness remain open. [Source and review map](SOURCE_MAP.md).
