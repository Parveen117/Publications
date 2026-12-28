# QG-H171 — The mixed-family mean obstruction after H165

10 December 2026. H165's added normal-rate scalar and proper-mean term
cancel the first normal bracket on two exact families: variable
longitudinal rate at flat transverse scale, and variable transverse
scale at constant longitudinal rate. Their intersection does not imply
closure when **both** variables move. This note gives an exact residual
identity on a smooth, exactly constrained mixed family, then a
nonzero rational Fourier jet. It tests H165's fixed Hamiltonian and
does not rule out other corrections.

## 1. Mixed constrained data and the adjusted electric momentum

Retain H165's fixed \(g>0,\ P_*>g/\kappa\), \(b=-2/(3g)\),
\(d_0=2\kappa^2P_*^2\) and \(c_0=d_0-g^2/2>0\).
Take \(A=1\), a smooth periodic \(B=w^2>0\), and a smooth rate
\(q=\Gamma=\gamma(x)\) with \(\langle\gamma\rangle=g\).
Put
\[
 {\cal R}={1\over4}\left({2\Pi\over B}-{\gamma\over\kappa}\right),
 \qquad \left({\Pi\over w}\right)'
       =-{\gamma w'\over2\kappa}.                 \tag{H171.1}
\]
The second equation is exactly the reduced spatial constraint
\(2({\cal R}B'-\Pi')=0\). Choose its periodic solution connected to
\(\Pi=P_*\) at \(w=1\). Such a solution exists for the explicit
profile below; a general pair \((\gamma,w)\) must obey the associated
zero-period integral condition. With zero magnetic gradient and second
Maxwell pair, the bare Hamiltonian is set to zero pointwise by
\[
 E_{\mathrm{bare}}
  =\Pi\left({\kappa\Pi\over B}-\gamma\right)
       -{B''\over\kappa}+{(B')^2\over4\kappa B}.
                                                        \tag{H171.2}
\]
It is positive for \(C^2\)-small perturbations of the flat
\(P_*(\kappa P_*-g)>0\) datum.

Let \(C\) be the unchanged H113/H157 order-\(a\) density and \(C_*\)
the H165.4 addition. At \(A=1,\bar q_A=g\), their pointwise values are
\[
 C_0(x)=bL[\gamma]+F(\gamma),\qquad
 C_{*,0}(x)={b\over4}(\gamma-g)\Delta d,\quad
 F(\gamma)={(\gamma-g)^3\over24g},\quad
 \Delta d=d-d_0.                                  \tag{H171.3}
\]
Thus the positive electric choice
\[
 E_a=E_{\mathrm{bare}}-a(C_0+C_{*,0})             \tag{H171.4}
\]
makes \(H_0+a(C+C_*)=D=\mathrm{Gauss}=0\) pointwise for all
sufficiently small \(|a|\). It changes the first-order bracket only
at order \(a^2\). No electric adjustment is omitted.

## 2. H171-T1: the exact mixed first-order remainder

H86/H87's canonical variation must be done before restricting to
the datum. On (H171.1–2), with \(d=t^2/2-(D_s\ln B)^2/2\),
\[
 \delta_N A=N\gamma,\qquad
 \delta_N B=-2\kappa N\Pi,\qquad
 \delta_N\Pi=-N\gamma\Pi-{(NB')'\over2\kappa},
 \qquad
 \delta_Nq=2N''+N(d-\gamma^2/2).                  \tag{H171.5}
\]
For the local \(C_*\) variation, an important cancellation occurs.
The \(N'\) coefficient from the rate square \(t^2/2\) is exactly
opposite the one from the gradient square
\(-(D_s\ln B)^2/2\). After imposing the spatial constraint,
\[
 \boxed{\delta_N d
 =-{\kappa\Pi N\over B^3}
 \left(2BB''+2B\Pi\gamma\kappa+(B')^2
             -8\Pi^2\kappa^2\right),}           \tag{H171.6}
\]
pointwise proportional to \(N\). Its antisymmetric local contribution
therefore vanishes.

At the same datum the proper-length mean has variation
\[
 \boxed{\delta_N\bar q_A
  =\left\langle N\left(d-{g\gamma\over2}\right)\right\rangle
  =c_0\langle N\rangle+\langle N\Delta d\rangle
       -{g\over2}\langle N(\gamma-g)\rangle.}     \tag{H171.7}
\]
The term from varying \(\sqrt A\) is essential here. H154.7 gives
the \(A,\Gamma\) derivatives of \(C\); relative to H113's flat
family its only new normal-flow term is
\(\delta_N\Gamma\mapsto\delta_N\Gamma+N\Delta d\).
The undifferentiated \(F'(\gamma)\) contribution cancels between
lapses, while self-adjointness of \(L\) gives
\[
 R_C=-b\int\Delta d\,[NL[M]-ML[N]]dx.
                                                        \tag{H171.8}
\]
The H165 local addition cancels the second-derivative part, and
the first two terms of H171.7 cancel the mean part. What remains
is the **finite-rank mean wedge**
\[
 \boxed{[a]\{H_0[N]+a(C+C_*)[N],
                H_0[M]+a(C+C_*)[M]\}
 =-{bg\over4c_0}\left[
    \langle N(\gamma-g)\rangle\int M\Delta d\,dx
   -\langle M(\gamma-g)\rangle\int N\Delta d\,dx
                \right].}                       \tag{H171.9}
\]
The bracket orientation is \(\{H[N],H[M]\}\) with
\(\delta_NF=\{F,H_0[N]\}\); this fixes the sign. Formula (H171.9)
vanishes on each of H165's two separate branches and can be nonzero
when the two rate contrasts are independent.

## 3. H171-T2: an exact nonzero constrained Fourier jet

Set \(\kappa=g=1,\ P_*=3\) and
\[
 \gamma=1+\epsilon\cos3x,\quad
 w=1+\eta\cos2x,\quad B=w^2,\quad
 \Pi=w\left[3-{\eta\over2}\cos2x
             +{\epsilon\eta\over2}
               \left(\cos x-{\cos5x\over5}\right)\right].
                                                        \tag{H171.10}
\]
Equation (H171.1) holds exactly, \(\Pi\) is periodic, and the
electric density (H171.4) is positive for sufficiently small
\(|\epsilon|,|\eta|,|a|\). The spatial metric has nonzero scalar
curvature for \(\eta\ne0\). With \(N=\cos3x,\ M=\cos2x\),
\[
 \langle N(\gamma-g)\rangle={\epsilon\over2},\quad
 \langle M(\gamma-g)\rangle=0,\quad
 \left.\partial_\eta\Delta d\right|_{\epsilon=\eta=0}
       =-42\cos2x.
                                                        \tag{H171.11}
\]
Here \(d_0=18,\ c_0=35/2,\ b=-2/3\). Substitution into
H171.9 yields the exact mixed Taylor coefficient
\[
 \boxed{\left.\partial_\epsilon\partial_\eta\,
   [a]\{H_{*,1}[\cos3x],H_{*,1}[\cos2x]\}
                         \right|_{\epsilon=\eta=0}
       =-{\pi\over5}\ne0.}                       \tag{H171.12}
\]
Because the residual is analytic near the flat datum, this
nonzero coefficient gives arbitrarily nearby constrained mixed
data with a failed first-order bracket. The fixed branch correction
can be extended with another mean term, but an extension chosen
only to fit this family still requires an independent off-family
action and refoliation test. No universal no-go is claimed.
[Sources and exact verification](SOURCE_MAP.md).
