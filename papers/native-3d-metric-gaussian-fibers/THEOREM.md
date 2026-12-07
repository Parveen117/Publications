# QG-H12 — A shear-covariant family of 3D Gaussian field fibers

8 December 2026. A first three-spatial-dimensional response to LMD-T7's fixed-background shear obstruction. The construction moves the **metric label and covariance together** instead of demanding one scalar Gaussian measure be quasi-invariant under a non-isometric shear. It is an exact family on flat three-tori, not a dynamical quantum metric or a 3+1 gravity model.

## 1. Metrics, distributions and covariance

Let \(q\) be a constant positive-definite \(3\times3\) matrix with \(\det q=1\), viewed as a flat metric on \(\mathbb T^3=\mathbb R^3/\mathbb Z^3\). The volume is ordinary unit Lebesgue measure. On real Fourier distributions set
\[
\lambda_q(k)=\left(1+4\pi^2 k^Tq^{-1}k\right)^{-3/2},
\quad k\in\mathbb Z^3,\qquad
C_q=(1-\Delta_q)^{-3/2}.                         \tag{H12.1}
\]
In particular \(\lambda_q(0)=1\). For \(h>0\), let \(\mu_{q,h}\) be the centered Gaussian law whose Fourier covariance is \(hC_q\), with real-field conjugacy \(\widehat s(-k)=\overline{\widehat s(k)}\). Equivalently the real cosine/sine coefficients in each positive half-lattice are independent with the matching variance. This is a selected *scalar* distribution law, not a tensor gravity measure.

For every \(\delta>0\), the series defines a Gaussian random distribution in \(H^{-\delta}(\mathbb T^3)\): since \(q\) is positive definite,
\[
\mathbb E_{\mu_{q,h}}\|s\|_{H^{-\delta}}^2
 =h\sum_{k\in\mathbb Z^3}(1+|k|^2)^{-\delta}
       \lambda_q(k)<\infty.                          \tag{H12.2}
\]
The summand is \(O(|k|^{-3-2\delta})\). The ultraviolet covariance eigenvalues have the critical \(|k|^{-3}\) order, but no 3D Wick/GMC source or pointwise metric is defined here.

## 2. H12-T1: exact metric-and-field shear covariance

For \(B\in SL(3,\mathbb Z)\), let \(f_B(x)=Bx\bmod\mathbb Z^3\), \(P_Bs=s\circ f_B\) in the distributional pullback sense, and \(q'=B^TqB=f_B^*q\). Then
\[
\boxed{(P_B)_*\mu_{q,h}=\mu_{q',h}.}             \tag{H12.3}
\]
This is equality of probability laws on the distribution space, without a Radon–Nikodym derivative relative to \(\mu_{q,h}\). With \(\mathcal H_{q,h}=L^2(\mu_{q,h})\), the map
\[
(\mathcal U_B^q\psi)(s')=\psi(P_B^{-1}s'),
\quad \mathcal U_B^q:\mathcal H_{q,h}\longrightarrow
                    \mathcal H_{B^TqB,h}                 \tag{H12.4}
\]
is unitary. For \(C\in SL(3,\mathbb Z)\), these arrows compose exactly:
\[
\mathcal U_C^{B^TqB}\mathcal U_B^q
 =\mathcal U_{BC}^q.                              \tag{H12.5}
\]
There is a covariant **family of Hilbert fibers**, even when the two measures are singular if put in the same fixed coordinate fiber.

*Proof.* Fourier pullback permutes coefficients by
\(\widehat{P_Bs}(k)=\widehat s(B^{-T}k)\). Its variance is
\[
h\lambda_q(B^{-T}k)
=h\left(1+4\pi^2k^TB^{-1}q^{-1}B^{-T}k\right)^{-3/2}
=h\lambda_{B^TqB}(k).                              \tag{H12.6}
\]
The integer lattice map is bijective and respects the real-field pairing, so every finite Gaussian cylinder has exactly the target law. Countable cylinders determine the distribution law. Equation (H12.3) proves the norm identity for (H12.4). Finally \(P_C P_B=P_{BC}\), and \(C^T(B^TqB)C=(BC)^Tq(BC)\), proving (H12.5). \(\square\)

## 3. H12-T2: the old singularity remains, without contradiction

Take \(q=I\) and LMD-T7's volume-preserving shear
\[
A=\begin{pmatrix}1&-2&-2\\0&1&0\\0&0&1\end{pmatrix},
\quad q_A=A^TA,\quad A^{-T}e_1=(1,2,2).
\]
The law of \(s\circ f_A\) is exactly \(\mu_{q_A,h}\), while
\(\mu_{q_A,h}\perp\mu_{I,h}\) as laws of scalar fields in the *same fixed Fourier coordinates*. Indeed, along \(k=ne_1\),
\[
\frac{\lambda_{q_A}(ne_1)}{\lambda_I(ne_1)}
=\left(\frac{1+4\pi^2n^2}{1+36\pi^2n^2}\right)^{3/2}
\longrightarrow\frac1{27}.                         \tag{H12.7}
\]
The normalized real cosine coefficients on this ray are independent under either law. Their empirical mean square tends almost surely to \(1\) under \(\mu_I\), and to \(1/27\) under \(\mu_{q_A}\): apply the strong law to the bounded-variance centered squares and Cesàro convergence to (H12.7). The two full-measure sets are disjoint. Thus moving from \(q\) to \(f_A^*q\) gives exact covariance **across fibers** while the fixed-\(q\) quasi-invariance demand still fails.

## 4. What has moved, and what has not

The metric \(q\) here is an external flat label; it has not been quantized or made to satisfy Einstein constraints. The field is scalar, and the construction has no time variable, gravitational Hamiltonian, source Wick measure, local apparatus, tensor degrees of freedom or physical inner product derived from 3+1 constraints. A unitary between fibers is not a unitary material-flow generator on one fixed Hilbert space. In particular, H12 does not undo LMD-T7 or import the one-dimensional LMD density/current algebra.

The exact new gate is now clear: specify a joint metric–field source state/measure and an action of 3D spatial diffeomorphisms on it, then derive a positive density and canonical/gravitational constraints. The flat Gaussian fiber family supplies a consistent covariance test for that attempt. Extending it to nonconstant metrics requires additional spectral and measure-domain work.

## Dependencies and review

- [LMD-T7](../native-logarithmic-material-density/THEOREM.md): fixed scalar 3D shear singularity and its sample-statistic proof.
- [QG-H6](../native-lmd-all-mode-flow/THEOREM.md): one-dimensional chart-indexed POVM family, used as a comparison of *types*, not imported as 3D gravity.
- Zachary A. Gelbaum, *Fractional Brownian Fields over Manifolds*, Trans. Amer. Math. Soc. 366 (2014), DOI [10.1090/S0002-9947-2014-06106-0](https://doi.org/10.1090/S0002-9947-2014-06106-0): credited spectral-manifold Gaussian-field method; H12's flat-torus covariance and shear proof are explicit here.

Review the \(B^{-T}\) Fourier orientation, \(B^TqB\) metric pullback, the distinction between equality across fibers and singularity in a fixed fiber, and the absence of a physical 3+1 constraint construction. Written analytic result.
