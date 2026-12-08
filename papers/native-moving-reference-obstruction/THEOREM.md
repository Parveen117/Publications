# QG-H116 — An evolving normal-rate reference reopens the first H–H bracket

8 December 2026. H113–H115 use an external nonzero reference normal rate \(\gamma_0\) held fixed while taking Poisson brackets. A natural relational move is to replace it by the instantaneous spatially invariant mean of the metric normal rate. That move changes the generator: the mean has a nonzero normal response. Here the additional first-order bracket is calculated exactly and shown nonzero on a smooth constraint-satisfying family. The result identifies the **moving-reference connection** missing from the fixed-branch trial; it rules out this naive promotion, not every possible dynamical reference or quantum completion.

## 1. H116-T1: a spatially invariant, dynamically moving label

On H104's positive metric circle let \(\Gamma=\{A,H_0[1]\}\) be H112's weight-two normal metric rate. The scalar \(q=\Gamma/A\) and proper-length density \(\sqrt A\) define
\[
\boxed{g[A,\Gamma]
=\frac{\int_0^{2\pi}\Gamma/\sqrt A\,dx}
       {\int_0^{2\pi}\sqrt A\,dx}
=\frac{\int\sqrt A\,q\,dx}{\int\sqrt A\,dx}.}       \tag{H116.1}
\]
Under the admitted orientation-preserving x-diffeomorphisms \(g\) is a scalar invariant. At flat \(A=B=1\), it equals \(\langle\gamma\rangle\), where \(\gamma=\Gamma|_{\rm flat}\). H115.3 gives its normal response **without imposing a constraint**:
\[
\boxed{\delta_Ng\big|_{A=B=1}
=\left\langle N\left(q_0+\kappa_g\mathcal H_0
-\frac{g\gamma}{2}\right)\right\rangle,\qquad
q_0=2\kappa_g^2P^2.}                               \tag{H116.2}
\]
The \(2N''\) integrates to zero, and the \(-g\gamma/2\) is the variation of the proper-length denominator. In particular, even when \(\mathcal H_0=0\), the mean rate is generally not preserved by arbitrary lapse evolutions.

## 2. H116-T2: explicit moving-label contribution to the cross bracket

Take H114.9 and **replace every occurrence** of its external \(\gamma_0\) in \(b=-2/(3\gamma_0)\), \(c_{\rm tr}=2/(3\gamma_0)\), and \(T_3=A(\Gamma/A-\gamma_0)^3/(24\gamma_0)\) by the functional \(g[A,\Gamma]\). Call the resulting formal generator \(H_a^{\rm dyn}\). At a flat point with \(g=\langle\gamma\rangle\), \(W_{\rm tr}=0\), and the derivative of its correction density with respect to the moving reference is
\[
\boxed{J_g(x)
=\frac{2}{3g^2}L[\gamma](x)
-\frac{(\gamma(x)-g)^2(\gamma(x)+2g)}{24g^2},\qquad
L[z]=\frac{z''+z-\langle z\rangle}{2}.}             \tag{H116.3}
\]
The transverse coefficient has no additional term *at the marked slice* because it multiplies \(W_{\rm tr}=0\). The difference from the held-fixed calculation is therefore
\[
\boxed{\{H_a^{\rm dyn}[N],H_a^{\rm dyn}[M]\}
-\{H_a^{\rm fixed}[N],H_a^{\rm fixed}[M]\}
=-a\,\mathcal E_g(N,M)+O(a^2),}                    \tag{H116.4}
\]
\[
\boxed{\mathcal E_g(N,M)
=\delta_Ng\int M J_g\,dx-\delta_Mg\int N J_g\,dx.} \tag{H116.5}
\]
The two expressions are compared at the same phase-space datum, with the fixed external label set numerically equal to \(g\) at that point. Equation (H116.5) is an antisymmetric rank-two global response. It is missed if \(g=\langle\gamma\rangle\) is substituted **after** evaluating fixed-label brackets.

**Proof.** At \(A=1\), H112 gives \(W_1=L[\gamma]\). Differentiating \(b(g)W_1+T_3(g)\) at fixed canonical fields gives (H116.3): \(b'(g)=2/(3g^2)\), while \(\partial_g[(\gamma-g)^3/(24g)]=-(\gamma-g)^2(\gamma+2g)/(24g^2)\). The \(g\)-dependence in the first-order Poisson cross terms contributes \(\delta_Ng\,J_g\) and its \(N\leftrightarrow M\) partner; the bracket convention produces the minus sign in (H116.4). \(\square\)

## 3. H116-T3: a constraint-satisfying Fourier counterexample

Use H113.1 with constant \(P_*>0\), \(u=0\), \(\gamma=g+\epsilon\cos(mx)\), integer \(m\ge2\), \(g\ne0\), and \(\gamma<\kappa_gP_*\) so that the electric momentum is positive. This datum satisfies the reduced classical \(H_0=D_0=\mathrm{Gauss}=0\). Let \(N=1,M=\cos(mx)\), \(q_0=2\kappa_g^2P_*^2\), \(V_0=q_0-g^2/2\). Direct evaluation of (H116.2)–(H116.5) is **exact in \(\epsilon\)**:
\[
\boxed{\mathcal E_g(1,\cos mx)
=\frac{\pi\epsilon(1-m^2)V_0}{3g^2}
-\frac{\pi\epsilon^3 V_0}{32g^2}
-\frac{\pi\epsilon^3}{32}.}                        \tag{H116.6}
\]
The first term is nonzero for generic \(V_0\) and \(\epsilon\). For example \(\kappa_g=0.1,P_*=2,g=0.1,\epsilon=0.02,m=2\) has positive electric energy, \(q_0=0.08,V_0=0.075\), and
\[
\boxed{\mathcal E_g=-0.4712455739228579,\qquad
\text{new first-order H–H defect}=+0.4712455739228579\,a.} \tag{H116.7}
\]
A 2048-point independent spectral evaluation agrees with (H116.6) to the shown digits. An \(O(a)\) adjustment of the electric momentum to satisfy the corrected trial constraint changes this first-order defect only at \(O(a^2)\); the counterexample persists perturbatively.

**Proof.** On this datum \(\delta_1g=V_0\) and \(\delta_{\cos mx}g=-g\epsilon/4\). Insert \(\gamma-g=\epsilon\cos(mx)\) into (H116.3). Circle averages of \(\cos^2,\cos^3,\cos^4\) are \(1/2,0,3/8\), yielding (H116.6). \(\square\)

## 4. Boundary and next construction

The only way \(g\) can be unchanged under **every** smooth normal lapse at a flat constrained point is \(q_0-g\gamma/2=0\) pointwise. For constant \(P_*\), nonzero \(g\) and nonconstant \(\gamma\), this condition fails. Thus the fixed-reference leaf used in H115 is not a dynamically preserved gauge slice on the smooth H113 family.

One may keep \(\gamma_0\) as an external branch parameter, but that choice alone does not make its reference leaf invariant. A viable moving-reference theory must derive a compensating connection or canonical clock/reference sector whose \(H\)–\(H\) response cancels (H116.5) while also respecting \(D\)–\(H\), positivity, full nonflat geometry and quantum ordering. The present calculation does **not** provide such an action, a unique correction, a physical quantum state or full quantum gravity. [Source and verification map](SOURCE_MAP.md).
