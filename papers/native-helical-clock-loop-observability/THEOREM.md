# H240. What a wrapped spin loop can determine on the evolving helical quantum geometry

At one area-clock value, the loop H235 assigns the same phase to infinitely many shape radii. In the physical zero-Maxwell-occupation sector, coherent products of this very same loop at nearby clock readings determine every normal quantum state of the radial geometry. A nonzero residual parity symmetry shows exactly where the proof ceases to apply to excited matter. This addresses a faithfulness question from Information Invariance on a specified, quantized Einstein–Maxwell sector.

## 1. A single event admits indistinguishable normalizable states

Fix one \(k\in\mathbb Z\setminus\{0\}\), one nonzero clock momentum \(\lambda\), the scalar compact-gauge constraint and one occupation block as in H234. In occupation zero the physical instantaneous space is scalar \(L^2((0,\infty),dy)\), after a constant normalization, with
\[
 y=\cosh r-1,\quad a(y)=y(y+2),\quad
 W=M_{e^{-2\pi i k y}},\qquad
 H(s)=\frac{\eta^2}{2\lambda}\partial_y(a\partial_y)+V_s(y),\quad
 \eta=\frac{\hbar}{2\pi}.
\]
Here \(s=\log\rho\) is the area clock, \(V_s\) includes H234's real smooth multiplication terms and \(H(s)=-\lambda/2-B(s)/\lambda\). The radial measure is flat in \(y\), since \(dy=\sinh r\,dr\). Use H234's self-adjoint radial realization and its propagator \(U(t,s)\). Smooth functions supported in a compact interior annulus belong to its operator domain; we will only require differential estimates on such tests. No assertion about their being an operator core at the singular endpoint is needed.

Let \(g(y)\) be a normalized smooth packet supported in an interior interval shorter than \(1/|k|\). The translated packets \(g_j(y)=g(y-j/|k|)\) for integers \(j\ge0\) are orthogonal and have exactly the same distribution for every bounded function of \(W\) at that clock. Their mean \(a(y)\) differs from that of \(g\) by \(2h(1+\langle y\rangle_g)+h^2\), where \(h=j/|k|\). The ambiguity occurs for normalized vectors, independently of generalized phase eigenstates.

## 2. Two nearby readings unwrap the radius through a controlled product

For a nonempty open clock interval \(I\) let \(\mathcal A_I\) be the **von Neumann algebra** generated on solution data by \(W_t=U(t,s_0)^*WU(t,s_0)\), \(t\in I\), and their adjoints. This includes finite ordered products and their bounded strong-operator limits. Information here means the expectation values of coherent ordered words, including both quadratures. One-time marginal probabilities alone have a different meaning.

Work first in data coordinates at an interior clock \(s\), so \(W_s=W\). For small positive or negative \(t\) with \(s+t\in I\), put
\[
 F_s(t)=W^* W_{s+t}\, W W_{s+t}^*,\qquad F_s(0)=I .
\]
On each smooth compact interior test its norm derivative is
\[
 F_s'(0)=\frac{i}{\eta}(W^*H(s)W+WH(s)W^*-2H(s))
       =\frac{i}{\eta}M_{d(y)},\qquad
 d(y)=-\frac{\hbar^2 k^2}{\lambda}\,a(y).
\]
The derivative of a transported multiplier at \(s\) is \(i[H(s),W]/\eta\) on these tests; the last identity is H235's symmetric phase-response sum. In particular the imaginary, linear-in-\(t\) response of this four-factor product already separates any two of the packets in section 1. The difference is the stated difference of their \(\langle a\rangle\)'s times \(-\hbar^2 k^2/(\eta\lambda)\).

For every real \(T\) the strong limit is
\[
 \lim_{m\to\infty} F_s(T/m)^m=\exp(iT M_d/\eta).
\]
For clarity, this product assertion and the analogous one used below can be obtained directly on a dense set. On smooth functions supported away from both endpoints, \(U(s+t,s)f=f-itH(s)f/\eta+O_f(t^2)\). Substitute this first-order trial solution in the evolution equation: the residual is \(O_f(|t|)\), since coefficients are smooth in the clock and \(H(s)f\) is again a compact smooth test. Integration with the unitary propagator bounds the error. Expanding the adjoint gives the inverse sign, for example by applying the forward estimate to the first-order inverse trial vector. Smooth bounded multipliers in the displayed products preserve these compact supports and give the corresponding first-order expansion. The \(O(t^2)\) constants can be chosen uniformly on compactly supported smooth families with bounded derivatives through sufficiently high finite order on a common annulus. The orbit \(e^{i\tau d/\eta} f\) is such a family on any bounded interval of \(\tau\). Telescope the difference of the two unitary products on this orbit. Its norm is at most \(C_{f,T} T^2/m\). Density and unitarity give the asserted strong limit. Only sufficiently large \(m\) are needed to keep the two clock readings in \(I\); \(T\) labels the product and need not be a duration available in that interval.

