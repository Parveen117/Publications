# QG-H231 — Three finite polarization projections give the signed geodesic half-area

Prepare the marked positive oscillator of H226 and prescribe three unimodular shapes. Successively project onto their first-excited doublets, returning to the initial shape. Every input polarization has the same success probability. Conditional on success its rotation is exactly minus half the oriented area of the geodesic triangle between the shapes. Only the endpoints enter. The shapes, spectral projections and preparations are specified. H227's time-dependent drive and H230's evolved field compare different experimental operations.

## 1. A finite comparison between two shapes

Use H226's fixed physical-coordinate Hilbert space \(L^2(\mathbb R^2,d^2a)\) for one marked real positive Fourier harmonic. Let \(S,T\) be positive symmetric two-by-two matrices with determinant one, and set \(c=n/(\hbar e^2)>0\). Its Gaussian and doublet are
\[
 \Omega_S=(c/\pi)^{1/2}e^{-c a^{\mathsf T}S^{-1}a/2},\qquad
 \Psi_S(v)=\sqrt{2c}(v^{\mathsf T}a)\Omega_S,\qquad
 \langle\Psi_S(v),\Psi_S(w)\rangle=v^\dagger S w .
\]
Let \(P_T\) project onto the two-dimensional range of \(\Psi_T\). Write \(C_{TS}\) for the coordinate matrix of the unnormalized success map, so that \(P_T\Psi_S(v)=\Psi_T(C_{TS}v)\).

**Theorem.** Put \(M=S^{-1}T\), and denote H187's hyperbolic shape distance by \(s\). Then
\[
 \begin{split}
 d&=\langle\Omega_T,\Omega_S\rangle
   =\frac{2}{\sqrt{2+\operatorname{tr}M}}=\operatorname{sech}(s/2),\\
 C_{TS}&=2d(I+M)^{-1}=d^2 U_{TS},\qquad U_{TS}=M^{-1/2}.
 \end{split}                                                     \tag{H231.1}
\]
The principal square root is defined by similarity to a positive symmetric matrix. The unitary polar part between the physical doublets, in the two marked coordinate metrics, is exactly \(U_{TS}\). It is parallel transport for the H226 connection along the unique H187 shape geodesic from \(S\) to \(T\). Both singular values of \(P_T|_{\operatorname{ran}P_S}\) equal \(d^2\). A normalized input therefore succeeds with probability \(d^4\).

**Proof.** The overlap of the Gaussians is \(2/\sqrt{\det(S^{-1}+T^{-1})}\). The normalized weight proportional to \(\Omega_S\Omega_T\) has covariance \(c^{-1}(S^{-1}+T^{-1})^{-1}\). For arbitrary complex polarizations this gives the full cross pairing
\[
 \langle\Psi_T(w),\Psi_S(v)\rangle
  =w^\dagger\,2d(S^{-1}+T^{-1})^{-1}v.
\]
Using the metric \(T\) of the target gives \(C_{TS}=2d(I+M)^{-1}\). The eigenvalues of \(M\) are \(\lambda,\lambda^{-1}>0\); \(M\) is self-adjoint in the \(S\)-inner product. The determinant identity and \(s=|\log\lambda|\) give the stated \(d\). For both eigenvalues one has \(2\sqrt\lambda/(1+\lambda)=d\). Functional calculus gives \(C_{TS}=d^2 M^{-1/2}\), including coincident shapes. Also \(U_{TS}^{\mathsf T}T U_{TS}=S\), with positive determinant. This proves the polar decomposition and equal singular values. The equality of both singular values uses two dimensions and determinant one.

For the geodesic, constant congruences of unit determinant preserve H187’s shape metric \(\tfrac12\operatorname{tr}[(S^{-1}dS)^2]\). Such a congruence takes the endpoints to \(I\) and \(\operatorname{diag}(\lambda,\lambda^{-1})\); their intervening vertical line in H187's upper half-plane is the unique geodesic. Undoing the congruence gives \(S(t)=S M^t\), \(0\le t\le1\), of speed \(|\log\lambda|\). Along it \(S(t)^{-1}\dot S(t)=\log M\), so H226 parallel polarization obeys \(\dot v=-\tfrac12\log(M)v\). Its endpoint is \(M^{-1/2}v(0)\). ∎

## 2. Triangle, reversal and an exact signed test

For \(S_0,S_1,S_2,S_3=S_0\), let \(d_i=d(S_i,S_{i+1})\) and \(r=\prod_{i=0}^2d_i^2\). In an oriented orthonormal frame at \(S_0\), with \(J_{21}=1,J_{12}=-1\), the success operator \(P_{S_0}P_{S_2}P_{S_1}\) restricted to the initial doublet has matrix
\[
 K=r\exp(\Theta J),\qquad
 \Theta=-\tfrac12\int_{\triangle(S_0,S_1,S_2)}\Omega_{\mathbb H},
 \qquad \Pr(\mathrm{three\ successes})=r^2 .                   \tag{H231.2}
\]
This follows by composing (H231.1) and using H187/H226 on the three geodesic sides. A standard successful ideal measurement here has positive Lüders operator \(P_S\); projections act sequentially on the same prepared oscillator in each trial. A reconstruction using independent preparations must estimate the corresponding *complex cross maps*. Outcome probabilities from unrelated doublet projections alone do not fix their relative phases. No limit of short sides or slow drive enters (H231.2).

