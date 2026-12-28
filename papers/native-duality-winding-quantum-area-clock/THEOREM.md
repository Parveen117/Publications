# H245. Quantum symmetry reduction for a Maxwell field with duality winding

H241's Maxwell field carries a spatially winding electric–magnetic phase on a dynamical helical metric. Its two real canonical pairs admit a positive quantization on either nondegenerate winding band. In the inner band the interaction preserves oscillator number; in the outer band it can create and annihilate pairs while preserving the occupation difference. Both survive imposition of the compact spatial constraint. For metric winding two, a Maxwell winding of one first admits four quanta outside vacuum, while winding three admits a pair that couples directly to the vacuum.

## 1. Oscillator orientation and positive ordering

On the marked circle of length \(2\pi\) use H241's nonzero integer metric winding \(k\) and matter winding \(n\notin\{0,k,-k\}\). Write \(u=\log\rho\), \(X=\log A\), \(\eta=\hbar/(2\pi)\), and \(J_{21}=1,\ J_{12}=-1\). The Maxwell density one-form is \(\frac12\Im(w^\dagger Q^{-1}dw)\), where \(Q=kI-inJ\). Use circular vectors \(v_\sigma=(1,-i\sigma)^T/\sqrt2\) for \(\sigma=\pm1\), with \(Jv_\sigma=i\sigma v_\sigma\). On that line \(Q\) has eigenvalue \(q_\sigma=k+\sigma n\). Translation through \(\delta\) acts on \(w_\sigma=v_\sigma^\dagger w\) with phase \(e^{im_\sigma\delta}\), \(m_\sigma=n+\sigma k=\sigma q_\sigma\).

For the ordinary two-oscillator Fock operators \(a_\sigma\), put
\[
 b_\sigma=\begin{cases}a_\sigma^\dagger&q_\sigma>0,\\
                            a_\sigma&q_\sigma<0,\end{cases}
 \qquad \widehat w_\sigma=\sqrt{2\eta|q_\sigma|}\,b_\sigma .
\]
This realizes \([\widehat w_\sigma,\widehat w_\tau^\dagger]
=-2\eta q_\sigma\delta_{\sigma\tau}\), the commutator fixed by the one-form. The underlying Hilbert space is positive even when the two symplectic orientations differ.

Use \(S=R(\phi/2)\operatorname{diag}(e^r,e^{-r})R(\phi/2)^T\) on the marked hyperbolic shape plane. In the circular basis its diagonal entries equal \(\cosh r\) and its \((+,-)\) entry is \(e^{i\phi}\sinh r\). Weyl quantize the real positive Maxwell quadratic \(w^\dagger Sw\) to give
\[
 \begin{aligned}
 M(S)=2\eta\bigg\{&\cosh r\sum_\sigma |q_\sigma|(N_\sigma+1/2)\\
 &+\sqrt{|q_+q_-|}\sinh r
  (e^{i\phi}b_+^\dagger b_-+e^{-i\phi}b_-^\dagger b_+)\bigg\},
 \qquad N_\sigma=a_\sigma^\dagger a_\sigma .                              \tag{1}
 \end{aligned}
\]
The isotropic lower comparison \(M(S)\ge e^{-r} M(I)\) holds as a quadratic form. In real components the Weyl form is the sum of two forms, one in the self-adjoint real part of \(\widehat w\) and one in its self-adjoint imaginary part, each contracted with \(S\). Thus the matrix inequality \(S\ge e^{-r}I\) passes to the quantization even on the exterior band. The zero-point term in (1) depends on shape and is retained.

## 2. Physical rotation charges and different excitation thresholds

Use the vacuum-invariant lift for the matter translation and the scalar lift for the marked shape. Their self-adjoint density generator is
\[
 \widehat d=\eta\left[2k(-i\partial_\phi)+
                    |q_+|N_+-|q_-|N_-\right].                          \tag{2}
\]
Indeed \((i/\eta)[\widehat d,\widehat w_\sigma]=im_\sigma\widehat w_\sigma\), and the axis angle \(\phi\) changes by \(2k\delta\). The weights in (2) are integers, so the lift is an honest representation of the marked translation circle. The Weyl lift for the classical moment map instead adds \(\eta(|q_+|-|q_-|)/2\). This shift is an integer multiple of \(\eta\) since \(k+n\) and \(k-n\) have the same parity. It changes the character used for the zero-charge condition. All particle thresholds here use (2) without an additional charged reference. The separate Weyl choice for the energy in (1) is rotation invariant.

