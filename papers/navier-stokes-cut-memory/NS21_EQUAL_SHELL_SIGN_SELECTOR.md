# NS-21 — Equal-shell angle and polarization select the source sign

9 December 2026. NS-11's negative/positive pair can be promoted
to an exact family. The wavevector angle determines whether a
lower generated shell exists; the relative normal polarization
selects which of the low/high outputs survives. This is an
initial source-derivative statement for globally smooth
two-dimensional/advected-scalar flows, not a singularity claim.

## 1. The two-wave family and its complete nonlinear driver

Take noncollinear p,q in Z² with |p|²=|q|²=K²>0.
Embed them in Z³ with zero third component. Write
d=det(p,q)≠0, c=p·q, J(a,b)=(-b,a),
P=2*pi*p·x, Q=2*pi*q·x. For real alpha,beta let

\[
 u_0^{\alpha,\beta}
 =(Jp+\alpha e_3)\cos P+(Jq+\beta e_3)\cos Q.
                                                        \tag{1}
\]

Every mode is divergence free and lies on one Fourier shell;
therefore M(0)=0 by NS-11. The horizontal velocity is
v_h=J grad psi for psi=(sin P+sin Q)/(2*pi).
Its scalar 2D vorticity is -4*pi²*K²*psi, so the horizontal
Leray-projected nonlinearity vanishes. The remaining vertical
nonlinear field is already divergence free. Direct
product-to-sum algebra gives the **complete** driver

\[
 \boxed{B_0=-\pi d\left[
     (\beta-\alpha)\sin(P+Q)
    +(\beta+\alpha)\sin(Q-P)\right]e_3.}       \tag{2}
\]

Indeed Jp·q=d and Jq·p=-d. The two output wavevectors
p+q and q-p are distinct and nonzero because p,q are
noncollinear. Their squared radii are 2K²+2c and
2K²-2c, respectively.

## 2. NS21-T1 — exact angle/polarization sign law

Each output in (2) has L2 norm squared equal to half the
square of its displayed amplitude. NS-11 (2) consequently
becomes

\[
 \boxed{M'(0)=2\pi^4d^2
  \left[(K^2+2c)(\beta-\alpha)^2
       +(K^2-2c)(\beta+\alpha)^2\right].}     \tag{3}
\]

Viscosity does not enter this first derivative because all
initial modes are on the same shell and M(0)=0.

If |c|<K²/2, both weights in (3) are positive. For a
sufficiently obtuse pair, c<-K²/2, choose
beta=-alpha≠0: only the lower p+q output survives and
M'(0)=8*pi^4*d²*alpha²*(K²+2c)<0.
Choose beta=+alpha instead: only the higher q-p output
survives and M'(0)=8*pi^4*d²*alpha²*(K²-2c)>0.
For c>K²/2 the roles reverse. This is a geometric
threshold at |cos(angle(p,q))|=1/2 in the continuum
description; the integer lattice need not realize the
threshold exactly. The statement concerns only the
given two-wave polarization family.

With beta=±alpha the two data have the same wavevector
support, same horizontal velocity, same initial energy
K²+alpha², enstrophy and viscous dissipation
(the latter two are fixed by their common shell), zero
integrated helicity, and zero initial M. Their source
derivatives can nevertheless have opposite signs. In
particular p=(1,2), q=(-2,-1), alpha=1 give
K²=5, c=-4, d=3 and reproduce NS-11's
-216*pi^4 versus +936*pi^4 pair.

## 3. Exact global evolution of this family

The horizontal field is a one-shell 2D Euler steady field
and evolves under viscosity by a scalar heat factor:
v_h(t)=exp(-4*pi²*nu*K²*t)*v_h(0).
The third component is a passive scalar under this smooth
globally bounded horizontal flow, with periodic diffusion.
Standard linear advection-diffusion estimates keep it
smooth on every finite interval. Thus every datum (1)
produces a global smooth 3D Navier–Stokes solution
independent of x_3.

The sign selection in (3) proves that signed source
acceleration does not distinguish singular from globally
smooth flow. It does show exactly which relation the
scalar zero reading loses: the output radius selected by
the normal polarization after Leray projection. A
universal source estimate must handle all such signed
channels and their coupled rank-three analogues.

| Claim | Status |
| --- | --- |
| Complete driver (2) and sign law (3) | Written two-wave Leray and Fourier-shell derivation |
| Opposite signs with matched initial scalars | Exact substitution at c<-K²/2 |
| Global smoothness of family (1) | 2D horizontal heat plus linear passive scalar |
| Rank-three all-data bound or admissible blowup | Open |
