# QG-H166 — Duality-invariant Maxwell stress-shape response

10 December 2026. H161 relates H155's Maxwell pseudoscalar to
one transverse curvature jet in a fixed incident duality
calibration; a constant Maxwell duality rotation defeats any
universal version of that formula. The same **H155 local analytic
Einstein–Maxwell family** has a stronger corner statement. The
transverse Maxwell stress shape and its calibrated incident
derivative have an oriented commutator whose coefficient equals
the first nonzero mixed Levi-Civita spin-curvature jet. Unlike
\(\mathcal F\wedge\mathcal F\), this stress commutator survives
every constant electromagnetic duality rotation. The statement
remains tied to H155's specified characteristic geometry and
vanishing incoming shear; it is not a new universal Einstein
equation or a quantum-gravity dynamics.

## 1. Typed stress shape and source data

Keep H155's metric and Maxwell sector, signature \((-+++)\):

\[
 g=-2e^{-M}du\,dv+G_{ab}dX^a dX^b,\quad
 X=(x,y),\quad G=G^{\mathsf T}>0,\qquad
 \mathcal F=d(\alpha_a dX^a),\quad
 f=\alpha_u,\quad h=\alpha_v.                  \tag{H166.1}
\]

The incident null axes are affine with \(M=0\), and the
ordered transverse \((x,y)\) orientation fixes
\(J=\begin{psmallmatrix}0&-1\\1&0\end{psmallmatrix}\).
H155 prescribes \(p,r>0\), a rate \(\lambda\), and

\[
 \begin{array}{ll}
 v=0:&G=\cos^2(pu)I_2,\quad
 f=p\cos(pu)(\cos\lambda u,\sin\lambda u)^{\mathsf T},\\
 u=0:&G=\cos^2(rv)I_2,\quad
 h=r\cos(rv)(1,0)^{\mathsf T}.
 \end{array}                                      \tag{H166.2}
\]

In this 2+2 block sector the transverse Maxwell stress is
already tracefree with respect to \(G\):

\[
 \boxed{T_{ab}=-e^M\left[f_a h_b+h_a f_b
       -(f^{\mathsf T}G^{-1}h)G_{ab}\right],\qquad
 G^{ab}T_{ab}=0.}                               \tag{H166.3}
\]

Let \(\mathsf S^a{}_b=G^{ac}T_{cb}\) be the corresponding
\(G\)-selfadjoint tracefree endomorphism. Its derivative
\(D_u\mathsf S\) uses H148's induced transverse
Levi-Civita connection \(C_u=\frac12G^{-1}G_u\):

\[
 D_u\mathsf S=\partial_u\mathsf S+[C_u,\mathsf S].
                                                        \tag{H166.4}
\]

This types the source/geometry boundary: \(T\) is Maxwell
stress; raising its index and comparing stress shapes at
different events uses \(G\) and its connection. At H155's
corner \(o=(0,0)\), \(G_o=I\), \((G_u)_o=0\),
\(M_o=(M_u)_o=0\), \((h_u)_o=0\), so the required jet is
fixed by the incoming data themselves. Here \(\mathsf S_o\)
and \((D_u\mathsf S)_o\) are **interaction-side limits**:
the isolated single-wave extensions each have
\(T_{ab}=0\) because one of \(f,h\) vanishes there.
With
\(K_d=\operatorname{diag}(1,-1)\) and
\(L_d=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\),

\[
 \boxed{\mathsf S_o=-prK_d,\qquad
 (D_u\mathsf S)_o=-pr\lambda L_d,\qquad
 [\mathsf S_o,(D_u\mathsf S)_o]
       =-2p^2r^2\lambda J.}                    \tag{H166.5}
\]

## 2. H166-T1: exact oriented curvature-jet identity

For an antisymmetric endomorphism \(H=cJ\) of the oriented
transverse plane, define its signed coefficient by
\([H]_J=c=-\operatorname{tr}(JH)/2\). H155's two shape jets
are \(X=(G_{uv})_o^{\rm tf}=-2prK_d=2\mathsf S_o\) and
\(Z=(G_{uuv})_o^{\rm tf}=-2pr\lambda L_d
=2(D_u\mathsf S)_o\). H148's mixed curvature and the
H155 Taylor expansion then give

\[
 \boxed{\mathcal K(u,v):=(d\omega)_{uv}
   =\frac12[\mathsf S_o,(D_u\mathsf S)_o]_J\,u^2v
       +O((|u|+|v|)^4)
   =-p^2r^2\lambda u^2v+O(d^4).}          \tag{H166.6}
\]

In particular, differentiating at the interaction corner
removes the remainder and yields the **exact jet identity**

\[
 \boxed{\left.\partial_u^2\partial_v\mathcal K\right|_o
  =[\mathsf S_o,(D_u\mathsf S)_o]_J
  =-\tfrac12\operatorname{tr}
     \bigl(J[\mathsf S_o,(D_u\mathsf S)_o]\bigr)
  =-2p^2r^2\lambda.}                         \tag{H166.7}
\]

**Minimal source-jet order in this family.** At \(o\), the
entire Maxwell two-form is
\(\mathcal F_o=p\,du\wedge dx+r\,dv\wedge dx\), so
\(g_o\), \(\mathcal F_o\), and the full \(T_o\) are
identical for every \(\lambda\). Nevertheless H166.7 varies
linearly with \(\lambda\). No algebraic rule taking only
these pointwise zero-jet values (even with the declared
orientation and \(p,r\)) can reproduce this selected
**curvature derivative** across the family. A source
derivative, or equivalent incident polarization history,
is necessary for such a local source-data reading here;
\((D_u\mathsf S)_o\) is sufficient. This does not constrain
rules that admit other higher or nonlocal geometric data.

