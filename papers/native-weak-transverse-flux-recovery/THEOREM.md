# QG-H220 — Weak recovery of transverse lattice flux on a cut slice

The signed R35 block has an exact local conservation law when its
directed edge transfers are routed to lattice faces. For H218's
finite preparations matching a chosen H199 trace, the *difference*
between the two native fluxes immediately above and below the
observed slice recovers the missing projected current divergence in
the distributional limit. Its time derivative, tested near the
interaction corner, recovers \(+2ab\). With second-order tangential
control of the actual discrete packet and sufficiently precise initial
data, the single-cell difference and its forward time difference also
converge pointwise. This result uses the exact
finite face current and supplies explicit sampling and localization
estimates.

## 1. Signed face transfers and a trace diagnostic

Let \(U^j(r)\) be the sixteen-role signed coefficient at block \(j\)
and component address \(r=(i,k)\). Write
\[
 V(r)=U^{j+1}(r)=\sum_d Z_d U^j(r-d),\qquad
 W_j(r,d)=\operatorname{Re}\langle V(r+d), Z_d U^j(r)\rangle,\qquad
 n_j(r)=\|U^j(r)\|^2 ,
\]
where \(d\in\{-1,0,1\}^2\). Summing transfers entering \(r\) gives
\(\|V(r)\|^2\); summing transfers leaving \(r\) gives
\(\|U^j(r)\|^2\) because \(Z^\dagger V=U^j\). Use H219's symmetric
routing: assign one half of each transfer to the path taking the
horizontal step first and one half to the path taking the vertical
step first. Each face current counts oriented positive crossings
minus negative crossings. The two orders coincide for axis moves;
a zero displacement crosses no face. At internal path vertices the
incoming and outgoing contributions cancel identically. Thus
\[
 n_{j+1}(i,k)-n_j(i,k)+
 J^x_{j,i+1/2,k}-J^x_{j,i-1/2,k}
 +J^y_{j,i,k+1/2}-J^y_{j,i,k-1/2}=0 .
 \tag{H220.1}
\]
The face currents are per native block and can be signed. This exact
current differs from simply reusing the R36 leading quadratic formula
at finite block size.

On \(k=0\), define
\[
 Q_{j,i}=[J^y_{j,i,1/2}-J^y_{j,i,-1/2}]/\epsilon,\qquad
 t_j=t_0+j\epsilon,\quad x_i=i\epsilon .
 \tag{H220.2}
\]
Associate the signed distribution \(Q_\epsilon\) to these grid values
by \(\langle Q_\epsilon,\phi\rangle=
\epsilon^2\sum_{j,i}Q_{j,i}\phi(t_j,x_i)\) for smooth compactly
supported tests inside the observed time/space patch. A block's
face currents and \(Q_{j,i}\) are indexed by the **earlier** time
\(t_j\). The factor \(1/\epsilon\) is the transverse face-spacing
normalization. There is no transverse sum in this two-dimensional
trace distribution.

## 2. Endpoint controls and the macroscopic tangential flux

Use the marked H218 target \(C(t,x)\) and its isometric embedding
\(b=\iota_C C(t,x)\) into the native coefficient. Fix a compact
neighborhood of the support of the tests strictly inside H211's
approximation patch; all ensuing grid neighbors in the measured
\((t,x)\) directions can be chosen there for small \(\epsilon\).
On this compact neighborhood take \(\|b\|\le H\), \(|x|\le X\),
and \(t\in[t_0,t_0+T]\) with sufficient room at both temporal
ends. Use H218's \(A_N,\kappa_N,E^{\rm an}_N\), and
\(0<\epsilon\le1,\ \epsilon\kappa_N\le1/2\).

