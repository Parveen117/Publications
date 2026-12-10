# QG-H211 — A transverse native current for marked cut traces

The R36 source has two native spatial directions. H198 and H203 studied
its restriction to fields independent of the second one. Restore that
coordinate \(y\) and observe at \(y=0\). Every prescribed analytic cut
matrix on this slice has a unique local analytic extension solving the
unmodified **two-spatial-direction leading equation**. On an H199 trace
the transverse current derivative cancels the previously computed
projected exchange. Every finite jet of the trace can also be realized
by actual finite real-frequency leading waves, with the entire
one-way incoming cut traces fixed. The latter statement holds even
with two fixed spatial periods. On a fixed local slice patch, finite
waves with unrestricted real spatial wavenumbers also approximate the
whole trace with a geometric error bound and exact incident axes.
These results distinguish
compatibility with native transport from a rule predicting which
trace is observed.

## 1. Exact analytic extension on a slice

Use H205's \(u=t/\sqrt2-x,\ v=t/\sqrt2+x\). Keep the original
observed real two-plane of component roles. The columns of
\(B=(b_+\ b_-)\) are the ordered characteristic channels. Rotate the
R36.13 channel frame by \(+\pi/8\). Then
\[
 A_x=\frac1{\sqrt2}\begin{pmatrix}1&0\\0&-1\end{pmatrix},
 \qquad
 A_y=-\frac1{\sqrt2}\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Constant frame conjugation preserves R36's algebraic readings. The
row action \(B_t+B_x A_x+B_y A_y=0\) is R36.17 in these coordinates.
Since \(A_y\) is invertible, it is equivalent to
\[
 B_y=\mathcal L B=2(\partial_u b_-\ \ \partial_v b_+),\qquad
 \mathcal L^2 B=4\partial_{uv}B.
 \tag{H211.1}
\]

**Theorem.** Given a real analytic trace \(C(u,v)\), the unique
real analytic germ with \(B(u,v,0)=C(u,v)\) and (H211.1) is
\[
 B=\sum_{j\ge0}\frac{4^j y^{2j}}{(2j)!}\partial_u^j\partial_v^j C
  +\sum_{j\ge0}\frac{4^j y^{2j+1}}{(2j+1)!}
       \partial_u^j\partial_v^j(\mathcal LC).
 \tag{H211.2}
\]
This is the constant-coefficient noncharacteristic analytic Cauchy
construction. Here convergence and uniqueness can be checked directly.

**Proof.** Extend \(C\) and \(\mathcal L C\) holomorphically to a local
bidisk. On a smaller closed bidisk let \(d_u,d_v>0\) be margins for
Cauchy's integral estimates, with both functions bounded on the enlarged
closed bidisk. Each mixed derivative of order \((j,j)\) is bounded by
its respective sup bound times \((j!)^2/(d_ud_v)^j\). Since
\(\binom{2j}{j}\ge4^j/(2j+1)\), the even terms on the smaller bidisk
are bounded by a constant times
\((2j+1)(|y|^2/(d_ud_v))^j\); the odd terms have the same convergence
radius. The series converges normally for \(|y|<\sqrt{d_ud_v}\).
Termwise differentiation on strictly smaller compact sets gives
(H211.1) and the prescribed trace. Conversely (H211.1) recursively
fixes every transverse Taylor coefficient of an analytic solution.
Reality follows from the real coefficients and data. This proof
alone does not put an arbitrary analytic germ in R36.16's finite
real-frequency class.

For \(M=B^{\mathsf T}B\) the native readouts in this frame are
\(n=M_{11}+M_{22},\ j_x=(M_{11}-M_{22})/\sqrt2,\ j_y=-\sqrt2 M_{12}\).
Equations (H211.1) and the product rule give, on the entire germ,
\[
 \partial_y j_y=-\sqrt2\big(\partial_v\|b_+\|^2+
                        \partial_u\|b_-\|^2\big)
                 =-(\partial_t n+\partial_x j_x).
 \tag{H211.3}
\]
No additional hidden role or new bulk interaction was used. Here
\(y\) labels R36's second native spatial argument. Identifying it
with a physical spacetime or orbit coordinate requires an additional
adapter.

If \(C\) is the prescribed H199 analytic development, the extension
therefore reproduces its projected Gram, marked spin and area on the
slice.
At its corner
\[
 B_y=0,\qquad B_{yy}=4C_{uv},\qquad
 (\partial_t\partial_y j_y)_0=2ab .
 \tag{H211.4}
\]
Indeed the cross-channel derivatives vanish at the one-way corner,
and H203 gives \(\partial_t K(0)=-2ab\) for
\(K=\partial_t n+\partial_xj_x\). More generally under H205's
one-way and corner area hypotheses the rightmost value is
\(2\det(r,s)\). The trace deficit at all points of the slice is
exactly \(2\det(C^{\mathsf T}C)\), since all actual components still
lie in the original measured real plane. For H199,
\(\|B_{yy}(0)\|_F\ge 2\sqrt2\,|ab|\), with equality precisely at
\(pq=-1/2\) in its chosen lift, by H199's mixed cut norm.
An arbitrary analytic trace failing the Einstein equations extends by
exactly the same procedure. The extra native-coordinate field away
from the slice has no imposed Einstein–Maxwell evolution. H198's
one-dimensional free-flow obstruction remains valid under its original
assumption.

## 2. Exact finite jets with both incident axes fixed

R36.16 explicitly constructs finite sums of real-frequency leading
waves. These admit a stronger realization of finite data than the
analytic extension alone would imply. Use R36's earned imaginary unit
\(\mathrm i\) to abbreviate real sine and cosine modes.

Consider one trace harmonic \(\exp[\mathrm i(nu+mv)]\) with
\(n,m>0\). Its time frequency is \((n+m)/\sqrt2\), and its signed
spatial coefficient in the exponent is \(m-n\) for \(x\). The
dispersion law permits the two signed transverse coefficients
\(k_y=\pm2\sqrt{nm}\). In the plus/minus channel basis the on-shell
coefficient condition reads
\[
 \begin{pmatrix}2m&-k_y\\-k_y&2n\end{pmatrix}
 \binom{d_+}{d_-}=0 .
 \tag{H211.5}
\]
For the two signs its kernel lines are spanned by
\((\sqrt n,\sqrt m)\) and \((\sqrt n,-\sqrt m)\), respectively.
They span the entire channel pair. Thus any specified amplitude of
this trace harmonic, independently in each real component direction,
is the trace of two admissible leading waves. Adding conjugates gives
a real trace. For \(m=0,n>0\) only the plus channel is allowed; for
\(n=0,m>0\) only the minus channel is allowed. The H199 free sine
seed has precisely these null modes and a constant.

**Theorem.** Take H199's free sine seed, or any fixed finite
one-way native seed satisfying the same constant wrong-channel
condition on each axis. Given any real cut jet of finite order \(N\)
whose restrictions to the two axes agree with the seed, there is
a finite native leading wave field with exactly those corner
derivatives and with both *entire* incident traces equal to the seed.
When the seed has spatial periods \(2\pi\) in \(x,y\), all the added
waves have these same periods. The amplitudes realizing the target
jet are additional preparation data.

**Proof.** For each integer \(d\ge1\) use the positive square
frequencies \(\nu_k=k^2,\ 1\le k\le d+1\). Put
\[
 f_d(z)=\mathrm i^{-d}d!\sum_{k=1}^{d+1}
 \frac{e^{\mathrm i\nu_k z}}{\prod_{l\ne k}(\nu_k-\nu_l)}.
 \tag{H211.6}
\]
Lagrange interpolation of \(x^j\) at the \(d+1\) distinct nodes shows
that the weighted sums of \(\nu_k^j\) are zero for \(0\le j<d\) and
one for \(j=d\), before the common prefactor. Consequently
\(f_d(0)=0\) and \(f_d(z)=z^d+O(z^{d+1})\).
For \(i,j\ge1\), set \(F_{ij}(u,v)=\operatorname{Re}[f_i(u)f_j(v)]\).
It vanishes identically on both axes, and its first nonzero homogeneous
term is \(u^i v^j\). Each frequency pair from the complex product has
\(n=k^2,m=l^2>0\); the conjugate supplies the opposite pair.
In (H211.5) both \(k_x=l^2-k^2\) and \(k_y=\pm2kl\) are integers.
Hence its real part with any fixed real matrix prefactor has a finite
native realization on the fixed spatial torus, and also on the full
plane. This torus is an optional restriction on allowed preparations;
no periodicity postulate about the physical example is needed.

Start with the seed, subtract its jet from the target and use each
residual coefficient of degree \(i+j=2\) to multiply \(F_{ij}\). At
each successive degree through \(N\), correct the new mixed residuals
by the corresponding \(F_{ij}\), dividing derivative residuals by
\(i!j!\) to obtain Taylor coefficients. Lower degrees and both axes
are preserved at every step. This proves the finite realization,
including all mixed components simultaneously. For separate jet
orders this procedure can select different finite preparations.
Agreement at every requested *finite* order therefore supplies no
fixed finite preparation realizing the full H199 germ.

## 3. Finite waves approximate the trace on a fixed local patch

For H199 or any analytic trace with the same complete axes as a
finite seed, one can choose finite leading-wave preparations with
uniformly decreasing error on a *fixed* observed patch.
Their real transverse wavenumbers need not all lie on a fixed
integer lattice. The preceding finite-jet theorem is the separate
result with fixed spatial periods.

Write \(z=e^{\mathrm i u}, w=e^{\mathrm i v}\) and
\(\xi=z-1,\eta=w-1\). Interpret the analytic trace defect
\(E=C-C_{\rm seed}\) in the local logarithm chart centered at \(z=w=1\).
It vanishes identically on either complex axis by analytic
continuation of its real incident data. Its convergent Taylor series
is therefore divisible by \(\xi\eta\). Since \(zw\ne0\) locally,
\[
 Q(\xi,\eta)=E/(zw\,\xi\eta)
\]
has removable singularities on both axes and is holomorphic nearby.
Choose \(0<R<1\) with \(Q\) holomorphic on a neighborhood of the
closed radius-\(R\) bidisk. Let \(M\) bound the absolute value of each
matrix entry there. Write \(Q_N\) for the Taylor polynomial including
all powers \(0\le i,j\le N\) in the two variables. On real
\(u,v\) use the trace
\[
 C_N=C_{\rm seed}+\operatorname{Re}[zw\,\xi\eta Q_N(\xi,\eta)] .
 \tag{H211.7}
\]
The factors enforce the *exact* entire incident traces of the seed.
After expansion as a polynomial in \(z,w\), all added harmonics have
\(1\le n,m\le N+2\) and their conjugates. Thus (H211.5) realizes every
\(C_N\) using a finite sum of genuine propagating native waves. These
waves may have incommensurate \(y\)-wavenumbers \(2\sqrt{nm}\).
The coefficients encode information from the chosen target \(C\).

For \(0<\theta<1,\ |\xi|,|\eta|\le\theta R\), Cauchy's estimate
bounds each Taylor coefficient of \(Q\) by \(M/R^{i+j}\). The
omitted terms with \(i>N\) or \(j>N\) have sum bounded by
\(2M\theta^{N+1}/(1-\theta)^2\). Since \(C\) is real on the real
slice, the error in the maximum-entry matrix norm satisfies
\[
 \|C-C_N\|_{\max}
 \le (1+\theta R)^2(\theta R)^2\,
             \frac{2M\theta^{N+1}}{(1-\theta)^2}.
 \tag{H211.8}
\]
The same pre-real-part holomorphic approximation controls derivatives
of any fixed order on smaller compact slice patches by Cauchy
estimates. H199's analytic extensions thus have actual finite waves
approximating their observed data on a fixed local domain. This
estimate controls neither preparation amplitudes nor convergence of
the extended fields at nonzero \(y\).

## 4. A stability and real-frequency boundary

Take the analytic boundary trace with one active role and channel
pair \((e^{\mathrm iN(u-v)},0)\), \(N\) a positive integer.
The actual real controls are its real and imaginary parts. Here
\(\partial_{uv}=N^2\) on that harmonic and (H211.2) gives
\[
 b_+=e^{\mathrm iN(u-v)}\cosh(2Ny),\qquad
 b_-=-\mathrm i\,e^{\mathrm iN(u-v)}\sinh(2Ny).
 \tag{H211.9}
\]
The trace is time independent and has spatial \(x\)-frequency \(-2N\).
At fixed \(y\ne0\) its extension grows exponentially in \(N\), while
any fixed finite-order Sobolev norm of the trace on a period grows
only polynomially. Thus no estimate from a fixed finite-order trace
Sobolev norm to even the spatial \(L^2\) norm at that depth can hold
uniformly for all these analytic traces. The same harmonic has
\(nm=-N^2<0\), requiring \(k_y^2=-4N^2\) in the dispersion relation.
It cannot itself be the exact global trace of a finite sum of
real-frequency native waves: distinct temporal/spatial trace
frequency pairs are linearly independent, and no permitted wave
supplies this pair. This explains why analytic germs, finite jets,
and exact global finite-source traces have different requirements.

For a propagating pair \(nm>0\) with \(n,m>0\), the transverse
Fourier amplitude is instead
\[
 P_y=\cos(2\sqrt{nm}\,y)I+
 \mathrm i\sin(2\sqrt{nm}\,y)
 \begin{pmatrix}0&\sqrt{n/m}\\\sqrt{m/n}&0\end{pmatrix}.
 \tag{H211.10}
\]
The opposite pair follows by complex conjugation. The multiplier norm
is bounded by \(1+2|y|\max(n,m)\), using \(|\sin z|\le |z|\) on
the real axis. The allowed pure null modes are constant in \(y\).
Consequently on propagating Fourier data with square-integrable
amplitude this continuation costs at most one tangential Sobolev
derivative via the Fourier multiplier estimate. The same bound
applies mode by mode to finite preparations, which need not have
finite norm on the whole plane. There is a grazing obstruction to a
uniform same-order amplitude bound: keep \(2\sqrt{nm}=k_0>0\) fixed
with \(\sin(k_0 y)\ne0\) and let \(n\) increase. A unit minus-channel
input then gives plus-channel amplitude
\(2n|\sin(k_0y)|/k_0\). This propagating growth is linear in the large
tangential frequency. The exponential example above uses frequencies
outside the propagating region.

The free two-dimensional transport admits many observed slice
histories. It supplies the required exchange kinematics but does
not assign the boundary trace, learn a Maxwell calibration, establish
a stable reconstruction from noisy data, or quantize the metric.

[Sources and exact verification](SOURCE_MAP.md)
