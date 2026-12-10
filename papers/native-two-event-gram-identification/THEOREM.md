# H214. Two information-current readings at one event identify H199's matter strengths

For H199's physical family \(|p|,|q|\le1\), the old information density \(n\) and longitudinal current \(j_{\rm native}\), measured at **one interior event** with incident area labels \((h,h)\), determine both normalized incident Maxwell strengths up to their simultaneous sign. This holds for every \(0<h\le1/1000\) on the declared marked chart, including vacuum and either single beam. It uses raw values with given incident traces. The scalar information deficit \(2(1+x+y)^2\) is identical across the entire family. The predictive dynamics and physical Gram calibration in this statement are H199's inputs.

The event is located using \(x=a\sin u,y=b\sin v\), with \(ab\ne0\), determined on the incoming cuts and transported as separate characteristic labels. The component \(j_{\rm native}\) is H203's reading in its fixed native eigenchannel basis. Here it is evaluated at an area-labelled event. A physical rule for building that apparatus remains open.

## One-event theorem

For an entry or linear reading \(Y\) put
\[
 L_Y=\frac{Y(h,h)-Y(h,0)-Y(0,h)+Y(0,0)}{h^2}.
\]
The entire axial values are known from the H199 cut inputs. Use \(G_{11}=(n+\sqrt2 j_{\rm native})/2\), and write \(W=1+L_{G_{11}}\). Form the two normalized detector outputs
\[
 z_h=-\tfrac12\left[1+(L_n+2)/h\right],\quad
 m=(4W/h+3+3z_h,\ 2z_h).
 \tag{A}
\]
Let \(\theta=(P,z,Q)=(p^2,pq,q^2)\), \(s=(P-Q,2z)\). Sections 2–4 and the exact ledger below give \(m=s+e_h(\theta)\) on the full parameter box, with \(\|D_\theta e_h\|_\infty<1/15\). The rank-one identity on the physical family yields the inverse of the leading reading,
\[
 P+Q=\sqrt{s_1^2+s_2^2},\qquad
 \Theta(s)=\left((\|s\|_2+s_1)/2,\ s_2/2,\ (\|s\|_2-s_1)/2\right).
 \tag{B}
\]
Thus \(s_1+i s_2=(p+iq)^2\). Formula (B) also holds at vacuum and satisfies \(\|\Theta(s)-\Theta(t)\|_\infty\le(1+\sqrt2)\|s-t\|_\infty/2<5\|s-t\|_\infty/4\) for distinct \(s,t\). This follows from the reverse triangle inequality for the Euclidean norm. It does not involve choosing a differentiable square root at zero.

It follows that the difference between \(m\) and \(s\), compared at any two physical triples, has norm at most \(\|s-t\|_\infty/12\). In particular the finite readings in (A) separate all the triples, including the endpoints. An explicit inverse iterates
\[
 s_{k+1}=m-e_h\!\left(\Pi_{\mathcal B}\Theta(s_k)\right),
 \qquad \mathcal B=[0,1]\times[-1,1]\times[0,1].
\]
Here \(\Pi_{\mathcal B}\) clips each coordinate to its interval. The iteration contracts on \(\mathbb R^2\) by at most \(1/12\) and returns the exact physical triple for calibrated data in the image. It evaluates the specified forward equations; directly substituting raw outputs into (B) would retain finite-baseline bias.

If two physical candidates differ by at most \(\epsilon\) in each primitive reading \(n,j_{\rm native}\) at the event, then
\[
 \|\theta-\tilde\theta\|_\infty \le 5\epsilon/h^3 .
 \tag{C}
\]
The use of the same density twice in (A) partly cancels its error. The exact output differences are \(\Delta m_1=(\Delta n/2+2\sqrt2\Delta j_{\rm native})/h^3\), \(\Delta m_2=-\Delta n/h^3\), giving \(\|\Delta m\|_\infty\le(1/2+2\sqrt2)\epsilon/h^3\). The lower bound \(\|\Delta m\|_\infty\ge(11/12)\|s-t\|_\infty\) and (B) prove (C). It assumes exact common labels and incoming data. At \(h=1/1000\), two triples a unit apart in maximum norm must therefore differ by at least \(2\times10^{-10}\) in one native reading. No physical detector precision is assumed.

