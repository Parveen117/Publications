# QG-H209 — Spectral tails of the Maxwell normal bracket and a quantum test space

On H196's Fourier restriction of the H170 chart, the classical bracket error has an exact expression in the discarded canonical gradients. On the flat-metric, zero-gravitational-momentum slice, an entire family of lapse pairs measures the angular momenta of the upper Maxwell modes. This gives an exact Sobolev operator norm, a sharp threshold for uniform convergence, and convergence on every fixed field at the critical index. On the separate frozen-background Maxwell quantum space, all fixed trigonometric lapse pairs have an eventually vanishing commutator defect on a specified dense test space.

## 1. Canonical gradient tails on the full chart

Let \(P_L\) be orthogonal projection onto frequencies \(|n|\le L\) on the marked \(2\pi\)-circle and \(Q_L=1-P_L\). Write \(\langle f,g\rangle=\int_0^{2\pi}fg\,dx\) for real functions and sum polarizations in vector pairings. The six canonical field pairs of [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md) use \(p_{G_{12}}=2P^{12}\). Restrict the full smooth constraints to those modes by exact integration as in [H196](../native-full-transverse-spectral-spin-constraint-gate/THEOREM.md). Fixed external smearings multiply pointwise. Evaluate the following at a bandlimited positive datum \(z_L\) with \(A>0,G>0\). With continuum functional gradients evaluated at this same datum, the exact identity for two generators \(F,B\) is
\[
 \{F_L,B_L\}_L-\{F,B\}(z_L)
 =-\sum_i\big[\langle Q_LF_{q_i},Q_LB_{p_i}\rangle
                 -\langle Q_LF_{p_i},Q_LB_{q_i}\rangle\big].       \tag{1}
\]
Indeed, taking the derivative of a restriction projects each gradient into \(E_L=\operatorname{ran}P_L\). Orthogonality splits the continuum pairing into retained and discarded terms. For \(F=H[N], B=H[M]\), H170.6 identifies the continuum bracket at \(z_L\) with \(D_L[(NM'-MN')/A_L]\). The structure function here takes the actual value of \(A_L\) at the point of evaluation.

There is a full **classical** consequence for fixed smooth data. For a smooth positive H170 datum \(z\) and smooth fixed smearings, take \(z_L=P_Lz\) componentwise. These Fourier partial sums converge in every \(C^m\) norm. Compactness of the circle and strict positivity imply that \(A_L,G_L\) have positive lower bounds independent of all sufficiently large \(L\). Integrating the smooth local densities H170.3–5 by parts gives functional gradients which are finite differential expressions in \(z_L\) and the smearings with smooth coefficients on this positive region. Consequently their \(H^m\) norms are bounded independently of \(L\) for each fixed integer \(m\ge0\). Each tail has \(L^2\) norm at most \(\langle L+1\rangle^{-m}\) times that bound, where \(\langle n\rangle=(1+n^2)^{1/2}\). Equation (1) gives an error \(O_{z,F,B,m}(\langle L+1\rangle^{-2m})\) against the continuum bracket **at the same projected datum**. This applies to the H–H, D–H and D–D brackets in H170.6 and allows both shape modes and Maxwell polarizations. The reduced Gauss density is identically zero in that representative. This pointwise consistency result concerns evaluations of the generators. It supplies neither estimates for all evolving trajectories nor operator convergence on varying Hilbert spaces.

## 2. Exact flat Maxwell tail and its norm

