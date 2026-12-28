# EFE-11 · Which field equation can three spatial cuts select?

[Results](CONTINUATION.md) · [EMK coefficient maps](TRANSLATION.md) · [Finite recovery](COMPASS.md) · [Symbolic controls](selection.py)

**Question.** Suppose three spatial cuts at one event supply the whole geometric input for predicting the energy density seen by an observer. What restrictions follow if this prediction is a component of the same stress tensor for every observer?

**Answer.** Under the assumptions below, a nontrivial universal rule is affine in the sum of the three ambient sectional curvatures. The resulting tensor equation is Einstein's with two free constants. This proof starts from a restriction on what an observer can read. It does not vary a gravitational action or assume additivity, linearity, continuity of the response, or stress conservation. The restriction itself is a strong physical hypothesis. We also derive a version for a restricted set of admitted events and give failure cases.

## 1. What one cut measures

Use the smooth four-dimensional, time-oriented Lorentz sector of [EFE-1](TRANSLATION.md), signature $(-+++)$, Levi-Civita connection and the [R10 descent and formal mixed arrows](CALCULUS.md). Fix an event. Let $n$ be unit future timelike and $x,y$ an orthonormal pair perpendicular to $n$. Use $R(x,y,z,w)=g(x,R(z,w)y)$. The scalar of interest is

$$
K(x,y)=R(x,y,x,y)=\tau(E_x[F_{xy},E_y]).
$$

Here $E_x$ is vector grade, $F_{xy}$ is spin curvature and $\tau$ is the normalized real trace. Descent or calibration to the tangent connection is essential. A generic master commutator need not have this interpretation.

### Two nonnegative responses give a signed result

For transport around the oriented rectangle of [EFE-3](CALCULUS.md), let $U(t,u)=I-tuR(x,y)$ in the mixed jet algebra, with $t^2=u^2=0$. Compare the two positive quadratic readings

$$
H_n=g+2n^\flat\otimes n^\flat,\qquad
P_\pm=H_n(x\pm Uy,x\pm Uy),\qquad
D=(P_+-P_-)/4 .
$$

In the observer frame $H_n$ is Euclidean. Polarization gives $D=H_n(x,Uy)=g(x,Uy)$ since $x\perp n$. Thus $K=-[tu]D$ with the stated loop order. Equal additive offsets between the channels cancel. Unknown gain or unequal drift requires calibration. The sum of the two channels alone loses the cross term. This prescription needs coherent access to both combinations of the same transported vector. It is a mathematical readout model, with no claim of a demonstrated detector.

For smooth finite rectangles take the negative central mixed difference
$-\sum_{i,j=\pm1}ijD(ih,jh)/(4h^2)$. Assume each raw $P_\pm$ has error at most $\epsilon$, and $|D_{tttu}|,|D_{tuuu}|\le M$ on the square. Then

$$
|\widehat K-K|\le \epsilon/(2h^2)+Mh^2/3 .
$$

The noiseless difference averages $-D_{tu}$ over the square. Averaging each variable in turn costs at most $Mh^2/6$ by Taylor's theorem. The first term is the sum of the absolute noise weights. The bound uses no independence. Missing smoothness or unknown response scale prevents turning a few finite loops into exact jets.

### When curvature comes from lengths

A spacelike surface through the event has local geodesic normal coordinates along a surface geodesic with $ds^2=A(u,v)^2du^2+dv^2$, $A(u,0)=1$, $A_v(u,0)=0$. Its intrinsic curvature is $k=-A_{vv}/A$, by the same connection calculation as [EMK-G1](TRANSLATION.md), with the $u$ derivatives cancelling. If $|A_{vvvv}|\le M_A$ and $A(\pm h)$ at fixed $u$ have absolute errors at most $\epsilon_A$ with the center normalized exactly, the estimate $-[A(h)+A(-h)-2]/h^2$ has error bounded by $M_A h^2/12+2\epsilon_A/h^2$. For positive bounds this is minimized at $h^4=24\epsilon_A/M_A$ if the chart allows it.

The surface bending matters. For the two second fundamental forms $h_t,h_s$ in an orthonormal normal frame of signs $-,+$, Gauss gives

$$
k=K-\det h_t+\det h_s .
$$

At fixed tangent plane use normal coordinates in spacetime and vary the two quadratic graph functions independently. Their Hessians prescribe the two forms up to the normal sign convention. Thus a score using only $(k,h_t,h_s)$ that must be unchanged under all such re-embeddings factors through $K=k+\det h_t-\det h_s$. Choose the graph with zero Hessians to evaluate that function. Even flat spacetime admits graphs with either sign of $k$. The length route needs the bending correction or a verified zero at the event. Its errors must be added to the length budget.

## 2. From a triple to one invariant

Order an observer's spatial triad as $e_1,e_2,e_3$. Write $K_{ij}=K(e_i,e_j)$ and $S=K_{12}+K_{13}+K_{23}$. Assume the geometric rule for density uses only the three corrected scalars, in the same units for all frames. It must be invariant under rotations of the triad for **all kinematic curvature data**.

