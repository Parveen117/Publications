# EFE-1, EFE-2 and EFE-4 · Which field equation survives a cut?

[Overview](README.md) · [Finite calculus](CALCULUS.md) · [Solutions](SOLUTIONS.md) · [Two strands](STRANDS.md) · [Lineage](SOURCES.md)

Consider two histories with the same retained AB reading. What information must be passed through B to predict the response at BC? For gravity a strong test is to recover **the entire operator on deviations**, including the part that survives zero Ricci curvature. Matching one contraction would leave this question open.

## EFE-1 · An invertible local translation

Fix the smooth, oriented, time-oriented four-dimensional sector with signature $(-+++)$ and a nonsingular coframe $e^a{}_\mu$. Take the bracket of endomorphisms in the order $[X,Y]=XY-YX$. Write $R_{ij}=[\nabla_i,\nabla_j]$ in commuting coordinates and $\mathrm{Ric}_{nj}=R^i{}_{nij}$. Indices $a,b$ label frame positions and $i,j$ coordinate directions. The coupling is $\kappa=8\pi G_N/c^4$ in conventional units. Later examples use $c=1$.

**Coefficient construction.** Use [NP-1](../ugd-kahler-propagation/NATIVE_PROPAGATION_ACTION.md) in the two-factor EMK algebra. The canonical cut swap is $K_c$. Define

$$
R_*=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
K=K_cR_*=\mathrm{diag}(1,-1),\quad L=KR_*=-K_c.
$$

Thus $K^2=I$, $R_*^2=-I$, $KR_*=-R_*K$. With $\tau=\mathrm{tr}_{\mathbb R}/4$ and $\eta=\mathrm{diag}(-1,1,1,1)$ choose

$$
(\gamma_0,\gamma_1,\gamma_2,\gamma_3)
=(R_*\otimes I,\ K\otimes K,\ K\otimes L,\ L\otimes I).
$$

Their anticommutator is $2\eta_{ab}I$. This choice of module and four directions is an input. Set $E_i=e^a{}_i\gamma_a$. The forward and inverse component maps are

$$
g_{ij}=\tau(E_iE_j),\qquad e^a{}_i=\tau(\gamma^a E_i),\qquad E^i=g^{ij}E_j .
$$

The inverse recovers a given vector-grade realization. A metric alone specifies a class of coframes up to local Lorentz gauge with compatible orientations. The positive response metric of EFE-2 does not select this signature.

**Connection.** Write $\Gamma_i$ for the tangent connection matrices, $(\Gamma_i)^k{}_j=\Gamma^k{}_{ij}$ in coordinates, and $B_i$ for the Lorentz connection in the vector representation. Define

$$
B_i=(e\Gamma_i-\partial_i e)e^{-1},\qquad
\Omega_i=\frac14 (B_i\eta^{-1})^{ab}\gamma_a\gamma_b,\qquad
F_{ij}=\partial_i\Omega_j-\partial_j\Omega_i+[\Omega_i,\Omega_j].
$$

Here $B_i^\top\eta+\eta B_i=0$. A vector-grade field differentiates as $D_i X=\partial_iX+[\Omega_i,X]$. Demand the torsion equation $D_iE_j-D_jE_i=0$. The product rule and trace cyclicity give metric compatibility. Indeed $D_iE_j=\Gamma^k{}_{ij}E_k$, so differentiating the trace pairing yields $\partial_i g=\Gamma_i^\top g+g\Gamma_i$. Torsion freedom selects the Levi-Civita connection. The trace here is on coefficients. The trace of a covariant two-tensor below uses $g^{-1}$.

**Reversal proof.** The identity $[\gamma_a\gamma_b,\gamma_c]=2(\eta_{bc}\gamma_a-\eta_{ac}\gamma_b)$ yields $[\Omega_i,\gamma_b]=(B_i)^a{}_b\gamma_a$. Recover $B_i$ by taking the pairing with $\gamma^a$, then $\Gamma_i=e^{-1}(\partial_i e+B_i e)$. Apply the commutator of the two derivatives to $E_n$. This gives

$$
[F_{ij},E_n]=E_k R^k{}_{nij},\qquad
R^k{}_{nij}=\tau(E^k[F_{ij},E_n]).
$$

For a noncoordinate frame $[X_i,X_j]=c^l{}_{ij}X_l$ subtract $c^l{}_{ij}D_l$ from the derivative commutator, hence $c^l{}_{ij}\Omega_l$ from the curvature formula with directional derivatives. The torsion equation likewise acquires $-c^l{}_{ij}E_l$. These terms matter in [EMK-C1](../emk-ugd-algebra/CONNECTION_CALCULUS.md). Its three inner derivations are algebra directions. They do not specify the spatial axes of a spacetime experiment.

