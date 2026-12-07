# QG-H51 — A local SPD quantum metric field coupled to finite-link SU(2)

8 December 2026. H40 quantized one global flat shape; H50 supplies a uniform matter gap for every bounded local full-SPD coefficient profile. Here each lattice vertex carries six continuous symmetric-matrix coordinates. Their exponentials supply the metric-dependent electric and magnetic tensors of H38. A selected local Neumann kinetic term gives a finite-volume joint quantum Hamiltonian with a unique entangled ground and a positive excitation gap. H50 makes its **matter-fiber** input uniform in lattice volume; an exact multi-coordinate overlap bound quantifies the selected joint ground energy. Neither that bound nor the fixed-volume joint gap is asserted uniform in volume.

## 1. H51-T1: local metric coordinates and the two joint forms

Fix H38's periodic cubic graph with side \(L\ge4\), \(N=L^3\) vertices, untruncated matter Hilbert space \(\mathcal K=L^2(SU(2)^E)\), and numbers \(r,\alpha>0\). At each vertex choose six real coordinates \(x_{v,ij}\in[-r,r]\), \(i\le j\), and let \(X_v\) be the symmetric matrix with those entries. Put

\[
 \mathcal Q=[-r,r]^{6N},\quad C_v(X)=e^{X_v},\quad
 q_v(X)=\frac{C_v(X)}{\det C_v(X)}.
                                                        \tag{H51.1}
\]

The inverse relation \(C_v=q_v/\sqrt{\det q_v}\) is exactly H37's selected spatial coefficient map. This is a lattice of positive spatial metric samples, not a diffeomorphism-invariant metric field. Since \(\|X_v\|_{\rm op}\le\|X_v\|_F\le3r\),

\[
 e^{-3r}I\preceq C_v(X)\preceq e^{3r}I,
 \qquad m=e^{-3r},\quad M=e^{3r},\quad\rho=e^{6r}.
                                                        \tag{H51.2}
\]

Let \(A_X\) be **H38's original full-SPD electric plus rooted magnetic operator** with coefficients \(C_v(X)\), and let \(E_0(X)\), \(h_X>0\) and \(K_X=A_X-E_0(X)I\) be its lowest eigenvalue, normalized matter vacuum and vacuum-normalized operator. On \(\mathcal H=L^2(\mathcal Q,dX)\otimes\mathcal K\) define Neumann geometry kinetic energy and two joint quadratic forms:

\[
 \begin{split}
 \mathfrak H_{\rm bare}[\Psi]
  &=\alpha\int_{\mathcal Q}\sum_{v,i\le j}
       \|\partial_{x_{v,ij}}\Psi_X\|^2dX
      +\int_{\mathcal Q}\langle\Psi_X,A_X\Psi_X\rangle dX,\\
 \mathfrak H_{\rm norm}[\Psi]
  &=\mathfrak H_{\rm bare}[\Psi]
       -\int_{\mathcal Q}E_0(X)\|\Psi_X\|^2dX
   =\alpha\|\nabla_X\Psi\|^2
       +\int_{\mathcal Q}\langle\Psi_X,K_X\Psi_X\rangle dX.
 \end{split}                                            \tag{H51.3}
\]

The common form domain is geometry \(H^1\) intersected with the direct-integral link \(H^1\) domain. Uniform ellipticity (H51.2), compactness of the finite product and bounded magnetic multiplication make the forms closed with compact resolvent. The lowest matter eigenvalue \(E_0(X)\) is continuous and bounded on \(\mathcal Q\); its subtraction is therefore legitimate. Positivity-improving heat kernels on the connected cube and link group give unique strictly positive joint ground states and strictly positive **fixed-volume** first gaps for both forms. The bare form is local in the chosen vertex coordinates and rooted link terms. The normalized form contains a generally nonlocal geometry potential \(-E_0(X)\); its zero convention is a separate selection. Both preserve internal SU(2) Gauss invariance.

