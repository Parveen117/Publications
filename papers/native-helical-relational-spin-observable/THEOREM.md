# QG-H235 — The spatial-circle spin at a specified helical area clock

H233's helical metric determines its own transverse spin loop: go once
around the oriented spatial circle on a fixed area slice. The resulting
phase is a bounded residual-gauge-invariant function of the dynamical
shape radius. H234's unitary area-clock evolution makes its value at a
chosen clock reading an operator on that sector's solution space. Its
symmetric quantum energy response equals the helical shape-gradient
term with an explicit factor. Relative Maxwell polarization can also
be read in the even matter sectors that this constraint permits.

## 1. One turn around the spatial base

Use the H233/H234 circle \(x\in\mathbb R/(2\pi\mathbb Z)\), oriented
toward increasing \(x\), its fixed nonzero integer \(k\), and
\(R(\theta)=\exp(\theta J)\), \(J_{21}=1,\ J_{12}=-1\).
Write the transverse metric as \(G=\rho S\), with positive
spatially homogeneous area \(\rho\) and
\[
 S(t,x)=R(kx)S_g(t)R(kx)^{\mathsf T},\qquad
 S_g=R(\phi_0/2)\operatorname{diag}(e^r,e^{-r})R(\phi_0/2)^{\mathsf T},
 \qquad \cosh r=\operatorname{tr}S_g/2,\quad r\ge0 .
\]
The oriented shape angle is \(\phi=\phi_0+2kx\).
Translation in \(x\) changes the origin of this angle. It preserves \(r\)
and the signed holonomy of the closed spatial curve. H187's shape
metric and oriented area form are
\(dr^2+\sinh^2 r\,d\phi^2\) and
\(\Omega_{\rm sh}=\sinh r\,dr\wedge d\phi\). The loop winds \(2k\)
times with sign. H225's parallel-vector convention gives
\[
 \boxed{\quad \Theta(r)=-2\pi k(\cosh r-1)\pmod{2\pi},\qquad
 W(r)=\exp[-2\pi\mathrm i k(\cosh r-1)].\quad}
 \tag{H235.1}
\]
Indeed a radius-\(r\) disk has area \(2\pi(\cosh r-1)\), and the
transport angle is minus half the signed area with multiplicity.
Equivalently H225's rotating spatial frame gives its formula with
\(m=2k,\ 2s=r\). The scalar transverse area makes no oriented skew
contribution to this connection. Equation (H235.1) extends smoothly
to \(r=0\), where the principal axes have no assigned orientation.

There is a local classical sign check. Let \(u=\log\rho\) on a smooth
clock interval, with \(r=r(u)\). H187's signed curvature is
\(d\omega=S^*\Omega_{\rm sh}/2\). Thus
\[
 (d\omega)_{ux}= k\sinh r\,\partial_u r,\qquad
 \partial_u\Theta=-\int_0^{2\pi}(d\omega)_{ux}\,dx
                 =-2\pi k\sinh r\,\partial_u r.
 \tag{H235.2}
\]
Here \(\Theta\) is lifted continuously by its zero value at \(r=0\).
The angular rate \(\partial_u\phi_0\) cancels. A pure common rotation
of shape and matter at fixed radius is a residual spatial translation;
it produces no change in this phase. The spatial-circle holonomy can
nevertheless differ from unity at that radius. For \(k=1,\cosh r=5/4\)
the phase is \(-\mathrm i\). At \(\cosh r=2\) it is \(1\), even
though the spatial shape varies. A single wrapped phase need not
determine the radius.

## 2. Area-clock solution-space operator

