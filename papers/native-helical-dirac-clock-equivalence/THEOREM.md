# QG-H237 — Dirac group averaging and the clock-conditioned spin spectrum

The helical Einstein–Maxwell sector has an exact spectral realization of its ordered scalar constraint. Averaging its unitary group picks out the same nonzero-longitudinal-momentum clock theory as H234, with a specific momentum measure. Both signs occur. The physical spatial-circle holonomy at a chosen area clock then has full unit-circle spectrum, a continuous phase distribution and an explicit countable ambiguity in radius.

## 1. A self-adjoint constraint before and after the compact shift reduction

Use H233's nonzero integer winding \(k\), fixed marked spatial circle and symmetry-preserving multipliers. Keep H234's scaled constraint, ordering, noncompact coordinates \(X=\log A\), \(u=\log\rho\), and \(\eta=\hbar/(2\pi)>0\). In the kinematic space with Lebesgue measure \(dX\,du\) the formal expression is
\[
 C'_{\rm diff}=\tfrac12 p_X^2-p_Xp_u+B(u),\qquad
 p_X=-i\eta\partial_X,\quad p_u=-i\eta\partial_u .
\]
The internal Hilbert space \(\mathcal K=\bigoplus_{n\ge0}L^2(\mathbb H^2;\operatorname{Sym}^n\mathbb C^2)\) carries the Friedrichs shape–Maxwell operators \(B_n(u)\) of H234.3, including the shape-dependent oscillator zero-point energy and the positive \(k^2e^{2u}\sinh^2r/(2\kappa^2)\) potential. Use \(\mathcal F_X\) with forward kernel \((2\pi\eta)^{-1/2}e^{-i\lambda X/\eta}\) so that \(p_X\) acts by \(\lambda\). Fix a reference \(u_0\) and use H234's unitary propagator on each block, for every \(\lambda\ne0\),
\[
 i\eta\partial_u U_\lambda(u,u_0)
     =-[\lambda/2+B(u)/\lambda]U_\lambda(u,u_0).                   \tag{1}
\]
Its common form domains, local strong propagation for operator-domain data and strong parameter continuity away from zero are specified in H234. The same construction applies on the whole number block before rotation averaging because each form is rotation invariant. Continuity on the Hilbert direct sum follows by finite-block approximation and unitarity. Hence \((Vf)(\lambda,u)=U_\lambda(u,u_0)f(\lambda,u)\) defines a measurable unitary on \(L^2(d\lambda\,du;\mathcal K)\). Values on the null set \(\lambda=0\) do not enter this unitary.

Let \(\mathcal F_u\) use the same normalization and frequency variable \(\nu\). Define the unitary spectral coordinates \(\mathcal T=\mathcal F_u V^\dagger\mathcal F_X\). The self-adjoint realization used here is
\[
 \widehat C=\mathcal T^\dagger M_{-\lambda\nu}\mathcal T,\qquad
 D(\widehat C)=\{f:\lambda\nu\,\mathcal T f\in L^2\}.             \tag{2}
\]
The real multiplication operator has its maximal self-adjoint domain. The inverse transforms of compact, smooth tensor tests in \((\lambda,\nu)\), away from \(\lambda=0\) and with values in a dense finite-block subspace, are an operator core. This follows by cutting off both variables including a shrinking neighborhood of zero and using density on bounded sets for the graph norm of multiplication. This transported core can have spatial tails.