Set \(A=1,G=I,\Pi=P^{ab}=0\) with arbitrary real retained Maxwell potentials \(a=(a_1,a_2)\) and momenta \(p=(\pi^1,\pi^2)\). These choices are an off-shell test of the full classical algebra. The gravitational momentum gradients of either Hamiltonian vanish at this slice. Metric variations of the Maxwell energy can be nonzero, but every gravitational term in (1) is paired with a vanishing momentum gradient. Therefore the full H–H defect here equals the Maxwell contribution. With \(e^2>0\), the Maxwell gradients are \(-e^{-2}\partial_x(Na')\) and \(e^2Np\), so the coupling cancels in the bracket. Define
\[
 A_N a=Q_L[-\partial_x(Na')],\qquad B_Np=Q_L(Np).
\]
The scalar error \(\Delta_L=\{H_L[N],H_L[M]\}_L-D_L[NM'-MN']\) is
\[
 \Delta_L=\langle A_Ma,B_Np\rangle-\langle A_Na,B_Mp\rangle .     \tag{2}
\]

Use \(f_n=(2\pi)^{-1}\int f(x)e^{-inx}\,dx\). Fix \(1\le j\le L\), \(N=\cos(jx), M=\sin(jx)\). For a discarded positive frequency \(k=n+j>L\), with \(L-j<n\le L\), the coefficients of \(A_Na,B_Np\) equal \(n(n+j)a_n/2,p_n/2\). Those for \(M\) are \(-i\) times the corresponding \(N\) coefficients. The negative modes are conjugates. All other discarded coefficients vanish. Parseval's identity yields
\[
 \boxed{\Delta_{L,j}=2\pi\sum_{\alpha=1}^2\sum_{n=L-j+1}^L
 n(n+j)\,\operatorname{Im}(a_{\alpha,n}\overline{p_{\alpha,n}}).}  \tag{3}
\]
For one polarization, \(a=A_0\cos(nx),p=B_0\sin(nx)\) give \(\Delta_{L,j}=\pi A_0B_0 n(n+j)/2\) when \(n+j>L\), and zero otherwise. Setting \(n=j\) recovers H202.3. Holding the fields fixed at \(n=1\) and taking \(j=L\) gives \(\pi A_0B_0(L+1)/2\). Thus the choice of a fixed testing lapse matters even for analytic data.

For any real \(s,t\), use the vector norm \(\|f\|_s^2=2\pi\sum_{\alpha,n}\langle n\rangle^{2s}|f_{\alpha,n}|^2\). At a fixed cutoff, all fields are smooth. Cauchy–Schwarz on the positive-frequency sums, retaining the factor of two for real fields, gives the **exact** bilinear norm
\[
 \boxed{\sup_{\|a\|_s,\|p\|_t\le1}|\Delta_{L,j}|
   =\tfrac12\max_{L-j<n\le L} n(n+j)\langle n\rangle^{-(s+t)}.} \tag{4}
\]
A cosine for \(a\) and a sine for \(p\), in a single maximizing mode and polarization, with amplitudes \(\pi^{-1/2}\langle n\rangle^{-s}\) and \(\pi^{-1/2}\langle n\rangle^{-t}\), attain it. For fixed \(j\), (4) is asymptotic to \(L^{2-s-t}/2\). Uniform decay on both unit balls holds exactly when \(s+t>2\). At equality the limiting norm is \(1/2\).

## 3. Critical regularity under fixed smooth lapse tests

At \(s+t=2\) every *fixed* pair \(a\in H^s,p\in H^t\) still gives a vanishing defect along its Fourier partial sums, including for every fixed pair of smooth real lapses \(N,M\). To see this, use the dual pairing between \(H^{s-2}\) and \(H^{2-s}\) in (2). Multiplication by a fixed smooth periodic function acts boundedly on all \(H^r\). For example, weighted Fourier convolution and \(\langle k\rangle^r/\langle n\rangle^r\le 2^{|r|/2}\langle k-n\rangle^{|r|}\) give a bound by a weighted \(\ell^1\) sum of the multiplier's coefficients. The two unprojected gradient maps are thus bounded \(H^s\to H^{s-2}\) and \(H^t\to H^t\). In the corresponding spaces, \(-\partial_x(N(P_La)')\) converges to \(-\partial_x(Na')\), and \(M P_Lp\) converges to \(Mp\). The high projection of each sequence tends to zero by comparison with the high tail of its fixed limit. Both pairings in (2) therefore tend to zero. This is convergence against fixed smooth lapse tests. For low regularity it describes a limit of bracket **differences** on smooth partial sums and requires no separate definition of nonlinear Einstein–Maxwell functionals at the rough datum.

For \(s+t>2\), dual Cauchy–Schwarz on the high frequencies gives the uniform estimate
\[
 |\Delta_L|\le C_{s,t,N,M}\langle L+1\rangle^{2-s-t}\|a\|_s\|p\|_t
\]
for bandlimited fields, with fixed smooth \(N,M\). The matched pair (4) shows the exponent is optimal for this class of tests. Below criticality one can fail even on a single fixed field pair. Take \(n_k=2^{k^2}\) for \(k\ge1\), use one polarization, and sum cosine and sine modes at \(n_k\) with amplitudes \(2^{-k}\langle n_k\rangle^{-s}\) and \(2^{-k}\langle n_k\rangle^{-t}\), respectively. The fields belong to the stated Sobolev spaces. With \(j=1,L=n_k\), the edge contains only \(n_k\) and (3) grows asymptotically as \((\pi/2)4^{-k}n_k^{2-s-t}\), which diverges for \(s+t<2\).

## 4. A dense quantum test space for the frozen Maxwell bracket

For this section only, hold the flat metric fixed as an external background and quantize the two Maxwell polarizations. Use the **real orthonormal** Fourier basis of H196 and the finite Schrödinger Schwartz space. Weyl order both the Hamiltonians and the shift. The fixed-background Hamiltonians are quadratic polynomials in the canonical coefficients. Their commutator divided by \(i\hbar\) equals the Weyl operator of their Poisson bracket exactly, by the canonical commutation relations for symmetrized quadratics. Thus the quantum defect is the Weyl operator of (2). In particular (3) becomes
\[
 \widehat\Delta_{L,j}=\tfrac12\sum_{\alpha=1}^2\sum_{n=L-j+1}^{L}
 n(n+j)\,\widehat J_{\alpha,n},\qquad
 \widehat J_{\alpha,n}=-i\hbar(q_{\alpha,n,c}\partial_{q_{\alpha,n,s}}
                          -q_{\alpha,n,s}\partial_{q_{\alpha,n,c}}). \tag{5}
\]
Indeed \(a_n=(q_{n,c}-i q_{n,s})/(2\sqrt\pi)\), and the analogous relation holds for \(p_n\). Each such angular momentum kills a radial spectator wavefunction in that mode. It acts nontrivially on angular excitations, so this does not give a finite-band operator identity.

There is an exact extension to **arbitrary fixed trigonometric lapse pairs**. Let both lapses have degree at most \(J\le L\). Let \(\Omega=|\partial_x|\) denote the Fourier multiplier \(|n|\) on the retained real coefficients, and \(\Omega_>\) its counterpart on the discarded outputs. If \(|k|>L, |k-n|\le J, |n|\le L\), then \(k,n\) have the same sign, \(n\ne0\), and \(|n|>L-J\). Hence \(kn=|k|\,|n|\) on every contributing term and
\[
 A_N=\Omega_> B_N\Omega,\qquad
 T=A_M^{\mathsf T}B_N-A_N^{\mathsf T}B_M
 =\Omega(B_M^{\mathsf T}\Omega_>B_N-B_N^{\mathsf T}\Omega_>B_M). \tag{6}
\]
In the real orthonormal basis (2) is \(q^{\mathsf T}Tp\) in each polarization. The parenthesis in (6) is skew. Therefore \(T\Omega\) is skew, \(\operatorname{tr}T=0\), and \(T\) acts only between the retained edge modes \(|n|>L-J\).

For each \(n\ge1\) and each polarization choose the normalized two-dimensional Gaussian proportional to \(\exp[-n(q_{n,c}^2+q_{n,s}^2)/(2e^2\hbar)]\). Embed a lower-band wavefunction into the next band by tensoring these normalized spectators. The union of the embedded finite-mode Schwartz spaces is dense in the Hilbert inductive limit by its definition. The zero mode always belongs to the active space. For a fixed test state originating in band \(K\), all edge modes are Gaussian once \(L\ge K+J\). The Weyl operator of \(q^{\mathsf T}Tp\) then acts on the spectator factor as
\[
 -i\hbar(q^{\mathsf T}T\nabla+\tfrac12\operatorname{tr}T)g
 = (i/e^2)q^{\mathsf T}T\Omega q\,g=0.                       \tag{7}
\]
Thus the embedded test state is annihilated by the exact finite-band defect for every such \(L\). This is an identity on the stated finite-mode embedded vectors.

## 5. Stabilization of the flat generators

Let \(\bar N=(2\pi)^{-1}\int N\,dx\). Keep both Maxwell polarizations and take
\[
 \widehat H^{\mathrm{ren}}_L[N]=\widehat H^{\mathrm{flat}}_L[N]
       -2\hbar\bar N\sum_{n=1}^L n\,I,\qquad
 \widehat D_L[\xi]=\operatorname{Op}_{\rm W}\!\int\xi\,p\cdot a'\,dx .
                                                                    \tag{8}
\]
These trigonometric-lapse and shift operators **stabilize on each embedded test vector**. More precisely, let the vector originate at band \(K\), let the smearing have degree at most \(J\), and let \(L\ge K+J\). Increasing \(L\) and applying (8) gives the embedding of the same result already obtained at \(K+J\). This defines linear operators on the dense cylinder test space, taking values in that space.

To prove this, expand the quadratic products in complex Fourier coefficients. A nonzero term has field modes \(n,m\) with \(|n+m|\le J\). A term mixing any original active mode \(|n|\le K\) with another therefore stays within \(K+J\). Beyond that band, both modes in a contributing product are spectators and have opposite signs. On their Gaussian, \(p_n g=i|n|a_n g/e^2\). The quadratic multiplication terms of \(\widehat H_L[N]g\) are proportional to \(-(|n||m|+nm)a_na_m\), which vanishes for opposite signs. For the Weyl shift the corresponding symmetrized coefficient is proportional to \(-(n|m|+m|n|)\), which also vanishes. The only scalar contractions of two spectator modes occur at \(n+m=0\). In each polarization the real sine/cosine oscillator pair of frequency \(n\) has total ground energy \(\hbar n\), so its scalar contribution to the Hamiltonian is \(\bar N\hbar n\). For the shift each real symmetrized position-momentum expectation in the centered Gaussian vanishes. Thus (8) cancels exactly the additional scalar at each newly added shell. These observations prove stabilization, including for vectors with arbitrary Schwartz dependence in the original zero mode.

Apply the two stabilized Hamiltonians successively, increasing the cutoff past \(K+\deg N+\deg M\) if necessary. The scalar subtraction in (8) does not change their commutator. The shift of \(NM'-MN'\) also stabilizes. Equation (7) therefore gives the limiting **operator identity on this dense test space**
\[
 [\widehat H^{\mathrm{ren}}[N],\widehat H^{\mathrm{ren}}[M]]/(i\hbar)
       =\widehat D[NM'-MN'] .                                      \tag{9}
\]
This is a hard-cutoff route to the flat Maxwell H–H return. [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md) already obtains the centerless H–H result from the two chiral current algebras in its chosen zero-mode sector and normalization. It also finds a central term in the mixed D–H current algebra there. Equation (9) concerns the H–H bracket alone. It establishes no self-adjoint extension, physical state condition, or coupled gravitational quantum algebra. Freezing a classical metric before quantizing removes the gravitational kinetic derivatives that produce H196.18 and H202.6. They remain a separate coupled-operator gate.

[Sources and verification](SOURCE_MAP.md)
