# QG-H156 — A derivative normal-rate counterterm passes two second-order mode gates

10 December 2026. H154 found a nonzero order-\(a^2\) normal bracket on
H113's **electric-adjusted, constrained periodic family**. A single
undifferentiated function of the normal rate cannot cancel its first two
mode witnesses. Here a finite, spatially covariant term containing two
derivatives of that rate cancels **both of those mode pairs at order
\(a^2\)**, exactly in the electric-profile amplitude. An independent
third pair retains a nonzero bracket. The full remaining all-lapse
functional is finite-rank and cannot be canceled by another smooth
finite-spatial-jet local term on a nonconstant member of this branch.
This is a bounded classical counterterm construction, not a quantum
constraint representation.

## 1. Typed local derivative and the trial

Keep H154's positive diagonal ADM–Maxwell chart on the \(2\pi\)-periodic
\(x\)-line, with \(\{A,\Pi\}=\delta\),
\(\{B,\mathcal R\}=\delta/2\), \(\kappa_g>0\), and its fixed
nonzero branch label \(g=\gamma_0\). H112's normal rate
\(\Gamma=\kappa_g(2A^{3/2}\Pi/B-4\sqrt A\,\mathcal R)\) has the same
spatial weight two as \(A\). Define the scalar and proper-length
derivative

