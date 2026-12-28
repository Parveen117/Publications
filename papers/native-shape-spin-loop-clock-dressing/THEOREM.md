# QG-H192 — A geometric spin loop needs null-clock dressing

10 December 2026. H187 and H189 supply a classical spin connection on
marked transverse shape space. H186 separately supplies a unitary
null-clock quantum evolution in a homogeneous electric-flux sector.
Here an exact shared-sector test makes their relationship precise. A
family of cusp-loop phases gives a bounded unitary multiplication
operator, but it does **not** preserve the null-clock constraint or
commute with shape evolution. Propagating its action from a selected
clock slice gives an exact relational operator on H186's solution
space. This construction requires the admitted homogeneous
Einstein–Maxwell reduction and a chosen loop/clock slice; it is not a
field-theory Dirac observable or an experimental spin detector.

## 1. A fixed-flux shape cylinder and its loop phase

Distinguish H186's null coordinates \(u,v_N\) from the positive
shape height \(q\). Write H187's shape coordinate as
\(z=\chi+iq\), with metric and volume form
\[
 ds^2_{\rm sh}=\frac{d\chi^2+dq^2}{q^2},\qquad
 d\mu=\frac{d\chi\,dq}{q^2},\quad q>0.                 \tag{H192.1}
\]
Choose the nonzero signed electric-flux components
\(\pi=(p,0)^{\mathsf T}\), \(p\ne0\). H184's joint congruence
transformation shows that the subgroup preserving this fixed flux
contains \(T:z\mapsto z+1\), represented by
\(R_T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\):
\(R_T^{-1}\pi=\pi\) and \(\pi^{\mathsf T}S(z)\pi=p^2/q\).
The orientation-preserving stabilizer of \(\pi\) in
\(SL(2,\mathbb Z)\) is exactly \(\langle T\rangle\), since its
first column must be \((1,0)^{\mathsf T}\). Thus the optional
fixed-flux quotient here is the complete hyperbolic cylinder
\[
 X=\mathbb H^2/\langle T\rangle,
 \qquad \chi\in\mathbb R/\mathbb Z.                       \tag{H192.2}
\]
This quotient is a choice within the marked reduced model, not a
claim that the full modular group acts at a frozen nonzero \(\pi\).

H189's connection \(\omega=d\chi/(2q)\) has trivial frame
transition for \(T\). Its oriented horizontal loop at any \(q\)
therefore has vector phase
\[
 W(q)=\exp\!\left(-\frac{i}{2q}\right).              \tag{H192.3}
\]
Treating this specified **configuration-space** loop phase as a
quantum shape function defines a bounded unitary multiplication
operator \(M_W f=Wf\) on
\(\mathscr H_X=L^2(X,d\mu)\). No spin degree of freedom or
universal loop-measurement rule is inferred from this choice.
The quotient is used to give this loop a global geometric meaning;
the local commutator below also holds on the marked \(\mathbb H^2\)
test domain before any quotient.

## 2. H192-T1: the static loop phase fails the constraint test

On the chosen flux sector H186's ordered constraint and fixed-null-
momentum generators descend to \(X\):
\[
 \mathcal C_\pi=4\partial_u\partial_{v_N}+B_X(u),
 \quad B_X(u)=-\frac43\Delta_X+
       \frac{2e^2p^2}{3\kappa\hbar^2}\frac{e^{2u/3}}q,
 \quad \Delta_X=q^2(\partial_\chi^2+\partial_q^2),
 \quad i\partial_u\phi_k=\lambda_k B_X(u)\phi_k,
 \quad \lambda_k=-\frac1{4k}\quad(k\ne0).              \tag{H192.4}
\]
These operators have a common positive closed form domain
\(H^1(X)\cap D(q^{-1/2})\). In particular, the one-dimensional
Hardy inequality in \(q\), integrated over \(\chi\), gives
\(-\Delta_X\ge1/4\) and \(B_X(u)\ge1/3\) on compactly supported
smooth functions and hence as forms. The form norms on a compact
\(u\)-interval are uniformly equivalent; the same common-form
evolution argument as H186 yields two-parameter unitaries
\(U_{k,X}(u,s)\). This is a selected quotient counterpart of H186,
not a new self-adjoint extension chosen at the cusp.