In H234 put \(\eta=\hbar/(2\pi)\). On each allowed nonzero
\(\lambda=p_{\log A}\) fiber, use its residual-translation-invariant
Hilbert space, stated factor ordering and Friedrichs form. The
area-clock equation and its generator are
\[
 \mathrm i\eta\,\partial_u\Psi=\mathcal H_\lambda(u)\Psi,\qquad
 \mathcal H_\lambda(u)=-\lambda I/2-B_u/\lambda,
\]
\[
 B_u=-\tfrac{\eta^2}{2}\Delta_{\rm sh}
    +\frac{e^u\eta |k|}{2\kappa}
        \big[d\Gamma(S_g)+\tfrac12\operatorname{tr} S_g\big]
    +V_{\rm hel}(u,r),\qquad
 V_{\rm hel}=\frac{e^{2u}k^2}{2\kappa^2}\sinh^2r .
 \tag{H235.3}
\]
Use the conventions and common form domain of H234; \(d\Gamma\)
acts on Maxwell oscillator occupations. Multiplication by \(W(r)\)
has unit norm and commutes with the residual translations. It is
smooth in \(S_g\) and preserves the energy form domain: by
\(|W'|^2=4\pi^2 k^2\sinh^2 r\) its gradient cost is controlled by the
last term in (H235.3). Compact clock intervals give uniform constants.
This uses the full helical spatial-gradient term. The same conclusions
hold for \(\overline W\).

Let \(U_\lambda(u,s)\) be H234's joint propagator on this fiber.
The loop at a prescribed clock value \(s\) acts on solutions by
\[
 (\mathsf W_s\Psi)(u)=U_\lambda(u,s)\,M_W\Psi(s).
 \tag{H235.4}
\]
Equivalently its Heisenberg operator on data at \(u_0\) is
\(U_\lambda(s,u_0)^\dagger M_W U_\lambda(s,u_0)\).
Both expressions use the same residual gauge reduction and preserve
that space. Equation (H235.4) follows directly from the propagator
composition law. The real and imaginary parts give bounded
self-adjoint readouts. Clock dressing specifies the event at which
the metric is measured. H192 instead supplies a chosen loop in a
configuration-space quotient of a homogeneous fixed-flux model;
in H235 the closed curve comes from the spatial metric on the
helical circle.

## 3. Exact response to the spatial spin phase

Use first the smooth compactly supported group-averaged shape and
finite-occupation core of H234. The angular and matter terms commute
with a radial multiplier. With
\(\Delta_{\rm sh}=\partial_r^2+\coth r\,\partial_r+
 (\sinh r)^{-2}\partial_\phi^2\), the radial product rule yields
\[
 [B_u,M_W]f=-\tfrac{\eta^2}{2}
       [2W'\partial_rf+(W''+\coth r\,W')f] .
 \tag{H235.5}
\]
This is nonzero. Taking one more commutator cancels the first
derivatives and gives the positive multiplication operator on the core
\[
 \boxed{\quad
 [M_{\overline W},[B_u,M_W]]
 =\eta^2|\Theta'|^2
 =\hbar^2 k^2\sinh^2r
 =2\kappa^2\hbar^2 e^{-2u}V_{\rm hel}(u,r).\quad}
 \tag{H235.6}
\]
Equivalently the result is \(\hbar^2\|\partial_x S\|^2_{\rm sh}/4\),
because \(\|\partial_x S\|^2_{\rm sh}=4k^2\sinh^2r\). This connects
the area-clock quantum response of the *actual loop* to its spatial
variation on the same model. For the clock generator
\(\mathcal H_\lambda\) multiply the right side by \(-1/\lambda\).
No lower bound independent of the state radius follows.

For the energy form \(b_u\) of \(B_u\) the operator identity has the
exact, domain-safe version
\[
 b_u[Wf]+b_u[\overline W f]-2b_u[f]
   =\hbar^2 k^2\int\sinh^2r\,\|f\|_{\rm mat}^2\,d\mu_{\rm sh}
 \quad (f\in D(b_u)).
 \tag{H235.7}
\]
Expand the gradients of \(Wf\) and \(\overline W f\); the two cross
terms cancel and all multiplication potentials cancel. The
weighted integral is finite by (H235.3). This argument uses the form
rather than assuming every form-domain vector is in the domain of a
double operator product. At a clock slice the two preparations
\(Wf,\overline W f\) thus give a symmetric finite phase-application
test within the model.