Reversal takes \(U_{TS}\) to \(U_{ST}=U_{TS}^{-1}\); the positive factors are symmetric. Hence the reverse loop has the same survival probability and opposite signed angle. The argument also gives the product of the same scalar factors and geodesic transports for a closed polygon. Constant orientation-preserving, determinant-one changes of the marked transverse basis preserve distances, pairings and the signed return; the coordinate map \(M\) is conjugated. Reversing the orientation of the marking reverses the convention for the angle.

Take the rational vertices
\[
 S_0=I,\qquad S_1=\begin{pmatrix}1&1\\1&2\end{pmatrix},\qquad
 S_2=\operatorname{diag}(1/2,2).
\]
Their upper-half-plane coordinates are \((0,1),(1,1),(0,2)\), in positive orientation. The values of \(2+\operatorname{tr}(S_i^{-1}S_{i+1})\) are \(5,5,9/2\). Using \(M^{-1/2}=(I+M^{-1})/\sqrt{2+\operatorname{tr} M}\) gives
\[
 U=\frac1{\sqrt{50}}\begin{pmatrix}7&1\\-1&7\end{pmatrix},\qquad
 \Theta=-\arctan(1/7),\qquad r=128/225,\qquad r^2=16384/50625 .
 \tag{H231.3}
\]
An independent area check uses \(\cosh s_i=3/2,3/2,5/4\) for the three sides. The hyperbolic cosine law gives the two equal interior angles \(A\) with \(\cos A=1/\sqrt5\) and apex angle \(B\) with \(\cos B=4/5\). Thus \(\tan A=2,\ \tan(B/2)=1/3\), so \(\tan(A+B/2)=7\). The curvature-minus-one triangle area \(\pi-2A-B\) is \(2\arctan(1/7)\).

There are two concrete ways to retain the sign:

- With unit linear input \(e_1\), compare final linear effects along \((e_1+e_2)/\sqrt2\) and \((e_1-e_2)/\sqrt2\). Conditional probabilities are \(9/25\) and \(16/25\), respectively. They interchange on traversal reversal. Multiplication by \(r^2\) gives joint successful-path probabilities.
- With circular input \(h=(e_1-i e_2)/\sqrt2\), one has \(Jh=i h\). The return amplitude against the same input is \(\langle h,Kh\rangle=r(7-i)/\sqrt{50}\). A *declared coherent* equal-arm comparison against an identity reference would read both quadratures. With the ideal, phase-fixed successful branch \(K\), normalized path-Pauli expectations after success are \((\langle X\rangle,\langle Y\rangle)=2r(\cos\Theta,\sin\Theta)/(1+r^2)\). Hence fringe visibility is \(2r/(1+r^2)\); success probability of this controlled comparison is \((1+r^2)/2\). A circular survival probability on its own loses the phase. This is a model of specified instruments and reference, with no measured apparatus asserted.

## 3. Vacuum and many-spectator controls

For the vacuum line the same endpoint comparison is the positive scalar \(d\) with zero phase, including on finite polygons. It still has a nonzero Fubini–Study metric. With the convention \(ds^2_{\rm FS}=\langle d\Omega,d\Omega\rangle-|\langle\Omega,d\Omega\rangle|^2\), (H231.1) gives
\[
 1-|\langle\Omega_T,\Omega_S\rangle|^2
 =\tanh^2(s/2)=s^2/4+O(s^4).
\]
Thus the induced vacuum metric is \(g_{\rm sh}/4\) with vanishing Berry curvature. Finite Fubini–Study distance is \(\arccos d\).

If the success measurement also requires \(m\) independent spectator real harmonics to change from their shape-\(S\) vacuum to their shape-\(T\) vacuum, their positive overlaps multiply the leg amplitude by \(d^m\). For a full cutoff of \(L\) positive sine/cosine shells with one marked harmonic excited, that leg amplitude is \(d^{2L+1}\). For a fixed nontrivial triangle the all-mode success probability therefore tends to zero with cutoff. A measurement acting only on the designated harmonic has no such product of spectator success factors. H230's evolution between endpoint representations uses the driven dynamics. This chapter instead compares finite calibrated effects in H226's common marked coordinates, and does not identify an instantaneous infinite-field vacuum across shapes or construct a coupled physical quantum-gravity observable.

[Sources and exact checks](SOURCE_MAP.md)