\[
 q:=\Gamma/A,\qquad z:=q-g,\qquad
 D_s f:=A^{-1/2}\partial_x f,\qquad
 D_s^2q:=A^{-1/2}\partial_x(A^{-1/2}q').       \tag{H156.1}
\]

An orientation-preserving \(x\)-relabeling sends \(A\) to a
weight-two metric coefficient and \(q\) to a scalar. Consequently
\(D_sq,D_s^2q\) are scalars and \(\sqrt A\,dx\) is the invariant
proper-length measure. In particular,
\(\sqrt A[2zD_s^2q+(D_sq)^2]\) is a local weight-one density.
This uses no new canonical field. The second derivative contains
\(\Gamma''\), hence derivatives of existing gravitational momenta.

Let \(C\) be exactly H154.3's first-order combination
\(-\mathfrak S+bW_1+T_3\), including its displayed lapse weight,
with \(b=-2/(3g)\). Set

\[
\begin{split}
 H_{a,2}[N]&=H_0^{(2)}[N]+aC[N]+a^2G[N],
       \qquad D_{a,2}=D_0^{(2)},\\
 G[N]&=\int_0^{2\pi}N\sqrt A\,
 \bigl[\alpha z^2+\beta z^3+\chi z^4
       +c\{2zD_s^2q+(D_sq)^2\}\bigr]dx,\\
 \alpha&=-\frac{\kappa_g}{12g^2},\qquad
 \beta=-\frac{\kappa_g}{72g},\qquad
 \chi=\frac{5\kappa_g}{576g^2},\qquad
 c=-\frac{\kappa_g}{36g^2}.
\end{split}                                           \tag{H156.2}
\]

The coefficients are tied to this fixed branch and H154's mode and
canonical normalization. They are a solution of the stated finite
bracket test, not a coupling derived from an action or H139's Fock
regulator.

## 2. H156-T1: exact coefficient of the two selected mode brackets

Use H113.1's unadjusted flat constrained datum

\[
 A=B=1,\quad \Pi=P_*>0,\quad
 \Gamma=\gamma(x)=g+\epsilon\cos2x,\quad
 \mathcal R=(2P_*-\gamma/\kappa_g)/4,
 \qquad g+|\epsilon|<\kappa_gP_* .              \tag{H156.3}
\]

The second classical Maxwell pair is zero. On this datum H112.4 gives

\[
 \delta_NA=N\gamma,\qquad
 \delta_Nq=2N''+N\bigl(2\kappa_g^2P_*^2-\gamma^2/2\bigr),
 \quad \delta_NF:=\{F,H_0^{(2)}[N]\}.           \tag{H156.4}
\]

For a local density \(K\), write its antisymmetric normal response
\(\mathcal E_K(N,M)=\int[M\delta_NK-N\delta_MK]dx\).
The cross bracket of \(H_0+a^2G\) is **minus**
\(a^2\mathcal E_G\) with this canonical order. Direct variation of
H156.1 gives, at \(A=1\),

\[
\begin{split}
 \delta_N(D_sq)&=(\delta_Nq)'-\tfrac12(N\gamma)\gamma',\\
 \delta_N(D_s^2q)&=(\delta_Nq)''-(N\gamma)\gamma''
                         -\tfrac12(N\gamma)'\gamma'.
\end{split}                                           \tag{H156.5}
\]

Let \(K_2=z^2,K_3=z^3,K_4=z^4\), and
\(K_d=2zD_s^2q+(D_sq)^2\), each multiplied by \(\sqrt A\).
Exact periodic integration yields the following responses; **every
table entry is divided by \(\pi\)**:

| Density after \(\sqrt A\) | \((N,M)=(\cos x,\cos3x)\) | \((N,M)=(\cos3x,\cos5x)\) |
| --- | ---: | ---: |
| \(K_2\) | \(16\epsilon\) | \(32\epsilon\) |
| \(K_3\) | \(12\epsilon^2\) | \(0\) |
| \(K_4\) | \(24\epsilon^3\) | \(48\epsilon^3\) |
| \(K_d\) | \(\epsilon(3\epsilon^2+3\epsilon g-112)\) | \(2\epsilon(3\epsilon^2-304)\) |

The \(P_*\)-dependent terms cancel *inside* the response of
\(K_d\). For example, putting \(U=2\kappa_g^2P_*^2-\gamma^2/2\)
in (H156.4) and integrating by parts gives the exact identity

\[
\begin{split}
\mathcal E_{\sqrt A K_d}(N,M)
={}&4\int\gamma''(MN''-NM'')dx
 +4\int(\gamma-g)(MN''''-NM'''')dx\\
 &+4\int\gamma'(MN'''-NM''')dx
 -3\int(\gamma-g)\gamma\gamma'(MN'-NM')dx .
\end{split}                                           \tag{H156.6}
\]

The four coefficient equations imposed by the two mode pairs and
their powers of \(\epsilon\) have the solution in H156.2.
Substituting the table gives, **exactly as functions of**
\(\epsilon\),

\[
\begin{split}
 \mathcal E_G(\cos x,\cos3x)
 &=\frac{\pi\kappa_g\epsilon
       (9\epsilon^2-18\epsilon g+128)}{72g^2},\\
 \mathcal E_G(\cos3x,\cos5x)
 &=\frac{\pi\kappa_g\epsilon
       (9\epsilon^2+512)}{36g^2}.
\end{split}                                           \tag{H156.7}
\]

These equal H154.14 and H154.18 divided by \(a^2\), respectively.
The equality concerns the *full* H154 residual, including its
order-\(a^2\) electric-adjustment contribution; using only
\(\{C,C\}\) would give different coefficients. \(\square\)

## 3. H156-T2: restored constraints and an independent failed pair

On the flat metric in H156.3, put
\(C_0=bL\gamma+(\gamma-g)^3/(24g)\),
\(L f=(f''+f-\langle f\rangle)/2\), and let \(G_0(x)\) be the
pointwise density inside H156.2's integral at \(A=1\). It is

\[
 \boxed{G_0=\frac{\kappa_g\epsilon^2}{g^2}
       \left(\frac14\cos^22x-\frac19\right)
       -\frac{\kappa_g\epsilon^3}{72g}\cos^32x
       +\frac{5\kappa_g\epsilon^4}{576g^2}\cos^42x.}
                                                        \tag{H156.8}
\]

Choose the smooth positive first electric momentum by

\[
 \frac{e^2(\pi_a^y)^2}{2}
 =P_*(\kappa_gP_*-\gamma)-aC_0-a^2G_0,\qquad
 \pi_a^y>0.                                       \tag{H156.9}
\]

Strict positivity of the zeroth-order energy and boundedness on the
circle ensure the radicand stays positive for sufficiently small
\(|a|\). Then the corrected \(H_{a,2}\), unchanged \(D_0^{(2)}\),
and reduced Maxwell Gauss constraints vanish pointwise. The added
order-\(a^2\) electric change affects the first-order cross only at
\(a^3\); \(\{H_0,H_0\}=D_0[(NM'-MN')/A]\) vanishes on this datum.
H154's order-\(a\) adjustment must still be kept in its
order-\(a^2\) cross calculation. Therefore

\[
 \boxed{\{H_{a,2}[\cos x],H_{a,2}[\cos3x]\}=O(a^3),\qquad
 \{H_{a,2}[\cos3x],H_{a,2}[\cos5x]\}=O(a^3).}
                                                        \tag{H156.10}
\]

This is exact cancellation of the \(a^2\) coefficient for every
admitted \(\epsilon\), not an assertion that the brackets vanish
at finite \(a\) or for other smears. To exhibit the missing
all-smear gate, take \((N,M)=(\cos2x,\cos4x)\). Directly from
H154.7–8 and H154.12, its pre-counterterm order-\(a^2\) value is

\[
 \frac{\pi\kappa_g\epsilon(3\epsilon^2+64)}{16g^2}
 +\frac{\pi\kappa_g\epsilon(\epsilon^2+24)}{12g^2}
 =\frac{\pi\kappa_g\epsilon(13\epsilon^2+288)}{48g^2}.
                                                        \tag{H156.11}
\]

The H156.2 counterterm has
\(\mathcal E_G(\cos2x,\cos4x)
 =\pi\kappa_g\epsilon(\epsilon^2+24)/(4g^2)\).
Thus on the **corrected constraint datum** (H156.9),

\[
 \boxed{\{H_{a,2}[\cos2x],H_{a,2}[\cos4x]\}
  =a^2\frac{\pi\kappa_g\epsilon^3}{48g^2}+O(a^3).}
                                                        \tag{H156.12}
\]

## 4. H156-T3: the all-lapse remainder and a local repair obstruction

The coefficient of the remaining bracket can be stated for **any**
smooth flat electric datum of H113.1, not only the cosine profile.
Let \(\gamma\) have mean \(g\) and obey
\(\gamma(x)<\kappa_gP_*\) everywhere. In H156.9 use the general
flat-frame values
\(C_0=bL\gamma+F(\gamma)\) and
\(G_0=\alpha d^2+\beta d^3+\chi d^4
       +c[2d\gamma''+(\gamma')^2]\), where
\(d=\gamma-g\) and \(F(\gamma)=d^3/(24g)\). The same
small-\(|a|\) argument makes this a positive pointwise
constraint datum. Define four linear readings of a lapse:

\[
\begin{split}
 A_N&=\langle N\rangle,&
 B_N&=\langle\gamma N\rangle,&
 H_N&=\langle hN\rangle,&
 T_N&=\langle tN\rangle,\\
 h&=\frac{d^2}{8g},&&
 t=\kappa_g\left[
   \frac{d^3}{72g^2}+\frac{d^2}{24g}
                       +\frac{d-\gamma''}{9g^2}\right].
\end{split}                                           \tag{H156.13}
\]

Here \(\langle\cdot\rangle=(2\pi)^{-1}\int_0^{2\pi}\cdot\,dx\)
and \((A\wedge T)(N,M)=A_NT_M-A_MT_N\). The exact
order-\(a^2\) coefficient left by H156.2 on the corrected datum is

\[
 \boxed{R_2(N,M)=2\pi\bigl[(A\wedge T)(N,M)
                   -\kappa_g b(B\wedge H)(N,M)\bigr].}
                                                        \tag{H156.14}
\]

**Proof.** Split H154.7's two gradients into differential
operators and means. With \(L_0=(1+\partial_x^2)/2\),
\(F'=h\), and \(m=-b/2\), their exact decomposition at the
flat datum is

\[
\begin{split}
 C_A[N]&=PN+j\langle N\rangle+m\langle\gamma N\rangle,\\
 C_\Gamma[N]&=QN+m\langle N\rangle,\\
 P&=-\tfrac12-\tfrac b4(\gamma+g)+\tfrac F2-\gamma h
       +\tfrac b4\gamma'\partial_x
       -\tfrac12(1+b\gamma)\partial_x^2,\\
 Q&=\tfrac b2+h+\tfrac b2\partial_x^2,
 \qquad j=\tfrac12+\tfrac b4(\gamma+3g).
\end{split}                                           \tag{H156.15}
\]

The electric-adjustment operator uses
\(L=L_0-\langle\cdot\rangle/2\). Put
\(V(q)=\alpha(q-g)^2+\beta(q-g)^3+\chi(q-g)^4\) and
\(S=2\kappa_g^2P_*^2-\gamma^2/2\). Up to a multiplication
operator, which cancels in the antisymmetric pairing, the
normal variation of H156.2 is

\[
 W=4cd\,\partial_x^4+4c\gamma'\partial_x^3
 +[2V'(\gamma)+4c\gamma''+2cdS]\partial_x^2
 +c[4dS'-d\gamma\gamma'+2\gamma'S]\partial_x .
                                                        \tag{H156.16}
\]

Direct periodic integration by parts shows that the **local
differential** part of H154.8 plus H154.12 cancels the
antisymmetric normal variation of H156.2 for arbitrary smooth
\(\gamma\). More explicitly, if \(\dagger\) is the formal circle
adjoint, the coefficients of every derivative in
\[
 2\kappa_g(P^\dagger Q-Q^\dagger P)
 +\kappa_gb(C_0L_0-L_0C_0)+W-W^\dagger
\]
vanish. The exact independent-jet
calculation is replayed in `verify_local_operator.py`; it makes
no use of \(\gamma''=-4(\gamma-g)\). Restoring the means in
(H156.15), using \(m(b/2+m)=0\), and discarding a constant
weight inside the wedge with \(A\) gives exactly (H156.14).
The extra electric adjustment \(-a^2G_0\) first changes this
coefficient at order \(a^3\). \(\square\)

There is a **locality obstruction** to repairing (H156.14) with
another order-\(a^2\) smooth finite-spatial-jet local density.
Indeed (H156.14) has a two-event kernel, up to the nonzero factor
\(1/(2\pi)\),

\[
 K(x,y)=t(y)-t(x)-\kappa_gb
     [\gamma(x)h(y)-\gamma(y)h(x)].              \tag{H156.17}
\]

For \(\gamma=g+\epsilon\cos2x\) with \(\epsilon\ne0\), choose
\(x\) where \(\gamma(x)=g\) and a distinct nearby \(y\) where
\(\gamma(y)=g+z\). Then \(\gamma''=-4(\gamma-g)\) and

\[
 \boxed{K(x,y)=\kappa_g\left[
 \frac{5z}{9g^2}+\frac{z^2}{8g}
                         +\frac{z^3}{72g^2}\right]\ne0}
                                                        \tag{H156.18}
\]

for sufficiently small nonzero \(z\). Nonnegative smooth lapse
bumps supported in disjoint small neighborhoods of these points
give \(R_2(N,M)\ne0\). The H86/H87 unmodified Hamiltonian and
any additional smooth finite-spatial-jet local Hamiltonian density
have Poisson brackets supported only where the two lapse
supports meet (including finitely many derivatives of those
supports). Their order-\(a^2\) cross therefore vanishes for these
disjoint bumps. An order-\(a^2\) electric readjustment changes
the first-order cross only at \(a^3\). Thus **no further local
finite-jet term alone** cancels the full H156 residual for every
smooth lapse pair on this nonconstant profile. The theorem permits
a separately justified nonlocal spatial-average correction or a
change to earlier generators.

The two-pair match does not imply all-lapse closure, even on the
flat family. Off-family data, higher orders in \(a\), quantum
ordering, \(D\)–\(H\), \(D\)–\(D\), Gauss, physical states and
an action selecting H156.2 remain open. H139's Fock anomaly and
H149's vacuum loop are separate domains; this classical
derivative counterterm is **not** a quantum anomaly cancellation.
[Sources, derivation and replay](SOURCE_MAP.md).
