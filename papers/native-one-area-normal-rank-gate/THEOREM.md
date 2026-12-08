# QG-H136 — One moving boundary area cannot clock every interior normal deformation

9 December 2026. H135 gives an exact energy-versus-boundary-area graph along one selected Einstein–Maxwell null-wave chart. This note tests whether that graph survives a different interior lapse with **the same boundary lapse**. It does not: at one and the same physical initial constraint datum, two smooth positive lapse choices produce identical first variation of the far-left transverse area but different first variations of the positive Maxwell energy. Thus the energy differential is not a function of that single area differential on the normal-deformation directions. This is a precise observer-rank obstruction in a classical chart, not a no-go for all relational constructions or a quantum-gravity law.

## 1. Common nonempty balanced datum

Take H93's exact source-free \(\sigma=-1\) null-wave initial slice on the x-line:

\[
A=B=1,\quad u_0=\alpha_0'\not\equiv0,\quad
\pi_0=-u_0/e^2,\quad
P(x)=P_0-\frac1{2e^2}\int_{-\infty}^x u_0(s)^2ds>0,
\quad R=\frac P4+\frac{u_0^2}{4\kappa_g e^2P}.
\tag{H136.1}
\]

Here \(\alpha_0\in C_c^\infty(\mathbb R)\), \(e^2,\kappa_g>0\), the coupled initial Hamiltonian/momentum/Gauss constraints vanish, and the exactly developed spacetime has nonzero Maxwell stress where \(u_0\ne0\). Compactify the y/z translation directions with fixed unit periods if a transverse area interpretation is desired. Let \(b=B_-\) be their far-left area factor and \(\mathcal E=\int h_{\rm EM}dx\) the positive x-diffeomorphism-invariant matter energy of H135 with \(g=1\). At this datum \(b=1\), \(\mathcal E=\int u_0^2/e^2>0\).

Choose \(P_0\) large enough that \(\kappa_gP_{\min}^2>\|u_0\|_\infty^2/e^2\). Define

\[
\Gamma_0(x)=\kappa_gP(x)-\frac{u_0(x)^2}{e^2P(x)}>0
\quad\hbox{where }u_0(x)\ne0.
\tag{H136.2}
\]

## 2. H136-T1: exact first-variation rank witness

For a smooth lapse \(N\) equal to one outside a compact interval, H87.7 and H119.8 give at (H136.1)

\[
\delta_Nu=(-Nu_0)',\quad
\delta_NA=N\Gamma_0,\quad
\delta_NB=-2\kappa_gNP.
\tag{H136.3}
\]

Consequently, with the compact matter support and \(h_{\rm EM}=u_0^2/(e^2\sqrt A)\) on the preserved null branch,

\[
\boxed{\delta_N\mathcal E
=-\frac1{e^2}\int_{\mathbb R}N'u_0^2dx
-\frac1{2e^2}\int_{\mathbb R}N\Gamma_0u_0^2dx,
\qquad
\delta_N b=-2\kappa_gP_0.}
\tag{H136.4}
\]

**Proof.** Differentiate \(\mathcal E=\int u^2/(e^2\sqrt A)dx\) using (H136.3). The \(u\) term is \(-2\int u_0(Nu_0)'/e^2=-\int N'u_0^2/e^2\) after integration by parts; the metric term is the second integral. On the far-left homogeneous end, \(u_0=0\), \(P=P_0\), and \(N=1\), so the limit of \(\delta_NB\) is the stated area variation. \(\square\)

Let \(f\in C_c^\infty(\mathbb R)\) equal one on a neighborhood of \(\operatorname{supp}u_0\) and set \(N_\epsilon=1+\epsilon f\), with \(|\epsilon|\) small enough for positivity. Since \(f'u_0^2=0\), (H136.4) gives the **same boundary-area rate** but a strictly different active-energy rate:

\[
\boxed{\delta_{N_\epsilon}b=\delta_1b=-2\kappa_gP_0,
\qquad
\delta_{N_\epsilon}\mathcal E-\delta_1\mathcal E
=-\frac{\epsilon}{2e^2}\int_{\mathbb R}\Gamma_0u_0^2dx\ne0
\quad(\epsilon\ne0).}
\tag{H136.5}
\]

Both lapse choices are generated from the **same** constraint datum, have identical far-left normalization, and preserve the selected transverse symmetry. The difference is an interior normal-deformation direction in the kernel of \(db\) but outside the kernel of \(d\mathcal E\).

## 3. H136-T2: failure of one-area completion on the full normal orbit

Suppose a single-valued differentiable function \(F\), depending only on \(b\) and fixed initial constants, could reproduce \(\mathcal E=F(b)\) for every admissible nearby lapse deformation of this same datum. Its first variation would obey \(\delta_N\mathcal E=F'(1)\delta_N b\) for every \(N\). Equation (H136.5) contradicts this requirement. More quantitatively, the two initial relational slopes differ by

\[
\boxed{\left.\frac{d\mathcal E}{db}\right|_{N_\epsilon}
-\left.\frac{d\mathcal E}{db}\right|_{N=1}
=\frac{\epsilon}{4\kappa_g e^2P_0}
\int_{\mathbb R}\Gamma_0u_0^2dx\ne0.}
\tag{H136.6}
\]

Thus H135.7 remains an **exact selected-gauge trajectory graph**, but cannot be promoted to a universal Dirac readout by removing its explicit coordinate-time parameter. Its failure is visible already in the first normal response, with no limiting continuum extrapolation or quantum assumption. The statement concerns \(\mathcal E\) as defined here; a different, properly dressed observable may exist and needs its own construction.

## 4. Native consequence and next test

One boundary relation cannot distinguish an interior lapse profile in its own response kernel. In H127/T24 terms, an event-history or higher observation-point catalogue must keep enough **independent** source/geometry relations to separate relevant normal directions before claiming path-equivalent physical readings. H129's two longitudinal characteristics still miss H131's transverse area, and H136 shows that even adding **one** boundary transverse area does not finish the refoliation problem for this active energy. A complete clock-free native arrow system would have to supply its own source-selected field/reference transport and an event readout that passes individual-gauge, finite-square, boundary and quantum operator tests. This paper proves an exact classical rank obstruction to a specific one-area completion; it does not specify the missing universal reference family or solve quantum gravity. [Source and review map](SOURCE_MAP.md).
