# QG-H23 — Fourier resolution rate and transported frames

8 December 2026. H19–H22 classify an ideal complete scalar-field record. Here a finite Fourier detector has a quantitative resolution law. Fixed-coordinate comparison of anisotropic flat metrics makes Hellinger affinity exponentially small in the number of modes. If the metrics are related by a torus shear and the Fourier frame moves with the metric and field, the matched observations have identical laws. These are statements about a selected Gaussian model, not a physical gravity detector.

## 1. H23-T1: a positive fixed-coordinate rate

Let q be a constant symmetric positive 3-by-3 matrix with determinant one, and compare H12's Gaussian law at q to that at I with the same h>0. Use the cube S_N={k in Z^3: |k_i|<=N}. Observe the real zero mode and sine/cosine coordinates for each nonzero pair k,-k. H20's selected vacuum noisy configuration has the same variance ratios because its common factor of two cancels. For nonzero k,

\[
r_q(k)=\frac{\lambda_q(k)}{\lambda_I(k)}
=\left(\frac{1+4\pi^2k^Tq^{-1}k}{1+4\pi^2|k|^2}\right)^{-3/2},
\quad a(r)=\left(\frac{2\sqrt r}{1+r}\right)^{1/2}.
                                                        \tag{H23.1}
\]

One real Gaussian coordinate has affinity a(r). Each positive half-lattice pair supplies two real coordinates, so summing one factor for every nonzero k counts exactly those two. The zero-mode factor is one:

\[
-\log A_N(q,I)=\sum_{k\in S_N\setminus\{0\}}F(r_q(k)),
\quad F(r)=-\log a(r)=\frac12\log\cosh\left(\frac12\log r\right).
                                                        \tag{H23.2}
\]

Put omega(x)=x/|x| for x nonzero and define the cube-cutoff coefficient

\[
c_\square(q)=\int_{[-1,1]^3}
 F\left[(\omega(x)^Tq^{-1}\omega(x))^{-3/2}\right]dx.
                                                        \tag{H23.3}
\]

The origin has measure zero. For every q different from I,

\[
\boxed{c_\square(q)>0,\qquad
-\log A_N(q,I)=c_\square(q)N^3+O_q(N^2).}           \tag{H23.4}
\]

All finite cylinders overlap, while their complete fixed-coordinate laws are singular. For equal priors the optimal binary classification error for these specified finite observations obeys

\[
P_{e,N}\leq \tfrac12 A_N(q,I)
=\tfrac12\exp[-c_\square(q)N^3+O_q(N^2)].          \tag{H23.5}
\]

This is an upper bound, not an exact classification-error exponent.

*Proof.* Uniform ellipticity gives r_q(k)=R_q(omega(k))+O_q(|k|^{-2}), where R_q(omega)=(omega^Tq^{-1}omega)^(-3/2). All ratios lie in a compact positive interval, so applying smooth F preserves this error. Its sum is O_q(N) in three dimensions. The bounded homogeneous angular function f_q(x)=F(R_q(omega(x))) has gradient O_q(1/|x|) away from zero. Unit lattice cells in the shell of radius j contribute O_q(j^2/j)=O_q(j) to the sum-versus-integral error. The origin cells are bounded and cube boundary cells contribute O_q(N^2). Thus the lattice sum of f_q is N^3 times its integral on [-1,1]^3 plus O_q(N^2). If c vanished, the quadratic form omega^Tq^{-1}omega would equal one in all directions by continuity, forcing q=I; otherwise F>0 on an open angular set. Finally P_e=(1/2) integral min(p_N,q_N) <= (1/2) integral sqrt(p_N q_N)=A_N/2. \(\square\)

## 2. H23-T2: a cubic finite Fisher tangent

Let H=H^T be nonzero and traceless, with q_t=exp(tH), hence det q_t=1. Differentiating the covariance ratio at t=0 gives

\[
d_H(k)=\left.\frac{d}{dt}\log r_{q_t}(k)\right|_{0}
=\frac32\frac{4\pi^2 k^THk}{1+4\pi^2|k|^2}.       \tag{H23.6}
\]

The classical Fisher form for these real Gaussian coordinates is

\[
g_N(H,H)=\frac12\sum_{k\in S_N\setminus\{0\}}d_H(k)^2,
\quad
\boxed{\lim_{N\to\infty}\frac{g_N(H,H)}{N^3}
=\frac98\int_{[-1,1]^3}(\omega(x)^TH\omega(x))^2dx>0.}
                                                        \tag{H23.7}
\]

For each fixed N, -log A_N(q_t,I)=t^2 g_N(H,H)/8+O_N(t^3). Uniformly in direction, the rate coefficient expands as

\[
c_\square(e^{tH})=\frac9{64}t^2
\int_{[-1,1]^3}(\omega(x)^TH\omega(x))^2dx+O_H(t^3).
                                                        \tag{H23.8}
\]

Each centered normal variance score has Fisher d^2/2. The bounded summands converge away from the origin to the angular integrand, and Riemann sums converge. A nonzero symmetric quadratic form is nonzero on an open angular set. Finally F(1+z)=z^2/16+O(z^3) yields the coefficients. The positive N^3 divergence is a finite flat precursor of H21's missing full-field anisotropic Fisher tangent. It does not affect H21's finite conformal tangent.

## 3. H23-T3: a shear-transported frame gives affinity one

For H12's nonorthogonal B in SL(3,Z), set q_B=B^TB. The same fixed-coordinate cube S_N has the decaying affinity (H23.4). In a transported observation, instead match the baseline field on S_N to the pulled-back q_B field on B^TS_N, pairing ell with k=B^T ell. H12's identity gives

\[
\widehat{P_Bs}(B^T\ell)=\widehat s(\ell),\qquad
\lambda_{q_B}(B^T\ell)=\lambda_I(\ell).            \tag{H23.9}
\]

The matched finite data vectors therefore have identical joint laws and affinity one for every N. H22's selected independent u,v vacuum law likewise matches after transporting scalar and dual-density test labels. Under the fixed Fourier cube its joint affinity is A_N^2 because the inverse v variance ratios have the same one-mode affinity.

Thus a fixed-chart statistical rate can be positive even for shear-related, geometrically equivalent labels. It cannot on its own distinguish physical geometries modulo diffeomorphisms. Any physical comparison must specify how its detector labels, rods and resources move.

## 4. Boundary, dependencies and review

The global cube has O(N^3) ideal real observation channels. This result does not price local hardware, energy, additional noise or backreaction. The flat metric is external: there is no quantum metric action, gauge reduction or 3+1 gravitational constraint solution.

- [H12](../native-3d-metric-gaussian-fibers/THEOREM.md): Fourier covariance, shear transport and original 1/27 ray.
- [H19](../native-3d-conformal-gaussian-sectors/THEOREM.md) and [H20](../native-conformal-metric-affinity/THEOREM.md): full-law boundary and Gaussian product affinity.
- [H21](../native-conformal-information-metric/THEOREM.md) and [H22](../native-dual-detector-metric-affinity/THEOREM.md): Fisher convention and selected dual-channel reciprocity.
- [Bolin and Kirchner](https://arxiv.org/abs/2101.07860): general fractional Gaussian equivalence context. The explicit cube rate and transported-cutoff comparison are proved here.

Review the two-real-mode count, 9/8 and 9/64 coefficients, the B^T versus B^{-T} orientation, and dependence on cutoff shape. Written theorem with finite regression; no laboratory claim.