The function \(d\) is strictly monotone on \(y>0\). The spectral calculus of this unitary group thus recovers every bounded radial multiplier in \(\mathcal A_I\) in data coordinates at \(s\). The same argument around every interior \(s\) gives *all of their transported versions* there. This is the step that recovers the hidden radius from the wrapped phase.

## 3. Local radial translations and the entire observable algebra

Let \(\phi\) be real smooth with derivative compactly supported in \((0,\infty)\) and put \(V=e^{i\phi(y)}\). The previous section puts \(V_s^* V_{s+t}\) in \(\mathcal A_I\). Its norm derivative at \(t=0\) on interior tests is
\[
 A_\phi=\frac{i}{\eta}(V^*H(s)V-H(s))
   =v\partial_y+v'/2+i b,\qquad
 v=-\frac{\eta}{\lambda}a\phi',\quad
 b=-\frac{\eta}{2\lambda}a(\phi')^2 .
\]
Any smooth real compactly supported interior velocity \(v\) can be prescribed, since \(a>0\) there. Its flow \(\Phi_T\) is a complete smooth orientation-preserving diffeomorphism equal to the identity off a compact set. The associated unitary group acts by weighted composition with \(\Phi_T\), with the factor \(\sqrt{\Phi'_T}\) and the phase \(\exp(i\int_0^T b(\Phi_\tau(y))d\tau)\). Differentiation gives exactly \(A_\phi\). Its orbit of any smooth compact interior test remains in a common compact interior set with bounded derivatives for bounded \(T\). The same telescoping proof as in section 2 therefore places this entire group in \(\mathcal A_I\).

If a bounded operator commutes with \(\mathcal A_I\), it must first commute with every bounded radial multiplier. In the scalar radial space this means it is multiplication by an essentially bounded function \(m(y)\) (the usual maximal abelian multiplication algebra). Commutation with each weighted composition requires \(m=m\circ\Phi_T\) almost everywhere; the smooth phase and positive Jacobian cancel. On any compact interior interval take a compactly supported velocity equal to 1 there. Invariance under its small translations implies \(m'=0\) as a distribution in the interior of that interval (test against translated compact smooth functions). The half-line is connected, so \(m\) is constant almost everywhere. The bicommutant theorem gives
\[
 \boxed{\quad\mathcal A_I=\mathcal B\big(L^2(\mathbb R_+,dy)\big)
   \quad\text{on each fixed nonzero-}\lambda\text{, zero-occupation fiber}.\quad}
\]
In particular distinct density matrices cannot agree on every ordered word from that open clock interval. Otherwise their normal linear functionals would coincide on the unital star algebra of words, hence on its ultraweak closure. This is an information-completeness result with specified access to products; it gives neither a finite tomographic sample complexity nor a norm approximation to arbitrary operators. The strong product estimates depend on the prepared test and its regularity. A physical implementation of the clock and controlled phase operations is an additional requirement.

## 4. An actual obstruction when matter is excited

In an allowed even occupation \(n\ge2\) the radial coordinate carries \(n+1\) matter components. The principal-axis parity \(\Pi=(-1)^{n_1}\) commutes with the radial Hamiltonian (H234.5). Its matter potential is diagonal in \(n_1,n_2\); \(L^2\) in the angular energy changes \(n_1\) by zero or two. Equivalently this is the reflection of one body polarization, lifted to radial equivariant wavefunctions. The underlying geometric reflection preserves the smooth invariant form core and its closed form: in angular variables it reverses the sign of \(L\), preserves \(L^2\), and leaves the two diagonal potentials fixed. Thus the parity commutes with the propagator and with every transported scalar loop. At \(n=2\) it separates \(|1,1\rangle\) from the span of \(|2,0\rangle,|0,2\rangle\). Between normalized wavepackets of opposite parity, all words in these loops have zero off-diagonal matrix elements. Equal superpositions with opposite relative signs give identical loop statistics even across the full clock interval. The directional analyzers of H235 supply other possible measurements.

The metric, reduced action, ordering and clock in this result are the ones in H233–H235. No flat thermodynamic response form, fundamental gravity derivation or unrestricted metric quantization is being identified with this operator algebra.

[Sources and exact controls](SOURCE_MAP.md)