For a differentiable core solution, its expectation obeys the
equivalent first-order current formula
\[
 \frac{d}{du}\langle M_W\rangle_\Psi=
 -\frac{\eta}{\lambda}\int W'(r)\,
     \operatorname{Im}\langle\Psi,\partial_r\Psi\rangle_{\rm mat}
             \,d\mu_{\rm sh}.
 \tag{H235.8}
\]
This follows from (H235.5) by integration by parts or by differentiating
the radial probability density with the signed clock generator in
(H235.3). It depends on the state current; no prescribed rotation rate
has replaced this dynamics.

## 4. A relative polarization readout permitted by the constraint

Write a nonzero classical matter potential coefficient as
\(c=|c|(\cos\chi,\sin\chi)^{\mathsf T}\). For \(r>0\) put
\[
 Q=(S_g-\cosh r\,I)/\sinh r .
\]
The two real matrices \(Q,JQ\) are symmetric. They transform by
conjugation under the rotation of both the shape and the matter
vector generated by residual translation. Therefore the pair
\[
 \left(\frac{c^{\mathsf T}Qc}{|c|^2},
       \frac{c^{\mathsf T}JQc}{|c|^2}\right)
   =\big(\cos(2\chi-\phi_0),\,\sin(2\chi-\phi_0)\big)
 \tag{H235.9}
\]
reads the matter axis relative to the shape eigenline. The pair
requires anisotropy and a nonzero matter coefficient. Without
division, replacing \(Q\) by \(S_g-\cosh r\,I\) gives smooth
numerators vanishing at isotropy. The doubled angle descends
because the shape principal eigenvector is a line.

For H234's scalar single-valued quantization, let \(b=(b_1,b_2)\)
denote its fixed Maxwell oscillator annihilators. The relative
analyzers \(d\Gamma(Q)=b^\dagger Qb\) and
\(d\Gamma(JQ)=b^\dagger JQb\) commute with the combined rotation
constraint and preserve each total-number \(N\) sector. On fixed
\(N\) their norms are at most \(N\). They may be used on regions
with \(r>0\) or as measurable bounded sector operators by a harmless
value at \(r=0\). Their readout at a specified area clock uses the
same propagator prescription (H235.4).

An explicit permitted signal is already present at \(N=2\). At a
principal angle \(\phi_0/2\) choose \(n\) along its principal line
and \(m=Jn\). The normalized states with two quanta in the direction
\((n\pm m)/\sqrt2\) are eigenstates of \(d\Gamma(JQ)\) with eigenvalues
\(\pm2\), and both give mean zero for \(d\Gamma(Q)\). Changing signs
of \(n,m\) changes neither state. Multiplying these fiber states by a
normalized smooth radial envelope supported at \(r>0\) gives
equivariant geometry/matter data satisfying the residual constraint.
This separates opposite relative \(45^\circ\) axes in the same
even sector. It does not require adiabatic transport.

A half-turn spatial translation fixes all helical metric tensors and
sends the matter vector and momentum to their negatives. Thus every
physical invariant state has even matter parity; the isolated
first-excited marked harmonic of H226 has zero group average here.
Moreover H233's helical gradient has
\(J^{\mathsf T}S_g^{-1}J=S_g\), so the matter kinetic and spring
matrices both involve \(S_g\). H226 used \(S_g\) and \(S_g^{-1}\)
for its externally driven homogeneous oscillator. The spatial
holonomy (H235.1) and the even relative detector (H235.9) do not
import that oscillator's driven doublet curvature into the helical
constraint.

The loop is intrinsic to the *admitted*, oriented, marked spatial
circle in this helical sector. It is independent of the origin on
that circle. The calculation supplies no physical rod, external
orientation apparatus, full inhomogeneous field quantization, or
experimental determination of the clock and detector.

[Sources and exact verification](SOURCE_MAP.md)
