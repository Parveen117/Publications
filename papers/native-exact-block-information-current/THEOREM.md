# QG-H219 — Exact local transfer of native density in one signed block

R36's leading information current and H203's exchange diagnostic use a continuous leading equation. The actual R35 signed update also admits an exact current. It depends on coherent amplitudes on nearby cells. A two-site calculation shows why the old site Grams alone cannot specify it. A finite-phase example separates the instantaneous current of a block from both the zero-phase cone and the group velocities of its two eigenphases.

## 1. Exact signed transfer on the nine-point stencil

In R35 component counts, write \(\psi'=Z\psi\), \(\psi'(s)=\sum_d Z_d\psi(s-d)\) for \(s\in\mathbb Z^2,\ d\in\{-1,0,1\}^2\). Each cell carries sixteen retained roles with the native positive matching pairing. Initially take finite support, and write \(n(s)=\|\psi(s)\|^2\). For every edge \(s=r+d\) assign the real signed quantity
\[
 W(r,s)=\operatorname{Re}\langle\psi'(s),Z_d\psi(r)\rangle .
 \tag{H219.1}
\]
For every state and block,
\[
 \sum_r W(r,s)=n'(s),\qquad \sum_s W(r,s)=n(r).
 \tag{H219.2}
\]
The first identity uses the forward update. The second uses
\(\sum_s Z_{s-r}^{\dagger}\psi'(s)=(Z^\dagger Z\psi)(r)=\psi(r)\).
Consequently the antisymmetric edge flux \(W(r,s)-W(s,r)\) satisfies the exact local continuity equation. Summing over a region cancels internal edges and leaves its exact net transfer through the cut. This also gives the half-space reading \(\langle\psi,(Z^\dagger PZ-P)\psi\rangle\) for gain in the space projected by \(P\). Absolute convergence under the finite-range pairing extends these regional identities to square-summable states.

To assign values on axis faces, route an axial displacement along its bond. For a diagonal displacement split its transfer equally along the two shortest rectilinear paths. Orient increasing-coordinate bonds positively and do not route self-edges. The divergence of either path equals the transfer from its start to its end, so this gives the exact lattice equation
\[
 n'(i,j)-n(i,j)+J_x(i+\tfrac12,j)-J_x(i-\tfrac12,j)
   +J_y(i,j+\tfrac12)-J_y(i,j-\tfrac12)=0.
 \tag{H219.3}
\]
The symmetric routing is a convention; the total gained by a region follows directly from (H219.2). The transfer need not be a probability for an individual edge.

For constant \(\psi=v\) in a stencil neighborhood, \(\psi'=v\) there because \(Z(1,1)=I\). Counting routed signed crossings of one face gives
\[
 J_i=\sum_d d_i\,\operatorname{Re}\langle v,Z_dv\rangle
     =\langle v,A_i v\rangle,\qquad A_i=\sum_d d_i Z_d .
 \tag{H219.4}
\]
In particular the old leading current is the constant-field value of this true block current. For nonconstant data each face averages finitely many bilinear readings. If all relevant input and output vectors approach the same trace value \(v\), the face value converges to (H219.4). Componentwise rotations of the complete role frame, applied to the data and block together, preserve the pairings.

## 2. A single block reads coherence that every local Gram omits

For the real source convention in [the verifier](verify_exact.py), write \(e_0\) for the first standard role in the ordered factors (parity \(x\), parity \(y\), source, record). Place \(e_0\) at \((0,0)\) and \(\pm e_0\) at \((1,1)\), with zero elsewhere. The two preparations have exactly the same R36 density, currents and within-cell Gram at every input site. Their total squared norm is two. At output \((0,0)\) put \(a=Z_{-1,-1}e_0,\ b=Z_{0,0}e_0\). The native block gives
\[
 \|a\|^2=11/256,\qquad \|b\|^2=5/16,\qquad
 \langle a,b\rangle=-7/128 .
\]
Thus the new density is \(63/256\) for the plus sign and \(119/256\) for the minus sign. For the plus preparation the transfer *from* \((1,1)\) *to* \((0,0)\) is \(-3/256\). Normalizing the input state divides all these densities and transfers by two. No rule reading only the collection of input site Grams can give the correct next density for both preparations.

In the language of the old information paper's complementary cuts, the effective second detector here is \(Z^\dagger P_{(0,0)}Z\). The initial site projection conceals the relative sign. If the corresponding off-site coherence is actually erased, the output on these preparations is the arithmetic mean of their two outputs. The result concerns a particular native signed block acting on intact inputs. In a Hilbert representation (H219.1) is the real part of the two-time Kirkwood–Dirac weight; local continuity for discrete-time quantum walks and such signed weights have classical literature.

## 3. Finite-phase current and both bands

Use the symbol \(Z(q)=\sum_d e^{i q\cdot d}Z_d\) on a plane wave \(e^{-iq\cdot r}v\). The sum of displacement times signed transfer per cell is also the routed face current. It gives the Hermitian matrices
\[
 J_i(q;v)=\langle v,V_i(q)v\rangle,\qquad
 V_i(q)=-iZ(q)^\dagger\partial_{q_i}Z(q),\qquad V_i(0)=A_i .
 \tag{H219.5}
\]
Unitarity makes \(Z^\dagger\partial_i Z\) anti-Hermitian. For a finite packet the sum of its displacement transfers is the one-step change in its first position moment, by (H219.2). Formula (H219.5) is its Fourier-space multiplier when that moment is defined.

On a separated eigenphase band \(ZP=e^{i\omega}P\), differentiate this equation and project back onto the band. Terms from \(\partial_iP\) cancel and give \(PV_iP=(\partial_i\omega)P\). The off-diagonal blocks between distinct bands can contribute for a coherent mixture. For a precise native example use markers \(e^{iq_x}=-1,e^{iq_y}=1\), and the unit-normalized carrier proportional to \(v=e_2-3e_{10}+e_{13}\) in the same zero-based source order. The squared norm before normalization is 11. Direct computation gives the following principal submatrices on the indices \(2,10,13\):
\[
 V_x=\begin{pmatrix}-1/2&-1/2&0\\-1/2&1/2&0\\0&0&1/2\end{pmatrix},
 \qquad V_y=\begin{pmatrix}1/4&0&0\\0&1/4&-1/4\\0&-1/4&-1/4\end{pmatrix}.
\]
These are restrictions for expectation calculations, with no claim that the three-coordinate span reduces either operator. The normalized instantaneous current is \((15/22,15/44)\); its component in direction \((1,1)/\sqrt2\) equals \(45/(44\sqrt2)>1/\sqrt2\). Both band group velocities at this phase are zero: R35's cosine dispersion is stationary there and the bands are separated at eigenvalues \(+i,-i\). Hence both current matrices have zero diagonal band blocks and \(Z^\dagger V_i Z=-V_i\) here. The next block reverses this coherent current, so its two-block mean is zero. A plane wave can be used on a compatible finite periodic component grid; on the unwrapped lattice the same local quadratic example is reproduced for finitely many blocks by a packet constant in carrier on its finite dependence region.

The example is a counterexample to imposing R36's leading current cone on the **instantaneous signed transfer** at all finite frequencies. The original algebraic R36 readout evaluated on any one coefficient still obeys that cone. A single particle trajectory or a physical speed is not inferred. The finite support front and R35's band group-velocity bound concern different observations.

[Sources and exact checks](SOURCE_MAP.md)