Two real continuous scalar outputs are minimal across this sign quotient. On any fixed nonzero strength circle inside the allowed square, write a continuous scalar statistic as \(b(\varphi)\), where \((p,q)\) is proportional to \((\cos\varphi,\sin\varphi)\). Sign invariance gives period \(\pi\). The difference \(b(\varphi)-b(\varphi+\pi/2)\) changes sign after a further \(\pi/2\). It vanishes somewhere, identifying two orthogonal strengths which are distinct modulo simultaneous sign.

For an explicit scale comparison set \(a=b=1/4,\ h=1/1000\). Subtract the vacuum result at the same event and multiply both differences by \(10^9\). The entries below give rounded, dimensionless model predictions. Each displayed difference is within \(0.00005\) of its exact value. In all rows the scalar deficit is exactly \(2(1+2h)^2\).

| Normalized strengths \((p,q)\) | \(10^9\Delta n\) | \(10^9\Delta(\sqrt2 j_{\rm native})\) |
| --- | ---: | ---: |
| \((1,-1/2)\) | 0.99925 | 0.12518 |
| \((1/2,-1)\) | 0.99962 | −0.62532 |
| \((1,0)\) | −0.00050 | 0.50046 |
| \((0,1)\) | 0.00000 | −0.50021 |

The degree-12 Taylor control below supplies these numbers. With \(t=h/R=0.064\), the absolute tail of each of \(n,\sqrt2 j_{\rm native}\) is at most \(4\sum_{k=13}^\infty(k+1)t^k=4t^{13}(14-13t)/(1-t)^2\), using the two bounded Gram entries. Subtracting two preparations costs at most twice this amount before rounding. The two sharp-cost calibrations in the first two rows have identical incident traces and the same corner cut two-jet. This table describes a calibrated forward model; detector noise and label error are independent inputs.

The following stronger-data comparison separates three independent calibration parameters on a convex box. This supplies a uniform analytic error estimate for the physical one-event inverse.

## 1. Uniform identification by finite differences

For the two-event comparison use
\[
 G_{11}(h,h),\qquad G_{12}(h,h),\qquad G_{11}(h,2h). \tag{1}
\]
A second version below uses only density and current at these same events.

Write \(\theta=(P,z,Q)=(p^2,pq,q^2)\). For \(k=1,2\) define the normalized rectangular difference for the required entries by
\[
 L_{ij}^k=\frac{G_{ij}(h,kh)-G_{ij}(h,0)-G_{ij}(0,kh)+G_{ij}(0,0)}{k h^2}.
\]
The incoming subtractions are known exactly from H199. In particular the numerators are \(G_{11}(h,kh)-(1+h)^2\) and \(G_{12}(h,h)-h\). Use only the three entries in (1) and set
\[
 z_h=\tfrac12-L_{12}^1,\quad W_k=1+L_{11}^k,\qquad
 P_h=3+\frac4h(2W_1-W_2),\quad Q_h=\frac4h(W_1-W_2)-3z_h.
 \tag{2}
\]
Denote the vector in the order \((P_h,z_h,Q_h)\) by \(F_h(\theta)\). At nonzero \(h\) it is a generally biased forward map. The calibration inverts this map, rather than equating \(F_h(\theta)\) with \(\theta\).

