# QG-H179 — A relational spin loop in the reduced Einstein–Maxwell sector

10 December 2026. H174's spin evaluated at a fixed coordinate point
changes under the spatial constraint. In H170's smooth, oriented,
symmetry-reduced classical developments, the transverse orbit area and
the Maxwell field strength can instead select an event. A field-defined
branch condition makes this selection unique on a neighborhood of the
entire H170 seed circle. The two exactly constrained initial data give
opposite curvature readings and opposite leading loop angles at the
same physical labels.

## 1. Two scalar labels and their canonical responses

Use the marked transverse translation generators of H170, with fixed
unit coordinate cell and transverse orientation. Its orbit area
\(T=\rho=\sqrt{\det G}\) is a scalar on the two-dimensional Lorentzian
base. If the orbits are compact, the fixed periods can equivalently
normalize their area. Fix a time orientation and a base orientation.
The second scalar is \(S=F_{\mu\nu}F^{\mu\nu}\) for the Maxwell
two-form \(F=d\mathcal A\). In H170's chart with only transverse
Maxwell potential and momentum, put \(w_a=\partial_x a_a\). Then
\[
 S=2(B^2-E^2),\qquad
 B^2=\frac{w^{\mathsf T}G^{-1}w}{A},\qquad
 E^2=\frac{e^4\pi^{\mathsf T}G\pi}{A\rho^2}.             \tag{H179.1}
\]
Indeed the normal electric covector is
\(F(n,\cdot)_a=e^2(G\pi)_a/(\sqrt A\,\rho)\), while
\(F(s,\cdot)_a=w_a/\sqrt A\), where \(s=A^{-1/2}\partial_x\).
This derivation includes any longitudinal shift. Both labels are
invariant under Maxwell gauge transformations.

