# QG-H199 — A mixed cut interaction with an exact local electrovac development

H198 excludes nonzero selected spin for H195's separable two-column
evolution. Here the two components, Gram probe, physical null lines
and both incoming cut traces are retained. A mixed evolution for the
cut matrix, together with an incoming Maxwell calibration, yields an
analytic Einstein–Maxwell patch with nonzero signed spin. At the corner
the area equation imposes a sharp, attainable lower bound on the mixed
correction. The feedback is a frame lift of classical reduced
Einstein–Maxwell dynamics. Its projection imposes no additional bulk
metric equation. R36 supplies the incident seed. Deriving the feedback
from R36 remains an independent problem.

## 1. Incoming native source and Maxwell calibration

Use H195's oriented characteristic channel basis, with positive
quarter-turn \(J_{21}=1\). The base coordinates \(u,v\) are the
dimensionless characteristic labels of the native leading equation,
marked as physical null coordinates. Fix \(0<|a|,|b|<1/2\) and set
\[
 \sigma=a\sin u,\qquad \tau=b\sin v,\qquad
 C_0(u,v)=\begin{pmatrix}1+\sigma&\tau\\0&1+\tau\end{pmatrix}.
                                                               \tag{H199.1}
\]
The columns depend on \(u,v\) separately, so (H199.1) is an exact
constant-plus-unit-mode solution of the one-dimensional R36 leading
flow. Its determinant is positive. The interacting cut matrix obeys
\(C(u,0)=C_0(u,0)\) and \(C(0,v)=C_0(0,v)\). At all events the
directional probe reads \(G=C^{\mathsf T}C\).

Use H170's block metric \(g=-2e^{-M}du\,dv+G_{ab}dX^a dX^b\) and
write \(\beta=\sqrt{\kappa/e^2}\,\alpha\) for the normalized transverse
Maxwell potential. Thus \(F=d(\alpha_a dX^a)\) is the physical field,
and \(R_{\mu\nu}=T_{\mu\nu}[d(\beta_a dX^a)]\). In the incident native
orthonormal component frame set \(e_1=(1,0)^T,e_2=(0,1)^T\). Choose two
real constants \(p,q\), fix \(\beta(0,0)=0\), and set
\[
 f(u,0)=\beta_u(u,0)=p\,\sigma' C_0(u,0)^{\mathsf T}e_1,\qquad
 k(0,v)=\beta_v(0,v)=q\,\tau' C_0(0,v)^{\mathsf T}e_2 .
                                                               \tag{H199.2}
\]
These axis data give the potential by integration. They specify both
polarizations using the source increments and an added calibration.
In physical units the incident strengths include the factor
\(1/\sqrt{\kappa/e^2}\). Every real pair \(p,q\) defines a local
evolution. Both incident null stresses are positive near the corner
when both constants are nonzero.

## 2. Evolution directly on cut readings

For an invertible \(C\) of positive determinant put
\[
 \rho=\det C,\quad \ell=\log\rho,\quad
 U=C_u^{\mathsf T}C+C^{\mathsf T}C_u,\quad
 V=C_v^{\mathsf T}C+C^{\mathsf T}C_v,\quad S=\rho G^{-1}.
\]
Here \(U,V\) denote the first derivatives of \(G\), and \(f=\beta_u\),
\(k=\beta_v\). Form the following function of the readings and their
first derivatives:
\[
 W=-(fk^{\mathsf T}+kf^{\mathsf T}-(f^{\mathsf T}G^{-1}k)G)
    -\tfrac12(\ell_u V+\ell_v U)
    +\tfrac12(UG^{-1}V+VG^{-1}U).
\]
The added mixed cut and Maxwell equations are
\[
 \boxed{\quad
 C_{uv}=\tfrac12 C^{-\mathsf T}
      (W-C_u^{\mathsf T}C_v-C_v^{\mathsf T}C_u),\qquad
 \beta_{uv}=-\tfrac12 S^{-1}(S_u k+S_v f).\quad}              \tag{H199.3}
\]
The unknowns on the right are \(C,\beta\) and their first jets alone.
Both \(G\) and the Maxwell source inside the patch are computed from
the incident data. Differentiating \(G=C^{\mathsf T}C\) gives
\(G_{uv}=W\), precisely the transverse Einstein equation in H155.4
with normalized Maxwell strength one. The second equation equals
\(\partial_u(Sk)+\partial_v(Sf)=0\).