For \(0<h\le1/1000\) on the marked chart, any two admissible strength triples satisfy
\[
 \tfrac78\|\theta-\tilde\theta\|_\infty
 \le\|F_h(\theta)-F_h(\tilde\theta)\|_\infty
 \le\tfrac98\|\theta-\tilde\theta\|_\infty .
 \tag{3}
\]
The guaranteed range is dimensionless in the area coordinates. To locate the two events on H199's original chart it suffices to impose \(h<|a|/2\) and \(2h<|b|/2\), with \(0<|a|,|b|<1/2\). For example \(a=b=1/4\) admits \(h=1/1000\). If one amplitude is smaller, decrease \(h\) to keep the coordinates invertible. These conditions work for either sign of each amplitude.

For a measured vector \(m\) in the calibrated image, (3) has a constructive inverse. Start anywhere in \(\mathcal B\) and iterate
\[
 \theta_{n+1}=\Pi_{\mathcal B}\big(\theta_n+m-F_h(\theta_n)\big),
\]
where the projection clips each coordinate to its interval. Section 3 bounds the Lipschitz constant of \(F_h-\mathrm{id}\) by less than \(1/8\). Coordinate clipping is nonexpansive in the maximum norm, so this iteration converges geometrically to the unique compatible triple. The forward evaluations use (4).

The map \(\theta\mapsto\left(\begin{smallmatrix}P&z\\z&Q\end{smallmatrix}\right)\) recovers the rank-one outer product of \((p,q)\), including the zero matrix. Its only ambiguity for a nonzero physical pair is simultaneous field sign. Pure one-beam inputs remain identifiable at the boundary. If two admissible candidate solutions' three raw readings agree to \(\epsilon\) entrywise, (2) gives an output difference at most \(10\epsilon/h^3\) for \(h\le1\), and (3) bounds the squared-strength triple difference by \(80\epsilon/(7h^3)\). If two candidates each fit the same noisy data to \(\epsilon\), substitute \(2\epsilon\) for the pairwise difference. These estimates assume the marked points and incoming subtractions are exact.

## 2. An analytic family regular at vacuum

Near vacuum, taking square roots of \(P,Q\) gives singular derivatives. Instead extend the **forward** model to the real convex box
\[
 \mathcal B=[0,1]\times[-1,1]\times[0,1],\qquad
 J=\begin{pmatrix}P&z\\z&Q\end{pmatrix}.
\]
Use two auxiliary Maxwell potentials and let \(A,B\) be the \(2\times2\) matrices of their \(x,y\) derivatives, with each potential as one column. Their incoming data are \(A(x,0)=( (1+x)e_1\ \ 0)\) and \(B(0,y)=(0\ \ (1+y)e_2)\). Write \(U=G_x,V=G_y\), \(l_x=\operatorname{tr}(G^{-1}U)/2,l_y=\operatorname{tr}(G^{-1}V)/2\). Use the analytic system
\[
 \begin{aligned}
 W=U_y=V_x
 &= -A J B^T-B J A^T+\operatorname{tr}(J A^T G^{-1}B)G
 -\tfrac12(l_x V+l_y U)
 +\tfrac12(UG^{-1}V+VG^{-1}U),\\
 H=A_y=B_x
 &=-\tfrac12\big[(l_x I-U G^{-1})B+(l_y I-V G^{-1})A\big].
 \end{aligned}
 \tag{4}
\]
For the physical rank-one \(J=ss^T\), \(s=(p,q)^T\), the linear combination of the auxiliary potentials with coefficients \(s\) has derivatives \(As,Bs\). Equations (4) are then exactly H199's projected mixed equations with its prescribed incident Gram and Maxwell data. Their uniqueness identifies the physical Gram. Values at other \(J\) provide a mathematical interpolation for the proof. They need no positive matter interpretation.

