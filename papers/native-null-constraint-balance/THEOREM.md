# QG-H91 — One null constraint is silent while the other carries the wave

8 December 2026. H87 constructed coupled Einstein–Maxwell
constraint data with nonzero gravitational and electromagnetic
terms that cancel. H88 gave a full evolving example. H89 found
that the classical null-balance readings are second-class
before quantum reduction. This packet combines those results
in the actual H86 thermo-ADM frame: the two light-direction
constraint densities are exact positive Maxwell squares.
On a nonzero null wave one Maxwell branch vanishes and the
opposite branch carries twice its energy. The gravitational
terms cancel each branch on the coupled constraint surface.
At a chosen finite quantum mode, the classically silent
Maxwell square has a bare ordering floor, exposing a concrete
decision needed before imposing a physical quantum constraint.
All statements use the selected Einstein–Maxwell action.

## 1. H91-T1: exact null constraint decomposition

Let \(h_g,d_g\) be H86's diagonal gravitational constraint
densities, \(A=a(v_x)>0\), and let H87's independent Maxwell
polarization have \(u=\alpha'\), momentum \(\pi\),
\[
h_m=\frac{e^2\pi^2+e^{-2}u^2}{2\sqrt A},\quad
d_m=\pi u,\quad
h_{\rm tot}=h_g+h_m,\quad d_{\rm tot}=d_g+d_m.
                                                            \tag{H91.1}
\]
For each spatial light orientation \(\tau=\pm1\), define
\(\mathcal L_\tau=h_{\rm tot}+\tau d_{\rm tot}/\sqrt A\)
and its gravitational/matter pieces by the same split.
Then, **off shell** in the smooth selected chart,
\[
\boxed{\mathcal L_\tau^{m}
=h_m+\frac{\tau d_m}{\sqrt A}
=\frac{(e^2\pi+\tau u)^2}{2e^2\sqrt A}\ge0.}          \tag{H91.2}
\]
Both are weight-one x-densities under H86's gauge-fixed
moving-frame shift. In particular \(d_m\) has weight two,
\(\sqrt A\) weight one; omitting H86's compensating
\(2A\xi'\) would fail this test.

On H87's preserved nontrivial null branch
\(s_\sigma=e^2\pi-\sigma u=0\), \(u\not\equiv0\),
\[
\boxed{\mathcal L_{-\sigma}^{m}=0,\qquad
\mathcal L_{\sigma}^{m}
=\frac{2u^2}{e^2\sqrt A}=2h_m>0
\quad\text{where }u\ne0.}                             \tag{H91.3}
\]
If the **total** classical Einstein–Maxwell constraints hold,
both \(\mathcal L_\tau^{tot}=0\), so
\[
\boxed{\mathcal L_{-\sigma}^{g}=0,\qquad
\mathcal L_{\sigma}^{g}
=-\frac{2u^2}{e^2\sqrt A}.}                            \tag{H91.4}
\]
The “silent” side is a relation among nonzero underlying
variables. The opposite side records their positive flux
and gravitational response. This is the ordinary null-stress
structure made explicit in the selected thermo-ADM
canonical variables, not a new field equation.

**Proof.** Complete the two squares in (H91.1).
Under the x-shift, H86 gives
\(\delta_\xi A=\xi A'+2A\xi'\);
H87 gives
\(\delta_\xi\pi=(\xi\pi)'\),
\(\delta_\xi u=(\xi u)'\).
Hence \(\delta_\xi(d_m/\sqrt A)
=(\xi d_m/\sqrt A)'\), proving the density claim.
Set \(e^2\pi=\sigma u\) in (H91.2).
The total constraints then give (H91.4).
\(\square\)

## 2. H91-T2: two independent coupled checks

H87-T4's exact noncompact initial datum has \(A=B=1\),
\(h_g=-u^2/e^2\), \(d_g=-\sigma u^2/e^2\),
\(h_m=u^2/e^2\), \(d_m=\sigma u^2/e^2\).
It satisfies (H91.3)–(H91.4) pointwise, with all
Gauss and transverse constraints also satisfied.

H88's exact evolving Rosen wave has the *opposite*
orientation \(\sigma=-1\) in its displayed t chart and
\[
h_g=\frac{bb_{uu}}{\kappa_g},\quad
d_g=-\frac{bb_{uu}}{\kappa_g},\quad
h_m=\frac{\alpha_u^2}{2e^2},\quad
d_m=-\frac{\alpha_u^2}{2e^2}.
                                                            \tag{H91.5}
\]
The full field equation
\(bb_{uu}=-\kappa_g\alpha_u^2/(2e^2)\)
makes \(\mathcal L_{+}^{g}=\mathcal L_{+}^{m}=0\)
while \(\mathcal L_{-}^{g}=-\alpha_u^2/e^2\)
and \(\mathcal L_{-}^{m}=+\alpha_u^2/e^2\).
This verifies the chiral split in a time-dependent
curved spacetime, not just initial constraint data.

The smear \(N/\sqrt A\) implicit in a null combination
is field-dependent when gravity is dynamical.
Therefore (H91.2)–(H91.4) are **algebraic density
identities**; taking their Poisson brackets while
pretending this smear is external would drop extra
metric terms. Classical \(H\)-\(H\) and \(D\)-\(H\)
closure is supplied separately by H87's unsplit
generators. No new null-constraint bracket is
inferred by renaming them.

## 3. H91-T3: finite observations distinguish silence from curvature

On H88's exact cosine wave, write the selected thermo
coordinate response as
\[
\mathcal P(u)=10-\frac{9}{[7-6\cos(\omega u)]^2},
\qquad
\mathcal P(0)=1.                                      \tag{H91.6}
\]
At the symmetric reference the odd first contrast is
exactly zero. For the arbitrary equally spaced labels
\(3,5,7\), set \(u_p=\eta(p-5)\) and \(h=2\eta\).
The **finite**, second response contrast is
\[
\boxed{\frac{\mathcal P(h)+\mathcal P(-h)-2\mathcal P(0)}
{h^2}
=\frac{9}{2\eta^2}
\left[1-\frac1{[7-6\cos(2\omega\eta)]^2}\right]>0}
                                                            \tag{H91.7}
\]
when \(0<|2\omega\eta|<\pi/2\).
Its local expansion is
\(108\omega^2-1980\omega^4\eta^2+O(\eta^4)\),
but (H91.7), not a limit, is the exact reading.
At the center the first-order selected pressure
reading is silent, while the second finite layer
detects the active \(R_{uu}=2\omega^2\) and
positive null Maxwell stress. The labels only
specify sampling positions: the same relation
holds for any equally spaced triplet, and no
prime-driven gravity law follows.

**Proof.** H88.8 gives (H91.6); it is even.
Insert \(u=\pm2\eta\), subtract twice its center,
and simplify. In the stated patch
\(\cos(2\omega\eta)<1\), so the bracket is
strictly positive. Expand the exact expression
only for the displayed local coefficient check.
\(\square\)

## 4. H91-T4: the silent branch is a quantum decision

At H89's **separate chosen finite periodic regulator**
with homogeneous \(A=1\), one nonzero sine/cosine
mode \(k\) gives
\[
\widehat{\mathcal L}_{-\sigma}^{m}[1]
=\frac{\widehat S_s^2+\widehat S_c^2}{2e^2},
\qquad
\inf\operatorname{spec}
\widehat{\mathcal L}_{-\sigma}^{m}[1]
=\hbar_*k>0                                        \tag{H91.8}
\]
for the bare positive symmetric-square prescription
and its standard regular oscillator representation.
The same mode has no common \(\widehat S_s,\widehat S_c\)
kernel. Therefore one cannot take the classically
silent matter branch (H91.3), add an unreduced
bare canonical quantization and simply set its
matter operator to zero on a nonzero state.

There are distinct lawful research choices to analyze:

| Choice | Immediate effect | Remaining coupled test |
| --- | --- | --- |
| Dirac-reduce \(s_\sigma\) first | The silent classical matter square becomes zero strongly; H89's chiral canonical pair remains | Quantum Gauss/ADM operators, ordering and their common domain |
| Retain unreduced canonical pair and bare square | Each selected mode contributes the positive floor in (H91.8) | A gravitational term, state or specified subtraction must balance it; full commutators still need checking |
| Choose a polarized/renormalized condition | Changes which balance readings annihilate the reference state | Gauge covariance, regulator stability and physical normalization |

Normal ordering may subtract the bare constant; summing
it over infinitely many modes needs a regulator. Equation
(H91.8) is not a prediction of a cosmological constant
or a proof that quantum gravity is inconsistent.
H84's separate gravitational Weyl covariance defect
is still unresolved. The concrete next gate is to
choose one matter route, retain H86's moving state-map,
and evaluate the joint Gauss, \(H\)-\(H\), \(D\)-\(H\)
and \(D\)-\(D\) quantum brackets on one domain.
[Sources and checks](SOURCE_MAP.md).
