# H238. Neutral pairs beyond the reduced helical oscillator

H233 fixes the classical matter fields under translation followed by transverse counterrotation. H234 quantizes the resulting finite matter oscillator together with the reduced geometry. In a full marked Maxwell field, projection to **states** invariant under this combined rotation and translation retains many more states. At a prescribed anisotropic helical metric, the flat-reference normal-ordered Hamiltonian has explicit matrix elements from vacuum to such states. Their sum gives a quantitative test of a particular embedding of the reduced model.

## 1. Flat reference and screw charge

On the marked circle of length \(2\pi\) use unit densitized lapse, fixed \(e,\hbar>0\), integer \(k\ne0\) and prescribed spatial shape
\[
 S(x)=R(kx)\operatorname{diag}(e^r,e^{-r})R(kx)^T
     =c I+s K(x),\qquad S^{-1}=c I-s K(x),
 \quad c=\cosh r,\ s=\sinh r ,
\]
where \(J_{21}=1,J_{12}=-1, R(\tau)=e^{\tau J}\), and \(K(x)=R(kx)\operatorname{diag}(1,-1)R(kx)^T\). Take \(r\) real. The matter generator per unit transverse coordinate area is H222's
\[
 H_L=\frac12\int_0^{2\pi}
   [e^2\pi_L^T S(x)\pi_L+e^{-2}a_L'{}^T S(x)^{-1}a_L']\,dx .       \tag{1}
\]
Use the ordinary flat marked potential/flux variables, restricted to nonzero physical Fourier wave numbers \(0<|n|\le L\). This truncation omits the separate massless Schrödinger zero mode. All high-frequency two-particle matrix elements below persist if that mode is retained with the same normalized test factor in bra and ket. Normal ordering is with respect to this flat nonzero-mode vacuum.

Use the circular polarization \(h_\sigma=(1,-i\sigma)^T/\sqrt2\), \(\sigma=\pm1\), and \(f_i(x)=e^{inx}h_\sigma/\sqrt{2\pi}\) for \(i=(n,\sigma)\). The real-field oscillator expansion in this traveling basis is
\[
 a_L=e\sum_i\sqrt{\hbar/(2|n|)}(f_i b_i+\bar f_i b_i^\dagger),
 \qquad
 \pi_L=-\frac i e\sum_i\sqrt{\hbar |n|/2}(f_i b_i-\bar f_i b_i^\dagger).
                                                                    \tag{2}
\]
The annihilators for distinct signed \(n\) are independent: together they represent the original sine and cosine oscillators. In particular both fields in (2) are self-adjoint. H233's screw action on coefficient functions is \(f(x)\mapsto R(-k\delta)f(x+\delta)\). Its one-particle eigenlabels here are
\[
 q_i=n-\sigma k,\qquad Q=\sum_i q_i b_i^\dagger b_i .              \tag{3}
\]
The physical cutoff commutes with this action. Equation (1) is invariant by change of variables and orthogonality of the rotation; the flat vacuum is invariant as well. Thus \([Q,:H_L:]=0\) on the finite-particle core. Classically the helical fields \(a(x)=R(kx)a_0\), \(\pi(x)=R(kx)\pi_0\) occupy only the zero *individual* screw-wave-number modes. In the Fock description, states of zero *total* screw charge can also contain excitations with opposite nonzero \(q_i\). This screw charge of the frozen-background comparison is distinct from H234's residual simultaneous rotation of its dynamical shape and reduced matter.

## 2. Exact leakage into neutral pairs

Put \(j=|k|\). For each integer \(j<p\le L-j\) and \(\sigma=\pm1\) define
\[
 i_+=(p+\sigma k,\sigma),\qquad i_-=(-p+\sigma k,\sigma),
 \qquad |p,\sigma\rangle=b_{i_+}^\dagger b_{i_-}^\dagger|0\rangle .
\]
Their physical wave numbers have opposite signs and their screw charges are \(+p,-p\). These two-particle states are normalized and pairwise orthogonal. On the nonzero-mode model the complete normal-ordered vacuum image is
\[
 \boxed{\quad :H_L:|0\rangle=
  -\hbar s\sum_{\sigma=\pm1}\sum_{j<p\le L-j}
               \sqrt{p^2-k^2}\ |p,\sigma\rangle .\quad}             \tag{4}
\]
Both its amplitude at a specified pair and its squared norm are independent of the conventional coupling scale \(e\).

