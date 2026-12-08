# QG-H88 — An evolving Maxwell balance and exact thermo-curvature response

8 December 2026. H87 gave a nontrivial balanced Einstein–Maxwell
**constraint datum**. This packet constructs a different, exactly evolving
classical spacetime in the same admitted MG-7 action and H86 regular
thermo chart. A null electromagnetic wave remains balanced while it
curves the transverse coframe. An explicit cosine/sine profile solves
all four-dimensional Einstein–Maxwell equations. Its coframe pullback
yields an exact curvature-to-selected-thermo-pressure relation and a
positive focusing-memory identity. The Rosen-wave solution itself is
standard classical GR; the new work here is its typed thermo-ADM
pullback, moving response-depth calculation and comparison with H87's
relational zero. It is not the time evolution of H87's particular
flat-spatial-slice datum.

## 1. H88-T1: an exact, active null balance in four dimensions

Use MG-7's independent gauge/coframe variations, vanishing cosmological
constant, Einstein coupling \(\kappa_g>0\), and Maxwell kinetic parameter
\(e^2>0\). On a patch \(b(u)>0\), choose null coordinates and fields
\[
ds^2=-2\,du\,dv+b(u)^2(dy^2+dz^2),\qquad
\mathcal A=\alpha(u)\,dy,\qquad F=\alpha_u\,du\wedge dy.
                                                            \tag{H88.1}
\]
Subscript \(u\) denotes an ordinary derivative along this chosen
smooth continuum coordinate, not a primitive native limit. Direct
connection and action variation give
\[
R_{uu}=-\frac{2b_{uu}}b,\quad R=0,\quad
T_{uu}=\frac{\alpha_u^2}{e^2b^2},\quad
F_{\mu\nu}F^{\mu\nu}=F_{\mu\nu}({}^\star F)^{\mu\nu}=0.
                                                            \tag{H88.2}
\]
All remaining Ricci and stress components vanish. The source-free
Maxwell equation is automatic: \(\sqrt{-g}=b^2\) and
\(\sqrt{-g}F^{vy}=-\alpha_u\) is independent of \(v\).
The **full** Einstein–Maxwell system therefore reduces exactly to
\[
\boxed{b_{uu}=-\frac{\kappa_g}{2e^2}\frac{\alpha_u^2}{b}.}
                                                            \tag{H88.3}
\]
The on-shell Maxwell Lagrangian density and scalar curvature are zero,
while \(R_{uu}=\kappa_g T_{uu}>0\) wherever \(\alpha_u\ne0\).
For the isotropic transverse profile in (H88.1),
\(R_{uyuy}=R_{uzuz}=-b b_{uu}\) and
\(C_{uiuj}=R_{uiuj}-g_{ij}R_{uu}/2=0\).
The Weyl tensor also vanishes although Ricci curvature does not.
These vanishing readings are not zero stress or Einstein vacuum.

An explicit local solution, for \(\omega>0\) and
\(|\omega u|<\pi/2\), is
\[
\boxed{b(u)=\cos(\omega u),\qquad
\alpha(u)=\frac{\sqrt2\,e}{\sqrt{\kappa_g}}\sin(\omega u).}
                                                            \tag{H88.4}
\]
Here \(b>0\), \(b_{uu}=-\omega^2b\), and
\(\kappa_g\alpha_u^2/(2e^2b)=\omega^2b\). Thus no small-wave
linearization is involved. The vanishing of \(b\) at the edge of
these Rosen coordinates is a chart boundary; this local calculation
does not assert a physical curvature singularity there.

**Proof.** The only independent nonzero connection components are
\(\Gamma^y{}_{uy}=\Gamma^z{}_{uz}=b_u/b\) and
\(\Gamma^v{}_{yy}=\Gamma^v{}_{zz}=b b_u\).
Their curvature gives (H88.2), including
\(R_{uiuj}=-b b_{uu}\delta_{ij}\). With \(F^2=0\), MG-7's
off-shell metric variation gives \(T_{uu}=e^{-2}\alpha_u^2/b^2\).
The Maxwell divergence and all other Einstein components vanish as
stated. The remaining \(uu\) equation is (H88.3); direct substitution
proves (H88.4). \(\square\)

