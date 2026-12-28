# QG-H173 — Proper-length mean repairs the mixed first-order response

10 December 2026. H165's scalar transverse-rate term repairs two
separate constrained branches, while H171 exposes a finite-rank
mean wedge when the longitudinal rate and transverse scale both vary.
The wedge comes from varying the proper average of the longitudinal
rate without also varying the proper circumference of its marked
circle. A combined rate–length mean removes this particular
first-order bracket on the **entire declared mixed constraint
family**, for all smooth lapse pairs. This is a scoped classical
integrability identity, not a full refoliation theorem.

## 1. The corrected mean variable

Retain H165/H171's periodic diagonal ADM–Maxwell chart. Fix
\(g>0,\ P_*>g/\kappa\), \(b=-2/(3g)\),
\(d_0=2\kappa^2P_*^2>0\), \(q=\Gamma/A\), and
\[
 t=-2\kappa\sqrt A\,\Pi/B,\quad D_s=A^{-1/2}\partial_x,\quad
 d={t^2\over2}-{(D_s\ln B)^2\over2},\quad
 \Delta d=d-d_0.                                  \tag{H173.1}
\]
The proper circumference \(L_A=\int_0^{2\pi}\sqrt A\,dx\)
is a spatial-diffeomorphism scalar. The fixed reference length
\(L_*=2\pi\) belongs to the marked \(A=1\) circle. Define
\[
 \bar q_A={1\over L_A}\int\sqrt A\,q\,dx,\qquad
 \boxed{Z:=\bar q_A-g+g\left({L_A\over L_*}-1\right).}
                                                        \tag{H173.2}
\]
The added first-order correction is
\[
 \boxed{C_\ell[N]={b\over4}\int N\sqrt A\,(q-g)\Delta d\,dx
   -{b\over2d_0}\,Z\int N\sqrt A\,\Delta d\,dx.}    \tag{H173.3}
\]
It changes only H165's **global mean factor and coefficient**; the
local scalar is unchanged. Every factor in (H173.3) has its
displayed spatial transformation type: \(q,d,Z,L_A\) are scalars,
\(\sqrt A\,dx\) is proper measure, and the marked \(g,P_*,L_*\)
are fixed labels. Accordingly \(\{D[\xi],C_\ell[N]\}\) has the
ordinary Hamiltonian-density transformation on the admitted
reduced x-diffeomorphisms. This does not assert refoliation
covariance.

## 2. H173-T1: all-lapse cancellation on the mixed family