## 2. H51-T2: volume-uniform matter input and genuine joint entanglement

If

\[
 0\le\theta e^{6r}<\frac1{26400},
 \qquad a=\frac12+13200\theta e^{6r},
 \quad\delta_{r,\theta}=
    \frac{e^{-3r}}{110}
       \log\!\left(\frac{1+a^{-1}}2\right)>0,
                                                        \tag{H51.4}
\]

H50 applies **simultaneously to every** \(X\in\mathcal Q\) and every finite \(L\):

\[
 K_X\succeq\delta_{r,\theta}(I-P_X),
 \qquad P_X=|h_X\rangle\langle h_X|.
                                                        \tag{H51.5}
\]

For a sufficiently small nonzero \(\theta\) at any specified finite graph, the matter vacuum is not common throughout \(\mathcal Q\). Indeed the admissible diagonal subpath \(X_v(t)=\operatorname{diag}(2t,-2t,0)\) for **every** vertex and \(0\le t<r/2\) is H38's non-isometric flat-shape path. At \(t=0\), H38.8 gives \(\dot K h=3\theta D_Y+O_L(\theta^2)\ne0\) for sufficiently small \(\theta>0\); differentiating \(K_Xh_X=0\) proves \(\dot h\ne0\). This fixed-volume response does not supply a single nonzero \(\theta\) threshold for all volumes.

In that response window **both joint ground states are entangled** across metric coordinates and matter links. If a strictly positive ground factored as \(f(X)\phi(U)\), the fiber eigenvalue equation would make the same positive \(\phi\) an eigenfunction of every \(A_X\), or equivalently every \(K_X\), almost everywhere. Positivity improvement forces any such eigenfunction to be the unique \(h_X\), contrary to the varying-vacuum subpath and continuity. The full positive ground lies in the internal Gauss sector, so this statement survives that restriction. At \(\theta=0\), all \(h_X=1\), and the normalized joint ground is the product of constant geometry and Haar matter states, with zero energy.

## 3. H51-T3: a multi-coordinate overlap certificate

Write \(d=6N\), \(|\mathcal Q|=(2r)^d\), and define

\[
 \overline P=\frac1{|\mathcal Q|}\int_{\mathcal Q}P_XdX,
 \qquad\lambda=1-\|\overline P\|,
 \qquad A=\frac{\alpha\pi^2}{4r^2}.
                                                        \tag{H51.6}
\]

The Neumann Poincaré gap of the \(d\)-cube with a **sum** of equal coordinate Laplacians is \(A\), independent of \(d\). The positive trace-class projection average has trace one; \(\lambda>0\) whenever the vacuum rays vary continuously, as above. H41's proof applies verbatim with the cube mean in place of the interval mean: decompose a normalized \(\Psi\) into its constant-in-\(X\) vector and zero-mean part, use vector-valued Poincaré and (H51.5), then apply \(I-P_X\) to the mean. This gives the explicit fixed-volume bound

\[
 \boxed{E_{\rm norm}\ge
  \frac{\lambda}{2/\delta_{r,\theta}+(2+\lambda)/A}>0.}
                                                        \tag{H51.7}
\]

The overlap can be bounded without a phase convention:

\[
 \lambda\ge\frac{1-\operatorname{tr}\overline P^2}{2}
 =\frac1{2|\mathcal Q|^2}
    \int_{\mathcal Q^2}
      \left(1-|\langle h_X,h_Y\rangle|^2\right)dX\,dY.
                                                        \tag{H51.8}
\]

Equations (H51.7)–(H51.8) exhibit the missing volume question: a uniform matter gap and a dimension-independent **bare geometry Poincaré gap** still do not estimate the vacuum overlap defect \(\lambda\) or the first excited gap of the coupled joint operator uniformly in \(N\). On the restricted vacuum bundle \(\Psi_X=f(X)h_X\), the exact trial form is