**Lemma.** Every such rule is $f(S)$, even for a discontinuous rule. Indeed the three readings are the diagonal of the symmetric curvature matrix on spatial bivectors. Proper rotations realize every proper rotation on this three-dimensional space via the spatial Hodge identification. Choose a unit vector with Rayleigh quotient equal to the mean of the three eigenvalues, which lies between the minimum and maximum. The orthogonal complement has this same mean. Rotate its eigenbasis by $45^\circ$ so both remaining diagonal entries equal the mean. Orientation can be fixed by one sign. The rule has the same value on $(S/3,S/3,S/3)$ and on the starting triple.

Every real diagonal triple is allowed kinematically. Take a spatial diagonal bivector block with all other components zero. More generally each algebraic curvature tensor is realized at the origin by the local metric $g_{ab}(z)=\eta_{ab}-R_{acbd}z^cz^d/3$ with zero first derivatives. Substitution of its Hessian into the coordinate curvature gives the tensor by pair symmetry and Bianchi, checked on the full linear space in [selection.py](selection.py). Signature persists in a neighborhood.

**Contraction.** Put $E_i^*=R(n,e_i,n,e_i)$ here. Direct contraction gives $\mathrm{Ric}(n,n)=\sum_i E_i^*$ and $R=2S-2\sum_i E_i^*$. Thus

$$
S(n)=G(n,n),\qquad G=\mathrm{Ric}-\tfrac12 Rg .
$$

This is a classical identity. No field equation has entered yet. All ten independent components of the Weyl tensor can vary without changing this function of $n$. [EFE-12](COMPASS.md) shows why retaining the individual readings is valuable.

## 3. An observer law without a chosen gravitational action

**Postulate.** The independently defined matter density is the contraction of a symmetric tensor $T$ with the observer twice. The proposed law is $T(n,n)=f(S(n))$ for every future unit observer. It uses no separate preferred direction, derivative of curvature, hidden field, other scalar invariant or event-dependent coefficient in $f$. These exclusions are substantive. An independently measured source can fail this law.

**Universal version.** Suppose the geometric response is required to transform as some symmetric tensor for every local metric two-jet, even before matching it against physical sources. One test tensor suffices. In an orthonormal frame take $G=\mathrm{diag}(0,1,-1,0)$. This is realizable. For any prescribed $G$ put $\mathrm{Ric}=G-\tfrac12(\mathrm{tr}_g G)g$, $P=(\mathrm{Ric}-Rg/6)/2$ and take
$R_{abcd}=g_{ac}P_{bd}+g_{bd}P_{ac}-g_{ad}P_{bc}-g_{bc}P_{ad}$. The preceding metric realizes it.

On this test let $n=(\sqrt{1+x^2+y^2},\pm x,\pm y,0)$. All four sign choices give $S=x^2-y^2$. Averaging the putative tensor $T$ over these signs gives

$$
f(x^2-y^2)=T_{00}+(T_{00}+T_{11})x^2+(T_{00}+T_{22})y^2 .
$$

Setting $x=y$ forces the last two coefficients to sum to zero. Differences of squares range over all real numbers. Hence $f(s)=a s-d$ globally. The test jet is a kinematic calibration and need not describe ordinary matter.

**Reverse derivation.** At every admitted event the rule now gives $(T-aG-dg)(n,n)=0$. Homogeneity extends vanishing to the open timelike cone. A quadratic polynomial vanishing there is identically zero. For $a\ne0$,

$$
\boxed{G+\Lambda g=\kappa T,\qquad \kappa=1/a,\quad\Lambda=d/a.}
$$

Conversely this equation with constant $\kappa\ne0$ returns $f(s)=(s-\Lambda)/\kappa$ for all triads. [EFE-1](TRANSLATION.md) transports the equation and any residual into the EMK algebra. A positive coupling requires positive slope. A constant response $a=0$ enforces only $T=d g$. The derivation fixes neither coupling, the spacetime dimension, the matter equations nor the existence of physical data obeying the postulate. On the stated smooth branch the contracted Bianchi identity now implies $\nabla^i T_{ij}=0$.

## 4. If the law holds only on realized states

The universal test jet may be inadmissible for the chosen matter. A local version uses only one event at a time. Define its range $I=\{S(n)\}$ for all unit future observers. It is an interval by connectedness. If $S$ is nonconstant, **$f$ is affine on $I$**.

Choose $s\in I$ with $Q=G+s g$ nonsingular. The determinant polynomial excludes at most four values. This form is indefinite because it vanishes on a timelike direction. On the nonempty relatively open future timelike part of its null cone, $B=T+f(s)g$ vanishes as a quadratic form, by normalization. Reduce $Q$ by real congruence to $|u|^2-|v|^2$ with both blocks present. On the product of unit spheres the restriction of $B$ is real analytic. The open patch extends by the identity theorem to its connected component. If a block has dimension one, simultaneous sign reversal covers the other component. Thus it vanishes on the entire product. Flipping only $u$ kills the mixed block. The two diagonal quadratic forms must be constant on their respective spheres with opposite constants. Hence $B=aQ$ and $T=aG+(as-f(s))g$. This proves affinity on the full range, including singular levels. The proof uses analyticity of a quadratic form on spheres, with no analyticity assumption on matter or $f$.

