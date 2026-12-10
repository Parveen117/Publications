# H210. Matter strengths from displaced cut responses

In H199 the entire incoming native cut traces are independent of the two matter strengths. A derivative *across* one of those traces measures its local response to the other cut. We show how three such first derivatives, at just two displaced events, identify both normalized incident strengths up to the simultaneous Maxwell sign on a bounded calibration family. The first event already gives an exact sign-definite discriminator for a nonzero first beam. These statements use H199's imported characteristic evolution and its calibrated Gram probe.

## 1. Data and measurements

Use H199's complete analytic incoming traces, its normalized Maxwell potential and its marked transverse basis. Let \(a b\ne0\). Near the collision the incident area increments provide coordinates
\[
 x=\rho(u,0)-1=a\sin u,\qquad y=\rho(0,v)-1=b\sin v,
 \qquad \rho=1+x+y .
\]
They are independent monotone relabelings of the two marked null rays on a small patch. Use the symbols \(f=\beta_x,\ k=\beta_y,\ U=G_x,\ V=G_y\). H199's mixed equations transform to these coordinates by the chain rule since \(x\) and \(y\) depend on separate arguments. The selected Gram has \(G=C^T C\).

Take \(h,d>0\) so that the transverse derivatives at \((h,0)\) and \((0,d)\) exist on a common real patch for the candidate solutions. The three real readings are
\[
 A_h=G_{11,y}(h,0),\qquad B_h=G_{12,y}(h,0),\qquad D_d=G_{11,x}(0,d).
 \tag{1}
\]
These readings require a calibrated transverse first derivative at each specified event. Sampling the two incoming Gram traces themselves, at any number of points, cannot produce them. H204 gives an explicit common choice when \(0<|a|,|b|\le1/4\) and \(|p|,|q|\le1\). Its bidisk of native radius \(10^{-5}\) contains the marked events for \(0<h<|a|\sin(10^{-5})\) and \(0<d<|b|\sin(10^{-5})\).

## 2. Exact forward responses on the first axis

Write \(r=1+x\) on \(y=0\), \(\nu=p/\sqrt2\), and \(z=pq\). Along this axis
\[
 G=\operatorname{diag}(r^2,1),\quad f=(pr,0)^T,\quad
 (G_y)_{11}(0)=0,\quad (G_y)_{12}(0)=1,\quad k(0)=(0,q)^T .
\]
H199 gives an exact comparison between \(A_h\) and the zero-first-beam response \(A_h^{(0)}=2(1+h)(1-\sqrt{1+h})\):
\[
 A_h-A_h^{(0)}=(1+h)^{3/2}\!
 \left[1-\cos(\nu h)+\tfrac12\int_0^h
  \frac{1-\cos(\nu(h-s))}{(1+s)^{3/2}}\,ds\right].
 \tag{2}
\]
The right side is independent of \(q\), and is strictly positive for **every** \(h>0\) and real \(p\ne0\) on the common patch. Even when the endpoint cosine returns to one, the integrand is positive on an open subinterval. On a prescribed range \(0\le |p|h/\sqrt2\le\pi\) it increases strictly with \(P=p^2\). For \(|p|h/\sqrt2\le\pi/2\) its derivative with respect to \(P\) is at least \((1+h)^{3/2}h^2/(2\pi)\), by \(\partial_P(1-\cos(\sqrt{P/2}\,t))=t^2\operatorname{sinc}(\sqrt{P/2}\,t)/4\).

The complementary reading on the same axis has the elementary expression
\[
 \frac{B_h}{\sqrt{1+h}}=\cos(\nu h)-h z\operatorname{sinc}(\nu h),
 \qquad \operatorname{sinc}(t)=\begin{cases}\sin t/t,&t\ne0,\\1,&t=0.\end{cases}
 \tag{3}
\]
It determines \(z\) from \(P\) whenever the sinc coefficient is nonzero. At nonzero integer multiples of \(\pi\) that coefficient vanishes. For unrestricted strength there is also no global monotonicity conclusion in (2) beyond the specified interval. For \(p=0\), both (2) and (3) are blind to \(q\).