At a reference grid point \((t_j,x_i,0)\) inside this neighborhood,
every state at time \(j\) or \(j+1\) and address at most one
sup-norm cell from \((i,0)\) differs from \(b(t_j,x_i)\) by at most
\[
 e= E^{\rm an}_N+
 \epsilon A_N[89(T+1)\kappa_N^2+2\kappa_N]+2\delta\sqrt{S'} .
 \tag{H220.3}
\]
To prove this, apply R35.12 at the endpoint time and address to
H218's finite modes first. Moving the comparison mode back to the
reference point costs phase at most
\(\epsilon(|\omega|+|k_x|+|k_y|)\le2\epsilon\kappa_N\).
Only the finite modes enter this comparison away from \(k=0\);
the analytic trace approximation is used on \(k=0\). To keep all
endpoints exact under truncation of the initial field, take
\(J'=\lfloor T/\epsilon\rfloor+1,\ L=\lceil X/\epsilon\rceil\).
Retain the initial rectangle of half-widths \(L+1+J'\) in \(x\)
and \(1+J'\) in \(y\); let \(S'\) be its number of addresses.
The radius-one block stencil gives exact locality through \(J'\)
blocks. Optional initial rounding at mesh \(\delta\) then costs
at most \(2\delta\sqrt{S'}\) by global unitarity as in H218.

For fine preparations we may use (H218.5) with \(89T\kappa_N^2+
3\kappa_N/2\) replaced by \(89(T+1)\kappa_N^2+2\kappa_N\) and
\(S_N\) replaced by \(S'\). Taking a positive rational \(\epsilon_N\)
below that bound is allowed. These sufficient choices give
\(e_N=O(\theta^{N+1})\), \(\epsilon_N=O(\theta^{N+1})\) for the
fixed patch and \(0<\theta<1\).

For a uniform state \(b\), \(Z(1,1)b=b\). Its face current
is \(j_x(b)=\operatorname{Re}\langle b,A_x b\rangle\), since the
total signed crossing weight associated with displacement \(d\) on
one horizontal-normal face is \(d_x\), and \(\sum_d d_x Z_d=A_x\).
For a nonuniform field, each contributing pair of endpoints of
\(J^x_{j,i+1/2,0}\) is within one cell of the reference location.
For each \(d\) the absolute route weights sum to \(|d_x|\): each
of the two orders contributes one half-crossing when \(d_x\ne0\).
Bilinearity of \(W\) and (H220.3) give
\[
 \begin{split}
 |n_j(i,0)-n(b)|&\le (2H+e)e=:b_n,\\
 |J^x_{j,i+1/2,0}-j_x(b)|&\le D_x(2H+e)e=:b_x,\qquad
 D_x=\sum_d |d_x|\|Z_d\|\le88 .
 \end{split}
 \tag{H220.4}
\]
The last bound is R35.14, since
\(|d_x|\le(|d_x|+|d_y|)^2\) and the entrywise norm sum used there
dominates the operator norm. Comparing a face to the left cell's
smooth value instead of the face midpoint is covered by (H220.3).
The analogous unsquared vertical face bound by itself would lose
a factor \(1/\epsilon\) upon differencing the two faces.

## 3. Exact summation by parts and a test-function estimate

Put \(n=n(C),\ j_x=j_x(C)\) for the projected H203/R36 readings of
the target and \(K=\partial_t n+\partial_xj_x\). Testing (H220.1)
on the thin slice and shifting integer sums gives exactly
\[
 \langle Q_\epsilon,\phi\rangle
 =\epsilon^2\sum_{j,i}\left[
 n_j(i,0)\frac{\phi_{j,i}-\phi_{j-1,i}}{\epsilon}
 +J^x_{j,i+1/2,0}\frac{\phi_{j,i+1}-\phi_{j,i}}{\epsilon}\right].
 \tag{H220.5}
\]
All time-end terms vanish by compact support. The opposite time and
space difference orientations here come from indexing the density
at a time vertex and the flux on the face to its right.

An explicit bound follows by taking a fixed finite rectangle containing
the test support and a collar. Let \(V_*\) bound the total area of
the associated grid squares, including those meeting that support or
its one-cell translates (for \(\epsilon\le1\) it suffices to enlarge
the chosen rectangle by two units in each direction). Norms below
are sup norms on the collar, or on the whole plane for the smoothly
zero-extended test. Define \(g=n\phi_t+j_x\phi_x\). Then
\[
 \begin{aligned}
 |\langle Q_\epsilon,\phi\rangle+\int K\phi\,dt\,dx|
 \le V_*\big[&
 b_n\|\phi_t\|+b_x\|\phi_x\|
 +\tfrac{\epsilon}{2}(\|n\|\|\phi_{tt}\|+\|j_x\|\|\phi_{xx}\|)\\
 &+\epsilon(\|g_t\|+\|g_x\|)\big].
 \end{aligned}
 \tag{H220.6}
\]
First replace the finite density and face flux in (H220.5), using
the sup norm of the smooth first derivative to bound each difference
quotient. The one-sided Taylor remainder after replacing those
differences is at most \(\epsilon/2\) times the second derivative
norm. On a grid square, replacing the smooth \(g\) by its value at
the grid corner costs at most \(\epsilon(\|g_t\|+\|g_x\|)\).
Integrating by parts gives \(\int g=-\int K\phi\), proving the sign
and estimate. For (H220.3)'s tuning the right side tends to zero:
the exact discrete transverse flux difference converges weakly to
\(-K\). By H211.3 this equals the analytic transverse derivative
\(\partial_yj_y\) of its leading extension on the given slice.
The estimate obtains it without assuming pointwise convergence of
a transverse lattice difference quotient.

## 4. Reading the exchange derivative at the corner

For H199, H203 gives \(K(0,0)=0,\ K_t(0,0)=-2ab\) in the marked
native variables. Let \(\phi\) be a nonnegative smooth bump of unit
integral supported in the unit disk of the \((t,x)\) chart and put
\(\phi_r(t,x)=r^{-2}\phi(t/r,x/r)\). Taking \(r\) small enough to
stay in the patch, the exact conclusion is
\[
 \boxed{\quad
 \lim_{r\downarrow0}\lim_{N\to\infty}
   \langle\partial_t Q_{\epsilon_N},\phi_r\rangle=+2ab .
 \quad} \tag{H220.7}
\]
For fixed \(r\), distributional differentiation means testing (H220.6)
on \(-\partial_t\phi_r\). Its limit is
\(-\int K_t\phi_r\). Continuity then gives the corner value.
There is also a sufficient single sequence. Using the fixed \(V_*\)
bound, the first derivatives of the new test cost \(O(r^{-4})\),
the second cost \(O(r^{-5})\), and the smooth target bias costs
\(O(r)\) since \(K_t\) is locally Lipschitz. Thus the total error is
\(O(e_N r^{-4}+\epsilon_N r^{-5}+r)\) for \(e_N\le1,\ r\le1\).
Choosing \(r_N=\theta^{(N+1)/6}\) gives convergence on this jointly
refined sequence. The many lattice cells contained in each bump and
the signed block fluxes are part of this readout. A single pointwise
face-gradient measurement is not certified by (H220.6).

## 5. Stronger pointwise recovery for derivative-controlled packets

Uniform convergence of the readouts alone does not permit division
by \(\epsilon\) in (H220.2). For a more precisely prepared H218 sequence
there is an independent modewise derivative estimate. Let \(\mathcal K\)
be a compact subset of the interior of the real trace patch, chosen
strictly inside the radius used for the analytic approximants. This
leaves an open collar for derivatives. Write \(A_N,\kappa=\kappa_N\)
as in H218, with \(\kappa\ge1\). Enlarge the truncation rectangle in
(H220.3) to half-widths \(L+4+J'',\,4+J''\), where
\(J''=\lfloor T/\epsilon\rfloor+4\), and denote its size by \(S''\).
These margins cover the face endpoints and every shifted endpoint in
the order-two tangential differences below. Choose the time window so
all sampled finite differences on \(\mathcal K\) occur after
initialization.

A sufficient stronger precision condition, besides
\(\epsilon\to0,\ 0<\epsilon\kappa\le1/2\), is
\[
 \epsilon A_N(1+T)\kappa_N^4\longrightarrow0,\qquad
 \frac{2\delta_N\sqrt{S''}}{\epsilon^2}\longrightarrow0 .
 \tag{H220.8}
\]
For instance choose both left sides at most \(\theta^{N+1}\) after
computing the larger rectangle for the chosen \(\epsilon\). Exact
initial values are allowed. One can first choose a sufficiently small
\(\epsilon\), then a positive rational mesh. This gives precision in
*differences* of the rounded preparations; the weaker value-only
rounding allowance of (H220.3) need not suffice.

**Modal derivative bound.** Consider a spatial phase of a native
wave with \(K=|k_x|+|k_y|\le\kappa\). Let
\(Z=Z_\epsilon(k),\ E=\exp(\mathrm i\epsilon A(k))\) and
\(G_Z=(Z-I)/\epsilon,\ G_E=(E-I)/\epsilon\). R35.2–3 give
\(\|Z-I\|^2=\ell=2(r+s)-rs\) with
\(r=(1-\cos(\epsilon k_x))/2,\ s=(1-\cos(\epsilon k_y))/2\);
hence \(\ell\le\epsilon^2(k_x^2+k_y^2)/2\).
Thus \(\|G_Z\|,\|G_E\|\le\kappa\). R35.12 for one block gives
\(\|G_Z-G_E\|\le89\epsilon\kappa^2\).
For integers \(h,l\ge0,\ s_0=h+l\le2\), apply \(h\) forward
tangential time differences and \(l\) forward spatial \(x\)
differences at spacing \(\epsilon\). Their spatial mode multiplier
is common to both evolutions, of absolute value at most
\(\kappa^l\). For \(0\le j'\le J''\) and \(\epsilon\le1\), the
difference between the resulting discrete evolutions at that sample
has modal operator norm at most
\[
 89\epsilon\big[(T+4)\kappa^{s_0+2}
                       +h\kappa^{s_0+1}\big].
 \tag{H220.9}
\]
Indeed split \(G_Z^h Z^{j'}-G_E^h E^{j'}\) into the time-evolution
difference multiplied by \(G_Z^h\) and the multiplier difference
times \(E^{j'}\). Telescoping the difference \(G_Z^h-G_E^h\) gives
the second summand. Only bounds for the individual factors and
R35.12 are needed; \(G_Z,G_E\) need not commute with each other.
A backward spatial difference is a translated forward one.

For the H211 leading mode the continuous time and \(x\) derivatives
have scalar multipliers \(\mathrm i\omega,-\mathrm i k_x\) in H218's
phase convention. Replacing a forward-difference multiplier by its
continuous counterpart costs at most
\(\epsilon\kappa^2/2\), by integrating a unit phase twice. At total
order \(s_0\) the resulting error costs at most
\((s_0/2)\epsilon\kappa^{s_0+1}\).
An endpoint displaced from \((j,i,0)\) by at most four indices in
each native coordinate costs an additional
\(8\epsilon\kappa^{s_0+1}\) for moving the phase back: its time shift
is bounded by \(4\epsilon|\omega|\) and its two spatial shifts by
\(4\epsilon(|k_x|+|k_y|)\). This comparison is made to the *finite
wave* at the central slice location and never assumes an off-slice
H199 target. Multiplying these bounds and (H220.9) by \(A_N\)
bounds the sum over the prepared modes. Initial rounding adds at
most \((2/\epsilon)^{s_0}2\delta_N\sqrt{S''}\), by the prior global
unitarity bound applied at each shifted sample.

Finally, the H211 analytic polynomial approximation converges in all
fixed tangential derivatives on the smaller slice compact set by
Cauchy estimates on an intermediate bidisk. Thus (H220.8–9) imply
that the actual state, every required translated state, and each
of their tangential lattice differences through order two converge
uniformly to the corresponding derivatives of \(b(t_j,x_i)\).
This statement concerns the specified target-dependent preparations.

**Implication for the single face pair.** For the forward difference
\(D\) and its associated one-cell shift \(S_D\), the discrete rule
\(D\langle f,g\rangle=\langle Df,S_Dg\rangle+
\langle f,Dg\rangle\) is exact. Iterating it to order two on
\(n_j(i,0)\) and on the finite sum of products defining each
routed \(J^x\) now gives their tangential derivatives in the limit.
The translated-state controls above are necessary for the terms
containing a diagonal endpoint at \(k=\pm1\). For the limiting
\(J^x\), summing its signed constant stencil coefficients gives
\(A_x\); termwise differentiated products are exactly those in
\(j_x(b)=\operatorname{Re}\langle b,A_x b\rangle\).
In particular (H220.1–2) give uniformly on grid points in
\(\mathcal K\),
\[
 \boxed{\begin{aligned}
 Q_{j,i}
   &=-D_t^+ n_j(i,0)-D_x^- J^x_{j,i+1/2,0}
                         \longrightarrow -K(t_j,x_i),\\
 (D_t^+Q)_{j,i}
   &=-(D_t^+)^2 n_j(i,0)-D_t^+ D_x^-J^x_{j,i+1/2,0}
                         \longrightarrow -K_t(t_j,x_i).
 \end{aligned}}\tag{H220.10}
\]
Here \(D_x^-\) of the right-face array subtracts the face to its
left. The arrows mean that the sup norm of each difference from
the displayed smooth value tends to zero. Thus for H199 the
single-cell forward time difference tends to \(+2ab\) at the corner.
One can include \(t=0\) exactly by taking \(t_0<0\) and choosing
\(\epsilon=|t_0|/m\) for sufficiently large integers \(m\);
otherwise sampling grid points approaching the corner gives the same
limit. This pointwise conclusion uses the modal derivative estimate
and the stronger precision on initial rounding. The weak result in
Sections 3–4 uses only readout-value control.

The target remains prepared using its analytic trace, the null and
role labels, and the classical H199 calibration. The limit is a
compatibility result for the native block and its routed current.
Matter selection, an independent physical detector and coupled
quantum closure do not follow from it.

[Sources and exact controls](SOURCE_MAP.md)
