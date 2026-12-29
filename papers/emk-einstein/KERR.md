# EFE-5 | Rotating geometry and the charge-sign ambiguity

[Exact calculation](kerr.py) · [Programme](README.md)

Can a frame description retain the mixed time and azimuth component of a rotating metric? In the local Kerr family the answer is yes. The check recovers the entire curvature operator before taking its Ricci trace. The charged family gives a further test. It has zero Ricci scalar yet generally fails the vacuum equations, and its metric cannot identify the sign of its electric charge.

## 1. Chart and input

Use signature $(-,+,+,+)$, geometrized units, $\Lambda=0$ and the Boyer–Lindquist chart $(t,r,x,\phi)$ with $x=\cos\theta$. Adopt the Kerr–Newman ansatz with mass parameter $M$, signed rotation parameter $a$ and signed charge parameter $Q$. Put

$$
w=1-x^2,\quad B=r^2+a^2,\quad \Sigma=r^2+a^2x^2=B-a^2w,
\qquad H=2Mr-Q^2,\quad \Delta=B-H.
$$

Work where $|x|<1$, $\Sigma>0$ and $\Delta>0$. Define a coframe $e$ with rows

$$
e^0=dt-aw\,d\phi,\qquad e^1=dr,\qquad e^2=dx,\qquad e^3=B\,d\phi-a\,dt
$$

and diagonal internal metric

$$
h=\operatorname{diag}(-\Delta/\Sigma,\Sigma/\Delta,\Sigma/w,w/\Sigma).
$$

Let $\Gamma_b$ have the normalized trace pairing $\tau(\Gamma_b\Gamma_c)=\eta_{bc}$. The orthonormal construction is $E_i=\sum_b\sqrt{|h_{bb}|}\,e^b_i\Gamma_b$. Pairing these coefficients gives the exact rational contraction

$$
g_{ij}=\tau(E_i E_j)=(e^\top h e)_{ij}.
$$

The script keeps the weights $h$ in the internal metric, including their derivatives. This is the change of frame by the diagonal square roots, with no square roots needed in the calculation. Expanding gives

$$
ds^2=-(1-H/\Sigma)dt^2-\frac{2awH}{\Sigma}dt\,d\phi
+\frac{\Sigma}{\Delta}dr^2+\frac{\Sigma}{w}dx^2
+w\left(B+\frac{a^2wH}{\Sigma}\right)d\phi^2 .
$$

The determinant of the $t,\phi$ block is $-\Delta w$, and $\det g=-\Sigma^2$. The off-diagonal metric entry is half the mixed coefficient of the line element.

## 2. Two independent curvature calculations

The coordinate calculation takes the Levi-Civita symbols of $g$ and builds the endomorphisms $R_{ij}=\partial_i\Gamma_j-\partial_j\Gamma_i+[\Gamma_i,\Gamma_j]$, where $\Gamma_i$ here denotes a matrix of Christoffel symbols. The Ricci convention is $R_{nj}=R^k{}_{nkj}$.

The second calculation uses the dual frame $X_c=P^i_c\partial_i$ with $P=e^{-1}$. Obtain $C^b{}_{cf}=-de^b(X_c,X_f)$ and write $[X_c,X_f]=C^b{}_{cf}X_b$. For $\nabla_{X_f}X_c=L^b{}_{cf}X_b$, the Koszul formula gives, for each fixed $b,c,f$ with no implicit sum,

$$
2h_{bb}L^b{}_{cf}=X_f h_{cb}+X_c h_{fb}-X_b h_{fc}
-h_{ff}C^f{}_{cb}+h_{cc}C^c{}_{bf}+h_{bb}C^b{}_{fc}.
$$

Compute $A_i{}^b{}_c=\sum_f e_i^f L^b{}_{cf}$ and $F^A_{ij}=\partial_i A_j-\partial_j A_i+[A_i,A_j]$. The relation $A_i=e\Gamma_i P-(\partial_i e)P$ follows by differentiating the frame components $ev$ of a tangent vector. Applying two derivatives in opposite orders yields the forward and reverse identities

$$
F^A_{ij} e=eR_{ij},\qquad R_{ij}=P F^A_{ij}e .
$$

The verifier uses the Koszul formula directly to compute $A_i$ independently of the coordinate symbols. It checks all $6\times16=96$ entries of the first identity, including zero entries, and $Pe=I$. Projection and contraction therefore recover the same Einstein tensor. This comparison tests a smooth, invertible tangent realization. General carriers with a nontrivial hidden kernel require their own descent conditions.

## 3. Vacuum, matter and limiting controls

For $Q=0$, all sixteen Ricci entries vanish as rational functions with $M,a$ free. The equatorial component $R^r{}_{xrx}=-M/r$ at $x=0$ survives for $M\ne0$. Zero Ricci curvature permits a tidal response. Setting $a=Q=0$ gives the Schwarzschild metric with $g_{xx}=r^2/(1-x^2)$. Setting $M=Q=0$ at arbitrary $a$ gives zero full curvature in oblate coordinates.

For the independently specified electromagnetic potential $\mathcal A=-Qr\,e^0/\Sigma$, set $\mathcal F=d\mathcal A$. The charged identities checked in the script are

$$
d\mathcal F=0,\qquad \partial_i(\Sigma\mathcal F^{ij})=0,\qquad
G_{ij}=2\left(\mathcal F_{ik}\mathcal F_j{}^k
-\tfrac14 g_{ij}\mathcal F_{kl}\mathcal F^{kl}\right).
$$

The factor two includes the adopted coupling and Maxwell normalization. In particular $R=0$ while $R_{rr}=-Q^2/(\Sigma\Delta)$, a direct failure of a vacuum test based on a scalar trace alone.

## 4. What the metric recovers

In the fixed chart with oriented azimuth and $H\ne0$,

$$
a=-\frac{g_{t\phi}}{w(1+g_{tt})},\quad H=(1+g_{tt})(r^2+a^2x^2),
\quad M=\tfrac12\partial_r H,\quad Q^2=2Mr-H .
$$

This uses calibrated coordinates, a radial derivative at fixed $x$, and the declared family. Flipping $a$ changes the mixed sign, equivalent to reflecting $\phi$ when orientation is free. Flipping $Q$ preserves every metric entry and reverses $\mathcal F$. A calibrated signed electromagnetic measurement could break that ambiguity. A gravitational measurement of this metric alone cannot.

## 5. Reproduction and scope

Run `python3.12 -IB kerr.py` with SymPy 1.14.0. All 351 checks use exact rational functions or their algebraic specializations in $\mathbb Q(r,x,M,a,Q)$. They test the displayed ansatz and its reverse identities on the regular chart. Horizon extension, global uniqueness, formation, stability and a derivation of the ansatz from primitive cuts lie outside these checks.

Classical inputs are documented by [Visser, *The Kerr spacetime*](https://arxiv.org/abs/0706.0622) and [Adamo and Newman, *The Kerr-Newman metric*](https://arxiv.org/abs/1410.6626). The calculation above fixes its own signature, orientation and electromagnetic normalization.