**Field balance.** Define $\mathcal R_{nj}=\tau(E^i[F_{ij},E_n])$, $\mathcal R=g^{nj}\mathcal R_{nj}$ and the vector-grade stress reading $\mathcal T_j=E^n T_{nj}$. Take symmetric metric matter with a separately specified action and no independent connection source. The equivalent EMK balance can be written

$$
\boxed{\quad E^n\tau(E^i[F_{ij},E_n])
       +(\Lambda-\tfrac12\mathcal R)E_j-\kappa\mathcal T_j=0 .\quad}
$$

Pair this with $E_m$ to get $\mathrm{Ric}_{mj}-(R/2)g_{mj}+\Lambda g_{mj}=\kappa T_{mj}$. Conversely multiply all four rows by $E^m$ and sum. Nondegeneracy and restriction to the vector grade make both implications exact. Raising or lowering $T$ with the wrong metric would spoil this equivalence. Off shell the same calculation transports **a nonzero residual**. Changing the stress law or action can therefore be tested without defining matter to be whatever cancels the geometry.

**What selects this equation?** The existing [MG-1–MG-7](../ugd-kahler-propagation/NATIVE_METRIC_DYNAMICS.md) admits a specified polynomial trace action. With $J_V=\gamma_0\gamma_1\gamma_2\gamma_3$, exterior products understood, its gravitational bulk terms are

$$
S_g=-\kappa^{-1}\int\tau((J_V+\gamma I)E E F)
       +\frac{\Lambda}{24\kappa}\int\tau(J_V E^4).
$$

$J_V^2=-I$ differs from the cut involution. The trace with $J_V$ gives $-\epsilon_{abcd}$ on four ordered generators. Nonzero Palatini coefficient, real Holst parameter $\gamma$ and no connection-coupled source give zero torsion by connection variation. Then the Holst coframe term vanishes by the first Bianchi identity. The remaining density is $(R-2\Lambda)\sqrt{-g}/(2\kappa)$. With $\delta S_m=\frac12\int\sqrt{-g}\,T^{ij}\delta g_{ij}$, all ten metric variations are reached because any symmetric $h$ has lift $\delta e=\frac12 e g^{-1}h$. The six missing frame variations are Lorentz gauge. This is a conditional action derivation and the preceding equation is a translation. Neither argument proves that only this action is admissible. Pure Holst, a degenerate coframe, a torsion source, or a higher-curvature term changes a premise. The matter equations remain separately required.

## EFE-2 · Three different geometric data

1. **Response tensor.** Use the [represented quarter-turn](../uncut-cut-measurement/QUANTUM_EMK_LOCAL_GEOMETRY.md) with $H>0$, $Z^2=-I$, $Z^\top H=-HZ$. For two real response columns $Y$ write $G_Y=Y^\top H Y$, $A_Y=-Y^\top H ZY$, $Q_Y=G_Y+iA_Y$. This $i$ represents the cut quarter-turn under the supplied intertwiner. With $\det G_Y>0$, $\chi=\det A_Y/\det G_Y$ lies in $[0,1]$ by Cauchy–Schwarz after orthogonalizing the columns. Both determinants scale by $(\det U)^2$ under $Y\mapsto YU$. Thus $\chi$ is basis invariant but loses orientation. For $Y=(e_1,e_2+e_3)$, $H=I$ and $Z=R_*\oplus R_*$, $\chi=1/2$. A projection commuting with $Z$ onto the first pair changes it to one.
2. **Master connection.** The [EMK-T1](../emk-ugd-algebra/README.md) mixed bracket survives separately flat channels. For constant coefficients in commuting directions $(R_*,0)$ and $(0,K)$, the sum has curvature $2R_*K$. Even this need not be the metric curvature. [R10](SOURCES.md) requires a smooth surjective $C$ with $\nabla_X(Cv)=C D_Xv$ throughout a patch. Differentiating twice gives $R^\nabla C=CF^D$. Equality of a single trace at one event is weaker.
3. **Seam metric.** In the coordinates $u=(x+y)/\sqrt2$, $v=(y-x)/\sqrt2$, the swap sends $v$ to $-v$. On the reflection-symmetric metric $g_S=A(v)^2du^2+dv^2$, write $W=A^2>0$. The two nontrivial Christoffel types are $W'/(2W)$ in $\Gamma^u{}_{uv}$ and $-W'/2$ in $\Gamma^v{}_{uu}$. Thus

