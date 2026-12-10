# QG-H216 — A conditional Maxwell selector for reciprocal incident cuts

A pair of mirrored incident cuts and two declared selection
requirements determine one entire local metric germ in the constant
incident-polarization Einstein–Maxwell family below. The metric
must inherit the exchange of the two preparations, and the mixed
directional Gram response relative to the free trace must be isotropic
at the marked corner. These requirements fix both normalized null
focusings to the magnitude of the marked spin. The residual Maxwell
fields form exactly one electromagnetic duality orbit. In the
restricted orthogonal calibration only a common field sign remains.

## 1. Reciprocal source and local classical developments

Use the dimensionless native labels \(u=t/\sqrt2-x_{\rm native}\),
\(v=t/\sqrt2+x_{\rm native}\) assigned to physical nulls as in H199.
Fix \(0<|a|<1/2\) and a finite real shear \(\alpha\). Use matching
incident area increments \(x=a\sin u,\ y=a\sin v\); these are valid
local null labels since their corner derivatives are both \(a\).
Let \(P=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\),
let \(e_1,e_2\) be the oriented real role basis, and set
\[
 C(x,0)=\begin{pmatrix}1+x&0\\ \alpha x&1\end{pmatrix},\qquad
 C(0,y)=\begin{pmatrix}1&\alpha y\\0&1+y\end{pmatrix}
       =P C(y,0)P .
 \tag{H216.1}
\]
The free extension \(C(x,0)+C(0,y)-I\) is a constant plus two finite
one-way R36 leading waves. Use its traces as data for H199's imported
characteristic interaction. The spacetime ansatz is
\(g=-2e^{-M}du\,dv+G_{ij}dX^i dX^j,\ G=C^{\mathsf T}C\).
In **area labels** prescribe the normalized Maxwell data with arbitrary
constant real role vectors \(F,K\),
\[
 \beta_x(x,0)=C(x,0)^{\mathsf T}F,\qquad
 \beta_y(0,y)=C(0,y)^{\mathsf T}K,\qquad \beta(0,0)=0 .
 \tag{H216.2}
\]
In \(u,v\) multiply by \(x'\) and \(y'\), respectively. The physical
Maxwell potential has H199's additional normalization. Constant
incident polarization in the chosen role frame, the null assignment
and the metric/field ansatz are part of this family.

