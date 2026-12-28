# QG-H162 — Off-family failure of the repaired classical normal bracket

## 1. The same Hamiltonian at a displaced transverse scale

H157's fixed \(H_{\rm rep}=H_0^{(2)}+aC+a^2(G+J)\) cancels its
normal bracket through order \(a^2\) on the \(A=B=1\) electric
family. Keep its reference \(B=1\), ordered transverse marking,
\(2\pi\)-periodic longitudinal chart and coefficients fixed. Take
\(A=1,\ B=S=1+\eta>0\) spatially constant, \(\Pi=P_*>0\), and
\[
 \Gamma=q=\gamma(x)=g+\epsilon\cos2x,\qquad
 \mathcal R=(2P_*/S-\gamma/\kappa)/4 .
\]
Here \(\kappa=\kappa_g>0,\ g\ne0,\ g+|\epsilon|<\kappa P_*/S\).
For the ordered lapses \(N=\cos x,\ M=\cos3x\), on the
**adjusted, constraint-satisfying datum** the result is
\[
 \boxed{\{H_{\rm rep}[N],H_{\rm rep}[M]\}
  =a^2(S^{-1}-1)
    \frac{\pi\kappa\epsilon(9\epsilon^2-18\epsilon g+128)}
         {72g^2}+O(a^3).}                                \tag{H162.1}
\]
The coefficient is exact in \(S,\epsilon\). For
\(\kappa=g=e^2=1,\ P_*=3,\ \epsilon=1/10\), its derivative at
\(\eta=0\) is \(-12629\pi/72000\), and at \(S=6/5\) its value is
\(-12629\pi/432000\).

