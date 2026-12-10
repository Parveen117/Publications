# QG-H208 — Completing the cut current with one orthogonal role

On H205's marked two-cut interface, the projected area condition forces
an exchange of the projected information current. One extra real role
with nonzero incident readings can compensate that exchange on an
entire local patch. There is a sharp price: the excess in the full
current deficit times the squared hidden mixed acceleration is at least
twice the squared incoming oriented area. H199 attains the bound for
every one of its Maxwell calibrations. The construction tests what a
quadratic current can decide when the projected cut development is
given. It supplies neither that development nor its matter calibration.

## 1. Projected and full readings

Use H205's coordinates \(u=t/\sqrt2-x,\ v=t/\sqrt2+x\) and its fixed,
oriented real component plane with ordered characteristic channels.
Let \(C=(c_+\ c_-)\) be a twice continuously differentiable matrix valued
in that plane, with positive determinant near \(C(0)=I\). On the full
incoming axes \(c_-(u,0)=e_2,\ c_+(0,v)=e_1\).
Write \(r=c_{+,u}(0),\ s=c_{-,v}(0),\ w=\det(r,s)\),
\(X=C_{uv}(0)\), and \(G=C^{\mathsf T}C\). The marked area condition
\((\det C)_{uv}(0)=0\) gives \(X_{11}+X_{22}=-w\). An H199
solution additionally satisfies the projected area equation everywhere
on a local analytic patch.

Take real readings in an orthonormal role frame. R36.3 gives two
independent readings in its eight-role plus-cut image, a pairing
isometry with inverse. R36.5–6 act on the two channel labels and by
identity on the role index in the leading one-dimensional equation.
Thus the two observed roles leave room for a third orthonormal real
direction in this same carrier. An arbitrary role assignment is valid
as local algebraic reading data. The unmodified finite transport and
its finite-mode leading dynamics impose further evolution conditions.

Write the additional orthogonal components as the columns of a matrix
\(H=(h_+\ h_-)\). The full Gram is
\(T=G+H^{\mathsf T}H\). For **any** such Gram \(M\), the one-dimensional
R36 current readings in the characteristic frame are
\[
 n(M)=M_{11}+M_{22},\qquad j_x(M)=(M_{11}-M_{22})/\sqrt2,\qquad
 K(M)=\partial_tn(M)+\partial_x j_x(M)
      =\sqrt2(\partial_vM_{11}+\partial_uM_{22}).
 \tag{H208.1}
\]
There is no dependence on the second spatial coordinate. For the
oriented eigenbasis obtained by rotating the R36.13 channel frame by
\(+\pi/8\), \(A_y\) has off-diagonal entries \(-1/\sqrt2\) and zero
diagonal. Hence \(j_y(M)=-\sqrt2 M_{12}\). Reversing one eigenvector
also reverses the corresponding matrix entry of \(A_y\); the sign
drops out of the deficit. In particular,
\[
 \mathfrak D(M)=n(M)^2/2-j_x(M)^2-j_y(M)^2=2\det M .
 \tag{H208.2}
\]
H195's two-coordinate phase/metric adapter continues to use the
**projected** \(C\). Feeding the full \(T\) into a physical metric
adapter would introduce a different transverse metric. Declaring this
projection is essential once additional roles are present.

## 2. A sharp product bound

**Theorem.** Assume the entire hidden matrix equals a constant \(H_0\)
on both incident axes. Put \(Z=H_{uv}(0)\), and denote the corner
excess of full over projected deficit by
\(\Delta=\mathfrak D(T)(0)-\mathfrak D(G)(0)\). If the full current
is conserved near the corner, then
\[
 \boxed{\quad \Delta\,\|Z\|_F^2\ \ge 2(|X_{11}|+|X_{22}|)^2\ \ge\ 2w^2.\quad}
 \tag{H208.3}
\]
The absolute values retain the separate exchange costs of the ordered
characteristic channels even when the signed sum is smaller.

**Proof.** Both first hidden derivatives vanish at the corner. The
pure second derivatives there also vanish. For the column pairs
\(h^0_\pm,z_\pm\) of \(H_0,Z\), respectively, the two derivatives of
\(K(H^{\mathsf T}H)\) at zero are
\(2\sqrt2\langle h^0_+,z_+\rangle\) along \(u\) and
\(2\sqrt2\langle h^0_-,z_-\rangle\) along \(v\).
H205.7 gives the two visible derivatives \(2\sqrt2 X_{11}\) and
\(2\sqrt2 X_{22}\). By additivity of (H208.1), full continuity forces
\[
 \langle h^0_+,z_+\rangle=-X_{11},\qquad
 \langle h^0_-,z_-\rangle=-X_{22}.
 \tag{H208.4}
\]
Cauchy–Schwarz on each column and then on the two column lengths
gives \(|X_{11}|+|X_{22}|\le\|H_0\|_F\|Z\|_F\).
At \(G=I\),
\[
 \Delta=2\big[\|H_0\|_F^2+\det(H_0^{\mathsf T}H_0)\big]
       \ge 2\|H_0\|_F^2 .
\]
Finally \(X_{11}+X_{22}=-w\). These identities prove the two
inequalities. A reservoir zero on both axes cannot compensate any
nonzero \(w\) in this regularity class. Allowing variable incoming
hidden data introduces first and pure second derivative contributions;
for example, take the H199 visible jets and a single hidden row
\((h_+,h_-)=((ab/2-1)u+v,\ u+(ab/2-1)v)\). The hidden value at the
origin is zero. Direct differentiation of (H208.1) gives
\(K_{\rm hid}(0)=0\) and
\((K_{\rm hid})_u(0)=(K_{\rm hid})_v(0)=\sqrt2ab\).
This cancels the H199 corner jet with variable incoming hidden
readings. This example concerns that jet only.