There is also agreement with the stated **local differential expression** on ordinary tests. Take finite sums of functions compact smooth in \((X,u)\) times compact smooth finite-block shape sections. After \(X\)-Fourier transform put \(g=\mathcal F_X f\). For a.e. \(\lambda\ne0\) each slice is in \(D(B_n(u))\), with \(B_n(u)g(u)\) continuous in \(u\). Equation (1) and the derivative formula for its adjoint, or pairing against strong solutions on these domains, give
\[
 i\eta\lambda\partial_u\big(U_\lambda(u,u_0)^\dagger g\big)=
 U_\lambda(u,u_0)^\dagger
   [i\eta\lambda\partial_u g+(\lambda^2/2+B(u))g].                \tag{3}
\]
The right side is globally square-integrable, including near \(\lambda=0\), by the compact clock support and rapid decay in \(\lambda\) of the original compact tests. Plancherel now puts these tests in (2), with \(\widehat C f=C'_{\rm diff} f\). Equation (2) specifies a realization; this argument does not establish essential self-adjointness on every smaller proposed differential test space.

The normalized Haar projection \(P_0\) on the simultaneous transverse rotations commutes with (1), hence strongly reduces (2). In the scalar charge convention \(\mathcal K_0=P_0\mathcal K\) consists of the invariant even-number sectors of H234. The integer winding changes the parametrization of the compact group without changing its normalized Haar projection. The Maxwell Gauss density already vanishes in the chosen representative. In what follows work on this compact-constraint subspace. Nonzero gauge charge, nonperiodic boundary conditions and non-helical local smearings require other constructions.

## 2. The spectral fiber and its physical inner product

Except at \(\lambda=0\), put \(E=-\lambda\nu\). The change of variables
\[
 F(\lambda,\nu)\longmapsto F(\lambda,-E/\lambda)
 \quad\hbox{on}\quad
 L^2\!\left(dE;L^2\!\left(\mathbb R^*,\frac{d\lambda}{|\lambda|};
                                  \mathcal K_0\right)\right)        \tag{4}
\]
is unitary from the spectral-coordinate space with measure \(d\lambda\,d\nu\). Under (4) the constraint is multiplication by \(E\). Thus its spectrum is the whole real line, purely absolutely continuous, and its Hilbert-space kernel is zero. A state with constraint value zero is instead obtained by group averaging on tests on which evaluation in the spectral variable makes sense.

Specifically take transformed tests \(F=\mathcal T f\) supported in \(a\le|\lambda|\le b\), \(|\nu|\le R\) for some \(0<a<b\), \(R<\infty\), such that \(F\in L^2(d\lambda;H^m(d\nu;\mathcal K_0))\) for every integer \(m\ge0\). The union is dense and stable under the group multipliers \(e^{-it(-\lambda\nu)/\eta}\). For these tests, using the inner product conjugate-linear in its first argument, define
\[
 \mathfrak R(f)[h]=\int_{\mathbb R}\frac{dt}{2\pi\eta}
               \langle f,e^{-it\widehat C/\eta}h\rangle .
\]
For large \(|t|\), integration by parts twice in \(\nu\) bounds the group matrix coefficient by \(C(1+|t|)^{-2}\), using \(|\lambda|\ge a\), the bounded supports and Cauchy–Schwarz for each derivative product. Sobolev traces give \(F(\lambda,0)\) a.e. and in \(L^2(d\lambda)\). Fourier inversion in \(E\) gives the exact average
\[
 \boxed{\quad\mathfrak R(f)[h]=
  \int_{\lambda\ne0}\frac{d\lambda}{|\lambda|}
           \langle F(\lambda,0),(\mathcal T h)(\lambda,0)\rangle .\quad} \tag{5}
\]
For example, the energy density obtained by integrating the fiber inner products in (4) is continuous on these tests by the one-dimensional Sobolev bounds. Its value at zero is (5). This justifies the formula without extending \(\delta(\lambda\nu)\) across a singular intersection. All compactly \(\lambda\)-supported \(L^2\) data away from zero arise as traces by multiplication by a compact smooth function of \(\nu\) equal to one at zero. Quotienting null vectors and completing gives
\[
 \mathcal H_{\rm phys}=L^2\!\left(\mathbb R^*,d\lambda/|\lambda|;\mathcal K_0\right).
                                                                    \tag{6}
\]
Changing \(u_0\) transports the data unitarily by (1), and does not change the norm. Taking the Haar projection inside or before (5) gives the same result. The invariant matter vacuum block \(n=0\) remains in this Hilbert space, with its nonzero potential in \(B_0\).

For separated tests with trace \(v(\lambda)=F(\lambda,0)\), the solution distribution of (5), in mixed \((\lambda,u)\) variables, is represented by
\[
 (2\pi\eta)^{-1/2} U_\lambda(u,u_0)\,v(\lambda)/|\lambda| .       \tag{7}
\]
This coefficient follows by inverse Fourier transform of \(\delta(\nu)v(\lambda)/|\lambda|\). As abstract Hilbert identifications, (6) maps unitarily to H234's unweighted clock data by \(v\mapsto v/\sqrt{|\lambda|}\), or to its absolute-flux data of weight \(2|\lambda|d\lambda\) by \(v\mapsto v/(\sqrt2|\lambda|)\). Subsequent propagation is exactly \(U_\lambda\) for both. The flux identification differs from (7) by the single overall constant \(\sqrt{\pi\eta}\), fixed by the averaging and Fourier conventions. The oriented flux in H234 is positive on \(\lambda<0\); the opposite branch reverses its sign. Group averaging keeps both branches as an orthogonal sum and uses a positive norm on each. Restricting to the positive-generator \(\lambda<0\) branch is an additional choice. Arbitrary completed states are defined in the norm (6); equation (7) need not define an ordinary distribution on every larger, unspecified set of test functions.

## 3. The longitudinal threshold

In the chosen kinematic measure \(p_X\) has continuous spectrum, with no point subspace at zero. The completion (6) contains packets arbitrarily near the threshold whenever their stated norm is finite. It contains no additional zero-longitudinal-momentum atom. Raw test functions crossing \((\lambda,\nu)=(0,0)\) are a genuine extension issue. In the trivialized representation take \(F=e^{-(\lambda^2+\nu^2)/2}v_0\) for fixed nonzero \(v_0\in\mathcal K_0\). Its group autocorrelation is \(\pi\|v_0\|^2/\sqrt{1+t^2/(4\eta^2)}\); the time integral diverges logarithmically. Adding such tests to (5) without a threshold prescription fails.

In the original differential variables a regular zero-momentum solution would require \(B_n(u)v(u)=0\). H234.4 gives \(B_n(u)\ge\eta^2/8\), so the only form-domain solution is zero. A slightly stronger local statement holds on any finite number block and compact clock interval for finite sums \(\sum_{j=0}^m\delta^{(j)}(\lambda)v_j(u)\), where the \(v_j\) are distributions in \(u\) with values in H234's form domain \(\mathcal V_n\). The highest derivative coefficient of the constraint is \(B_n(u)v_m\), because each explicit factor of \(\lambda\) lowers the delta derivative order. As a form map \(\mathcal V_n\to\mathcal V_n^*\), \(B_n(u)\) is coercive with locally uniform constants: its positive kinetic and strictly positive local weight control the defining \(\mathcal V_n\) norm, with the spectral lower bound controlling \(L^2\). Its smooth bounded inverse between the dual and the form space on compact clock intervals therefore also acts on these vector-valued distributions. Hence \(v_m=0\) and induction removes all lower coefficients. This does not classify unrestricted shape distributions, singular modifications of the test space, or a compactification of \(X\). The winding parameter \(k\ne0\), matter occupation \(n=0\) and longitudinal momentum \(\lambda=0\) are distinct.

## 4. The spatial spin loop commutes strongly with the Dirac constraint

Let \(M_W\) multiply by H235's spatial holonomy
\[
 W(r)=\exp[-2\pi i k(\cosh r-1)] .
\]
For a specified area clock \(s\), define the kinematic operator in mixed coordinates at time label \(u\) by
\[
 (\mathcal O_s f)(\lambda,u)=U_\lambda(u,s)M_W U_\lambda(s,u)f(\lambda,u).
                                                                    \tag{8}
\]
It is unitary. In the spectral representation (2) it acts by \(U_\lambda(u_0,s)M_W U_\lambda(s,u_0)\), which is independent of \(\nu\) and leaves \(\lambda\) fixed. Thus (8) and its adjoint preserve the constraint domain and commute with **every spectral projection** of \(\widehat C\), as well as with the rotation constraint. They preserve the tests of (5) and descend to the same clock-conditioned unitary on the physical space. Its real and imaginary parts are bounded self-adjoint Dirac readouts. More generally the same dressing works for any bounded rotation-invariant internal observable.

At the reading \(s\), undo this unitary clock transport. In each allowed number block, H234's equivariant radial functions have measure \(2\pi\sinh r\,dr\) and values in \(\operatorname{Sym}^n\mathbb C^2\). Put \(y=\cosh r-1\), so that the measure becomes \(2\pi\,dy\), and resolve \(|k|y=j+t\), integer \(j\ge0, 0\le t<1\). The holonomy then multiplies by \(e^{-2\pi i\operatorname{sgn}(k)t}\). In particular its full physical spectrum is the unit circle, purely absolutely continuous with respect to Haar measure and with countable infinite multiplicity. There are no normalizable states of exact single phase. More explicitly, for normalized group-averaged data transported to the chosen clock as radial profiles \(f_{\lambda,n}(r)\), the phase density with respect to \(dt\) is
\[
 \frac{2\pi}{|k|}\sum_{n\ {\rm even}}\sum_{j=0}^\infty
 \int\frac{d\lambda}{|\lambda|}
 \left\|f_{\lambda,n}\!\left(\operatorname{arcosh}
                     [1+(j+t)/|k|]\right)\right\|^2 .              \tag{9}
\]
Tonelli's theorem and the change of variables give normalization exactly. A phase outcome can combine arbitrarily many distinct shape radii. H235's classical phase at a point is recovered by concentration of appropriate packets, not by a normalizable radius delta vector.

The spectral coordinate change removes the time-dependent generator from the constraint for this deparametrizable sector, using its exact interacting propagator. It supplies no scattering limits as \(u\to\pm\infty\), and does not replace \(B(u)\) by a free Hamiltonian in the physical dynamics. The kinematic measure, the particular positive lapse rescaling in H234 and the Laplace–Beltrami/oscillator ordering enter the result. Equivalence to a differently rescaled or ordered quantum constraint, arbitrary spatial lapse/shift operators, and native derivation of the Einstein–Maxwell action remain open.

[Sources and exact controls](SOURCE_MAP.md)
