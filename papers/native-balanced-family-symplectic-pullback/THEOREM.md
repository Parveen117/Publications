# QG-H100 — Symplectic pullback of the exact balanced-wave family

8 December 2026. H98/H99 built a useful quantum edge
representation for one integrated constraint, but did
not derive its edge phase from gravity. H93's *exact*
classical Einstein–Maxwell solution family permits a
direct audit. On its marked flat initial slice the
gravitational coframe is fixed while its momenta respond
to a compact Maxwell wave. Pulling back the full
canonical one-form gives precisely a chiral wave
symplectic form. With the two momentum ends held
fixed, the corresponding solution variations remain
compact on H93's short-time slab, so no endpoint flux
spoils that result. The reduced gradient of
gravitational momentum then inherits a noncommuting
chiral stress algebra. This supplies a source-derived
route around H98's *naive* local commuting-\(P\)
prescription; it does not construct the full quantum
Einstein–Maxwell Dirac space.

## 1. H100-T1: pull back the actual ADM–Maxwell one-form

Take H87-T4/H93 with \(\sigma=-1\),
\(\alpha_0\in C_c^\infty(\mathbb R)\) nonconstant,
\(u_0=\alpha_0'\), \(P_0>\mathcal I/2\),
\(\mathcal I=\int u_0^2/e^2dx\).
At \(t=0\), \(A=B=1\), gravitational momenta
\(\Pi=P(x)\), \(\pi^{yy}=\pi^{zz}=R(x)\)
are H87.15, and Maxwell momentum
\(\pi^y=-u_0/e^2\). Per unit transverse
coordinate area, H86's restricted canonical
potential plus the Maxwell term is
\[
\Theta=\int_{\mathbb R}
\bigl(P\,\delta A+2R\,\delta B+
\pi^y\,\delta\alpha\bigr)dx.                         \tag{H100.1}
\]
On tangent variations **within this exact solution
family on its marked initial slice**,
\(\delta A=\delta B=0\) although \(\delta P,\delta R\)
need not vanish. Hence the exact pullback is
\[
\boxed{
\Theta_{\rm fam}
=-\frac1{e^2}\int_{\mathbb R}
\alpha_0'(x)\,\delta\alpha_0(x)\,dx,\quad
\Omega_{\rm fam}(f,g)
=\frac2{e^2}\int_{\mathbb R}f(x)g'(x)\,dx.}         \tag{H100.2}
\]
Here \(f=\delta_1\alpha_0\), \(g=\delta_2\alpha_0\)
are compact smooth variations. The form is
weakly nondegenerate on compact variations
before fixing the end difference:
\(\Omega(f,g)=0\) for all compact \(g\)
implies \(f'=0\) and thus \(f=0\).

In H89's sine/cosine matter regulator, its
one-mode pullback is
\[
\Theta_n=\frac{k}{e^2}
(a_c\,\delta a_s-a_s\,\delta a_c),\quad
\Omega_n=-\frac{2k}{e^2}
\delta a_s\wedge\delta a_c,\quad
\boxed{\{a_s,a_c\}_{\rm red}
=\frac{e^2}{2k}.}                                   \tag{H100.3}
\]
This is **exactly** H89.9's Dirac bracket for
\(\sigma=-1\). In particular, the nonempty
balance wave is a canonical reduced degree
of freedom on the solved classical family.
The equality is an explicit symplectic
comparison, not an identification of
native Extra Ideas fields with Maxwell.

**Proof.** Substitute H87's initial
\(\pi^y=-\alpha_0'/e^2\) in (H100.1);
the two gravitational configuration
variations vanish on the marked slice.
Antisymmetrize a second variation to obtain
\(-e^{-2}\int(f'g-g'f)\), then integrate
by parts to get (H100.2). Inserting
\(\alpha=a_sf_s+a_cf_c\) and
\(\alpha'=-ka_cf_s+ka_sf_c\) gives (H100.3).
\(\square\)

## 2. H100-T2: fixed end data and the moving minimum

H87's end difference is
\(P_+-P_-=-\mathcal I/2\). Fix \(P_-=P_0\)
and \(P_+\), equivalently fix \(\mathcal I\),
as **boundary data**. Tangent variations then
obey
\[
\delta P(x)=-\frac1{e^2}
\int_{-\infty}^x u_0(s)\,\delta u_0(s)\,ds,
\qquad \delta P_\pm=0.                               \tag{H100.4}
\]
Since \(u_0,\delta u_0\) are compact,
\(\delta P,\delta R\) are compact as well.
For the exact H93 solution, \(\delta W'\)
is compact in U and \(\delta W\) has
constant tails. At fixed short time,
\(\delta Q=\delta W(U)-\delta W(-V)\)
vanishes at both spatial ends because
both arguments enter the same tail;
\(\delta E\) and the evolved canonical
variations do too. Thus fixed-end
tangent perturbations have no symplectic
flux through spatial infinity on the
uniform H93 slab. With the standard
on-shell symplectic-current conservation
of the admitted MG-7 action,
(H100.2) is independent of the chosen
short-time slice **for these variations**.
This does not establish finiteness for
arbitrary varying-end or global-time data.

The fixed-\(\mathcal I\) surface is itself
presymplectic. The wave energy
\(H_{\rm ch}=\mathcal I[\alpha]\) has
\[
\delta H_{\rm ch}(f)
=\frac2{e^2}\int u_0 f'\,dx,\qquad
X_H\alpha=-\alpha',\qquad
\Omega_{\rm fam}(X_H,f)
=-\delta H_{\rm ch}(f).                              \tag{H100.5}
\]
On the regular level \(\mathcal I>0\),
\(X_H\) lies in the kernel of the
form restricted to \(\delta\mathcal I=0\):
it translates the wave profile while
keeping the intensity and both end
momenta fixed. Whether to quotient
that flow as gauge or use it as a
relational clock needs a boundary/observer
choice; the kernel alone does not
make that physical decision.

**Proof.** Differentiate H87.15 and use
\(\delta\mathcal I=2e^{-2}\int u_0\delta u_0=0\)
for the second end of (H100.4).
The exact H93 formulas express \(Q,E\)
locally in \(W,W'\), so the stated
tail cancellation follows. Standard
symplectic-current conservation applies
to two solutions of the linearized
field equations with no endpoint flux.
The Hamiltonian vector calculation
is direct from (H100.2). \(\square\)

## 3. H100-T3: the derived gravitational momentum is not canonical

Before fixing \(\mathcal I\) in the selected
chiral regulator, (H100.2) induces
\[
\{u(x),u(y)\}_{\rm red}
=-\frac{e^2}{2}\partial_x\delta(x-y).
                                                            \tag{H100.6}
\]
Set \(T(x)=u(x)^2/e^2\) and
\(T[f]=\int fTdx\). Its smooth
classical smear algebra is
\[
\boxed{\{T[f],T[g]\}_{\rm red}
=T[f'g-fg'].}                                        \tag{H100.7}
\]
The H87 *solved* momentum relation reads
\(P_x=-T/2\), so the **derived**
gravitational response satisfies
\[
\boxed{
\{P_x[f],P_x[g]\}_{\rm red}
=-\frac12P_x[f'g-fg'],}
                                                            \tag{H100.8}
\]
generically nonzero. This does not
contradict the unreduced canonical
\(\{P(x),P(y)\}=0\): H87's constraint
surface and flat-coframe gauge have
changed the bracket of derived
observables. H98's attempted local
substitution was inconsistent only
if it also kept those **unreduced**
commuting \(P\) brackets.

Quantizing this reduced chiral stress
with H97's selected Fock ordering
adds its established Virasoro central
return. The leading classical
bracket (H100.7) is accounted for
by the pulled-back symplectic form;
the quantum contact still requires
a boundary/reduced-state interpretation
and does not close the unreduced
local ADM algebra. Moreover,
\(P_x[f]\) with nonconstant \(f\)
need not preserve a fixed-\(\mathcal I\)
boundary sector. Connecting such
sectors requires an edge prescription
like H98/H99; (H100.2) **does not**
derive their independent edge phase.

**Proof.** Invert (H100.3) mode by
mode to obtain (H100.6), or
differentiate the chiral field kernel.
It gives
\(\{u(x),T[g]\}=-(g u)'(x)\),
and hence \(\{T(x),T[g]\}
=-gT'-2g'T\). Smear with \(f\)
and integrate by parts for (H100.7).
Substitute \(P_x=-T/2\) to get
(H100.8). \(\square\)

## 4. Boundary of the result

This is a solved *classical* Einstein–Maxwell
solution-family pullback and a chiral
reduced Poisson structure. It clarifies
which part of H98/H99 was source-derived
and which edge conjugate remains an
extra regulator choice. Quantizing
the reduced current is a possible
sectoral route, but local
operator-valued metric/coframe,
positive interior geometry, covariant
stress, Gauss/ADM Dirac state,
unfixed boundary sectors and
native-to-Maxwell identification
remain open. The complete
four-dimensional quantum-gravity
problem is not solved.
[Sources and verification](SOURCE_MAP.md).