**Constraint data.** Set the magnetic gradient and second Maxwell
pair to zero. Write \(z=\gamma-g,\ b=-2/(3g)\) and use H157's functions
\[
 F=z^3/(24g),\quad h=F'(\gamma),\quad
 t=\kappa\left[z^3/(72g^2)+z^2/(24g)+(z-\gamma'')/(9g^2)\right].
\]
Put \(C_0=b(\gamma''+z)/2+F,\ G_0=V(\gamma)+c[2z\gamma''+(\gamma')^2]\)
with the fixed \(V,c\) of H156.2. The H157 proper-mean factors are
\(X=(1-S)/(2\kappa P_*),\ Y=0\). Choose the positive electric momentum:
\[
 E=e^2(\pi_a^y)^2/2
   =E_{\rm bare}-a C_0-a^2(G_0+Xt),\qquad
 E_{\rm bare}=P_*(\kappa P_*/S-\gamma).                  \tag{H162.2}
\]
H86's kinetic density is
\(\kappa(A^{3/2}\Pi^2/B-4\sqrt A\Pi\mathcal R)\). H86's spatial
curvature density vanishes at constant \(A,B\); H87's electric
density is \(E/\sqrt A\). These and the correction densities cancel
pointwise. The spatial constraint and reduced Gauss law also vanish.
Compactness and the strict inequality guarantee \(E>0\) for sufficiently
small \(|a|\). In particular the \(Xt\) contribution is retained in
the datum whenever \(S\ne1\).

## 2. Canonical calculation and constant-scale interpretation

Use \(\delta_N=\{\cdot,H_0^{(2)}[N]\}\) and
\(\Delta E=E-E_{\rm bare}\). Varying before restricting to the datum gives
\[
\begin{aligned}
 \delta_N A&=N\gamma,& \delta_N B&=-2\kappa NP_*,\\
 \delta_N\Pi&=-NP_*\gamma+N\Delta E/2,&
 \delta_N\mathcal R&=\kappa NP_*^2/(2S^2)-N''/(2\kappa),\\
 \delta_N q&=2N''+N(2\kappa^2P_*^2/S^2-\gamma^2/2
                                  +\kappa\Delta E/S),&
 \delta_N\Gamma&=\delta_Nq+N\gamma^2 .
\end{aligned}                                             \tag{H162.3}
\]
The \(N''\) in the momentum flow follows from varying
\(NB''/(\kappa\sqrt A)\). Here
\(\{A,\Gamma\}=(2\kappa/S)\delta,\ \{\Gamma,\Gamma\}=0\).
At \(\Delta E=0\), displacing \(S\) changes \(\delta_N\Gamma\) by
a spatial constant times \(N\). The only new first-order term is
its antisymmetric pairing with \(C_\Gamma[N]=bL[N]+Nh\),
\(L[N]=(N''+N-\langle N\rangle)/2\). It vanishes by self-adjointness
of \(L\), preserving H113's first-order cancellation for all lapses.

Let \(R_{\rm pre}(N,M)\) be the full coefficient of order \(a^2\)
for \(H_0^{(2)}+aC\) at \(S=1\), including H154.12's electric
adjustment. By (H162.3) its self-bracket and electric-adjustment
terms both acquire the factor \(1/S\). H156's
\({\cal E}_G=\delta_NG[M]-\delta_MG[N]\) is independent of \(S\):
the constant part of \(2\kappa^2P_*^2/S^2-\gamma^2/2\) cancels by
periodic integration in H156.5–6. The datum change at order \(a^2\)
affects the \(aC\) cross only from order \(a^3\).

For arbitrary smooth \(\gamma\) of mean \(g\), put
\(A_N=\langle N\rangle,\ B_N=\langle\gamma N\rangle,\
H_N=\langle hN\rangle,\ T_N=\langle tN\rangle\).
In H157 the proper-mean momentum is
\(\int A\Pi\,dx/\int\sqrt A\,dx=P_*\). Its numerator has zero
bare variation by (H162.3), and the variation of the ratio is
\(-P_*B_N/2\). Since \(B=S\) is constant,
\(\delta_N\overline B=-2\kappa P_* A_N\).
It follows that \(\delta_N X=A_N+X B_N/2,\ \delta_NY=B_N\).

The nonzero \(X\) also multiplies a local normal variation. Write
\(t_{\rm loc}=\sqrt A\,\kappa[f(q)-D_s^2q/(9g^2)]\) with
\(f(q)=(q-g)^3/(72g^2)+(q-g)^2/(24g)+(q-g)/(9g^2)\);
\(D_s=A^{-1/2}\partial_x\) denotes the proper-length derivative.
For \(W=NM'-MN'\), periodic integration gives
\[
 {\cal E}_{t_{\rm loc}}(N,M)
 =\kappa\int\gamma'W\left[2f''(\gamma)-\gamma/(6g^2)\right]dx=0 .
\]
Indeed \(\sqrt A D_s^2q=\partial_x(D_sq)\) and
\(\delta_N(D_sq)=(\delta_Nq)'-(N\gamma)\gamma'/2\).
Its antisymmetric variation integrates to
\((3/2)\int\gamma\gamma'Wdx\); \(f''(\gamma)=\gamma/(12g^2)\)
gives the cancellation.

H157 gives \(R_{\rm pre}={\cal E}_G+2\pi(A\wedge T-\kappa bB\wedge H)\)
at \(S=1\), where \((B\wedge T)(N,M)=B_NT_M-B_MT_N\).
The ordered cross has sign \(-{\cal E}_{G+J}\), hence for all lapse
pairs on the constant-\(S\) family
\[
 R_{2,S}=(S^{-1}-1)R_{\rm pre}-\pi X(B\wedge T).          \tag{H162.4}
\]
For the odd pair of section 1, all these averages against \(N,M\)
vanish by \(\pi\)-antiperiodicity. H154.14 then gives (H162.1).

**Transverse marking.** Under \(y'=\lambda y,\ z'=\lambda z\), the
components per unit transverse coordinate area transform as
\(B'=B/\lambda^2,\ \Pi'=\Pi/\lambda^2,\
\mathcal R'=\mathcal R,\ \pi_{\rm new}^{y'}=\pi^y/\lambda\).
Thus \(E'=E/\lambda^2\), while \(\Gamma\) and \(g\) are unchanged.
A constant positive \(B\) can be normalized locally by changing the
transverse marking. This also changes the displayed \(P_*\) and the
numerical transverse area reference. Equations (H162.1–4) test a
single fixed marked Hamiltonian and keep its calibration fixed.

## 3. A genuinely inhomogeneous spatial metric fails at first order

Keep the same Hamiltonian and take \(g>0,\ P_*>g/\kappa\). Define
\[
 w(x)=1+\eta\cos2x,\quad A=1,\quad B=w^2,\quad
 c_* =P_*+g/(2\kappa),\quad
 \Pi=c_*w-gB/(2\kappa),\quad
 \mathcal R=(2\Pi/B-g/\kappa)/4 .
\]
For sufficiently small \(|\eta|\), this gives \(w>0,\ q=\Gamma=g\).
Choosing the same purely electric polarization, set
\[
 E=\Pi(\kappa\Pi/B-g)-B''/\kappa+(B')^2/(4\kappa B).       \tag{H162.5}
\]
The compact circle and strict positivity at \(\eta=0\) ensure \(E>0\)
near zero. The choice \(\Pi'=\mathcal R B'\) enforces the spatial
constraint. H86's spatial curvature term at \(A=1\) is
\(B''/\kappa-(B')^2/(4\kappa B)\), so (H162.5) enforces the bare
Hamiltonian constraint. With constant \(q=g\), \(C_0,G_0,h,t\)
all vanish. This datum therefore solves the full corrected constraints
pointwise for every \(a\) as well. The three-metric
\(dx^2+w^2(dy^2+dz^2)\) has scalar curvature
\(-4w''/w-2(w'/w)^2\), equal to \(16\eta/(1+\eta)\) at \(x=0\).
For \(\eta\ne0\) this geometry cannot arise from the flat family by
a coordinate change.

For fixed \(N=1\) and \(M=\cos2x\) write
\(\{H_{\rm rep}[N],H_{\rm rep}[M]\}=a r_1(\eta)+O(a^2)\).
Directly on (H162.5),
\[
 \boxed{r_1(\eta)
 =-\frac1g\int_0^{2\pi}\cos2x
   \left[\frac{2\kappa^2\Pi^2}{B^2}
                  -\frac{(B')^2}{2B^2}\right]dx,\qquad
 r_1'(0)=\frac{4\pi\kappa^2 P_*c_*}{g}.}                  \tag{H162.6}
\]
In particular some intrinsically curved, exactly constrained data
arbitrarily close to the flat data fail already at order \(a\).
For \(\kappa=g=e^2=1,\ P_*=3\) the slope is \(42\pi\).
A finite witness at \(\eta=40/401\) has
\[
 \boxed{r_1(40/401)=55148473\pi/12963510>0.}
\]
Indeed \(\langle(1+\eta\cos2x)^{-1}\rangle=(1-\eta^2)^{-1/2}\);
differentiation gives the squared-denominator mean in (H162.6).
Here \(\sqrt{1-\eta^2}=399/401\). Throughout the circle
\(0.9<w<1.1,\ \Pi>2.6,\ \Pi/B-1>1.6,\ |B''|<1\);
these bounds in (H162.5) give \(E>0\).

**Proof.** At \(A=1\) spatial curvature gradients must be varied
before restricting the metric to its prescribed profile. H86.5 gives
\[
\begin{split}
 \delta_N\Pi={}&-Ng\Pi-\frac{(NB')'}{2\kappa},\\
 \delta_N\mathcal R={}&\frac{\kappa N\Pi^2}{2B^2}
 -\frac{N''}{2\kappa}-\frac{N'B'}{4\kappa B}
 -\frac{NB''}{4\kappa B}+\frac{N(B')^2}{8\kappa B^2}.
\end{split}
\]
Together with \(\delta_NA=Ng,\ \delta_NB=-2\kappa N\Pi\),
these give
\(\delta_N\Gamma=2N''+N(g^2/2+D)\) with
\(D=2\kappa^2\Pi^2/B^2-(B')^2/(2B^2)\).
At constant \(q=g\), H154.7 reduces to
\(C_A[N]=-(1+bg)L[N]\), \(C_\Gamma[N]=bL[N]\).
In the ordered cross bracket all constant-coefficient terms vanish
by self-adjointness. The remaining term is
\(-b\int D(NL[M]-ML[N])dx\).
Since \(L[1]=0,\ L[\cos2x]=-3\cos2x/2\), this is the first
formula in (H162.6). Finally \(\Pi/B=c_*/w-g/(2\kappa)\) and
\((B'/B)^2=O(\eta^2)\) uniformly on the circle. Differentiating
the integral gives the slope. The \(a^2(G+J)\) variation cannot
cancel a nonzero coefficient of \(a\). \(\square\)

Both tests concern the specified trial on constrained classical
data in its reduced ADM–Maxwell chart. The first isolates its
dependence on the marked transverse scale. The second uses a
nonzero intrinsic spatial curvature and the corresponding canonical
spatial derivatives. Testing another Hamiltonian entails a fresh
off-family calculation. [Sources and verification](SOURCE_MAP.md)