## 3. One-role completion and attainment on H199

Choose one unit role \(e\) orthogonal to the observed plane and
positive constants \(\lambda_+,\lambda_-\). Define scalar amplitudes by
\[
 \begin{aligned}
 h_+(u,v)&=\sqrt{\lambda_++\|c_+(u,0)\|^2-\|c_+(u,v)\|^2},\\
 h_-(u,v)&=\sqrt{\lambda_-+\|c_-(0,v)\|^2-\|c_-(u,v)\|^2},
 \qquad b_\pm=c_\pm+h_\pm e .
 \end{aligned}
 \tag{H208.5}
\]
Both radicands have strictly positive corner values, so the positive
square roots exist locally with the regularity of \(C\); analytic
incoming developments yield analytic completions on a sufficiently
small real patch. Each \(h_\pm\) equals \(\sqrt{\lambda_\pm}\) on both
axes by the one-way incident traces. The squared norm of \(b_+\)
depends only on \(u\), and that of \(b_-\) only on \(v\). Equation
(H208.1) now gives \(K(T)=0\) throughout the patch. The visible
projection still has the entire original \(C\), hence the same
projected area, Gram and marked spin. The hidden readings transfer
exactly the amount lost or gained by the selected current. If
\(w\ne0\), H205 excludes zero additional roles for this fixed
visible field and additive orthogonal readout. One extra real role
therefore attains the minimum in that class. Both characteristic
channels can occupy the same role.

The completion can be expressed as a coupled first-order evolution
along the opposite characteristics. Put \(D_+=\partial_v\),
\(D_-=\partial_u\), and
\[
 \Omega_\pm=
 \frac{(D_\pm c_\pm)e^{\mathsf T}-e(D_\pm c_\pm)^{\mathsf T}}{h_\pm}.
 \tag{H208.6}
\]
These matrices are skew relative to the real matching form.
Differentiating (H208.5) gives
\(D_\pm h_\pm=-\langle c_\pm,D_\pm c_\pm\rangle/h_\pm\), hence
\(D_\pm b_\pm=\Omega_\pm b_\pm\). The visible derivatives on the
right are supplied. This lift is not an independent native law
selecting them. Uncoupled hidden columns obeying the original
one-dimensional R36 transport would each conserve their own current
and would fail to compensate a visible exchange.

For H199, \(r=(a,0),\ s=(b,b)\) give \(w=ab\); the two diagonal
entries of \(X\) are \(-ab/2\) for every real calibration \(p,q\).
Take \(\lambda_+=\lambda_-=\lambda>0\). At the corner
\[
 H_0=(\sqrt\lambda\ \ \sqrt\lambda),\qquad
 Z=\frac{ab}{2\sqrt\lambda}(1\ \ 1),\qquad
 \Delta=4\lambda,\qquad
 \|Z\|_F^2=\frac{a^2b^2}{2\lambda}.
 \tag{H208.7}
\]
Their product is exactly \(2a^2b^2\). Lowering the incident excess
deficit at fixed nonzero \(ab\) requires a larger mixed hidden
acceleration. The local existence radius may depend on the chosen
background. All constructions preserve the projected H199 area
throughout their common neighborhood, including for the vacuum
calibration. The continuum of background intensities and the
admitted matter calibrations are not selected by full continuity.

## 4. What the full deficit would measure

At every point with \(G>0\), set \(B=HG^{-1/2}\). Then
\[
 \frac{\mathfrak D(T)}{\mathfrak D(G)}
   =\det(I+B^{\mathsf T}B)
   =1+\|B\|_F^2+\det(B^{\mathsf T}B).
 \tag{H208.8}
\]
The ratio exceeds one whenever any orthogonal hidden component is
nonzero. This argument applies to arbitrary hidden backgrounds and
any compatible number of roles. Demanding the *same* full mismatch
\(2(\det C)^2\) pointwise would force \(H=0\) pointwise, whereupon
H205's exchange obstruction returns for \(w\ne0\). With one row the
ratio is exactly \(1+HG^{-1}H^{\mathsf T}\).

For H199 even a constant multiplicative recalibration of the full
deficit cannot recover the projected deficit along both incident
traces while keeping a nonzero constant \(H_0\) there. Write
\(H_0^{\mathsf T}H_0=B_0=(b_{ij})\). On the \(u\)-axis,
\(G=\operatorname{diag}((1+a\sin u)^2,1)\), so the ratio is
\[
 1+b_{22}+\frac{b_{11}+\det B_0}{(1+a\sin u)^2}.
\]
For \(a\ne0\), constancy forces \(b_{11}=\det B_0=b_{12}=0\)
by positivity. On the \(v\)-axis this reduces the ratio to
\(1+b_{22}/(1+b\sin v)^2\), giving \(b_{22}=0\) for \(b\ne0\).
This also fixes the constant ratio to one. Variable calibrations or
different physical readouts require additional choices.

The full native cone identity and its one-dimensional continuity
can therefore be satisfied together in a declared interacting lift.
Recovering the physical area from the full current, selecting the
coupling from a native source, and closing the coupled quantum
constraints remain separate tasks.

[Sources and exact verification](SOURCE_MAP.md)
