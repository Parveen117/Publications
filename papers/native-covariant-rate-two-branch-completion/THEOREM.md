# QG-H165 — A covariant rate completion across two exact classical branches

10 December 2026. H113 cancels the first normal-normal bracket of a
projective rate correction on a marked flat electric family. H162 gives an
exactly constrained nearby family with spatially varying transverse metric
on which that same trial fails already at first order. This note constructs
one **spatially covariant**, mean-sensitive first-order completion that
passes both named families for all smooth lapse pairs. It is an existence
result for a restricted response equation, not a generally covariant
Hamiltonian or a quantum-gravity solution.

## 1. Rate and gradient scalars

Use H86/H87's diagonal ADM–Maxwell canonical chart on a periodic
longitudinal circle, with \(A=q_{xx}>0\), \(B=q_{yy}=q_{zz}>0\),
gravitational momenta \(\Pi,\mathcal R\), and \(\kappa=\kappa_g>0\).
H112's longitudinal normal rate is
\[
 q:=\Gamma/A,
 \qquad \Gamma=\kappa(2A^{3/2}\Pi/B-4\sqrt A\mathcal R).
                                                        \tag{H165.1}
\]
Introduce the transverse normal expansion and proper spatial gradient
\[
 t:={\{B,H_0[N]\}\over NB}=-{2\kappa\sqrt A\Pi\over B},
 \quad D_s=A^{-1/2}\partial_x,
 \quad d:=\frac{t^2}{2}-\frac{(D_s\ln B)^2}{2}.
                                                        \tag{H165.2}
\]
The quotient defining \(t\) is shorthand for the lapse-independent
coefficient of the normal flow; it does not require dividing at zeros of
any particular lapse. Since \(A,\Gamma\) have spatial weight two,
\(B\) weight zero and \(\Pi\) weight minus one, \(q,t,d\) are scalars
under the admitted longitudinal spatial diffeomorphisms. They are
canonical/normal-response scalars, not new configuration variables.

Fix branch labels \(g>0, P_*>g/\kappa\), and put
\[
 b=-\frac2{3g},\quad d_0=2\kappa^2P_*^2,\quad
 c_0=d_0-\frac{g^2}{2}>0,\quad
 \bar q_A={\int_0^{2\pi}\sqrt A\,q\,dx\over
                  \int_0^{2\pi}\sqrt A\,dx},\quad
 \Delta d=d-d_0.                                      \tag{H165.3}
\]
All spatial integrals and reference labels use the same marked circle
as H113–H162. Define the added first-order Hamiltonian functional
\[
 \boxed{C_*[N]={b\over4}\int N\sqrt A\,(q-g)\Delta d\,dx
  -{b\over2d_0-g^2}(\bar q_A-g)
                 \int N\sqrt A\,\Delta d\,dx.}        \tag{H165.4}
\]
The first term is local and the second uses one proper-length mean.
Both terms transform as Hamiltonian smearings under the admitted
spatial diffeomorphisms. The fixed labels \(g,P_*\) are **not** varied
as phase-space functions. Let \(H_{*,1}=H_0+a(C+C_*)\), where \(C\)
is the fixed H113 order-\(a\) correction, equivalently H157's
first-order term.

## 2. H165-T1: exact first-order cancellation on the curved family