For either axis write \(s=a\sin u\) or \(a\sin v\),
\(d=\|F\|\) or \(\|K\|\), and \(h=\alpha^2/2\). At the corner set \(M=0\).
On each axis take
\[
 M=-\log(s'/a)-h\log(1+s)-\tfrac12d^2[(1+s)^2-1].
 \tag{H216.3}
\]
Indeed the area is \(1+s\) there, the normalized Maxwell norm is
\(d^2(s')^2\), and the reciprocal traces both give
\(\operatorname{tr}[(G^{-1}G_i)^2]/4=(1+h)(s'/(1+s))^2\), where
\(i=u\) or \(v\). With \(\ell=\log\sqrt{\det G}\), substitution in
\(-\ell_{ii}-M_i\ell_i-\operatorname{tr}[(G^{-1}G_i)^2]/4\)
gives \(d^2(s')^2\) on each full incident arc, as required.

For each finite \(\alpha,F,K\) the axis data are analytic near the
common corner. Use exactly H199.3 for \(C_{uv},\beta_{uv}\); it makes
\(G_{uv}\) satisfy the reduced Einstein equation and fixes the skew
freedom of the cut lift by symmetric relative acceleration.
Its right-hand side is analytic near \(C=I\). H199's double-integral
Picard proof therefore gives a unique analytic germ. Its trace
equation \((\det C)_{uv}=0\) gives \(\det C=1+x+y>0\) locally.
H199's mixed base equation integrates with (H216.3), and its Bianchi
propagation of the two null constraints applies unchanged. Thus these
are genuine local solutions of the specified classical equations for
all the stated parameters. This argument gives no common patch size
for unbounded parameter values.

## 2. What each selection requirement fixes

At the marked corner, in the area labels, the incident velocities are
\(r=(1,\alpha)^{\mathsf T}\), \(s=(\alpha,1)^{\mathsf T}\). Write
\(A=C_x(0), B=C_y(0)\) and \(X=C_{xy}(0)\). Their wedge and the
signed spin in H205's \(J_{21}=1\) convention are
\[
 w=1-\alpha^2,\qquad
 \varsigma_{xy}=\tfrac12r\cdot s=\alpha .
 \tag{H216.4}
\]
The trace of the area equation forces
\(\operatorname{tr}X=-w\). At \(C=I\) the relative acceleration
norm used in H199 agrees with the Frobenius norm of \(X\).
For every real matrix with that trace,
\(\|X\|_F^2\ge w^2/2\) by orthogonal decomposition into its scalar
and trace-free parts. Equality requires \(X=-wI/2\).
For the actual mixed equation with (H216.1–2) put
\[
 D=\operatorname{diag}(1,-1),\quad
 z_F=F_1+\mathrm iF_2,\quad z_K=K_1+\mathrm iK_2,\quad
 Z=z_Fz_K,\quad
 S=FK^{\mathsf T}+KF^{\mathsf T}-(F\cdot K)I
   =(\operatorname{Re}Z)D+(\operatorname{Im}Z)P .
\]
These complex numbers are shorthand for two real components. At
\(C=I\), \(G_x=A+A^{\mathsf T},\ G_y=B+B^{\mathsf T}\) and
\(\ell_x=\ell_y=1\). The normalized Maxwell contribution to
\(W=G_{xy}\) in H199.3 is \(-S\). The other terms give
\((\alpha^2-1)I+\alpha P\). Subtracting
\(A^{\mathsf T}B+B^{\mathsf T}A=2\alpha P\) and dividing by two gives
\[
 X=-\tfrac12[wI+S+\alpha P],\qquad
 \|X\|_F^2=\tfrac12\{w^2+(\operatorname{Re}Z)^2+
                                  (\operatorname{Im}Z+\alpha)^2\}.
 \tag{H216.5}
\]
Each mixed term is bilinear in the two incoming derivatives, so the
equation holds in the area labels. In the original \(u,v\), the corner
mixed matrix and marked spin acquire a common factor \(a^2\).

**Least mixed response, or isotropic Gram repair.** Attaining the
area lower bound is equivalent to \(Z=-\mathrm i\alpha\).
An equivalent frame-independent *marked directional* test uses
H195's readings \(Q(z)=z^{\mathsf T}Gz\). Carry the fixed free seed
\(C_{\rm free}=C(x,0)+C(0,y)-I\) as a reference with Gram
\(G_{\rm free}=C_{\rm free}^{\mathsf T}C_{\rm free}\). At the corner
\[
 H=(G-G_{\rm free})_{xy}
   =G_{xy}-(A^{\mathsf T}B+B^{\mathsf T}A)
   =X+X^{\mathsf T}=-wI-S-\alpha P .
\]
Both Grams are unchanged by smooth left orthogonal changes of the
component frame when the reference is carried with the observed
field. The cut-matrix expressions use the displayed native frame.
Among unit directions the spread of \(z^{\mathsf T}Hz\) is
\(2|Z+\mathrm i\alpha|\). The \(e_1,e_2\) reading difference is
\(-2\operatorname{Re}Z\); that of \(z_\pm=(1,\pm1)^{\mathsf T}/\sqrt2\)
is \(-2(\operatorname{Im}Z+\alpha)\). Vanishing of both differences
tests isotropy. Once exchange has forced \(\operatorname{Re}Z=0\),
the \(z_\pm\) pair suffices. The marked reference and the requirement
of isotropy are extra ingredients.

**Exchange of the metric.** Impose invariance of the metric germ under
\((u,v,X^1,X^2)\mapsto(v,u,X^2,X^1)\). A deterministic
exchange-equivariant rule on the reciprocal data (H216.1) must give
such a metric if those are its only marked inputs. At the corner,
\(R_{uu}=a^2\|F\|^2,\ R_{vv}=a^2\|K\|^2\), and the transverse Ricci
block is \(-a^2 S\). Invariance thus forces
\[
 \|F\|=\|K\|,\qquad \operatorname{Re}Z=0,
\]
the second equality following from \(PSP=S\). These conditions also
suffice. In the nonzero case, equal lengths and a purely imaginary
product imply \(K=\epsilon P F\) for \(\epsilon=+1\) or \(-1\).
This follows since \(P\) acts on the complex coordinate as
\(z\mapsto\mathrm i\bar z\). The zero case has \(F=K=0\).
Under exchange the transformed cut, potential and base are
\[
 C'(x,y)=P C(y,x)P,\quad
 \beta'(x,y)=P\beta(y,x),\quad M'(u,v)=M(v,u).
\]
Their equations have the same form, the cut traces agree and
the new incident vectors are \((PK,PF)=\epsilon(F,K)\) in the
nonzero case. A common reversal of the Maxwell potential leaves the
metric data and equations invariant. Uniqueness with the incident
data and base axes in (H216.3) proves invariance of the full metric.
Exchange alone admits vacuum and arbitrary common strength along either
sign branch. Least mixed norm alone fixes a product, allowing unequal
strengths for \(\alpha\ne0\) and single beams at \(\alpha=0\).

## 3. Joint selection gives a unique metric and a duality orbit

The product \(Z=-\mathrm i\alpha\) and equal lengths imply
\[
 \boxed{\quad \|F\|^2=\|K\|^2=|\alpha|,\qquad
 K=-\operatorname{sgn}(\alpha)PF\quad(\alpha\ne0).\quad}
 \tag{H216.6}
\]
For \(\alpha=0\) both vectors vanish. Consequently, with
\(\ell=\log\det C\) and \(\ell_u(0)=\ell_v(0)=a\),
\[
 \frac{R_{uu}(0)}{\ell_u(0)^2}=\frac{R_{vv}(0)}{\ell_v(0)^2}
 =\left|\frac{(d\omega)_{uv}(0)}{\ell_u(0)\ell_v(0)}\right|
 =|\alpha| .
\]
These directional ratios remove independent nonzero coordinate
rescalings of the marked rays. The signed spin uses the chosen
transverse orientation.

**Duality and uniqueness of the metric.** For fixed positive
\(\rho=\det C=\sqrt{\det G}\) take spacetime orientation
\(du\wedge dv\wedge dX^1\wedge dX^2\) and \(J_{21}=1\). Write the
normalized Maxwell two-form as
\(\mathcal F=du\wedge(f_i dX^i)+dv\wedge(k_i dX^i)\).
For the H199 block metric its Hodge dual has transverse covectors
\[
  (\star\mathcal F)_{u\bullet}=-\rho JG^{-1} f,\qquad
  (\star\mathcal F)_{v\bullet}=+\rho JG^{-1} k .
  \tag{H216.7}
\]
For instance \((\star\mathcal F)_{u1}=+\rho(G^{-1}f)_2\):
the inverse null block supplies \(-e^M\), the permutation
\((u,1,v,2)\) is odd and the volume density is \(e^{-M}\rho\).
The other three components follow by antisymmetry and the two
remaining complementary index pairs. With \(\det C>0\),
\(\rho JG^{-1}C^{\mathsf T}=\rho J C^{-1}=C^{\mathsf T}J\).
Thus \(\mathcal F_\theta=\cos\theta\,\mathcal F+
\sin\theta\,\star\mathcal F\) changes the incoming role vectors to
\[
 F_\theta=R_{-\theta}F,\qquad K_\theta=R_{\theta}K,\qquad
 R_\theta=\cos\theta\,I+\sin\theta\,J.
 \tag{H216.8}
\]
Source-free \(d\mathcal F=d\star\mathcal F=0\) and
\(\star^2=-1\) preserve Maxwell's equations. The Maxwell stress is
invariant under this constant duality rotation. Equivalently in this
sector, at any point write \(f=C^{\mathsf T}f_0,\ k=C^{\mathsf T}k_0\).
The two null stresses depend on \(\|f_0\|^2,\|k_0\|^2\), the mixed
null stress vanishes, and the transverse stress is
\(-e^M C^{\mathsf T}S(f_0,k_0)C\). Opposite rotations of \(f_0,k_0\)
preserve both lengths and their complex product, hence every component.
The dual field has the same transverse form and locally a transverse
potential after integration and the corner normalization. Keeping \(C\)
and \(M\) fixed therefore solves the same Einstein and cut-lift
equations with the dual data. The local characteristic uniqueness
identifies this development with that of \((F_\theta,K_\theta)\).

For nonzero \(\alpha\), (H216.6) leaves a circle of choices for \(F\).
Since \(PR_{-\theta}=R_\theta P\), all of them are reached from one
another by (H216.8), and all yield exactly the same metric germ in
the fixed coordinates. For \(\alpha=0\) the orbit is the single
vacuum field. A general duality rotation changes the Maxwell field;
the result identifies the metric and classifies the fields within
the declared incident family.

**Orthogonal calibration.** Restricting to the original two axes
\(F=pe_1,\ K=qe_2\) gives \(Z=\mathrm i pq\). The joint conditions
are \(pq=-\alpha,\ p^2=q^2=|\alpha|\), leaving just the common field
sign when \(\alpha\ne0\). The \(z_\pm\) Gram readings alone then test
least cost, because \(\operatorname{Re}Z=0\) identically.

At \(\alpha=\pm1\) the projected wedge is zero, but the marked spin
has unit magnitude. The selected \(C_{xy}(0)=0\) and both normalized
null focusings equal one. The vanishing corner acceleration does not
extend to a free patch. For example in the area labels
\[
 C_{xxy}(0)=\tfrac12\begin{pmatrix}1&-\alpha\\-\alpha&-1\end{pmatrix}
 \qquad (\alpha=\pm1).
 \tag{H216.9}
\]
For a direct calculation differentiate H199.3 in \(x\).
At the corner \(C_{xx}=C_{xy}=0,\ f_x=pe_1,\ k_x
=-[(I-G_x)k+(I-G_y)f]/2\) by its Maxwell equation. Substitution
with \(q=-\alpha p,\ p^2=1\) gives (H216.9). These cases separate
a zero minimum corner cost from the higher response of the selected
solution.

H216 replaces H199's asymmetric incident directions with reciprocal
ones. Its metric-exchange assumption therefore cannot be applied to
H199 to close H201's residual family. The two added selection
requirements, the constant incident-vector Maxwell calibration, the
directional Gram adapter and the classical interaction are declared
inputs. Deriving these requirements and the dimensional coupling
from the native source, extending the result beyond this reciprocal
family, and proving coupled quantum closure remain open.

[Sources and exact verification](SOURCE_MAP.md)