Two ranges sharing two distinct values fix the same affine law. A connected chain of such overlaps and inclusion of any singleton ranges in the calibrated set suffice. In particular, on a connected region where no event is isotropic in $G$, two distinct observer values at a point persist as overlapping intervals in nearby frames by continuity. On an isotropic event with $I=\{s\}$, one only has $G=-s g$ and $T=-f(s)g$.

**Sharp limits.** At two algebraic test events use $G_\pm=\pm\mathrm{diag}(0,1,1,1)$ and $f(s)=s$ for $s\ge0$, $f(s)=2s$ otherwise. The event ranges meet only at zero. The respective sources $G_+$ and $2G_-$ work with the same continuous function but have different slopes. A single observer or a vacuum term alone cannot calibrate both constants either. Allowing extra inputs also breaks the selection, for example $T=R G$ is tensorial and generally fails the one-scalar rule. This last algebraic control need not be a conserved matter model.

### A finite way to reject a candidate

Take $n_\pm(h)=\sqrt{1+h}\,n\pm\sqrt h\,e_1$. For any symmetric tensor the mean $m(h)$ of the two contractions is affine in $h$ because the flux terms cancel. For $h_1=9/16$, $h_2=16/9$, put $t=h_1/h_2$. The contrast $m(h_1)-(1-t)m(0)-t m(h_2)$ must vanish. A synthetic $S=1+h$ and proposed density $S^2$ give $-175/256$. Under a uniform absolute bound on each reported mean, the least correction that can make these three means affine is $175/512$. The coefficient absolute sum is two and the opposite signed endpoint and middle corrections attain it. Passing these finite tests alone cannot certify a general function on a continuum.

## 5. Why the positive seam coefficient cannot serve every plane

The calibrated proposal $K=-\chi/\ell^2$, $0\le\chi\le1$, in [EFE-2](TRANSLATION.md) gives a bounded interval at fixed $\ell>0$. Suppose it is imposed on **all** ambient spacelike two-planes at an event. Then the curvature has constant sectional form there. A different sufficient premise is the sign $K\le0$ on all these planes together with null convergence $\mathrm{Ric}(k,k)\ge0$. The latter follows from Einstein's equation with $\kappa>0$ and the null energy condition, or can be imposed separately.

**Proof.** For orthonormal $n,x,y$ of signs $-,+,+$, write $B_\pm=K(x\cosh r\pm n\sinh r,y)$ and $K_0=K(x,y)$. Then

$$
\begin{aligned}
(B_++B_-)/2-K_0
&=\sinh^2r\,[K_0+R(n,y,n,y)],\\
B_+-B_-&=4\sinh r\cosh r\,R(n,y,x,y).
\end{aligned}
$$

A common interval of width $W$ bounds each left side in magnitude by $W$. These are quantitative finite-boost inequalities. Allowing arbitrary boosts gives zero for both bracketed curvature combinations after division. With only the upper sign bound, division by $\sinh^2 r$ instead gives $R(k,y,k,y)\le0$ for $k=n\pm x$. The two orthonormal screen readings sum to $\mathrm{Ric}(k,k)\ge0$, so both vanish and the two signs give the same equalities.

For fixed $n,y$, $K(x,y)$ is therefore independent of the spatial unit $x\perp y$. Two spatial planes in the rest three-space share a line, and any two observer rest spaces share at least a two-plane. Hence all spatial sectional values are the same $K_*$. The injective design in [EFE-12](COMPASS.md) now gives $R_{abcd}=K_*(g_{ac}g_{bd}-g_{ad}g_{bc})$. On a connected smooth region the contracted Bianchi identity makes $K_*$ constant since $G=-3K_*g$.

The sign alone is insufficient. With bivector order $01,02,03,12,13,23$, take $\mathrm{diag}(-1,-1,-1,0,0,0)$. All spatial plane readings are nonpositive, yet $\mathrm{Ric}(n+x,n+x)=-2$ for the reference unit time and spatial axis. A chosen seam, a restricted set of boosts, or a response metric used only on field values does not impose universal bounded sectional curvature. The signed pair in §1 avoids this particular obstruction.

## Comparisons

The sectional contraction belongs to classical GR, and the surface correction is the Gauss equation. See [Giulini's lectures](https://www.itp.uni-hannover.de/fileadmin/itp/ag/giulini/handouts/ART-SS20/Lecture6.pdf) and [the review of the initial-value formulation](https://doi.org/10.1007/s41114-020-00030-z). Lorentzian sectional bounds and rigidity have prior theory, including [Punzi, Schuller and Wohlfarth](https://arxiv.org/abs/gr-qc/0605017). [Lovelock's theorem](https://arxiv.org/abs/1005.2386) classifies natural symmetric divergence-free tensors under its hypotheses. Here the restrictive premise is the information admitted to the density rule. The comparison supplies no claim of priority. The [certificate](extension.json) checks algebraic identities and finite witnesses. The quantifiers over observers and intervals are established by the written arguments.
