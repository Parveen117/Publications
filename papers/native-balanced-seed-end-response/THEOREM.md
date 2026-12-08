# QG-H94 — Finite-time end response and intensity ledger for the balanced seed

8 December 2026. H93 gives an exact classical development of H87's
\(\sigma=-1\) flat-spatial Einstein–Maxwell seed. This packet extracts two
independent readings from that *same* solution: a conserved Maxwell
coordinate energy, and the exact finite-time response of H86's selected
transverse thermo coordinates at the two spatial ends. Their first relative
rate determines integrated wave intensity in a specified clock; their
second relative rate also sees the otherwise invisible background ADM
momentum. This is a precise response-depth test, not a physical pressure
law or a solution of the quantum constraints.

## 1. H94-T1: a transported wave and a conserved coordinate intensity

Keep H93's conventions and \(N=\sqrt A=\sqrt E,\xi=0,B=Q\). Write
\(u_0=\alpha_0'\in C_c^\infty(\mathbb R)\) and
\[
\mathcal I:=\frac1{e^2}\int_{\mathbb R}u_0(x)^2\,dx>0.
                                                        \tag{H94.1}
\]
For the transverse Maxwell polarization the *reduced canonical*
Hamiltonian in this gauge is exactly
\[
H_m[N]=\int_{\mathbb R}
\frac{N}{2\sqrt A}\left(e^2(\pi^y)^2+
\frac{\alpha_x^2}{e^2}\right)dx
=\frac12\int_{\mathbb R}\left(e^2(\pi^y)^2+
\frac{\alpha_x^2}{e^2}\right)dx.                       \tag{H94.2}
\]
Thus \(\dot\alpha=e^2\pi^y\), \(\dot\pi^y=\alpha_{xx}/e^2\),
and \(\alpha_{tt}=\alpha_{xx}\) on this selected metric chart. H93's
right-moving solution is
\[
\alpha(t,x)=\alpha_0(x-t),\quad
\pi^y(t,x)=-u_0(x-t)/e^2,\quad
H_m(t)=\mathcal I.                                    \tag{H94.3}
\]
The equality follows by translating the integrable intensity, or
directly from the Hamilton equations. It is a *coordinate* conservation
law per transverse area for this polarization and slicing, while
\(R_{UU}\) and \(T_{UU}\) are active wherever \(u_0(x-t)\ne0\).
No globally conserved gravitational energy, physical detector reading,
or universal propagation theorem is inferred.

## 2. H94-T2: exact two-end response beyond the first jet

Write \(P_-:=P_0\) and
\(P_+:=P_0-\mathcal I/2>0\), the constant end values of H87's
longitudinal gravitational momentum. At each spatial end of H93's
uniform positive slab, the limiting metric functions are
\[
Q_\pm(t)=1-2\kappa_gP_\pm t,\qquad
E_\pm(t)=Q_\pm(t)^{-1/2}.                              \tag{H94.4}
\]
The finite-time H86 transverse *coordinate pressure* is consequently
\[
\boxed{\mathcal P_{\perp,\pm}(t)
=10-\frac9{[7-6\sqrt{1-2\kappa_gP_\pm t}]^2}.}       \tag{H94.5}
\]
The exact end contrast \(\Delta\mathcal P_\perp(t)
:=\mathcal P_{\perp,+}(t)-\mathcal P_{\perp,-}(t)\)
is the difference of the two displayed functions. In their common
regular thermo patch it expands as
\[
\mathcal P_{\perp,\pm}(t)
=1+108\kappa_gP_\pm t
-918\kappa_g^2P_\pm^2t^2
+6858\kappa_g^3P_\pm^3t^3+O(t^4).                    \tag{H94.6}
\]
In particular, the exact first and second response rates at the
reference slice obey
\[
\boxed{\Delta\dot{\mathcal P}_\perp(0)
=-54\kappa_g\mathcal I,\qquad
\Delta\ddot{\mathcal P}_\perp(0)
=-1836\kappa_g^2(P_+^2-P_-^2)
=918\kappa_g^2\mathcal I(P_++P_-).}                  \tag{H94.7}
\]
The first identity recovers H92's \(\sigma=-1\) result; it cancels
the common additive baseline \(P_0\). The second contains \(P_0\).
For two admitted H87 seeds with the same \(u_0\) but different
\(P_0>\mathcal I/2\), the Maxwell intensity, \(\Delta\dot{\mathcal P}\),
and wave profile coincide, while
\(\Delta\ddot{\mathcal P}\) differs. Hence higher response depth
distinguishes a background that the first relative observation misses.
The identities concern fixed \(t,x\) and the selected H86 response
chart; changing the lapse, time label or constitutive chart changes
these derivative readings.

**Proof.** Outside the translated compact wave, both arguments \(U\)
and \(-V\) in H93's \(W(U)-W(-V)\) lie in the same linear tail of \(W\).
There \(W'=-\sqrt2\kappa_gP_\pm\), so
\(Q=1+W'(U+V)=1-2\kappa_gP_\pm t\) and the derivative ratio in H93's
\(E\) is one. Insert \(\sqrt Q\) into H93.13 for (H94.5).
Ordinary differentiation of that exact expression gives (H94.6)–(H94.7);
the Taylor expression is a check, not the definition of the finite
observation. \(\square\)

## 3. H94-T3: why a single pressure value misses active curvature

At \(t=0\), \(Q=1\) and \(\mathcal P_\perp=1\) *at every x*, although
the source curvature varies over the wave support:
\[
R_{UU}(0,x)=\frac{2\kappa_g}{e^2}u_0(x)^2.
                                                        \tag{H94.8}
\]
Thus no pointwise function of the **single** selected coordinate value
\(\mathcal P_\perp(0,x)\) can reproduce these variable curvature
components. The mixed response, however, retains that information:
\[
\dot{\mathcal P}_\perp(0,x)=108\kappa_gP(x),\qquad
\boxed{R_{UU}(0,x)
=-\frac1{27}\partial_x\dot{\mathcal P}_\perp(0,x).}   \tag{H94.9}
\]
Indeed \(P_x=-u_0^2/(2e^2)\) by the H87 momentum constraint.
Equation (H94.9) is a coordinate-component identity in H93's
double-null/ADM and H86 thermo charts; the metric coframe, Maxwell
source and momentum constraint were already supplied independently.
It does not make constitutive pressure a physical stress tensor or
define a coordinate-free curvature scalar. It illustrates the
relation-first point sharply: one static value is blind, while its
spatially compared *change* registers the active source.

## 4. Gates left open

H94 is an exact corollary of a selected classical Einstein–Maxwell
sector, with the original H87 nondecaying gravitational momentum tails.
The end contrast is a comparison in a fixed clock, not a local
experiment or a universal vacuum constant. H86's thermo pressure has
not been derived as physical fluid pressure; Extra Ideas R29's native
zero has not been identified with Maxwell. The common-domain quantum
Gauss/ADM algebra, H89's second-class balance reduction and H84's
covariance issue remain open. [Sources and verification](SOURCE_MAP.md).