\[
 \mathfrak H_{\rm norm}[fh]
 =\alpha\int_{\mathcal Q}\left(|\nabla f|^2
      +|f|^2\sum_{v,i\le j}
          \|\partial_{x_{v,ij}}h_X\|^2\right)dX.
                                                        \tag{H51.9}
\]

Thus the matter-vacuum quantum metric supplies a Born–Huang **upper variational** energy, not an exact geometry force. The true ground can use excited matter components.

## 4. H51-T4: the bare local vacuum force and its selection boundary

At fixed graph, analytic perturbation from \(\theta=0\) evaluates the first-order matter vacuum energy under Haar. Each rooted plaquette obeys \(\mathbb E_0|b_{v,m}|^2=3/4\). Distinct orientations have zero cross expectation: condition on a link belonging to one rooted plaquette but not the other. Hence, uniformly over the compact coordinate cube at fixed \(N,r\),

\[
 E_0(X;\theta)
  =\frac{3\theta}{4}\sum_v\operatorname{tr}C_v(X)
      +O_{N,r}(\theta^2).
                                                        \tag{H51.10}
\]

At \(X_v=0\), a diagonal coordinate has first derivative \(3\theta/4+O_{N,r}(\theta^2)\); an off-diagonal shear coordinate has zero first-order derivative. Along the uniform traceless path \(X_v(t)=\operatorname{diag}(2t,-2t,0)\), the leading bare vacuum force vanishes at zero but its second derivative is \(6\theta N+O_N(\theta^2)\), agreeing with H45. The exact finite-volume derivative is Hellmann–Feynman \(\partial_xE_0=\langle h_X,(\partial_xA_X)h_X\rangle\) in the common form sense. The bare model therefore includes a concrete metric-dependent matter energy; subtracting \(E_0(X)\) removes that selected potential and changes the geometry dynamics.

No local metric momentum or Hamiltonian/momentum constraint algebra, diffeomorphism quotient, spacetime time, physical matter stress law, continuum limit, or uniform joint spectral gap follows. The flat coordinate kinetic, compact walls, fiber subtraction and metric-to-link map are declared model choices. H50's fixed-spacing small-coupling criterion does not reach the physical YM weak-coupling continuum trajectory.

**Later control.** [H52](../native-joint-gap-overlap-control/THEOREM.md) gives an exact two-label positive model in which a uniform matter-fiber gap, fixed geometry-switch gap, entangled positive ground and nonvanishing average-vacuum projection defect coexist with an exponentially closing **joint** gap. Its rank-one projector fibers are nonlocal, so this is a logical nonimplication rather than an H51 gap-closing result.

**Later local result.** [H53](../native-local-metric-ym-joint-uniform-gap/THEOREM.md) uses the vertex-block locality of the **bare** form (H51.3) to prove a volume-uniform joint metric–matter gap in a smaller explicit small-coupling window. It does not transfer to the fiber-normalized form, whose subtraction \(-E_0(X)\) is generally nonlocal.

- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): local full-SPD gauge-invariant link forms and noncommon-vacuum tangent.
- [H50](../native-full-spd-local-ym-uniform-gap/THEOREM.md): uniform fixed-spacing full-SPD matter gap under ellipticity.
- [H37](../native-observed-metric-ym-coefficients/THEOREM.md): the classical metric-to-\(C\) map.
- [H40](../native-continuous-shape-ym-coupling/THEOREM.md): one-coordinate quantum shape and entanglement argument.
- [H41](../native-shape-vacuum-overlap-bound/THEOREM.md): projection/Poincaré energy bound.
- [H45](../native-ym-vacuum-shape-force/THEOREM.md): unshifted shape-vacuum curvature.

Review the six-coordinate ellipticity bound, cube Poincaré constant, noncommon-vacuum path, matter-fiber versus joint-gap distinction, locality lost in fiber subtraction, and off-diagonal Haar cross moment. Finite toy tests check the projection estimate and SPD coordinate map; the untruncated operator conclusions rest on the written form and positivity arguments.