**Derivation.** On \(y=0\), \(\partial_x\log\rho=\partial_y\log\rho=1/r\). Put \(H=V_{11}/r-1\), \(B=V_{12}\) and use primes for \(x\)-derivatives. The transverse Einstein and Maxwell equations give
\[
 \begin{aligned}
 H'&=H/(2r)-1/(2r)-p k_1, &
 k_1'&=k_1/(2r)+p H/2,\\
 B'&=B/(2r)-p r k_2, &
 k_2'&=-k_2/(2r)+pB/(2r).
 \end{aligned}
 \tag{4}
\]
Thus \(w=(H+i\sqrt2 k_1)/\sqrt r\) obeys \(w'=i\nu w-(2r^{3/2})^{-1}\), \(w(0)=-1\). Duhamel's formula gives (2) after subtracting the \(p=0\) solution. The pair \((B/\sqrt r,\sqrt{2r}\,k_2)\) rotates at frequency \(\nu\) from \((1,\sqrt2 q)\), giving (3).

## 3. A second axis that resolves the one-beam branch

On \(x=0\), write \(r=1+y\) and \(C=\left(\begin{smallmatrix}1&y\\0&r\end{smallmatrix}\right)\).
Then \(C^{-T}k=q e_2\). Use the real moving-frame fields
\[
 E=C^{-T} U C^{-1}=I/r+\begin{pmatrix}d_1&d_2\\d_2&-d_1\end{pmatrix},
 \qquad F=C^{-T}f .
\]
The trace is fixed by \(\partial_x\log\rho=1/r\). Define \(Z=d_1+i d_2\), \(L=q(F_1+iF_2)\), \(Q=q^2\). Now primes denote \(y\)-derivatives. The opposite first jet satisfies the complex linear system
\[
 Y'=M_Q Y+b,\quad Y=\binom Z L,\quad Y(0)=\binom1z,\qquad
 M_Q=\begin{pmatrix}-(1/2+i)/r&-i\\-iQ/2&-(1+i)/(2r)\end{pmatrix},
 \quad b=\binom{(1-i)/(2r^2)}0 .
 \tag{5}
\]
Since \(Ce_1=e_1\), \(G_{11,x}(0,y)=1/r+\Re Z(y)\). Its only unknown inputs are \(z,Q\), with a regular formula even at \(q=0\).

For a direct check on (5), set \(D=C_yC^{-1}\), \(\Omega=(D-D^T)/2\), \(S_0=D+D^T-I/r\), and \(T=E-I/r\). Differentiating H199's Gram and Maxwell equations in the moving frame gives
\[
 T'=[\Omega,T]-T/(2r)-S_0/(2r)
     -(FK^T+KF^T-(F\cdot K)I),\qquad
 F'=\Omega F-F/(2r)+TK/2,\quad K=q e_2 .
\]
Here \(D=\left(\begin{smallmatrix}0&1\\0&1\end{smallmatrix}\right)/r\). Taking the two independent components of \(T\) and the two components of \(F\) gives (5).

**Uniform monotonicity.** At fixed \(|z|\le1\), on \(0\le Q\le1\) and \(0<d\le10^{-3}\),
\[
 \partial_Q D_d\le -d^2/5 .
 \tag{6}
\]
Thus \(D_d\) identifies \(Q\) once \(z\) is known. The derivative in (6) is in the two-parameter linear system (5), which also makes sense off the physical surface \(z^2=PQ\).

To prove (6) put \(J=\partial_Q M_Q\), \(T_1=\partial_Q Y\). Then \(T_1'=M_Q T_1+JY\), with \(T_1(0)=0\), \((T_1)_Z'(0)=0\), and \((T_1)_Z''(0)=-1/2\). On the stated positive interval the induced maximum matrix norm gives \(\|M_Q\|\le3,\ \|M_Q'\|\le2,\ \|M_Q''\|\le3,\ \|J\|=1/2\) and \(\|b\|\le1,\ \|b'\|\le2\). The integrating-factor norm bound gives \(\|Y\|\le e^{3d}(1+d)<2\); the equation then gives \(\|Y'\|\le7,\ \|Y''\|\le27\). In turn \(\|T_1\|\le d e^{3d}<1,\ \|T_1'\|\le4,\ \|T_1''\|\le18\). Differentiating again gives
\[
 \|T_1'''\|\le 3+2\cdot2\cdot4+3\cdot18+27/2 <87.
\]
Taylor's integral remainder bounds \(\Re(T_1)_Z(d)\le-d^2/4+87d^3/6\le-d^2/5\), as claimed.

## 4. What is recovered

In particular take \(|p|,|q|\le1\), \(0<h,d\le10^{-3}\) on a common patch. From (2) recover \(P\), from (3) recover \(z\), and from (5)–(6) recover \(Q\). The resulting matrix
\[
 \begin{pmatrix}P&z\\z&Q\end{pmatrix}=(p,q)^T(p,q)
\]
specifies \((p,q)\) up to simultaneous sign. A zero matrix detects vacuum within H199's calibrated family. A single nonzero diagonal identifies which incident direction carries the field and fixes its squared strength. The numerical differentiation or physical instrumentation needed to obtain (1) is a separate question. The squared-strength sensitivities in (2) and (6) shrink with squared baseline. This theorem supplies an inverse measurement in an admitted classical dynamics. A native rule for choosing the dynamics or preparing a matter sector, and the coupled quantum constraints, remain open.

[Sources and exact controls](SOURCE_MAP.md)