## 2. H88-T2: the same spacetime in H86's moving ADM chart

Set \(u=(t-x)/\sqrt2\), \(v=(t+x)/\sqrt2\), so
\(-2du\,dv=-dt^2+dx^2\). Relative to t slices, the exact solution has
\[
N=1,\quad \xi=0,\quad A=1,\quad B=b(u)^2,\quad
\pi=\frac{\alpha_u}{\sqrt2e^2},\quad
\partial_x\alpha=-\frac{\alpha_u}{\sqrt2}.
                                                            \tag{H88.5}
\]
Hence \(e^2\pi=-\partial_x\alpha\): H87's \(\sigma=-1\)
null-balance square remains zero at every event.
With H86's gravitational momentum convention, the ADM momenta are
\[
\boxed{\Pi=-\frac{b b_u}{\sqrt2\kappa_g},\qquad
\mathcal R=-\frac{b_u}{2\sqrt2\kappa_g b}.}
                                                            \tag{H88.6}
\]
These follow from
\(\pi^{ij}=\sqrt q(K^{ij}-q^{ij}K)/(2\kappa_g)\),
\(K_{ij}=\dot q_{ij}/2\). In particular \(\Pi=2b^2\mathcal R\).

Substitution into H86's exact diagonal Hamiltonian and shift generator
gives the **pointwise** constraint densities
\[
\begin{array}{c|cc}
 & \text{gravity}&\text{Maxwell}\\ \hline
h & b b_{uu}/\kappa_g & \alpha_u^2/(2e^2)\\
d &-b b_{uu}/\kappa_g &-\alpha_u^2/(2e^2)
\end{array}                                                \tag{H88.7}
\]
so both sums vanish precisely by (H88.3). The y,z momentum
constraints and Maxwell Gauss also vanish. This explicitly checks
the four-dimensional solution against H87's reduced canonical
balance, including the gravitational momentum signs.

For H86's stable thermo coframe set \(v_x=0\) and
\[
\boxed{v_\perp(u)
=\frac15\left[\frac{9}{(7-6b(u))^2}-9\right],\qquad
p_x=\frac5{54}\Pi,\qquad
p_\perp=2a_v(v_\perp)\mathcal R.}                       \tag{H88.8}
\]
On the local branch \(0<b<7/6\),
\(a(v_\perp)=b^2\), \(a_v>0\) and
\(\Delta=9+5v_\perp=9/(7-6b)^2>0\). Thus the wave stays in an
invertible selected thermo chart near \(u=0\). The temporal lapse
and physical Maxwell potential still come from independent sectors.
The chart does not derive the Einstein action or electromagnetic
coupling from native records.

**Proof.** The t-slice metric is
\(\operatorname{diag}(1,b^2,b^2)\), with
\(\dot b=b_u/\sqrt2\) and \(b_x=-b_u/\sqrt2\).
Use the displayed momentum definition to get (H88.6). H86's
curvature density with \(A=1,B=b^2\) and its momentum generator then
simplify to (H88.7); the matter entries follow from H87.3.
Solving \(b=7/6-1/(2\sqrt{9+5v_\perp})\) yields (H88.8)
on the stated positive branch. \(\square\)

## 3. H88-T3: exact curvature–thermo-response identity

Define the **selected dimensionless coordinate response**
\(\mathcal P=1-5v_\perp\), which H86 calls thermo pressure along
fixed entropy. It is not a separately derived perfect-fluid stress.
On this coframe chart
\[
b(\mathcal P)=\frac76-\frac1{2\sqrt{10-\mathcal P}},\quad
b_{\mathcal P}=-\frac1{4(10-\mathcal P)^{3/2}},\quad
b_{\mathcal P\mathcal P}
=-\frac3{8(10-\mathcal P)^{5/2}}.                     \tag{H88.9}
\]
Putting \(\Delta=10-\mathcal P\), the Einstein response (H88.3)
is equivalently the **exact conditional** identity
\[
\boxed{\frac{b}{2\Delta^{3/2}}\,\mathcal P_{uu}
+\frac{3b}{4\Delta^{5/2}}\,\mathcal P_u^2
=\frac{\kappa_g}{e^2}\alpha_u^2.}                    \tag{H88.10}
\]
It links an active null Maxwell response, curvature
\(R_{uu}=-2b_{uu}/b\), and a moving thermo coordinate. It is the
Einstein–Maxwell equation expressed through H86's selected
invertible coframe, not an independent new gravity law.