All parameters in \(\mathcal B\) have a complex parameter polydisk of radius one around them with entries of \(J\) bounded in modulus by two. Put \(R=1/64\). On \(|x|,|y|\le R\) use the induced Euclidean matrix norm, including for complex matrices. Take the closed convex jet set
\[
 \|G-I\|\le1/8,\qquad \|U\|,\|V\|\le4,\qquad \|A\|,\|B\|\le3/2 .
\]
Here \(\|G^{-1}\|\le8/7\), \(\|G\|\le9/8\), \(\|J\|\le4\), and \(|l_i|\le32/7\). Set \(I_*=8/7,\ g_*=9/8,\ D_*=4,\ f_*=3/2,\ j_*=4\). The positive norm majorants
\[
 W_*=2j_* f_*^2+2j_* f_*^2 I_*g_*+2I_*D_*^2<78,\qquad
 H_*=2I_*D_*f_*<14
\]
follow term by term from (4). Integrate \(W\) over the characteristic rectangle for \(G\) and once for \(U,V\); integrate \(H\) once for \(A,B\). The seed is the free Gram extension from its two axes, its axial derivatives and the incoming Maxwell extensions. For \(C_x^0=\operatorname{diag}(1,0)\) and \(C_y^0=\left(\begin{smallmatrix}0&1\\0&1\end{smallmatrix}\right)\), the Gram traces are \((I+s C_i^0)^T(I+s C_i^0)\). The resulting seed bounds on \(\|G-I\|\), \(\max(\|U\|,\|V\|)\), \(\max(\|A\|,\|B\|)\) are \(9R/2+3R^2,\ 5/2+4R,\ 1+R\), respectively. For the first two use \(\|C_y^0+(C_y^0)^T\|=1+\sqrt2<5/2\). Adding \(78R^2,78R,14R\) respectively leaves all three strictly within the jet set.

For the contraction norm take the maximum of \(\|\delta G\|/R,\|\delta U\|,\|\delta V\|,2\|\delta A\|,2\|\delta B\|\), uniformly on the bidisk. A unit perturbation has \(\|\delta G^{-1}\|\le I_*^2 R=1/49\) and \(|\delta l_i|\le4/49+8/7=60/49\). Writing \(T=\operatorname{tr}(J A^T G^{-1}B)\), one has \(|T|\le2 j_* f_*^2 I_*\) and \(|\delta T|\le2j_*[f_* I_*+f_*^2/49]\). Thus the Maxwell terms in \(W\) cost at most \(2 j_* f_*+|\delta T|g_*+|T|R<29\) in derivative. The logarithmic and quadratic terms each cost at most \((60/49) D_*+32/7<19/2\). These give \(\|\delta W\|<48\). Also \(\|\delta H\|\le(120/49) f_*+32/7<9\). The integrated map therefore contracts by at most \(\max(48R,18R)=3/4\) on the closed jet set. Iteration from the seed converges uniformly to a jointly holomorphic solution. The symmetric Gram remains real positive on the real slice. The axial values and (4) give compatible first derivatives. In particular \(|G_{ij}|\le2\) throughout the product domains.

This radius applies to the projected dynamics in \(x,y\). On the physical rank-one slice it analytically continues H199's same unique projected solution. On the real rectangle specified in Section 1, the original null labels invert by their local arcsines, the incoming lapse data in H199.4 are regular, and the mixed base equation integrates with positive Gram. H199's null-constraint propagation applies there. No analytic radius in \(u,v\) is being identified with \(R\).

## 3. A uniform bound on the measurement error in parameter space

The mixed Gram jets in the area chart obey
\[
 (G_{xy})_{11}=-1,\quad (G_{xy})_{12}=1/2-z,\quad
 (G_{xxy})_{11}=(P-3)/2,\quad (G_{xyy})_{11}=-(3z+Q)/2 .
 \tag{5}
\]
They follow from (4) at the origin and its directional derivatives. At the origin \(G=I\), \(G_x=\operatorname{diag}(2,0)\), \(G_y=\left(\begin{smallmatrix}0&1\\1&2\end{smallmatrix}\right)\), \(A=e_1e_1^T, B=e_2e_2^T\). In differentiating (4), the second axial Gram derivatives are \(2(C_i^0)^T C_i^0\); mixed first-jet derivatives use \(W,H\) from (4). This computes (5) on the whole box, including its nonphysical interior. Working only on the physical surface \(z^2=PQ\) would not establish the subsequent convex-segment estimate.