Let \(B(x)>0\) be smooth, periodic and sufficiently \(C^2\)-close to one. Set
\[
 A=1,\quad q=\Gamma=g,\quad
 \Pi=c_*\sqrt B-{gB\over2\kappa},\quad
 c_*=P_*+{g\over2\kappa},\quad
 \mathcal R={1\over4}\left({2\Pi\over B}-{g\over\kappa}\right),
                                                        \tag{H165.5}
\]
with zero magnetic gradient and the positive electric energy density
\[
 E=\Pi\left({\kappa\Pi\over B}-g\right)
       -{B''\over\kappa}+{(B')^2\over4\kappa B}.
                                                        \tag{H165.6}
\]
These are H162's exactly constrained data: the Hamiltonian and spatial
constraints and the reduced Gauss law vanish pointwise. H113's \(C\),
H157's higher corrections, and \(C_*\) vanish on this datum. The
nonzero \(x\)-dependence of \(B\) can yield intrinsic scalar curvature.
On this family H162's canonical flow before restriction gives
\[
 \delta_N A=Ng,\quad
 \delta_N q=2N''+N(d-g^2/2),\quad
 d={2\kappa^2\Pi^2\over B^2}-{(B')^2\over2B^2}.
                                                        \tag{H165.7}
\]

For all smooth periodic lapses \(N,M\), define
\(W_2=NM''-MN''\) and
\[
 W_{\rm av}=\langle N\rangle\int M\Delta d\,dx
                   -\langle M\rangle\int N\Delta d\,dx,
 \qquad \langle N\rangle={1\over2\pi}\int Ndx.
\]
The **ordered** H162 first-order bracket of \(H_0+aC\) is
\[
 R_C(N,M):=[a]\{H_0[N]+aC[N],H_0[M]+aC[M]\}
 =-b\int d\,[N L[M]-M L[N]]dx
 =-{b\over2}\int d\,W_2dx-{b\over2}W_{\rm av},
                                                        \tag{H165.8}
\]
where \(L[N]=(N''+N-\langle N\rangle)/2\). The last equality
uses only periodic integration and the constant \(d_0\) dropping out
of the antisymmetric mean. It applies to every \(B(x)\) of (H165.5),
not solely H162's cosine example.

The local term of (H165.4) has zero value at \(q=g\). Its normal
variation is \(b\Delta d\,\delta_Nq/4\); the \(N\)-proportional
part of H165.7 cancels in the antisymmetry. Remembering that
\(\delta_N F=\{F,H_0[N]\}\) makes the ordered bracket the **negative**
of \(\int[M\delta_N C_*-N\delta_M C_*]dx\), its local contribution is
\[
 R_{*,\mathrm{loc}}={b\over2}\int\Delta d\,W_2dx.
                                                        \tag{H165.9}
\]
At constant \(q=g\), the proper-mean variation is
\(\delta_N\bar q_A=\langle N(d-g^2/2)\rangle
=c_0\langle N\rangle+\langle N\Delta d\rangle\).
The antisymmetrization of the last term against
\(\int M\Delta d\) is zero; thus the global term contributes
\[
 R_{*,\mathrm{mean}}={b\over2}W_{\rm av}.       \tag{H165.10}
\]
Since \(\int W_2dx=0\), H165.8–10 prove the exact formal
first-order all-lapse identity
\[
 \boxed{\{H_{*,1}[N],H_{*,1}[M]\}=O(a^2)}
                                                        \tag{H165.11}
\]
on every datum (H165.5–6). Both families have \(D=0\), so the
classical right side of the hypersurface-deformation bracket
vanishes at these data. The coefficient \(c_0>0\) follows from
the displayed positive-rate branch; no singular denominator is used.

For the H162 finite witness \(\kappa=g=1,P_*=3,\ B=(1+\frac{40}{401}\cos2x)^2\), the bare first-order residual for
\((N,M)=(1,\cos2x)\) is
\(55148473\pi/12963510\). H165.9 and H165.10 give separately
\(-4/3\) and \(+1/3\) times that residual, so their sum is its
negative. The cancellation is not a small-\(\eta\) approximation.

## 3. H165-T2: original flat electric family remains a gate

On H113's flat electric branch \(A=B=1,\Pi=P_*\), let
\(q=\gamma(x)\) have spatial mean \(g\). Then \(d=d_0\) pointwise,
\(\bar q_A-g=0\), and \(C_*=0\). The exact H113 electric adjustment is
\(E=P_*(\kappa P_*-\gamma)-aC_0\), with
\(\gamma<\kappa P_*\) and sufficiently small \(|a|\) so
\(E>0\) everywhere. The global term in (H165.4) has
zero first variation: both factors vanish at this datum. The local
term varies only through \(\delta_Nd\). Directly from H112.3,
\[
 \delta_Nd=(-2\kappa^2P_*^2\gamma
                +8\kappa^3P_*^3)N,                \tag{H165.12}
\]
while the variation of \((D_s\ln B)^2\) is zero there.
This is pointwise proportional to \(N\); its antisymmetric lapse
pairing vanishes. Therefore the H113 all-lapse first-order
cancellation also remains valid after adding \(C_*\).

These two branches overlap at the constant-rate flat datum. H165
does **not** prove closure for mixed nonconstant \(q\) and
nonconstant \(B\), for a general metric \(A\), or at order \(a^2\).
Indeed \(C_*\)'s first derivatives need not vanish on both branches,
so H154/H157's higher-order cancellations must be retested with it.
The coefficient and mean are selected by these exact families; no
Einstein–Maxwell action, native cut-to-metric selection, unique
physical Hamiltonian, regulator, or quantum physical space follows.
[Sources and exact checks](SOURCE_MAP.md).