$$
K_S=-\frac{A''}{A}=\frac{(W')^2}{4W^2}-\frac{W''}{2W}.
$$

Normalize $A(0)=1$ and $A'(0)=0$. The response proposal $b=A''(0)=\chi/\ell^2$ needs an independent length $\ell$. It fixes $K_S(0)=-b$ but leaves all higher even derivatives free. Reversing gives $\chi=-\ell^2K_S(0)$ only under that calibration and only if the inferred value is in range. It does not recover $Y$, orientation or sheets.

**The older physics repository makes a stronger, different prediction.** In [R12 §5](SOURCES.md) the observation has equal tags, continuation probability $0<r<1$, square-zero $N=E_{31}$, $Q_0=\mathrm{diag}(1,1,1,0)$ and inverse movements $T_\pm=I\pm c_s v N$. The tagged information equation is

$$
M=(1-r)Q_0+\frac r2\sum_\pm T_\pm^\top M T_\pm
= (1-r)Q_0+r(M+c_s^2v^2N^\top M N).
$$

Since $X\mapsto N^\top X N$ squares to zero, the unique solution is $M=Q_0+bv^2E_{11}$ with $b=rc_s^2/(1-r)$. Pulling back to the first two modes gives **the full profile** $W=1+bv^2$, $K_S=-b/(1+bv^2)^2$. With known $r$, only $|c_s|$ is recovered. Erasing the tags at the anchored zero-state experiment loses the quadratic cost in R12. R12 uses locally anchored experiments. Its positive response cost alone supplies no global circumference measurement. The comparison $rc_s^2/(1-r)=\chi/\ell^2$ is a cross-calibration to test. Neither derivation imposes that equality or turns a Fisher metric into a physical gravitational metric.

## EFE-4 · Conservation before and after projection

The full covariant Jacobi identity gives $D_{[i}F_{jk]}=0$ in a coordinate frame. With metric-compatible torsion-free descent this becomes the second differential Bianchi identity. Contract first on one curvature index and then with the inverse metric to obtain $\nabla^i\mathrm{Ric}_{ij}=\partial_jR/2$. Thus $\nabla^iG_{ij}=0$ and any solution with constant $\kappa\ne0,\Lambda$ has $\nabla^i T_{ij}=0$. In reverse, a divergence-free source only makes the field residual divergence-free. For example flat space with $T=0$ and $\Lambda\ne0$ fails the field equation despite conservation.

A constant involution splits connection coefficients $a_i$ and curvature $f_{ij}$ into even and odd parts by conjugation. The even projection of the full identity reads

$$
\sum_{\rm cyc}(\partial_i f^e_{jk}+[a_i^e,f^e_{jk}])
=-\sum_{\rm cyc}[a_i^o,f^o_{jk}],\qquad
f^e_{ij}=f_{ij}(a^e)+[a_i^o,a_j^o].
$$

For $a_1=E_{12},a_2=E_{23},a_3=E_{31}$ and involution $\mathrm{diag}(1,1,-1)$, the left side is $\mathrm{diag}(1,-1,0)$ and the odd commutator sum is its negative. They cancel in the full law. A moving involution adds derivative terms. One cannot declare this internal matrix current to be a symmetric conserved spacetime stress.

### A complementary observation experiment

This is a local algebraic observation model. Assume direct access to $S(v,v)$ for $S=G-\kappa T$ in a fixed orthonormal frame. No device implementing it is assumed. Test the field equation without presupposing that $S=-\Lambda g$.

Take $u$ unit timelike and $e_i$ three orthonormal spatial directions. Six null vectors $u\pm e_i$ recover $S_{0i}$ by quarter differences and $S_{00}+S_{ii}$ by averages. Three more null vectors $u+(3e_i+4e_j)/5$ for $i<j$ give $S_{ij}$ after subtracting known terms and dividing by $24/25$. The exact blind space is $\mathbb Rg$, since every null vector kills $g$. Nine are necessary for a nine-dimensional image with one scalar per linear query. A timelike reading at $u$ then fixes $S_{00}$, hence all ten entries. If the full consistency test succeeds, $S_{00}=\Lambda$ in this model. This cannot separate a stress proportional to $g$ from a bare cosmological term without independent input.

With common additive offset $d$, record $y(v)=S(v,v)+d$. One calibrated repetition at $2k$ for the first null vector $k$ gives $d=(4y(k)-y(2k))/3$. The eleven linear unknowns now have eleven independent rows. With separate absolute error at most $\epsilon$ per reported value, the exact worst-case bound for this unconstrained reconstruction of $S_{00}=y(u)-d$ is $8\epsilon/3$ by the coefficient sum, attained by aligned errors. This needs access to absolute scale on the ray. A normalized direction-only readout cannot perform that repetition.

[Algebra checks](algebra.py) · [Independent geometric checks](geometry.py) · [Response and projection checks](helix.py)

