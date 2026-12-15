# QG-H254 — One calibration for two relations fixes a mixed response

12 December 2026

**What must agree at the shared role?** Let two ordered relations
meet. Each supplies a rule for calibrating the size of a step.
If both rules describe one comparison, they must give the same
calibration around a small rectangle. We ask what this forces on
the change of either relation along the other.

Within a specified local class the answer is unique. The derivation
uses a positive two-channel Gram, a closed pair of additional readings,
a one-direction focusing rule and a test of splitting an affine stretch.
It gives the mixed equations used in H199, including their relative
coefficients. No mixed action is varied. The focusing rule and the
extra readings carry substantial physical content. Their derivation
from R36 alone remains open.

## 1. Records and the one-direction assumption

Take two local operation labels $u,v$, with independent increasing
relabellings. Let $C$ be an oriented invertible real two-by-two matrix,
$G=C^{\mathsf T}C$, $\rho=\det C>0$, $\ell=\log\rho$.
Use complex notation for two real entries. Set

$$
 H(a+ib)=\begin{pmatrix}a&b\\ b&-a\end{pmatrix},\qquad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 z\cdot Z=\operatorname{Re}(\bar z Z).
$$

For each direction $j$ the record is $(s_j,z_j,w_j)$, where

$$
 R_j=C_jC^{-1}=\tfrac12(s_j I+H(z_j))+\alpha_j J,\quad
 s_j=\partial_j\ell,\qquad
 w_j=C^{-\mathsf T}\partial_j\psi.                              \tag{1}
$$

Here $C_j=\partial_j C$. The pair $\psi$ is a real two-component
potential in the column marking. Equivalently the covectors
$C^{\mathsf T}w_j$ have zero circulation on every sufficiently small
rectangle. This is an extra relation. Its value at a single point
does not enter the rule. Constant changes of column basis transform
$\psi$ covariantly with the columns.

Under a local left rotation of $C$ by $\theta$, $z_j,w_j$ rotate
by $2\theta,\theta$ and $\alpha_j$ increases by $\partial_j\theta$.
Use $D_j=\partial_j-i d\alpha_j$ on an entry rotating by $d\theta$.
In particular $H(z)w$ is the complex number $z\bar w$.
Write $(s,z,w)$ for the $u$ record and $(t,Z,W)$ for the $v$ record.

**Calibration assumption.** In a calibrated step parameter, impose
the one-direction relation $-\partial_{\rm step}s_{\rm step}=Q_{\rm step}$
for the logarithmic area slope. Use a positive rotationally invariant
quadratic cost, isotropic in the absence of a preferred direction.
For two independent principal stretches with rates $h,k$ require their
costs to add. An affine stretch of one line with the other fixed
sets the unit of cost. Normalize the additional pair in its own units.

These assumptions give

$$
 Q_u=\tfrac12(s^2+|z|^2+|w|^2).
$$

Indeed the three rotation weights are $0,2,1$, leaving only the
three squared norms. The stretch part is $a(h+k)^2+b(h-k)^2$.
Additivity gives $a=b$. The affine test $C=\operatorname{diag}(1+cu,1)$
with $w=0$ has $-\partial_u s=s^2=|z|^2$, fixing $a+b=1$.
A positive coefficient of $|w|^2$ was absorbed into $\psi$. Its
conversion to a measured field is undetermined.

Assume a common positive multiplier $e^{-M}$ converts the two axis
increments to calibrated increments along their respective lines.
A factor constant along a given line is immaterial. Applying the chain
rule to the focusing equation gives

$$
 M_u=-\frac{\partial_u s+Q_u}{s},\qquad
 M_v=-\frac{\partial_v t+Q_v}{t}.                              \tag{2}
$$

On a rectangle with $st\ne0$, one $M$ exists locally exactly when
$\partial_v M_u=\partial_u M_v$. Under separate relabellings, $M$
changes by single-variable log Jacobians. The test of mixed
derivatives is unaffected. Equation (2) is an assumption about how
relations share a scale. Under the metric identification below it
already amounts to the two null focusing constraints.

### A three-cut test of the assumption

In a candidate calibrated parameter take the center cut and two
neighbors at signed displacements $\pm h$. Express the neighboring
Grams in the center frame, and compare the field increments there,

$$
 T_\pm=(C^{-\mathsf T}G_\pm C^{-1})^{1/2},\qquad
 b_\pm=C^{-\mathsf T}(\psi_\pm-\psi).
$$

Use the positive square root. A direct check of the normalized
one-direction rule is