Write \(D=W-C_u^{\mathsf T}C_v-C_v^{\mathsf T}C_u\).
Any \(X=C_{uv}\) giving the same Gram acceleration obeys
\(C^{\mathsf T}X+X^{\mathsf T}C=D\), or
\[
 X C^{-1}+(X C^{-1})^{\mathsf T}=C^{-\mathsf T}D C^{-1}.
\]
Equation (H199.3) chooses symmetric relative acceleration
\(X C^{-1}\). Every other choice adds a skew matrix to it. Orthogonality
of symmetric and skew matrices in the Frobenius product proves unique
minimization of \(\|X C^{-1}\|_F\) at each fixed first jet.
This specifies the extra native frame evolution. At \(C=I\) the
ordinary Frobenius norm agrees with the relative one. These two
minimizations fix different questions from choosing a fundamental
interaction law.

## 3. Incoming constraints and exact analytic development

Set \(M(0,0)=0\). On either incoming axis denote its varying sine
profile by \(s\) (equal to \(\sigma\) or \(\tau\)), put \(r=1+s\),
and take \((d,h)=(p,0)\) on the \(u\)-axis or \((q,1/2)\) on the
\(v\)-axis. The required incident value is the source functional
\[
 M=-\log\!\big(s'/s'(0)\big)-h\log r
             -\tfrac12 d^2(r^2-1).                             \tag{H199.4}
\]
Near the corner \(r>0\) and \(s'/s'(0)>0\), so the expansions
\(\ell_i=s'/r\) are nonzero on the chosen arcs. For the varying null
coordinate \(i\), \(\tfrac14\operatorname{tr}[(G^{-1}G_i)^2]
=(1+h)(s'/r)^2\). The incident Maxwell norm is \(d^2(s')^2\)
since \(C G^{-1}C^{\mathsf T}=I\). Substitution gives
\[
 -\ell_{ii}-M_i\ell_i-\tfrac14\operatorname{tr}[(G^{-1}G_i)^2]
       =d^2(s')^2 .
\]
Both full incoming arcs thus satisfy the null Einstein constraints.

Equation (H199.3) has analytic right sides near the seed
\(C(0,0)=I\). Write it as \(Y_{uv}=\Phi(Y,Y_u,Y_v)\) for
\(Y=(C,\beta)\). If \(Y(u,0)=A(u),Y(0,v)=B(v)\), simultaneous
integration of \(\Phi(Y,P,Q)\) gives the fixed-point map
\[
 \left(A+B-A(0)+\int_0^u\!\int_0^v\Phi,\quad
 A'+\int_0^v\Phi(u,v'),\quad B'+\int_0^u\Phi(u',v)\right).
\]
The double integral uses the rectangle from the origin to \((u,v)\).
Use the uniform norm on bounded holomorphic triples on a small complex
bidisk. Take a closed ball about the free extensions
\((A+B-A(0),A',B')\) whose pointwise range lies in a compact subset of
the analytic domain of \(\Phi\). The integral correction and its
Lipschitz constant are \(O(d_0)\) for bidisk radius \(d_0\), since
\(\Phi\) and its first derivatives are bounded there. A small enough
bidisk gives a contraction into the ball. Its fixed point has
\(P=Y_u,Q=Y_v\). Reality and positivity of \(\det C\) hold on a
sufficiently small real neighborhood by uniqueness and continuity.
This constructs a unique analytic germ from the incident native cuts
and polarizations in the chosen frame.

