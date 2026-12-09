# QG-H202 (draft) — Sharp spectral-edge defect and fixed-mode recovery

10 December 2026. H196 found a local constraint defect on the one-harmonic
Fourier–Galerkin restriction of the admitted H170 Einstein–Maxwell chart.
This note determines the exact dependence of **those two witnesses** on an
arbitrary finite harmonic cutoff. The result isolates the missing double
frequency: a fixed tested harmonic recovers the continuum bracket once
the cutoff retains twice that harmonic, while every finite cutoff still
has an edge harmonic with a nonzero defect. This is a statement about the
specified Galerkin restriction, not an impossibility theorem for finite
regulators or a native gravity equation.

## 1. Chart and conventions

For an integer \(L\ge1\), let \(E_L\) be the real span of
\(1,\cos(jx),\sin(jx)\), \(1\le j\le L\), on the marked \(2\pi\)-circle.
Expand **all six** configuration fields \(A,G_{11},G_{12},G_{22},a_1,a_2\)
and their canonical momenta in \(E_L\); the off-diagonal gravitational
canonical momentum is \(2P^{12}\) as in H196. Restrict H170.4–5 by exact
integration, with the positive configurations \(A(x)>0,G(x)>0\) at every
\(x\). Denote the resulting Hamiltonian and shift by \(H_L[N],D_L[\xi]\)
and the orthogonal Fourier projector by \(P_L\). No sampled-grid aliasing
is introduced. The whole finite chart is an open cotangent bundle, and
the constant spatial translation still acts exactly on it. The claims
below concern **local** lapse brackets at the positive flat
configuration \(A=1,G=I\).

Choose a retained harmonic \(1\le r\le L\), and write
\(\delta_{L,r}=1\) if \(L\ge2r\), zero otherwise.

## 2. H202-T1: an exact Maxwell threshold

Set \(e^2=1\), all gravitational momenta zero, and
\[
 a_1=\cos(rx),\quad\pi^1=\sin(rx),\quad a_2=\pi^2=0,
 \qquad N=\cos(rx),\quad M=\sin(rx).                 \tag{H202.1}
\]
This is an off-shell phase-space test of an off-shell algebra identity.
Only the Maxwell canonical pair contributes to its bracket. The
unprojected gradients for the two lapses are
\[
 \begin{array}{c|cc}
 &\delta H/\delta a_1&\delta H/\delta\pi^1\\\hline
 N&r^2\cos(2rx)&\frac12\sin(2rx)\\
 M&r^2\sin(2rx)&\frac12[1-\cos(2rx)]
 \end{array} .                                         \tag{H202.2}
\]
Finite-mode functional gradients are their \(P_L\) projections. If
\(L<2r\), both projected coordinate gradients vanish; if \(L\ge2r\),
every displayed mode is retained. The continuum structure-function
shift is \(NM'-MN'=r\), so H170.5 gives
\[
 \boxed{\begin{aligned}
  \{H_L[N],H_L[M]\}&=-\delta_{L,r}\,\pi r^2,\\
  D_L[(NM'-MN')/A]&=-\pi r^2,\\
  \{H_L[N],H_L[M]\}-D_L[r]&=(1-\delta_{L,r})\pi r^2.
 \end{aligned}}                                        \tag{H202.3}
\]
The coefficient \(\pi\) in these equations is the circle integral,
not a Maxwell momentum. The result uses the complete restricted
Einstein–Maxwell Hamiltonian: gravitational momentum gradients vanish
at (H202.1), so the nonzero metric gradients of Maxwell energy
cannot contribute to a gravitational canonical bracket there.

## 3. H202-T2: exact cubic gravitational threshold and quantum symbol