$$
 \lim_{h\to0}\frac{\operatorname{tr}(T_++T_- -2I)
           +(\|b_+\|^2+\|b_-\|^2)/4}{h^2}=0.                 \tag{2a}
$$

Indeed $\log\det T_\pm=\ell_\pm-\ell$ and
$T_\pm=I\pm h\,\operatorname{sym}R+O(h^2)$, where the derivative
in $R$ uses this step parameter. In the expansion of
$\operatorname{tr}(T_\pm-I)-\log\det T_\pm$ the leading term is
$h^2\operatorname{tr}((\operatorname{sym}R)^2)/2$.
Thus the limit on the left is
$\partial_{\rm step}s_{\rm step}+Q_{\rm step}$. A change of center
frame conjugates both square roots and rotates both increments.
No absolute orientation or metric on the base enters this test.

Along one line with nonzero expansion, (2a) can always be used to
define the calibration locally. The restriction on the interaction
comes from requiring the two calibrations to agree. Equation (2a)
is equivalent to the assumed rule in the limit. Exact cancellation
at finite spacing would be a stronger requirement.

## 2. The class of possible updates

The mixed rates are smooth functions of the two first records at
zero slopes, with no other directional data or derivatives. Scalar
coefficients may depend smoothly on $\rho$. Require covariance
under the frame rotations and the two relabellings, and symmetry
under exchange of the two names $u,v$. Require compatibility for
arbitrary smooth axis data at a crossing with $st\ne0$, including
independently variable pure second derivatives.

A mixed rate has weight one in each direction. With smoothness at
zero, separate positive degree-one homogeneity implies bilinearity
by differentiation along rays. Matching the rotation weights now
gives the full list

$$
 \begin{aligned}
 r=\partial_v s=\partial_u t
   &=L st+P\,z\cdot Z+Q\,w\cdot W,\\
 D_v z=D_u Z&=A(tz+sZ)+B wW,\\
 D_v w&=Dtw+EsW+Fz\bar W+G_0 Z\bar w .
 \end{aligned}                                                  \tag{3}
$$

The expression for $D_u W$ interchanges the records. $L,P,Q$ are
real. $A,B,D,E,F,G_0$ can be complex, so no reflection assumption is
needed. The equality of shape derivatives follows by differentiating
$R_j$ in (1) and taking symmetric parts. The skew part is the frame
compatibility condition. Only the Gram dynamics will be fixed here.

Closure of the extra pair gives two complex restrictions. Differentiate
$C^{\mathsf T}w$ along $v$ and $C^{\mathsf T}W$ along $u$ and cancel
the frame terms to obtain

$$
 D_v w-D_u W=\tfrac12(sW-tw+z\bar W-Z\bar w),
 \qquad D-E=-\tfrac12,\quad F-G_0=\tfrac12.                    \tag{4}
$$

**Split test.** In the absence of the extra field, splitting one
affine single-line stretch into two labelled increments should preserve
that stretch. Require the data

$$
 C=\sqrt{\rho_0}\operatorname{diag}(1+a u+b v,1),\qquad
 \psi=\text{constant},\qquad M=\text{constant}
$$

to be admitted near the origin for arbitrary $\rho_0>0$ and nonzero
$a,b$. This is a condition on aligned inputs in the proposed class.
The two distinct R36 characteristic columns do not imply it.

## 3. Common calibration selects the update

**H254-T1.** In the class above the split test, (4) and exactness of
(2) select

$$
 \boxed{\begin{aligned}
 r&=-st,\qquad \rho_{uv}=0,\\
 D_v z=D_u Z&=-\tfrac12(tz+sZ+wW),\\
 D_v w&=\tfrac12(z\bar W-tw),\qquad
 D_u W=\tfrac12(Z\bar w-sW),\\
 M_{uv}&=\tfrac12(z\cdot Z-st).
 \end{aligned}}                                                \tag{5}
$$

Thus a given relation $(s,z,w)$ changes the next directional record
$(t,Z,W)$ by an explicit local rule. Exchanging their roles gives
the reciprocal change.

**Proof.** Differentiate $M_u=-\partial_u\log|s|-Q_u/s$ along $v$.
Only $-\partial_u(r/s)$ can contain the free derivatives
$\partial_u z,\partial_u w$. They cannot occur in the other order.
Varying them independently forces $P=Q=0$. On the split test
$r=-st$, so $L=-1$ at every area. This proves the area law without
imposing area additivity on general incoming pairs.

The remaining first-order expression is

$$
 \partial_vM_u=-\tfrac12 st-
 \frac{\tfrac12 t(|z|^2+|w|^2)+z\cdot D_vz+w\cdot D_vw}{s}.
                                                                    \tag{6}