Taking the trace of \(G_{uv}=W\) with \(G^{-1}\) gives
\(\rho_{uv}=0\). Integrating the incoming traces yields
\[
 \boxed{\quad\det C=1+\sigma+\tau,\qquad
               \det C_0-\det C=\sigma\tau.\quad}               \tag{H199.5}
\]
The remaining mixed base equation fixes
\[
 M_{uv}=-\ell_u\ell_v+
       \tfrac14\operatorname{tr}(G^{-1}U G^{-1}V).
\]
Double integration with (H199.4) determines \(M\). The mixed Maxwell
stress vanishes. The metric and field ansatz make the base–fiber
Einstein components vanish identically. The only remaining Einstein
residuals are \(E_{uu}\) and \(E_{vv}\), where \(E=R-T\) has zero
trace. The Maxwell equations and contracted Bianchi identity give
\(\nabla^\mu E_{\mu\nu}=0\). In coordinates this gives
\(\partial_v(\rho E_{uu})=0\) and \(\partial_u(\rho E_{vv})=0\).
The axial constraints set both residuals to zero, proving the full
local source-free Einstein–Maxwell equations.

In particular, uniqueness of the same characteristic system for
\((G,\beta)\) implies that the projected bulk geometry equals the
ordinary reduced Einstein–Maxwell development of these incoming Gram
and Maxwell traces. The added evolution fixes the undetermined
rotation of the cut frame while the geometry evolves. This constructs
a conditional interface from source data, with no independent bulk
selection beyond the imported equations.

## 4. Sharp interaction cost and marked spin

At the corner \(G=I\). The cut \(u\)-derivative has only the first
column \((a,0)^T\). The \(v\)-derivative has only the second column
\((b,b)^T\). For any matrix field with these first jets the determinant
product rule gives
\[
 \rho_{uv}=ab+\operatorname{tr}C_{uv}.
\]
The electrovac area equation sets this expression to zero.
Consequently \(\|C_{uv}\|_F\ge |ab|/\sqrt2\), with equality precisely
when \(C_{uv}=-ab I/2\). This bound uses only the incident first jets
and the electrovac area equation. Write
\(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
The full (H199.3) gives
\[
 C_{uv}(0,0)=-\tfrac{ab}{2}
           [I+(\tfrac12+pq)L].
\]
Thus a real polarization calibration with \(pq=-1/2\) attains the
absolute area bound while satisfying all the other Einstein–Maxwell
equations. The opposite sign of the two normalized incident strengths
is part of this choice. For example \(p=1,q=-1/2\) works.
The correction \(C-C_0\) vanishes along each entire axis and starts
at order \(uv\). Isotropy of the mixed acceleration for this calibration
is a corner statement.

The first Gram derivatives are
\[
 G_u=2a\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
 G_v=b\begin{pmatrix}0&1\\1&2\end{pmatrix}.
\]
H148's curvature convention gives
\[
 -\tfrac14[G_u,G_v]=\tfrac{ab}{2}J,\qquad
 \boxed{\quad (d\omega)_{uv}(0,0)=ab/2.\quad}                  \tag{H199.6}
\]
Continuity keeps the signed curvature nonzero on an open neighborhood,
including interior interaction points. The corner null curvatures are
\(R_{uu}=p^2a^2\), \(R_{vv}=q^2b^2\). The incoming shears already
determine the corner spin. Maxwell feedback enables an electrovac
development of these incident data. Attribution of that corner spin
to Maxwell polarization or to a quantum operator would require
different evidence.

H198 applies to the unmodified separable evolution \(C_{uv}=0\) with
its characteristic columns. Here the extra input is the physical null
identification, the Einstein–Maxwell law lifted to cut variables, the
relative-frame convention and the Maxwell calibration (H199.2).
A predictive derivation from R36 needs an independent mixed readout
law and source polarization rule that fix or test those choices.
Finite native lattice dynamics, global continuation and quantum
constraints remain open.

[Source map and verification](SOURCE_MAP.md)