At the same flat positive configuration take \(a=\pi=P=0\),
\(\Pi=\lambda\cos(rx)\), \(\kappa>0\), and choose \(N=1,M=\cos(rx)\).
H196.16 differentiated the **full** gravitational kinetic density at
this configuration. The \((A,\Pi)\) and two diagonal \((G,P)\) pairs
contribute respectively three and two times \(\kappa^2 I_{L,r}\), where
\[
 I_{L,r}=\int_0^{2\pi}
 \left[P_L(N\Pi^2)P_L(M\Pi)
       -P_L(M\Pi^2)P_L(N\Pi)\right]dx.               \tag{H202.4}
\]
Put \(\delta_3=\mathbf1_{L\ge3r}\). The four factors are exactly
\[
 \begin{aligned}
 P_L(N\Pi^2)&=\tfrac{\lambda^2}{2}(1+\delta_{L,r}\cos2rx),\\
 P_L(M\Pi)&=\tfrac\lambda2(1+\delta_{L,r}\cos2rx),\\
 P_L(M\Pi^2)&=\tfrac{\lambda^2}{4}(3\cos rx+\delta_3\cos3rx),\\
 P_L(N\Pi)&=\lambda\cos rx.
 \end{aligned}                                         \tag{H202.5}
\]
The \(3r\) term is orthogonal to the final \(r\) factor. Exact
integration therefore gives
\[
 \boxed{I_{L,r}=-\tfrac{\pi\lambda^3}{4}(1-\delta_{L,r}),
 \quad\{K_L[1],K_L[\cos rx]\}
 =-\tfrac{5\pi\kappa^2\lambda^3}{4}(1-\delta_{L,r}).}
                                                        \tag{H202.6}
\]
Here \(K_L\) is the momentum-quadratic part of \(H_L\). The flat
spatial-curvature potential has variation
\(\delta V_M/\delta G_{11}=\delta V_M/\delta G_{22}
=P_L(M'')/(2\kappa)\), and \(\delta V_M/\delta A=0\);
the unit-lapse potential gradients vanish. The resulting
kinetic–potential bracket is \(2\int\Pi M''dx=-2\pi r^2\lambda\).
It equals H170.4's \(D_L[-r\sin(rx)]\) directly, because the flat
shift density has only \(2\Pi\xi'\). Thus the **full** test gives
\[
 \boxed{\{H_L[1],H_L[\cos rx]\}
       -D_L[-r\sin(rx)]
       =-\tfrac{5\pi\kappa^2\lambda^3}{4}(1-\delta_{L,r}).}
                                                        \tag{H202.7}
\]
This proves recovery of this **particular point/lapse bracket** at
\(L\ge2r\), not closure for arbitrary configurations or lapses.

For each \(L\), use H196.6's symmetric second-order differential
ordering on \(C_c^\infty(Q_L)\). The cotangent variable \(p\) in
the principal symbol is the classical counterpart of
\(\widehat p=-i\hbar\partial_q\); this convention fixes the
commutator sign. The order-three principal symbol of
\([\widehat H_L[1],\widehat H_L[\cos(rx)]]/(i\hbar)\)
is \(\{K_L[1],K_L[\cos(rx)]\}\). At any \(L<2r\) and
\(\lambda\ne0\), (H202.6) makes that symbol nonzero at an interior
configuration and cotangent direction. The expected quantized shift
is a first-order operator under any smooth multiplication ordering of
\(1/A\). Lower-order changes to the symmetric Hamiltonian ordering
cannot remove the cubic symbol. Hence **that class of ordered local
quantum constraints fails the proposed shift identity for every finite
band** by choosing \(r=L\). This argument proves neither a statement
about physical-kernel states nor a no-go for different regulators,
counterterms, or nonstandard operator representations.

## 4. Fixed-mode recovery is nonuniform at the moving edge

For every fixed integer \(r\), both exact defects (H202.3) and
(H202.7) vanish at the stated test data for all \(L\ge2r\). For
\(\lambda\ne0\), at every cutoff the permitted choice \(r=L\) has
\[
 \big|\{H_L[1],H_L[\cos(Lx)]\}-D_L[-L\sin(Lx)]\big|
 =\frac{5\pi\kappa^2|\lambda|^3}{4}>0.              \tag{H202.8}
\]
In particular for a fixed \(\kappa>0\) and \(\lambda=1\), the
supremum of this **specified family of cubic defects** over retained
\(1\le r\le L\) is bounded below by \(5\pi\kappa^2/4\) for all
\(L\). This is a nonuniformity under these raw amplitudes; it does
not assert nonconvergence in stronger norms that penalize high
frequencies. It also does not turn the special \(L\ge2r\) recovery
into a full Dirac algebra at finite or infinite \(L\).

There is also an invariant-subspace boundary. If a smooth real lapse
\(F(x)\) obeys \(F E_L\subseteq E_L\), then \(F\) is constant.
Indeed \(1\in E_L\) first gives \(F\in E_L\); multiplying the
complexified top modes \(e^{iLx}\) and \(e^{-iLx}\) shows that
every positive and every negative Fourier coefficient of \(F\),
respectively, must vanish. Global spatial translation works because
differentiation preserves \(E_L\), whereas an exact unprojected local
lapse multiplication generally leaves it. This lemma concerns
invariance of the **unchanged continuum flow**; it does not preclude
an appropriately modified finite constraint algebra.

For this H170 generator and witness family, a finite-band scheme
claiming exact local closure must account for the double-frequency
response even at its highest retained harmonic, whether by enlarging
the canonical phase space, changing the constrained generators or
another demonstrated mechanism. Merely evaluating the nonlinear
integrals exactly, as here, does not supply that response.

One can identify the discarded response without an approximation.
Embed the finite coefficient chart into the \(2L\)-band chart by
setting every additional canonical coordinate and momentum to zero.
The restricted Hamiltonians have the same values there, but their
Poisson brackets differ by the canonical gradient pairings of the
extra Fourier modes. At the edge \(r=L\), the added \(2r\) pairings
contribute exactly \(-\pi r^2\) to (H202.3)'s Maxwell bracket and
\(+5\pi\kappa^2\lambda^3/4\) to (H202.6)'s gravitational kinetic
bracket. They cancel the corresponding low-band defects. This is an
exact accounting of **discarded Fourier response** in these tests,
with no assertion that the coefficient loss is a universal physical
information invariant.

[Sources and exact verification](SOURCE_MAP.md).