Expand \(G_{ij}=\sum_{m,n\ge0}c_{mn}x^m y^n\) for each sampled entry. Cauchy's inequality, first in any single parameter and then in \(x,y\), gives \(|\partial_{\theta_l} c_{mn}|\le 2R^{-(m+n)}\). Radii tending up to one and \(R\) suffice. For \(k\le2\), \(L_{ij}^k=\sum_{m,n\ge1} c_{mn}h^{m-1}(kh)^{n-1}\). The degree-\(j\) terms after the division by \(kh^2\) have parameter derivative at most
\[
 \frac{2}{R^2}\left(\frac hR\right)^j\sum_{v=0}^j 2^v
 \le\frac4{R^2}(2h/R)^j .
\]
To retain a useful finite range, sum the first twelve total degrees exactly before bounding the rest. For each total degree \(n\) and observed entry let
\[
 A_{n,k}^{ij}=\sum_{v=1}^{n-1} k^{v-1} c^{ij}_{n-v,v}.
\]
Its contribution to \(L_{ij}^k\) is \(h^{n-2} A_{n,k}^{ij}\). These are small rational polynomials in \((P,z,Q)\), obtained by coefficient multiplication in (4). Explicitly, if \([m,n]\) denotes a Taylor coefficient, the mixed recurrences are \(G[m,n]=W[m-1,n-1]/(mn)\) when \(mn>0\), \(A[m,n]=H[m,n-1]/n\) when \(n>0\), and \(B[m,n]=H[m-1,n]/m\) when \(m>0\). Pure axial coefficients are the stated incoming data. The inverse is computed recursively from \(G G^{-1}=I\), beginning with \(G[0,0]=I\).

For a polynomial \(p=\sum_\alpha b_\alpha \theta^\alpha\), use \(\Gamma(p)=\sum_\alpha |\alpha|\,|b_\alpha|\) to bound its gradient one-norm throughout the real box. Polynomial arithmetic through degree 12, detailed in the [finite ledger](baseline_ledger.py), gives the following upper bounds at \(h_*=1/1000\). Each bound also holds for \(0<h\le h_*\) by positivity of the majorants.

| Row of \(F_h-\mathrm{id}\) | Degree-12 parameter derivative bound | Upper bound |
| --- | --- | ---: |
| \(z\) | \(E_z=\sum_{n=3}^{12}h_*^{n-2}\Gamma(A_{n,1}^{12})\) | \(1/500\) |
| \(P\) | \(\sum_{n=4}^{12}4h_*^{n-3}\Gamma(2A_{n,1}^{11}-A_{n,2}^{11})\) | \(1/100\) |
| \(Q\) | \(\sum_{n=4}^{12}4h_*^{n-3}\Gamma(A_{n,1}^{11}-A_{n,2}^{11})+3E_z\) | \(1/50\) |

For example the degree-three normalized contributions are \(A_{3,k}^{11}=[P-3-k(3z+Q)]/4\) and \(A_{3,1}^{12}=-P/4-z-5/4\). The former fixes the identity terms in (2); the latter is its first off-diagonal bias.

From the Cauchy bound above, degrees \(n\ge13\) give row-gradient bound \(T_h=(12/R^2)(2h/R)^{11}/(1-2h/R)\) for each normalized rectangular difference, including the factor three for the parameter row sum. The respective remainder bounds for the reconstructed \(z,P,Q\) rows are \(T_h,12T_h/h,8T_h/h+3T_h\). At \(h_*\), \(12T_{h_*}/h_*<103/1000\); all combined row bounds are strictly below \(1/8\). Each remainder bound decreases as \(h\) decreases. The segment between any two real box parameters stays in the box. Integrating this Jacobian bound along the segment proves (3) across the physical sign quotient and its vacuum vertex.