At a regular symmetric observation point with \(b=1,b_u=0\),
\(\mathcal P=1,\mathcal P_u=0,\Delta=9\), so
\[
\boxed{\mathcal P_{uu}
=\frac{54\kappa_g}{e^2}\alpha_u^2.}                 \tag{H88.11}
\]
The first response layer can vanish there while the second is
strictly positive. For (H88.4) at \(u=0\),
\(\mathcal P_{uu}=108\omega^2\). Its local observation tower begins
\[
\mathcal P(u)=1+54\omega^2u^2
-\frac{495}{2}\omega^4u^4+O(u^6).                   \tag{H88.12}
\]
The exact radical (H88.8) defines the response; the displayed series
only exposes its low-order observer layers. Changing the observation
point changes those derivatives. None of these layers is a prime
rotation law or an observed material pressure.

**Proof.** Differentiate (H88.9) twice along \(u\), retaining both
\(b_{\mathcal P}\mathcal P_{uu}\) and
\(b_{\mathcal P\mathcal P}\mathcal P_u^2\). Multiply (H88.3) by
\(-2b\) to obtain (H88.10). Evaluate at the symmetric reference and
expand the exact cosine inverse to obtain (H88.11)–(H88.12).
\(\square\)

## 4. H88-T4: focusing memory and a global return obstruction

For any smooth solution of (H88.3) with \(b>0\) on an interval,
\[
\boxed{b_u(u_+)-b_u(u_-)
=-\frac{\kappa_g}{2e^2}
  \int_{u_-}^{u_+}\frac{\alpha_u(s)^2}{b(s)}\,ds\le0.}
                                                            \tag{H88.13}
\]
The inequality is strict if the Maxwell wave is nonzero on a set
of positive measure. In particular, a compact wave pulse entering
with \(b_u=0\) cannot exit with the same zero transverse slope while
the positive Rosen patch and the selected action remain in force.
After the pulse \(b_{uu}=0\), so the outgoing slope is a retained
geometric record. This is a conditional plane-wave focusing memory,
not a universal relation between all native memories and Riemann
curvature. In the thermo chart \(b_{\mathcal P}<0\); its corresponding
coordinate slope changes with the chosen source map.

**Proof.** Integrate (H88.3) and use
\(\alpha_u^2/b\ge0\). If \(\alpha_u\) vanishes after the pulse,
(H88.3) makes \(b_u\) constant there. \(\square\)

## 5. Status and quantum-gravity gate

H88 provides a full *classical* time-dependent solution, an exact
ADM/thermo pullback, active null-balance stress, a curvature-to-response
identity and a positive memory obstruction. The solution is a
classical Einstein–Maxwell plane wave, not a new claim to discover
plane waves; its coupling and continuum action remain selected.
The physical native-to-Maxwell dictionary and R38's independent
operational count-to-light map are still missing. H88 does not evolve
H87-T4's special flat-spatial-slice datum, select boundary conditions
for it, or make H84's quantum Weyl correction covariant.

The next mathematical gate is a quantum constraint construction
around a moving balanced background on one declared domain:
represent the independent Maxwell Gauss law together with
\(H_{\rm tot},D_{\rm tot}\), retain the thermo state-map compensator,
and check their regulated commutators. The null square
\(\mathcal Z_\sigma=0\) is a **classical subspace condition**;
quantizing it as a physical vacuum constraint would require an
ordering, positive state and compatibility with those generators.
[Sources and verification](SOURCE_MAP.md).