On \(C_c^\infty(X)\), direct differentiation gives the exact
nonvanishing commutator
\[
 \boxed{\quad[B_X(u),M_W]f
   =W(q)\left[-\frac{4i}{3}\partial_q f
       +\left(\frac{4i}{3q}+\frac1{3q^2}\right)f\right].\quad}
                                                               \tag{H192.5}
\]
The electric potential is multiplication and drops out; the
shape kinetic term causes the residual. For example choose a smooth
bump constant near \(q=1\). At that point the residual is
\(W(1)(4i+1)f/3\ne0\). Since \(M_W\) is independent of both null
coordinates,
\([\mathcal C_\pi,M_W]=[B_X(u),M_W]\ne0\) on a
 smooth compact common test domain. A static cusp phase cannot be
 applied pointwise to *every* solution of this \(X\) constraint and
 still solve it.
Here the propagator and packets are the separately constructed
\(X\) counterparts of H186's marked-space ones: a periodic lift
from \(X\) has infinite \(L^2(\mathbb H^2)\) norm and is not a
subspace of the original marked Hilbert space.

Even form-domain invariance of the raw multiplier is unavailable.
For a real cutoff \(\eta\) equal to one near \(q=0\), the
\(\chi\)-independent \(f(q)=\eta(q)q^{3/2}\) lies in
\(H^1(X)\cap D(q^{-1/2})\); near zero its kinetic and electric
form integrands behave as \(q\) and \(q^0\), respectively.
But \(|\partial_q(Wf)|^2\) contains the nonintegrable
\(q^{-1}/4\) term from \(|W' f|^2\). The compactly supported
calculation H192.5 is valid, and the solution-space construction
below uses only \(M_W\)'s Hilbert-space boundedness.

This also gives a direct nonstationary state. Let
\(g\in C_c^\infty((1,2);\mathbb R)\) be nonzero and
\(f(\chi,q)=e^{iaq}g(q)\), \(a\ne0\), normalized if desired.
It is periodic in \(\chi\) and lies in the operator domain. An
integration by parts, with inner product conjugate-linear in the
first entry, yields
\[
 \boxed{\quad
 \langle f,[B_X(s),M_W]f\rangle
   =\frac{4a}{3}\int_1^2
       \frac{W(q)|g(q)|^2}{q^2}\,dq\ne0.\quad}       \tag{H192.6}
\]
For this support \(\operatorname{Re}W(q)>0\). The initial
null-clock derivative of the static phase expectation is
\(i\lambda_k\langle f,[B_X(s),M_W]f\rangle\), so it is nonzero
for every fixed \(k\ne0\). This failure is independent of the
nonzero flux magnitude, though that flux is essential to the
selected clock sector and potential.

## 3. H192-T2: a relational solution-space operator

Fix a reference null-clock value \(s\). For every \(k\ne0\),
define the **clock-dressed** family of bounded operators
\[
 \boxed{\quad
 \mathcal W_{k;s}(u)
   =U_{k,X}(u,s)M_WU_{k,X}(s,u).\quad}              \tag{H192.7}
\]
Every \(\mathcal W_{k;s}(u)\) is unitary and strongly continuous in
\(u\), and \(\mathcal W_{k;s}(s)=M_W\). If
\(\phi_k(u)=U_{k,X}(u,s)f_k\) is a solution, then
\[
 (\mathcal W_s\phi)_k(u)
  :=\mathcal W_{k;s}(u)\phi_k(u)
  =U_{k,X}(u,s)M_W f_k                            \tag{H192.8}
\]
is another solution of the **same** flux and null-momentum
constraint, with the same norm. Equation H192.8 proves the
solution-space intertwining directly without requiring global
domain preservation by the raw multiplier \(M_W\). Its expectation
is constant along this selected flow:
\[
 \langle\phi_k(u),\mathcal W_{k;s}(u)\phi_k(u)\rangle
       =\langle f_k,M_W f_k\rangle .                 \tag{H192.9}
\]
It extends fiberwise to negative-\(k\) packets in the separate
\(X\) counterpart of H186 and is
unitary both in the unweighted direct-integral norm and in the
positive null-flux norm \(4\int_{k<0}|k|\|f_k\|^2dk\).
This is a precise **relational completion** of the chosen
configuration-space phase in one homogeneous sector: it depends on
the reference clock slice and the selected H186 propagator. It
does not make the undressed phase conserved, and it does not
construct the spin holonomy of an inhomogeneous sourced spacetime
loop.

The full modular re-marking would jointly move a nonzero flux by
H184.8, and H189's central \(-I\) and frame transition require a
specified vector representation. Neither full modular invariance
nor a preferred physical loop follows from the cylinder result.
The native cut-to-action law, coupled spatial quantum constraints,
and detector comparison remain open.

[Sources and exact verification](SOURCE_MAP.md).