## 4. The same two events with information density and current

Use H203's marked readings \(n=\operatorname{tr}G\), \(j_{\rm native}=(G_{11}-G_{22})/\sqrt2\), so \(G_{11}=(n+\sqrt2 j_{\rm native})/2\). The subscript denotes the original native current in its fixed eigenchannel basis. Its coordinate component is evaluated at the area-labelled events without treating it as a newly transformed current. The raw triple
\[
 G_{11}(h,h),\qquad n(h,h),\qquad G_{11}(h,2h)
 \tag{6}
\]
requires only the R36 density/current formulas. The off-diagonal Gram probe can be omitted. In particular the scalar deficit \(\mathfrak D=2(1+x+y)^2\) agrees for all the calibrations whereas the recorded pair of readings retains their distinguishing information.

Let \(L_n^1\) be the same rectangular difference for \(n\). Replace \(z_h\) in (2) by
\[
 z_h^{\rm cur}=-\frac12\left(1+\frac{L_n^1+2}{h}\right)
\]
and use \(Q_h^{\rm cur}=4(W_1-W_2)/h-3z_h^{\rm cur}\). On the full box (4) gives \(\operatorname{tr}G_{xy}=-2\), \(\operatorname{tr}G_{xxy}=0\), \(\operatorname{tr}G_{xyy}=-4z-2\). Thus the density's constant and linear terms in \(L_n^1\) are \(-2\) and \(-h(2z+1)\). In the same degree-12 ledger put \(N_n=A_{n,1}^{11}+A_{n,1}^{22}\). The finite row-gradient bounds for \(z^{\rm cur}\) and \(Q^{\rm cur}\) are
\[
 \sum_{n=4}^{12} h_*^{n-3}\Gamma(N_n)/2 < 1/500,\qquad
 \sum_{n=4}^{12} h_*^{n-3}
 \Gamma\!\big(4(A_{n,1}^{11}-A_{n,2}^{11})+3N_n/2\big)<11/1000 .
\]
Their remaining tails are bounded by \(T_h/h\) and \(11T_h/h\), respectively; the density includes two diagonal entries. Consequently the same \(1/8\) Jacobian-error bound, injectivity (3) and contracting inverse hold for (6). Raw errors at most \(\epsilon\) in each of (6) again give the pairwise bound \(80\epsilon/(7h^3)\). If the primitive instruments read \(n,j_{\rm native}\) with errors at most \(\eta\) each, use \(\epsilon=(1+\sqrt2)\eta/2\). Propagation and physical calibration still use H199.

**One-event error budget in (A).** Besides the three-parameter estimates, the same coefficients give the two independent rows for \(e_h\). After subtracting \((P-Q,2z)\) the terms through total degree three cancel. For degrees 4 through 12 the finite row-gradient bounds at \(h_*\) are
\[
 \sum_{n=4}^{12}h_*^{n-3}\Gamma(4A_{n,1}^{11}-3N_n/2)<1/250,\qquad
 \sum_{n=4}^{12}h_*^{n-3}\Gamma(N_n)<1/250 .
\]
The remaining respective tails are at most \(7T_h/h\) and \(2T_h/h\). The ledger verifies both full row bounds are \(<1/15\) for \(0<h\le h_*\). Integrating on convex segments in \(\mathcal B\) bounds \(e_h\) between two physical triples. Equation (B) then transfers that estimate to the sign quotient without assuming the physical rank-one set itself is convex.

This gives a conditional finite-observation inverse within a known calibrated family. The pointwise colliding solution, the marked Gram instrument and the Einstein–Maxwell feedback are inputs. Neither an independent native matter-selection principle nor a detector with the displayed accuracy has been constructed.

[Sources and verification](SOURCE_MAP.md)
