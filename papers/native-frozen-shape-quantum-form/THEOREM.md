# QG-H223 — A weak normal bracket on a frozen transverse shape and its strong-operator gate

A spatially varying prescribed shape can be included in the densitized Maxwell normal generator. In a shape-adapted two-polarization representation the normal generators have norm limits on cylinder test states and their H–H quadratic-form bracket gives the expected shift without a scalar term. Unless the tested deformation preserves the shape, its shift functional fails to be represented by a Hilbert-space vector even on the spectator vacuum. The distinction between these conclusions matters for a future coupled quantization.

## 1. External shape, canonical fields and regulator

On H170's marked \(2\pi\)-circle, use [H222](../native-densitized-shape-bracket/THEOREM.md)'s densitization \(h\mapsto\sqrt A\,h\) and retain the Maxwell contribution. Prescribe a fixed diagonal shape \(S=G/\sqrt{\det G}=\operatorname{diag}(e^{2s},e^{-2s})\), with real trigonometric polynomial \(s(x)\). Take smooth real fields and real trigonometric lapse and shift functions throughout. The positive constant \(e\) is the square root of the Maxwell coupling \(e^2\). In this section the shape is external. The continuum change
\[
 a=e S^{1/2}b,\qquad \pi=e^{-1}S^{-1/2}p,\qquad
 J=\operatorname{diag}(1,-1),\quad \Gamma=s'J
\]
preserves the matter symplectic form. Starting with \(\frac12\int N(e^2\pi^{\mathsf T}S\pi+e^{-2}a'{}^{\mathsf T}S^{-1}a')\,dx\), periodic integration by parts gives
\[
 \begin{aligned}
 H[N]&=\tfrac12\int N(|p|^2+|b'+\Gamma b|^2)\,dx
       =H^0[N]+\tfrac12\int b^{\mathsf T}U_N b\,dx,\\
 H^0[N]&=\tfrac12\int N(|p|^2+|b'|^2)\,dx,\qquad
 U_N=N\Gamma^2-(N\Gamma)',\\
 D^b[\xi]&=\int \xi p^{\mathsf T}b'\,dx+\int p^{\mathsf T}\xi\Gamma b\,dx .
 \end{aligned}                                                     \tag{1}
\]
The continuum canonical gradients are \(B_N b=-(Nb')'+U_N b\), \(C_N p=Np\). For \(\xi=NM'-MN'\), \(MU_N-NU_M=\xi\Gamma\). Substitution in the canonical bracket, using the free H–H identity or integration by parts, gives \(\{H[N],H[M]\}=D^b[\xi]\).

Fourier-truncate the **transformed** canonical pair \(b,p\) to \(|n|\le L\). Multiplication by \(S^{1/2}(x)\) need not preserve a Fourier band. This regulator therefore chooses its basic coordinates before projection. Use the real orthonormal basis \(1/\sqrt{2\pi},\cos(nx)/\sqrt\pi,\sin(nx)/\sqrt\pi\) and \(p_i=-i\hbar\partial_{b_i}\), \(\hbar>0\). Both zero modes retain their Schrödinger coordinates and momenta on \(L^2(\mathbb R^2)\). Each added positive-frequency real oscillator pair in each polarization has the normalized spectator proportional to \(\exp[-n(b_{n,c}^2+b_{n,s}^2)/(2\hbar)]\). Denote the resulting inductive Hilbert space by \(\mathcal H\) and the dense union of finite-band Schwartz spaces embedded by these spectators by \(\mathcal C\). It includes wavefunctions with arbitrary Schwartz dependence in both zero-mode coordinates. There is no normalizable massless zero-mode vacuum chosen here.

## 2. Norm convergence of each normal generator on the cylinder tests

In a finite band take Weyl ordering for quadratic expressions. Define \(\bar N=(2\pi)^{-1}\int N\) and subtract
\[
 c_L[N]=2\hbar\bar N\sum_{n=1}^L n
       +\frac{\hbar}{4\pi}\left(\sum_{n=1}^L\frac1n\right)
                              \int\operatorname{tr}U_N\,dx .       \tag{2}
\]
The first term is the two-polarization free-shell energy in [H209](../native-spectral-maxwell-bracket-tail/THEOREM.md). For each polarization the nonzero-mode vacuum variance of \(b(x)\) is \(\hbar(2\pi)^{-1}\sum_{n=1}^L1/n\), independent of \(x\); this gives the second term. In particular \(\operatorname{tr}U_N=2N(s')^2\). The subtraction concerns only the nonzero spectators. Denote the resulting operator by \(\widehat H^{\rm ren}_L[N]\).

For every \(\psi\in\mathcal C\) the embedded vectors \(\widehat H^{\rm ren}_L[N]\psi\) converge in \(\mathcal H\). Their limit defines a densely defined symmetric operator \(\widehat H[N]:\mathcal C\to\mathcal H\). The free contribution stabilizes on every fixed test by H209. For the added potential, let the test originate in band \(K\) and let the trigonometric matrix \(U_N\) have degree \(j\). A term mixing an original active field mode with another stays within \(K+j\). Beyond that band the potential acts only on new Gaussian coordinates. Normal ordering removes its vacuum scalar. The remaining terms acting on those spectators create two oscillator quanta. In the real basis their matrix entries vanish unless the positive mode numbers \(n,m\) satisfy \(|n-m|\le j\) when both exceed \(j\); each nonzero coefficient is bounded in magnitude by \(C_{U,\hbar}/\sqrt{nm}\). This follows directly from \(b_n=\sqrt{\hbar/(2n)}(a_n+a_n^\dagger)\) for each real oscillator and the finite Fourier support of \(U_N\). Distinct unordered occupation pairs are orthogonal, with a fixed multiplicity bound from the two sine/cosine labels and polarizations. For \(L>2j+K+1\) the squared norm of the difference between any larger cutoff and \(L\) is therefore bounded by \(C\|\psi\|^2\sum_{n>L-j}n^{-2}=O(\|\psi\|^2/L)\). Terms with a zero mode have already stabilized. This proves the Cauchy statement and, by polarization of the finite-band symmetric operators on pairs of tests, symmetry of the limit on \(\mathcal C\). Its image can contain infinitely many mode pairs.

## 3. Exact H–H identity as a sesquilinear form

Let \(P_L\) be the orthogonal mode projection and \(Q_L=1-P_L\). Write \(\operatorname{Op}_{\rm W}\) for finite-dimensional Weyl ordering. The finite commutator of two quadratic Weyl generators divided by \(i\hbar\) is exactly the Weyl ordering of their canonical bracket. Constants in (2) commute. Relative to the continuum shift in (1) evaluated on the retained variables, the finite classical bracket has error
\[
 E_L=\langle Q_L B_M b,Q_L C_N p\rangle
         -\langle Q_L B_N b,Q_L C_M p\rangle .                    \tag{3}
\]
It follows by splitting the continuum gradient pairings into the two orthogonal frequency regions. Fix \(N,M,s\) and let \(j\) bound the degrees of \(N,M,U_N,U_M\). All factors of (3) involve only retained inputs \(|n|>L-j\), since differentiation preserves Fourier support. For any fixed pair of tests originating in band \(K\), these variables are in a common real centered Gaussian whenever \(L\ge K+j\). Every real Weyl pair \(\operatorname{Op}_{\rm W}(b_i p_j)\) has zero expectation in that spectator. In fact this holds for arbitrary real centered Gaussian oscillator widths in the diagonal basis used here, including \(i=j\). Hence every matrix element of \(\operatorname{Op}_{\rm W}(E_L)\) between these two tests is exactly zero for all such cutoffs.

The finite shift \(\widehat D^b_L[\xi]=\operatorname{Op}_{\rm W}(D^b[\xi]|_{E_L})\) also has stabilizing **matrix elements** between each fixed pair of tests. The ordinary free shift stabilizes as a vector by H209. Each extra \(b_i p_j\) with a high spectator index has zero matrix element if both indices are spectators, by the centered Weyl identity, or if just one is a spectator, by centering. Increasing the cutoff therefore adds zero matrix elements. Denote the resulting form by \(d^b[\xi](\phi,\psi)\). Norm convergence of both normal generators in section 2 allows taking the limit of the exact finite commutator forms, giving
\[
 \boxed{\quad
 \frac{\langle\widehat H[N]\phi,\widehat H[M]\psi\rangle
      -\langle\widehat H[M]\phi,\widehat H[N]\psi\rangle}{i\hbar}
       =d^b[NM'-MN'](\phi,\psi)
 \quad(\phi,\psi\in\mathcal C).\quad}                            \tag{4}
\]
The inner product is conjugate-linear in the first argument. No additional scalar appears in this H–H identity with the stated cutoff, spectators and Weyl shifts. Equation (4) requires no composition of two limiting unbounded operators. It makes no assertion about a D–H commutator or a physical state space.

## 4. When the limiting shift has a vector representative

For a trigonometric shift let \(h(x)=\xi(x)s'(x)\). If \(h=0\) identically, the shift in (1) is exactly the free one and stabilizes on each test as a vector. Conversely if \(h\not\equiv0\), then for **every** nonzero \(\psi\in\mathcal C\) there is no \(v\in\mathcal H\) with \(d^b[\xi](\phi,\psi)=\langle\phi,v\rangle\) for all tests \(\phi\). This gate concerns this representation and this domain.

Normalize the given test and use its origin band \(K\). The additional shift in polarization \(\alpha\) is the Weyl ordering of \(\sigma_\alpha\int h p_\alpha b_\alpha\), with \(\sigma_1=1,\sigma_2=-1\). In the real orthonormal basis let \(h_{ij}=\int h e_i e_j\). For \(n\) above the active and smearing bands the free shift has no new oscillator excitation, and terms with any old index cannot create two new quanta. If \(\bar h\ne0\), both real oscillator labels at each sufficiently high \(n\) have \(h_{ii}=\bar h\). Their normalized two-quanta test vectors, tensored with the original test, have matrix elements of magnitude \(\hbar|\bar h|/\sqrt2\). This uses \((b_i p_i+p_i b_i)|0\rangle/2=i\hbar|2_i\rangle/\sqrt2\). Distinct labels give fixed orthogonal test vectors whose coefficients persist for every subsequent cutoff.

If \(\bar h=0\), choose a nonzero real coefficient \(H_\ell\) of \(\cos(\ell x)\) or \(\sin(\ell x)\) in \(h\), \(\ell\ge1\). For every sufficiently large \(n\) take \(i=(n,c)\), and \(j=(n+\ell,c)\) for the cosine case or \(j=(n+\ell,s)\) for the sine case. The product-to-sum identities give \(h_{ij}=H_\ell/2\). The off-diagonal pair \(h_{ij}(b_i p_j+b_j p_i)\) produces a component along \(|1_i,1_j\rangle\) of magnitude
\[
 \frac{\hbar |H_\ell|}{4}
 \left(\sqrt{(n+\ell)/n}+\sqrt{n/(n+\ell)}\right)
 \ge\frac{\hbar |H_\ell|}{2}.                                    \tag{5}
\]
These are also distinct fixed orthogonal occupation tests. Bessel's inequality rules out a representing vector in either case. The signs of the two polarizations cannot cancel orthogonal occupation channels.

For a concrete H–H test use \(s=\sin x,N=1,M=\sin x\). Then \(\xi=\cos x\) and \(h=\cos^2x\) has mean \(1/2\). With all nonzero modes in their vacuum and an arbitrary normalized Schwartz zero-mode factor, the four real labels per positive \(n\ge2\) give
\[
 \boxed{\ \|\widehat D^b_L[\cos x]\psi\|^2
            \ge (L-1)\hbar^2/2\qquad (L\ge2).\ }                  \tag{6}
\]
A scalar subtraction cannot remove these two-quanta components. The H–H form (4) and the failure (6) hold in the same frozen-shape test.

If \(s\) is later made a dynamical diagonal shape coordinate, the classical one-form gains a compulsory term,
\[
 \pi^{\mathsf T}\delta a+\Pi_s\delta s
 =p^{\mathsf T}\delta b+(\Pi_s+p^{\mathsf T}Jb)\delta s .
\]
Consequently the new shape momentum absorbs the extra matter term in the **total classical spatial shift**. This identifies where an interacting quantum treatment must account for the isolated matter dilation. H223 supplies neither a quantum geometric momentum with that subtraction nor the resulting coupled Hamiltonian products. General transverse frames, local coupled constraint closure and native selection of the metric or action remain open.

[Source map and exact controls](SOURCE_MAP.md)