**Proof.** In an ordered summand \(b_i^\dagger b_{i'}^\dagger\), with \(i'=(m,\tau)\), (2) gives the coefficient
\[
 -\frac{\hbar\sqrt{|nm|}}4\int\frac{dx}{2\pi} e^{-i(n+m)x}
 h_{-\sigma}^{T}[S(x)+\operatorname{sgn}(nm)S(x)^{-1}]h_{-\tau}.
                                                                    \tag{5}
\]
For equal physical signs the bracket is \(2cI\), and its constant Fourier coefficient would require \(n+m=0\), which is impossible. For opposite signs it is \(2sK(x)\). Since \(K(x)h_{-\tau}=e^{2i\tau kx}h_\tau\), the contraction requires \(\sigma=\tau\) and \(n+m=2\sigma k\). Taking \(n>0>m\) parametrizes every unordered pair exactly once as \(i_+,i_-\) above. The second ordering doubles (5). This proves (4). All scalar terms were removed by normal ordering; their values could not alter any of these orthogonal matrix elements. ∎

For \(L\ge 2j+1\) this gives the exact and asymptotic squared norm
\[
 \|:H_L:|0\rangle\|^2
   =2\hbar^2s^2\sum_{p=j+1}^{L-j}(p^2-j^2)
   =\frac23\hbar^2s^2 L^3+O_{k,r,\hbar}(L^2).                    \tag{6}
\]
It vanishes for \(r=0\), in agreement with the flat generator. For fixed \(r\ne0\) the ordinary embedding that keeps the zero-screw-wave-number Fock modes active and takes all others in their flat vacuum already fails invariance at the first cutoff allowing such a pair. Even the vacuum has no vector representing **all** the stabilized two-particle matrix elements (4) in that reference Fock space, by Bessel's inequality. The same high-pair channels occur on tensoring any state in the two zero-charge modes with flat spectators. These facts concern the frozen-background matter generator and this choice of spectators. They leave H233's exact classical sector and H234's quantization of its reduced Hamiltonian intact.

## 3. What a sudden switch does in a single high pair

The same Fourier calculation gives a time-resolved check at fixed background. For each complete high pair above, number-preserving matrix elements conserve individual screw charge. A mode of charge \(p>j\) has positive physical frequency label \(p+\sigma k\) for either helicity, so in this block the normal terms use the constant \(S+S^{-1}=2cI\) and are diagonal. A charge \(-p<-j\) works the same way with negative labels. Consequently the entire high-pair generator is
\[
 \frac{H_{p\sigma}}\hbar =
 c[(p+\sigma k)N_++(p-\sigma k)N_-]
 -d_p (b_+^\dagger b_-^\dagger+b_+b_-),\qquad
 d_p=s\sqrt{p^2-k^2}.                                              \tag{7}
\]
Here \(N_\pm=b_\pm^\dagger b_\pm\). The other complete high pairs are independent. If the shape was flat during preparation and (1) is then held fixed, the Heisenberg equations at this cutoff for \((b_+,b_-^\dagger)^T\) have matrix \(i\partial_t=\sigma k c I+D_p\), with
\[
 D_p=\begin{pmatrix}pc&-d_p\\d_p&-pc\end{pmatrix},\qquad
 D_p^2=\omega_p^2 I,\qquad \omega_p=\sqrt{p^2+k^2s^2}.
\]
Thus the number created in either initially empty mode is exactly
\[
 \boxed{\qquad |\beta_p(t)|^2=
 \frac{(p^2-k^2)s^2}{p^2+k^2s^2}\,
             \sin^2\!\left(t\sqrt{p^2+k^2s^2}\right).\qquad}        \tag{8}
\]
Equations (4) and (8) refer, respectively, to a Hamiltonian matrix element and the expectation following the declared sudden switch. Dividing (8) by \(t^2\) and taking \(t\to0\) for a fixed pair recovers \(d_p^2\). No uniform Taylor expansion in time over unbounded \(p\) is used.

The infinite linear symplectic evolution of these blocks is bounded on the flat one-particle norm at each fixed time: in (7) the two coefficients \(pc/\omega_p,d_p/\omega_p\) are bounded uniformly in \(p\). Finitely many low nonzero modes do not affect the Hilbert–Schmidt test. Assume \(ks\ne0\). For \(t\notin\pi\mathbb Z\), the average of \(\sin^2(pt)\) over positive integers is \(1/2\), by summing \(e^{2ipt}\). Also \(\omega_p-p=O(p^{-1})\), so replacing \(\sin^2(\omega_pt)\) by \(\sin^2(pt)\) costs \(O_t(p^{-1})\) per pair. Each \(p\) has four real-field traveling oscillators across its two helicities, each with mean (8). The cutoff expected total number grows as \(2s^2L+O(\log L)\) for fixed \(t,k,r\); at most finitely many edge labels lack their partners and do not change the leading term. The off-diagonal Bogoliubov block is not Hilbert–Schmidt at such times.

At \(t\in\pi\mathbb Z\) one instead has
\[
 |\beta_p(t)|^2=\frac{t^2 k^4s^6}{4p^2}+O_t(p^{-4}).
\]
The sum is then finite and the individual time map is implementable on the reference nonzero-mode Fock space. For nonzero such \(t\), the newly occupied modes have divergent *flat-reference excitation energy*: their total weight per \(p\) is \(4\hbar p|\beta_p(t)|^2\), producing \(\hbar t^2 k^4s^6\log L+O(1)\). Shale's criterion concerns square summability of the creation matrix. The isolated implementable times do not provide a strongly continuous unitary dynamics in this reference representation for all times.

H224 computed the obstruction to static canonical relabelling of distinct shape vacua. H223 studied a shape-adapted representation of a frozen diagonal field. Here the new information is the precise screw-neutral pair, its amplitude, the cutoff power, and its sudden-switch dynamics for the spatial helix. H230 instead evolves a spatially homogeneous shape smoothly and compares instantaneous endpoint representations. None of these comparisons imposes the omitted full gravity–matter constraints or establishes how an interacting quantization treats these pairs.

## 4. A sharp band with a shape-independent positive oscillator structure

There is also a direct classification in the real rotating frame, with arbitrary prescribed smooth positive \(S_0(t)\), \(\det S_0=1\), for the helical shape \(S(x,t)=R(kx)S_0(t)R(kx)^T\). Use unit densitized lapse and zero shift. Set \(a(x)=R(kx)y(x)\), \(\pi(x)=R(kx)z(x)\) so the symplectic pairing is unchanged. A body coefficient proportional to \(e^{iqx}h_\sigma\) has physical frequency \(n=q+\sigma k\), in agreement with (3). Reality relates body coefficients at \(q\) and \(-q\). The following formulas apply to each complete body block, with its conjugate understood.

The quadratic form on its canonical pair \((y_q,z_q)\) has electric matrix \(M=e^2S_0\). Its magnetic matrix is
\[
 B_q=e^{-2}(iqI+kJ)^\dagger S_0^{-1}(iqI+kJ)
     =e^{-2}Q_q S_0 Q_q,\qquad Q_q=-J(iqI+kJ)=kI-iqJ .      \tag{9}
\]
Indeed \(J^T S_0^{-1}J=S_0\). The matrix \(Q_q\) is Hermitian and has eigenvalues \(k+\sigma q\) on \(h_\sigma\). In particular:

- **Interior band, \(|q|<j=|k|\).** The positive, shape-independent matrix \(W_q=\operatorname{sgn}(k)Q_q/e^2\) satisfies \(B_q=W_q M W_q\). In the canonical oscillator coordinate \(u_q=(W_q^{1/2}y_q+iW_q^{-1/2}z_q)/\sqrt{2\hbar}\), the evolution is \(i\dot u_q=W_q^{1/2}M W_q^{1/2}u_q\). No conjugate amplitude enters, including for a time-dependent shape that rotates its principal axes. At \(S_0=I\) this is the ordinary flat oscillator prescription, with the two positive physical frequencies \(|q+\sigma k|\). At frozen shape put \(c=\operatorname{tr}S_0/2=\cosh r\), \(s^2=c^2-1\). The Hermitian number matrix has trace \(2jc\) and determinant \(j^2-q^2\). Its two frequencies are \(jc\pm\sqrt{q^2+j^2s^2}\). At \(q=0\) this recovers H233's \(j e^{\pm r}\).

- **Edge, \(|q|=j\).** One helicity has physical frequency zero. Its configuration does not enter the magnetic energy, and its conjugate momentum is conserved for the unit-lapse evolution. The electric matrix can still couple that momentum to the other helicity. The full block therefore has a Schrödinger zero coordinate and no positive massless oscillator width on its kernel. In the projected model (1), which explicitly removes the physical zero modes, the remaining single oscillator has number frequency \(2jc\). Adding a spectator frequency on the null configuration would change the reference prescription.

- **Exterior band, \(|q|>j\).** At \(S_0=I\) both helicities oscillate, and the flat positive width is uniquely \(W_q=|Q_q|/e^2\), since \(B_q=W_q(e^2I)W_q\). At a second shape this same width satisfies (9) in the number-preserving form precisely if \(S_0\) commutes with \(\operatorname{sgn}(Q_q)=\pm iJ\). A real symmetric positive unimodular \(2\times2\) matrix commuting with \(J\) equals \(I\). Thus every nonidentity shape produces mixing in the flat oscillator convention. Equations (4)–(8) quantify that mixing for a fixed shape and the nonzero-mode cutoff.

There is no alternative positive compatible complex structure on a *complete* exterior block preserving both the flat flow and a nonidentity shape flow. On its real phase space the flat Hamiltonian is positive definite; its generator \(A_0\) has a unique preserved positive compatible complex structure \(J_0\). Indeed a preserved structure commutes with \(A_0\), hence with its normalized rotation \(J_0=\pm A_0(-A_0^2)^{-1/2}\), the sign fixed by positivity. The product \(-J_0 J_1\) for a second commuting compatible structure \(J_1\) is then a positive involution in the \(J_0\) inner product and equals the identity. Consequently a common structure would have to be the flat one already excluded above. The comparison is for the canonically marked fields without an added time-dependent change of coordinates. Prescribing a fresh instantaneous Fock vacuum is a different operation. The low-band result concerns the Maxwell field on these prescribed helical metrics. H233 proves self-consistency of the coupled geometry for its individual \(q=0\) mode; arbitrary excited body modes can source additional metric harmonics.

[Sources and exact controls](SOURCE_MAP.md)