For oscillator occupations \(j_+,j_-\) and integer shape harmonic \(l\), the physical selection rule is
\[
 2k l+|k+n|j_+-|k-n|j_-=0.                                          \tag{3}
\]
Each solution gives nonzero smooth invariant packets, for example by multiplying its angular harmonic by a smooth radial function supported away from the polar origin. Haar averaging gives the orthogonal projection onto the kernel. The two off-diagonal terms in (1) preserve that kernel: their shape weight \(\pm2k\) cancels the weight of the indicated oscillator product. On the inner band \(|n|<|k|\), the signs of \(q_+\) and \(q_-\) agree and the products exchange occupations. On the outer band they have opposite signs and the products change both occupations together. Thus the coupled operator preserves respectively \(N_++N_-\) or \(N_+-N_-\). In fact H241’s classical conserved duality form \(w^\dagger Q^{-1}w\) has Weyl operator \(2\eta\sum_\sigma\operatorname{sgn}(q_\sigma)(N_\sigma+1/2)\). This identifies the surviving occupation combination with a conserved observable already present on this classical sector.

- For \(k=2,n=1\), (3) implies \(j_++j_-\equiv0\pmod4\). Every nonnegative pair with this total is admissible with its matching \(l\). The first nonvacuum total is four and the matter vacuum is an invariant sector for all shapes.
- For \(k=2,n=3\), (3) becomes \(j_+-j_-\equiv0\pmod4\). The first nonvacuum total is two with \((j_+,j_-,l)=(1,1,-1)\). In the area-clock potential the matrix element from vacuum to this pair at shape \((r,\phi)\) is \(\eta e^u\sqrt5\sinh r\,e^{-i\phi}/(2\kappa)\). Acting on a nonzero smooth radial vacuum packet gives a nonzero physical pair component. This is an off-diagonal matrix element of the generator, with no identification of oscillator occupation as a conserved observable in this outer regime.

## 3. Shape backreaction, compactness and global quantum clock

The kinetic metric on the shape plane is \(dr^2+\sinh^2r\,d\phi^2\). On \(L^2(\mathbb H^2)\otimes\mathcal F_2\), choose its Laplace–Beltrami energy and the positive Maxwell form (1). The H241 rescaled constraint at \(p_X=\lambda\) contains
\[
 B(u)=-\frac{\eta^2}{2}\Delta_{\rm H}
       +\frac{k^2e^{2u}}{2\kappa^2}\sinh^2r
       +\frac{e^u}{4\kappa} M(S).                                    \tag{4}
\]
Take the common form domain as the completion of smooth compactly supported shape sections with finite oscillator span in the norm obtained from \(1+B(0)\). The positive form is closable: the shape derivative, multiplication by \(\sinh r\), and the two Maxwell real-component forms expressed using \(S^{1/2}\) have jointly closable graph on this core. For the last operators, integration against compactly supported smooth finite-oscillator test sections gives a densely defined formal adjoint. Completing gives the Friedrichs realization. The coefficients of the three positive terms stay uniformly comparable on every compact interval of \(u\), and depend smoothly on \(u\) in the norm of forms on that completion.

For fixed finite \(u\), the full \(B(u)\) has compact resolvent, including its outer-band infinite pair ladder. A bounded form ball has squared norm outside \(r\le R\) at most a constant times \(1/\sinh^2 R\). On the disk its occupation tail \(N_++N_->L\) has squared norm bounded by a constant depending on \(R,u\) times \(1/(L+1)\), since \(M(S)\ge e^{-R}M(I)\) there and \(\min|q_\sigma|>0\). For fixed cutoffs, Rellich compactness applies on the disk to the finitely many shape coefficient functions with bounded local \(H^1\) norm. Taking \(R\) first and \(L\) second proves compactness of the form embedding. The compact shift group leaves the form invariant, so its physical restriction has compact resolvent as well.

With either sign of \(\lambda\ne0\), H234's area-clock equation is
\[
 i\eta\partial_u\psi_\lambda=(-\lambda/2-B(u)/\lambda)\psi_\lambda .
\]
For \(\lambda<0\) the generator is positive. The smooth family of uniformly equivalent closed forms on each compact time interval meets the common-form-domain propagation theorem. It gives unique unitary evolution, preserving the form domain and satisfying the equation in its dual. Time reversal handles the opposite generator sign; uniqueness patches the compact intervals to all real \(u\). The invariant subspace and the conserved number or difference blocks reduce the propagator by the same symmetry. This is a quantization of H241's synchronized classical sector with evolving geometry. Embedding its states into the unconstrained Maxwell field and closing the unreduced quantum constraints are separate open problems.

[Sources and verification](SOURCE_MAP.md)
