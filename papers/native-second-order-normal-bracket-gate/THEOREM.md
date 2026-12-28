# QG-H154 — A second-order normal-bracket obstruction on the adjusted electric family

10 December 2026. H113's projective, momentum-rate and cubic
combination cancels the *first-order* classical Hamiltonian–Hamiltonian
cross functional for every smooth lapse pair on one constrained
periodic electric family. H150 uses that result as a bounded
candidate for the separately normalized two-flavor quantum problem.
Here we calculate the next classical order on **H113's own
electric-adjusted constraint surface**. An exact pair of Fourier
lapses has a nonzero \(a^2\) normal bracket. A second pair then
excludes one narrowly specified rate-only fourth repair. This
is a classical counterexample to one formal trial, not a
no-go theorem for quantum gravity or all counterterms.

## 1. Declared phase space and trial

Use H86/H87's diagonal, \(y,z\)-translation-invariant ADM–Maxwell
chart on the \(2\pi\)-periodic \(x\)-line. Its canonical pairs obey
\(\{A(x),\Pi(x')\}=\delta(x-x')\) and
\(\{B(x),\mathcal R(x')\}=\delta(x-x')/2\). H112 defines the
normal metric rate

\[
 \Gamma=\kappa_g\left(
    \frac{2A^{3/2}\Pi}{B}-4\sqrt A\,\mathcal R
    \right),\qquad
 W_1[A,\Gamma]=D\mathfrak S_A[\Gamma],
                                                    \tag{H154.1}
\]

with \(\mathfrak S[A]\) the normalized-length projective response
of H104.3. Let \(g:=\gamma_0\ne0\) be a **fixed branch label**,
not an evolving spatial mean. Define

\[
 b=-\frac{2}{3g},\qquad
 F(q)=\frac{(q-g)^3}{24g},\qquad
 T_3[A,\Gamma]=A F(\Gamma/A),                     \tag{H154.2}
\]

and use H113's *unchanged* three-term trial, with \(a\) a formal
nonzero coefficient:

\[
 H_a[N]=H_0^{(2)}[N]+a\,C[N],\qquad
 C[N]=\int_0^{2\pi} N A^{-1/2}
       \{-\mathfrak S[A]+bW_1[A,\Gamma]
                    +T_3[A,\Gamma]\}\,dx,\qquad
 D_a=D_0^{(2)}.                                   \tag{H154.3}
\]

The superscript \((2)\) admits two classical transverse Maxwell
pairs, with the second pair set to zero **on the selected datum**.
No second quantum Fock flavor is deleted by that classical
choice. If H140's conditional shared mode/density convention is
used, \(a=a_2=2a_1\); the bracket calculation needs only
\(a\ne0\) sufficiently small.

At \(A=B=1\), \(\Pi=P_*>0\), choose

\[
 \Gamma=\gamma(x)=g+\epsilon\cos2x,\quad
 \mathcal R=\frac{2P_*-\gamma/\kappa_g}{4},\quad
 u=0,\quad
 E:=\frac{e^2(\pi^y)^2}{2}
  =P_*(\kappa_gP_*-\gamma)-a\,C_0(x),             \tag{H154.4}
\]

where \(\langle\gamma\rangle=g\),
\(\gamma(x)<\kappa_gP_*\), and

\[
 Lf=\frac{f''+f-\langle f\rangle}{2},\quad
 C_0=bL\gamma+F(\gamma)
    =-\frac{3b\epsilon}{2}\cos2x
      +\frac{\epsilon^3}{24g}\cos^3 2x.           \tag{H154.5}
\]

H113.8 proves that for sufficiently small \(|a|\) the positive
choice of \(\pi^y\) in (H154.4) is smooth and satisfies
\(H_a=D_0^{(2)}=\mathrm{Gauss}=0\) pointwise. H113.2–7 prove the
first-order normal-bracket cross functional vanishes **before**
this electric adjustment. We retain the adjustment when testing
the next order.

## 2. H154-T1: the correction self-bracket

The local rate has, on the entire declared canonical chart,

\[
 \{A(x),\Gamma(x')\}
   =\frac{2\kappa_g A(x)^{3/2}}{B(x)}
       \delta(x-x'),\qquad
 \{\Gamma(x),\Gamma(x')\}=0.                      \tag{H154.6}
\]

The second equality follows because \(\Gamma\) is a local
function of \(A,B,\Pi,\mathcal R\) without spatial derivatives;
its equal-point canonical self-bracket is antisymmetric.
At \(A=B=1,\Gamma=\gamma\), let \(C_A[N]\) and \(C_\Gamma[N]\)
be its functional derivatives at fixed \(\Gamma\) and \(A\),
respectively. Directly differentiating H104.3 and H112.5 gives

\[
 \begin{split}
 C_\Gamma[N]&=bL[N]+N F'(\gamma),\\
 C_A[N]&=-L[N]+b\mathcal B_\gamma[N]
   +N\left(\frac{F(\gamma)}2-\gamma F'(\gamma)
                  -\frac b2 L\gamma\right),       \tag{H154.7}\\
 \mathcal B_\gamma[N]&=
   -\frac{\gamma N''}{2}
   +\frac{\gamma'N'}4+\frac{\gamma''N}4
   +\frac{\gamma\langle N\rangle}4
   +\frac{3g\langle N\rangle}4
   -\frac{gN}2-\frac{\langle N\gamma\rangle}2 .
 \end{split}
\]

Here \(\mathcal B_\gamma\) is the adjoint of H112.9's
second projective variation in its first argument; the terms
with circle averages are retained. Equation (H154.6) implies

\[
 \{C[N],C[M]\}
   =2\kappa_g\int_0^{2\pi}
      \left(C_A[N]C_\Gamma[M]
            -C_\Gamma[N]C_A[M]\right)\,dx.         \tag{H154.8}
\]

For \(N=\cos x\), \(M=\cos3x\) and H154.4, exact Fourier
integration yields

\[
 \boxed{\{C[\cos x],C[\cos3x]\}
 =\frac{\pi\kappa_g\epsilon
       (3\epsilon^2-9\epsilon g+16)}{36g^2}.}    \tag{H154.9}
\]

This self-bracket alone is **not** the full \(a^2\) residual:
the constraint-surface adjustment changes the first cross
bracket at the same order.

## 3. H154-T2: the electric-adjusted full bracket

On the flat electric datum H87.3 reads \(h_{\rm EM}=E/\sqrt A\).
H154.4 changes \(E\) by \(-aC_0\), and therefore changes the
normal flow of \(\Pi\) by \(-aNC_0/2\). From H154.1,

\[
 (\delta_N\Gamma)_{\rm adjusted}
       -(\delta_N\Gamma)_{\rm unadjusted}
       =-\kappa_g aN C_0,\qquad
 \delta_NF:=\{F,H_0^{(2)}[N]\}.                   \tag{H154.10}
\]

The correction \(C\) has no explicit Maxwell momentum; H87.3
has no \(B\) dependence in this reduced electric chart. Thus
(H154.10) is the complete electric-change contribution to its
first cross bracket. Be careful with the canonical order:

\[
 \{H_0[N],C[M]\}+\{C[N],H_0[M]\}
 =-\left(\int M\delta_NC\,dx-\int N\delta_MC\,dx\right).
                                                    \tag{H154.11}
\]

Using the self-adjointness of \(L\), the additional \(a^2\)
cross contribution for any smooth \(N,M\) is

\[
 \Delta_{\rm electric}^{(2)}(N,M)
 =\kappa_g a^2 b
   \int_0^{2\pi}C_0
       \{N L[M]-M L[N]\}\,dx.                    \tag{H154.12}
\]

For the first lapse pair, \(L[\cos x]=0\),
\(L[\cos3x]=-4\cos3x\), and \(b<0\) when \(g>0\).
The value of (H154.12) is **positive**:

\[
 \Delta_{\rm electric}^{(2)}
   (\cos x,\cos3x)
 =a^2\frac{\pi\kappa_g\epsilon(\epsilon^2+32)}
               {24g^2}.                         \tag{H154.13}
\]

The original unadjusted first-order cross is zero by H113.7.
The bare \(\{H_0[N],H_0[M]\}\) is the spatial constraint, which
vanishes on H154.4. Combining (H154.9) and (H154.13) gives the
**exact**, not just asymptotic, constrained-family result

\[
 \boxed{\{H_a[\cos x],H_a[\cos3x]\}
  =a^2\frac{\pi\kappa_g\epsilon
       (9\epsilon^2-18\epsilon g+128)}
       {72g^2}.}                                 \tag{H154.14}
\]

There are no hidden higher powers of \(a\) in this evaluation:
the electric energy in H154.4 is affine in \(a\); \(C\) and
\(\Gamma\) are independent of the electric momentum, and the
change in the \(H_0\)-flow of \(\Gamma\) is likewise affine.

An exact rational witness uses
\(\kappa_g=g=e^2=1\), \(P_*=3\), and \(\epsilon=1/10\).
Then \(0.9\le\gamma\le1.1<3\),
\[
 C_0=\tfrac1{10}\cos2x+\tfrac1{24000}\cos^3 2x,
 \qquad
 E\ge\frac{57}{10}-\frac{2401}{24000}
   =\frac{134399}{24000}>0
 \quad(0<|a|\le1),                               \tag{H154.15}
\]
and the fully corrected constraints vanish pointwise while

\[
 \boxed{\{H_a[\cos x],H_a[\cos3x]\}
       =\frac{12629\pi}{72000}a^2>0.}           \tag{H154.16}
\]

The dimensionless choice of \(a\) in this displayed chart is a
mathematical witness, not a measurement of a physical coupling.

## 4. H154-T3: a second mode and a restricted rate-only no-go

On the same smooth adjusted family use
\((N,M)=(\cos3x,\cos5x)\). The two exact contributions are

\[
 \begin{split}
 \{C[N],C[M]\}
 &=\frac{\pi\kappa_g\epsilon(3\epsilon^2+208)}
         {18g^2},\\
 \Delta_{\rm electric}^{(2)}(N,M)
 &=a^2\frac{\pi\kappa_g\epsilon(\epsilon^2+32)}
         {12g^2}.
 \end{split}                                     \tag{H154.17}
\]

The first line is the coefficient of \(a^2\) before
multiplication by \(a^2\). The resulting exact bracket is

\[
 \boxed{\{H_a[\cos3x],H_a[\cos5x]\}
  =a^2\frac{\pi\kappa_g\epsilon(9\epsilon^2+512)}
             {36g^2}.}                          \tag{H154.18}
\]

At the rational witness of H154.15 it is
\(51209\pi a^2/36000>0\).

Now admit **only** an additional order-\(a^2\) term of the
homogeneous, undifferentiated normal-rate form
\[
 H_{4}[N]=a^2\int_0^{2\pi}
    N A^{1/2}F_4(\Gamma/A)\,dx,                    \tag{H154.19}
\]
where one fixed \(C^2\) function \(F_4\), independent of
\(\epsilon,N,M\), is defined near \(g\). As in H113.6, its
order-\(a^2\) contribution to the ordered bracket
\(\{H_{\mathrm{new}}[N],H_{\mathrm{new}}[M]\}\)
on the unadjusted datum is
\[
 -2a^2\int_0^{2\pi}
     F_4''(\gamma)\gamma'
       (NM'-MN')\,dx.                              \tag{H154.20}
\]

At \(\gamma=g+\epsilon\cos2x\), continuity of \(F_4''\)
gives \(F_4''(\gamma)=F_4''(g)+o(1)\) uniformly as
\(\epsilon\to0\). The two values of
\(\int\gamma'(NM'-MN')dx\) are respectively
\(4\pi\epsilon\) and \(8\pi\epsilon\). Thus H154.19
has leading mode-response ratio \(1:2\). The residuals
(H154.14) and (H154.18) have leading coefficients
\(16\pi\kappa_g/(9g^2)\) and
\(128\pi\kappa_g/(9g^2)\), ratio \(1:8\).
No single fixed \(F_4\) of the stated form can cancel **both**
brackets for every sufficiently small \(\epsilon\).
Indeed canceling the \((1,3)\) pair forces
\(F_4''(g)=2\kappa_g/(9g^2)\); this contributes only
\(-32\pi\kappa_g\epsilon/(9g^2)+o(\epsilon)\) to the
\((3,5)\) bracket. Its uncanceled leading residual is
\(32\pi\kappa_g\epsilon/(3g^2)+o(\epsilon)\).
If needed, a further \(O(a^2)\) electric adjustment restores
the pointwise constraints after H154.19 without changing this
leading order-\(a^2\) bracket test.

Derivative-dependent, mixed geometry–matter, nonlocal or
different-representation corrections lie outside H154-T3.
H154 says nothing about whether some larger family closes
the classical constraints, much less about a common Fock–metric
operator domain, Gauss, refoliation or a physical Hilbert space.
[Sources, exact replay and boundaries](SOURCE_MAP.md).