Use exactly H171's constrained data:
\[
 A=1,\quad q=\Gamma=\gamma(x),\quad
 \langle\gamma\rangle=g,\quad B=w(x)^2>0,\quad
 {\cal R}={1\over4}(2\Pi/B-\gamma/\kappa),\quad
 (\Pi/w)'=-\gamma w'/(2\kappa),                 \tag{H173.4}
\]
with the periodic \(\Pi\) connected to \(P_*\) at \(w=1\).
The positive electric energy is H171.2 with the order-\(a\)
constraint adjustment specified below. These data have
\(L_A=L_*,\bar q_A=g\), hence \(Z=0\) and
\[
 C_\ell\big|_{\rm datum}[N]
 ={b\over4}\int N(\gamma-g)\Delta d\,dx.         \tag{H173.5}
\]
The H86/H87 normal flow before restriction gives
\[
 \delta_N A=N\gamma,\quad
 \delta_N q=2N''+N(d-\gamma^2/2),\quad
 \delta_N d=N\,{\cal D}(B,\Pi,\gamma),            \tag{H173.6}
\]
where the exact undifferentiated coefficient \({\cal D}\)
is H171.6. In particular, the \(N'\) terms from the transverse
rate square and proper gradient square cancel.

At \(A=1\), the variation of the proper mean and circumference are
\[
 \delta_N\bar q_A
    =\langle N(d-g\gamma/2)\rangle,\qquad
 \delta_N(L_A/L_*)={1\over2}\langle N\gamma\rangle.
                                                        \tag{H173.7}
\]
The second term in \(Z\) therefore removes H171's mixed
\(\gamma\) wedge:
\[
 \boxed{\delta_N Z=\langle N d\rangle
       =d_0\langle N\rangle+\langle N\Delta d\rangle.}
                                                        \tag{H173.8}
\]
This is an equality of normal responses **at (H173.4)**.
It is not a statement that \(Z\) is conserved on arbitrary data.

Put \(W_2=NM''-MN''\) and
\(W_{\rm av}=\langle N\rangle\int M\Delta d
 -\langle M\rangle\int N\Delta d\). H171.8 gives the
ordered first-order bracket of the unchanged H113 correction \(C\):
\[
 R_C=-{b\over2}\int\Delta d\,W_2\,dx
     -{b\over2}W_{\rm av}.                       \tag{H173.9}
\]
The first term of H173.3 contributes
\(+b\int\Delta d\,W_2/2\). The second term has value zero
but a nonzero derivative: H173.8 gives the ordered contribution
\[
 R_{\ell,\mathrm{mean}}
 ={b\over2d_0}
  \left[\langle Nd\rangle\int M\Delta d
        -\langle Md\rangle\int N\Delta d\right]
 ={b\over2}W_{\rm av}.                          \tag{H173.10}
\]
Here the product of the two \(\Delta d\) averages drops out
antisymmetrically. The correction's remaining variations are
proportional to \(NM\) and cancel in the ordered bracket.
Consequently, for every smooth periodic \(N,M\),
\[
 \boxed{\{H_0[N]+a(C+C_\ell)[N],
              H_0[M]+a(C+C_\ell)[M]\}=O(a^2)}
                                                        \tag{H173.11}
\]
on all admissible mixed data (H173.4) satisfying the positivity
conditions. Since \(D=0\) on this family, the classical
hypersurface-deformation right side vanishes there.

**Constraint-surface adjustment.** At \(A=1\), the correction
density is \(C_0=bL[\gamma]+(\gamma-g)^3/(24g)\) plus
\(C_{\ell,0}=b(\gamma-g)\Delta d/4\); the global \(Z\)
term vanishes. Choose
\[
 E_a=E_{\rm bare}-a(C_0+C_{\ell,0}).              \tag{H173.12}
\]
Then \(H_0+a(C+C_\ell)=D=\mathrm{Gauss}=0\) pointwise.
Strict positivity of \(E_{\rm bare}\) on a \(C^2\)-small
neighborhood of the flat branch persists for sufficiently
small \(|a|\). This adjustment changes the first-order
bracket only at order \(a^2\); H173.11 includes it.

## 3. Independent branch and mixed controls

On the original H113 flat family, \(A=B=1,\Pi=P_*\),
\(\bar q_A=g,L_A=L_*\), and \(\Delta d=Z=0\).
The global factor has zero first variation as a product;
the local factor's variation is pointwise proportional to
\(N\), as in H165.12. The H113 all-lapse first-order
identity therefore remains valid. On H162's curved
constant-rate branch, \(\gamma=g\), equations H173.8–10
reduce to the same cancellation.

For H171's exactly constrained mixed Fourier family with
\(\kappa=g=1,P_*=3\), \(N=\cos3x,M=\cos2x\), its
H165 residual has exact mixed coefficient \(-\pi/5\).
Replacing the mean with \(Z\) contributes \(+\pi/5\)
at the same coefficient, so the H173 response is zero
for every \(\epsilon,\eta\) in the admitted local family,
not only to mixed Taylor order.

Equation H173.11 settles one **first-order normal-normal**
bracket on a constrained \(A=1\) slice. It does not
select \(C_\ell\) uniquely, establish closure at \(a^2\),
cover general \(A\) or arbitrary matter/polarizations,
or quantize a common gravity–matter representation. The
proper-length term was chosen to repair H171's residual;
an action-based origin and true off-family tests remain open.
[Sources and exact controls](SOURCE_MAP.md).