For every smooth lapse \(N\), the **full reduced canonical chart**
satisfies
\[
 \{T,H[N]\}=N\{T,H[1]\},\qquad
 \{S,H[N]\}=N\{S,H[1]\}.                                \tag{H179.2}
\]
The \(A,G\) velocities in H170 contain no lapse gradient. For the
remaining terms write \(U=e^2G\pi/(\sqrt A\,\rho)\) and
\(V=\rho G^{-1}w/(e^2\sqrt A)\). The Maxwell equations generated
by \(H[N]\) give \(\dot w=(NU)'\) and \(\dot\pi=(NV)'\).
The coefficients of \(N'\) in \(\dot B^2\) and \(\dot E^2\) are
both \(2e^2\pi^{\mathsf T}w/(A^{3/2}\rho)\), hence they cancel
in \(\dot S\). The remaining terms are proportional to \(N\).
Both scalars obey \(\{T,D[\xi]\}=\xi T'\) and
\(\{S,D[\xi]\}=\xi S'\). Equations (H179.1–2) also apply when the
magnetic gradient is nonzero.

## 2. An invertible pair of clock responses

Use H170.11–13 with \(A=\rho=e^2=\kappa=1\), momentum sign
\(\lambda=\pm1\), \(\beta=\eta=1/4\), and \(\sigma=\eta\sin x\).
Here \(w=0\) on the entire circle and the matter Hamiltonian density
is \(\mathcal E=11/4-(\sigma')^2/4\). Thus on both seeds
\[
 T=1,\quad nT=-6,\quad sT=0,\qquad
 S=-4\mathcal E=-11+\frac{\cos^2 x}{16},\quad
 sS=-\frac{\sin 2x}{16}.                                \tag{H179.3}
\]
The coefficient \(nT\) equals \(T\operatorname{tr}(G^{-1}n(G))/2\).
In the oriented symmetric-root frame,
\(G^{-1}n(G)\) has matrix \(-6I+4\lambda\beta K\),
\(K=\operatorname{diag}(1,-1)\), and the electric vector is along
the first axis. For unit lapse and zero shift the Maxwell momentum
has zero initial velocity because \(w\) vanishes identically. The
first magnetic variation vanishes as well. The logarithmic normal
rates of the three factors in
\(|S|=2e^4(\pi^{\mathsf T}G\pi)A^{-1}\rho^{-2}\) are therefore
\(-6+4\lambda\beta,-2,+12\). This gives \(nS=(4+\lambda)S\).

At the event represented on either seed by \(x=\pi/4\), set
\[
 (t_*,s_*)=(1,-351/32),\qquad
 \begin{pmatrix}\delta T\\ \delta S\end{pmatrix}
 =
 \begin{pmatrix}-6&0\\(4+\lambda)s_*&-1/16\end{pmatrix}
 \begin{pmatrix}N\\\xi\end{pmatrix},\qquad
 \Delta=(dT\wedge dS)(n,s)=3/8.                         \tag{H179.4}
\]
Here \(\delta=\{\cdot,H[N]+D[\xi]\}\), evaluated on the exact
constraint surface. The nonzero determinant works for arbitrary
smooth lapse and shift values at the event. The inverse function
theorem gives a local inverse of the label map \(C=(T,S)\).

## 3. Intrinsic choice among the four periodic preimages

The numbers \((t_*,s_*)\) alone label four events on the initial
circle. The following two inequalities choose the same branch in
both developments without using the desired spin reading. In the
region where \(\nabla T\) is future timelike, let
\(u=\nabla T/\sqrt{-h(\nabla T,\nabla T)}\) for the base metric \(h\).
Let \(v\) be the unique unit spacelike vector orthogonal to \(u\)
for which \((u,v)\) is positively oriented. Let \(e\) be the unit
transverse vector obtained by raising \(F(u,\cdot)_a\) with \(G\).
This requires nonzero transverse electric field. Let \(J_G\) be the
positive quarter-turn in the oriented transverse metric. Define
\[
 b=\langle J_G e,(G^{-1}v(G))e\rangle_G,\qquad
                 b>0,\quad v(S)<0.                      \tag{H179.5}
\]
The derivative \(v(G)\) acts on the Gram matrix of the marked
Killing fields. Under a constant change of that basis the matrix
transforms by congruence, and the associated endomorphism by
conjugation. With the stated orientations fixed, \(b\) is a
scalar on the base and is also invariant under \(e\mapsto-e\).

On the seed circle \(u=n,\ v=s\). In the symmetric-root
orthonormal frame the vector \(e=(1,0)^{\mathsf T}\) and
\(G^{-1}s(G)=\sigma'\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
It follows that \(b=\cos x/4\). The four roots of \(S=s_*\)
satisfy \(\cos^2 x=1/2\). Exactly one has both \(\cos x>0\) and
\(\sin 2x>0\). It is \(x=\pi/4\). This coordinate identifies the
root for verification only. Equations (H179.4–5) define its label
and select it from the fields.

In any smooth local development through the given compact initial
circle, choose a sufficiently short two-sided neighborhood of that
circle. Monotonicity of \(T\) along a transverse timelike flow
follows from \(nT=-6\) and compactness, so throughout this
neighborhood the reference level \(T=1\) is precisely the seed
circle. The four simple roots persist as smooth inverse branches for
nearby labels. To see uniformity, take disjoint neighborhoods of the
four roots. On the compact complement in the seed circle \(S-s_*\)
is bounded away from zero. Shrinking the spacetime neighborhood
and the label neighborhood preserves this bound and the four pairs
of strict signs. Thus (H179.5) selects one inverse \(p_\Phi=C_\Phi^{-1}\)
there for the field configuration \(\Phi\). This statement concerns
the germ near the compact reference level. Other occurrences in a
longer development are outside its scope.

## 4. Curvature and loop selected by the fields

Write the transverse spin curvature two-form as
\(\mathscr F=\widehat f\,\mathrm{vol}_h\) using the sign convention
of H174. Both \(\widehat f\) and
\(\Delta=(dT\wedge dS)/\mathrm{vol}_h\) are scalars on the oriented
base. On the selected branch
\[
 \widehat f_\lambda(p_\Phi(t_*,s_*))
    =2\lambda\beta\,\sigma'(\pi/4)=\lambda\frac{\sqrt2}{16},
 \qquad
 p_\Phi^*\mathscr F
   =\left(\frac{\widehat f}{\Delta}\circ p_\Phi\right)
                  dT\wedge dS,\qquad
 \left.\frac{\widehat f}{\Delta}\right|_*=\lambda\frac{\sqrt2}{6}.
                                                               \tag{H179.6}
\]
For a sufficiently small positively oriented rectangle \(Q\) in the
label plane containing the reference label, H147's parallel-vector
angle around the boundary of the field-selected disk \(p_\Phi(Q)\)
obeys
\[
 \Theta_\lambda(Q)=-\int_Qp_\Phi^*\mathscr F
   =-\lambda\frac{\sqrt2}{6}|Q|+
                      O(|Q|\operatorname{diam} Q).             \tag{H179.7}
\]
Here \(|Q|\) is its coordinate area in the fixed label units.
Smoothness bounds the remainder. For sufficiently small nonzero
rectangles the angles have opposite signs, and their phases
\(e^{i\Theta_\lambda}\) differ.

For an orientation- and time-orientation-preserving base diffeomorphism
\(\varphi\), the pullback fields satisfy
\(C_{\varphi^*\Phi}=C_\Phi\circ\varphi\). The two sign conditions
pull back as scalars, hence
\(p_{\varphi^*\Phi}=\varphi^{-1}\circ p_\Phi\) on the transformed
solution germ. Substitution gives
\(p_{\varphi^*\Phi}^*(\varphi^*\mathscr F)=p_\Phi^*\mathscr F\).
This proves finite base-diffeomorphism invariance of both readings
on the declared solution germs, including changes mixing the two
base coordinates. Frame rotations and Maxwell gauge transformations
also preserve them.

The construction assumes the marked symmetry reduction and orientations
of H170. Its clock matrix is an explicit canonical check at the exact
data. A global phase-space functional on arbitrary initial data, its
full Poisson algebra with the constraints, a quantum loop operator
and a physical state space remain open. The values above compare
two classical initial data in the specified units.

[Sources and exact verification](SOURCE_MAP.md)