$$

Compare with the expression obtained by interchange. The terms
proportional to $t/s$ require
$\operatorname{Re} A=\operatorname{Re} D=-1/2$.
The terms pairing $z$ with $Z$ and $w$ with $W$ across the two
directions require $\operatorname{Im}A=\operatorname{Im}E=0$.
The remaining cubic terms divided by $s$ must vanish separately
from those divided by $t$. Their numerator is

$$
 \operatorname{Re}\{(B+\bar F)\bar z\,wW+G_0 Z\bar w^2\}.
$$

This gives $B=-\bar F$ and $G_0=0$. Equation (4) fixes
$D=-1/2$, $E=0$, $F=1/2$, hence $B=-1/2$.
Substitution in (6) gives the last line of (5) in either order.
The selected equations also satisfy the whole split test, proving
sufficiency for these conditions. $\square$

The proof uses nonzero expansion to test a law on an open set. The
mixed polynomial identities extend continuously to zero expansion.
Reconstructing $M$ by division there would require another argument.

## 4. Which assumptions carry the selection?

**Removing the split test.** For any real constant $L$, keep
$P=Q=0$ and take

$$
 A=D=L/2,\quad E=(L+1)/2,\quad B=-1/2,\quad F=1/2,\quad G_0=0.
$$

Both orders still give the same derivative of $M$ and (4) still
holds. Now $\rho_{uv}=(1+L)\rho st$. For $L=0$ two nonzero area
slopes give a different rectangle reading. This is a test of a
specific additional choice of composition.

**Removing exchange symmetry.** With the order of the labels
marked, add $i\chi(tz-sZ)$ to both $D_vz$ and $D_uZ$ in (5), for
a real constant $\chi$. Leave the other directional rates unchanged.
Both orders of (6) gain $\chi\,z\cdot(iZ)$. The term vanishes on
the split test but changes the shape when $tz\ne sZ$. It respects
proper frame rotations. Requiring the same rule when the two labels
are exchanged excludes it. This is one counterfamily.

**Removing closedness.** Calibration alone gives eight real linear
conditions on the twelve real entries in the last two lines of (3).
The remaining four are supplied by (4). For example, suppressing
$B,F,G_0$ simultaneously removes exchange between the two channels
without violating (6) for $A=D=-1/2,E=0$. It generally fails (4).

## 5. Comparison with the classical gravity sector

Set $\beta=\psi/\sqrt2$, $f=\beta_u$, $k=\beta_v$, $U=G_u$,
$V=G_v$ and $S=\rho G^{-1}$. By (1),
$U=C^{\mathsf T}(sI+H(z))C$ and $f=C^{\mathsf T}w/\sqrt2$,
with the same identities for the second direction. Differentiating
and using (5) gives

$$
 \begin{aligned}
 G_{uv}
 &=\tfrac12(UG^{-1}V+VG^{-1}U)-\tfrac12(sV+tU)\\
 &\quad -(fk^{\mathsf T}+kf^{\mathsf T}-(f^{\mathsf T}G^{-1}k)G),\\
 \beta_{uv}&=-\tfrac12 S^{-1}(S_u k+S_v f),\\
 M_{uv}&=-st+\tfrac14\operatorname{tr}(G^{-1}U G^{-1}V).
 \end{aligned}                                                  \tag{7}
$$

For the matter term use
$H(wW)=wW^{\mathsf T}+Ww^{\mathsf T}-(w\cdot W)I$,
identifying complex entries with real columns on the right.
For the potential derivative one obtains
$C^{\mathsf T}(H(z)W+H(Z)w)/(2\sqrt2)$.
Equation (2) reads
$-\ell_{uu}-M_u s-\operatorname{tr}((G^{-1}U)^2)/4
=f^{\mathsf T}G^{-1}f$ and likewise along $v$.

These are H199's projected mixed and constraint equations once
one supplies its marked metric $-2e^{-M}du\,dv+G_{ab}dX^a dX^b$
and its transverse Maxwell identification. They agree with H215's
action route through a different set of hypotheses. The frame of
$C$ is free up to a local orthogonal choice compatible with its
orientation. H199's symmetric relative lift makes an additional choice.

This derivation neither selects the initial potential from bare
incoming cuts nor fixes a physical field unit. H201's matter ambiguity
remains. The conclusion covers the stated smooth local classical
model. A microscopic R36 derivation of the calibration, the extra pair
and the split test, and a quantum constraint representation remain open.

[Sources and controls](SOURCE_MAP.md) · [Transport and a signed prediction](../native-transported-relation-spin/THEOREM.md)
