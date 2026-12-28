# QG-H197 — The first oriented electric-axis rate resolves a homogeneous shear circle

10 December 2026. H193 exhibits a full circle of exactly constrained
homogeneous Einstein–Maxwell momenta that agree on the initial metric,
electric flux, scalar normal rates and spin loop. Its Maxwell scalar
rate distinguishes some members. This note determines exactly what
that scalar history cannot see, and supplies a conditional pair of
**first normal jets** that reconstructs the remaining marked shear
angle. This is a classical inverse calculation within H170's admitted
homogeneous sector. The electric-axis rate is a geometric field
reading; no operational detector or native cut-to-metric map is
constructed.

## 1. The exact source-bearing circle

Keep H193.7 in the fixed marked transverse basis and orientation:
\[
 A=1,\quad G=I,\quad \kappa=e^2=1,\quad \Pi=3,\quad a=0,
 \quad \pi=(\sqrt{11/2},0)^{\mathsf T},\quad
 P_\theta=I+\tfrac14(\cos\theta\,K+\sin\theta\,L),
                                                        \tag{H197.1}
\]
where \(K=\operatorname{diag}(1,-1)\) and
\(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
Every \(\theta\in\mathbb R/2\pi\mathbb Z\) is exactly constrained.
The seed has \(\rho=\sqrt{\det G}=1\),
\(n\log\rho=-6\), \(n\log A=2\) and
\[
 V_n=G^{-1}nG=-6I+\cos\theta\,K+\sin\theta\,L.
                                                        \tag{H197.2}
\]
The normal \(n_\rho\) chosen as the future-directed unit vector
parallel to the timelike \(\nabla\rho\) agrees with \(n\) at the
homogeneous seed. Local ODE development preserves homogeneity and
the purely electric flux sector.

Let \(S_F=F_{\mu\nu}F^{\mu\nu}\). The nonzero scalar and its
first normal logarithmic rate are
\[
 S_F=-\frac{2e^4\pi^{\mathsf T}G\pi}{A\rho^2},\qquad
 \boxed{\quad q:=
 \left.\frac{n_\rho S_F}{S_F}\right|_{\rho=1}
       =4+\cos\theta .\quad}                          \tag{H197.3}
\]
This is H193.8, retained here for a complete two-channel inverse.

## 2. H197-T1: a scalar-history reflection obstruction

Let \(R=\operatorname{diag}(1,-1)\) act by constant re-marking of
the transverse coordinates. It fixes \(A,G,\Pi,\pi,a\) in
(H197.1) and sends \(P_\theta\mapsto P_{-\theta}\).
The H170 Einstein–Maxwell equations are covariant under that
constant transformation. Uniqueness of the local homogeneous ODE
development therefore gives two solutions related by this
transverse reflection. Consequently
\[
 \boxed{\quad S_F^{(\theta)}(\tau)
       =S_F^{(-\theta)}(\tau),\qquad
 \rho^{(\theta)}(\tau)=\rho^{(-\theta)}(\tau)
 \quad}                                                   \tag{H197.4}
\]
in the same homogeneous time gauge on their common local interval.
Since \(n_\rho\rho=-6\) at the seed, \(\rho\) can also parametrize
both histories intrinsically nearby. Any jet or
history of these reflection-even scalar readings has the same
values for \(\theta,-\theta\). The same holds for their
orientation-even covariant scalar contractions. The conclusion
does not cover oriented pseudoscalars constructed from derivatives,
which can distinguish the pair. With the marked transverse
orientation held fixed, the two canonical momenta are distinct
unless \(\sin\theta=0\).

This is stronger than the elementary fact that the first rate
(H197.3) gives only \(\cos\theta\): taking more derivatives of the
**same reflection-even scalar history** cannot recover its missing
sign. The zero-jet electric flux and metric agree for the whole
circle.

## 3. H197-T2: a first-jet oriented-axis inverse

On a homogeneous solution where the electric field is nonzero, let
\[
 w=G^{-1}F(n_\rho,\cdot),\qquad
 e=\frac{w}{\sqrt{G(w,w)}},\qquad
 b=G(J_Ge,\nabla_{n_\rho}e).                         \tag{H197.5}
\]
The metric dual \(w\) and unit vector \(e\) are transverse; \(J_G\)
is the positive quarter-turn for the *marked* transverse
orientation. Thus \(b\) is invariant under constant orientation-preserving
re-markings of the transverse Killing basis, Maxwell gauge changes, and
reparametrization of the homogeneous slice normal preserving its
unit future orientation. Under transverse reflection its sign
reverses, as it should.

In the purely electric homogeneous sector H184.1 gives
\(w=e^2\pi/(\sqrt A\rho)\), a fixed coordinate direction times a
positive scalar. The transverse Levi-Civita connection obeys
\(\Gamma^a_{ib}=\frac12(G^{-1}\partial_iG)^a{}_b\).
Taking the derivative of the unit normalization removes its
longitudinal component, leaving
\[
 \boxed{\quad b=\tfrac12G(J_Ge,V_n e),\qquad
            b\big|_{\rho=1}=\tfrac12\sin\theta .\quad}
                                                        \tag{H197.6}
\]
The source-derived axis is \(e=(1,0)\) at the seed. Thus one scalar
rate and one oriented electric-axis rate yield
\[
 \boxed{\quad (q-4,2b)=(\cos\theta,\sin\theta),\qquad
      (q-4)^2+4b^2=1,\qquad
      \theta=\operatorname{atan2}(2b,q-4)\pmod{2\pi}.\quad}
                                                        \tag{H197.7}
\]
These are **two first normal jets** in the declared protocol.
No zero-jet reading in (H197.1) separates the circle. The
scalar history alone never resolves \(\theta\leftrightarrow-\theta\);
the oriented-axis jet supplies the missing sign. The axis rate alone
has its separate \(\theta\leftrightarrow\pi-\theta\)
ambiguity. This is a conditional minimality statement for these
readings, not for all possible probes.

For two compatible exact data pairs \((q_1,b_1),(q_2,b_2)\) on
the unit circle, let
\(d=\sqrt{(q_1-q_2)^2+4(b_1-b_2)^2}\). Their shortest angular
distance satisfies
\[
 \boxed{\quad
  d=2\sin(\operatorname{dist}_{S^1}(\theta_1,\theta_2)/2).
 \quad}                                                   \tag{H197.8}
\]
This uniform chord control has no singular \(1/|\sin\theta|\)
or \(1/|\cos\theta|\) of the separate scalar or axis inversions.
It does not remove error in the physical calibration of
\(n_\rho,J_G\) or the electric axis.

In this homogeneous purely electric sector choose conformal time
\(d\tau=N\,dt/\sqrt A\) and
\(u=(\tau-x)/\sqrt2,\ v=(\tau+x)/\sqrt2\).
The null Maxwell polarizations
\(a_u=a_v=a_\tau/\sqrt2\) are the **same** covector at
each event. Merely reading both instantaneous null axes does not
give two independent directions; their oriented normal variation
and scalar magnitude supply the complementary data in (H197.7).

The exact inverse is for the one-parameter H193.7 circle, not an
unrestricted reconstruction of \(G,P\) or full four-dimensional
Dirac observables. It retains the marked orientation and admitted
Einstein–Maxwell action. Quantum constraints, a native information
source law and an operational polarization measurement remain open.
[Sources and exact checks](SOURCE_MAP.md).