The transverse block has no base/fiber metric cross terms;
the all-lowered \(R_{abuv}\) equals \(C_{abuv}\). Thus
\(\mathcal K\) is a selected mixed Weyl/spin component in a
sourced solution. The source stress commutator determines
this **one leading jet under H155's fixed free gravitational
data**, not every Weyl component or a generic local
stress-to-curvature law.

## 3. H166-T2: optical phases and signed finite response

Define scalar incident phases \(U=pu\), \(V=rv\) and
\(\mathcal N=\sqrt{R_{uu}(o)R_{vv}(o)}=2pr\).
Normalize the stress shape by
\(\mathsf Q=(2/\mathcal N)\mathsf S=\mathsf S/(pr)\)
and set \(\mathscr K=d\omega/(dU\wedge dV)\). Then

\[
 \mathsf Q_o=-K_d,\qquad
 (D_U\mathsf Q)_o=-\frac\lambda p L_d,\qquad
 \mathfrak C:=[\mathsf Q_o,(D_U\mathsf Q)_o]_J
 =-\frac{2\lambda}{p}.                       \tag{H166.8}
\]

The relational form of the response is

\[
 \boxed{d\omega=\frac{\mathfrak C}{2}U^2V\,
                   dU\wedge dV
       +O((|U|+|V|)^4)dU\wedge dV,\qquad
 \left.\partial_U^2\partial_V\mathscr K\right|_o
       =\mathfrak C.}                           \tag{H166.9}
\]

This formulation uses the **marked optical-phase scalar fields**,
not arbitrary null coordinates. Under reciprocal affine changes
\(u'=cu,v'=c^{-1}v\), \(c>0\), with
\(p'=p/c,r'=cr,\lambda'=\lambda/c\), the phases,
\(\mathcal N\), \(\mathsf Q\), and \(\mathfrak C\) are
unchanged. For the positive phase square
\(D_\varepsilon=[\varepsilon,2\varepsilon]^2\), the H147
parallel-vector angle and phase satisfy

\[
 \boxed{\Theta_\lambda(\varepsilon)
 =-\int_{D_\varepsilon}d\omega
 =-\frac74\mathfrak C\,\varepsilon^5
      +O(\varepsilon^6)
 =\frac72\frac\lambda p\,\varepsilon^5
      +O(\varepsilon^6),\qquad
 \operatorname{Hol}=e^{i\Theta_\lambda}.}       \tag{H166.10}
\]

An oriented stress-shape change, rather than a scalar
Maxwell energy change, carries the sign. H155 fixes the
incoming metric and null energy profiles for every
\(\lambda\).

## 4. Exact duality and negative controls

At the corner, write \(z_f=f_x+if_y\) and
\(z_h=h_x+ih_y\) in the marked orthonormal transverse
frame. For the chosen volume orientation
\(du\wedge dv\wedge dx\wedge dy\), the Hodge star acts on
the null polarization vectors as
\(*: f\mapsto-Jf,\ h\mapsto+Jh\). A constant source-free
Maxwell duality rotation therefore gives

\[
 \mathcal F_\alpha=\cos\alpha\,\mathcal F
                   +\sin\alpha\,*\mathcal F,
 \qquad z_f\mapsto e^{-i\alpha}z_f,\quad
 z_h\mapsto e^{+i\alpha}z_h,\quad
 z_fz_h\mapsto z_fz_h.                          \tag{H166.11}
\]

The complex product represents the tracefree transverse
bilinear \(f h^{\mathsf T}+h f^{\mathsf T}
 -(f\cdot h)I\) in this corner frame. It is duality
invariant, as is the full Maxwell stress \(T\). Consequently
\(\mathsf S\), its covariant derivative, \(\mathfrak C\),
and the metric spin response are unchanged by every
constant duality rotation of an H155 development. In
particular \(\alpha=\pi/4\) changes H161's
\((\mathcal F\wedge\mathcal F)/\mathrm{vol}_g\) while
H166.7–10 remain valid. The duality-rotated field need not
retain H166.2's particular incident vector components, but
it lies in the **same constant-duality orbit** of the solution.

The raw phase of \(z_fz_h\) changes under a rotated
transverse frame. By contrast \(\mathsf S\) and
\(D_u\mathsf S\) transform by conjugation, and \(J\)
commutes with oriented SO(2) frame changes. The traced
commutator in H166.7 is therefore a frame-covariant
**oriented scalar**. Reversing the declared orientation
reverses its sign.

When \(\lambda=0\), \((D_u\mathsf S)_o=0\) while
\(\mathsf S_o\ne0\); H155's aligned metric has
\(d\omega=0\) exactly although Maxwell Ricci remains
nonzero. The duality-rotated aligned metric has the same
control. Reflecting the marked \(y\) direction exchanges
\(\lambda\) with \(-\lambda\), so the signed commutator and
spin curvature reverse while the incoming energies do not.
H149's Ricci-flat vacuum has nonzero selected spin with
\(\mathsf S=0\), an opposite control against a universal
stress-only equation.

The covariant derivative and stress endomorphism use the
transverse metric, but their **corner values** in H166.5
come from H155's fixed incoming geometry and electromagnetic
data. No unique metric follows from a general stress field.
Physical detector construction, a native cut-to-metric map,
generic refoliation, and the joint quantum constraints and
state space remain open. [Sources and audit](SOURCE_MAP.md).
