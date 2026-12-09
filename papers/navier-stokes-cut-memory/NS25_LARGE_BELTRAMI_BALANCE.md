# NS-25 — A large three-dimensional zero-driver class with stable perturbations

9 December 2026. NS-20 identifies the complete projected
nonlinear driver, rather than a zero scalar stretching reading.
A fully three-dimensional Beltrami field has zero driver and
an exact heat-decaying evolution at *arbitrarily large*
amplitude. Here a written enstrophy bootstrap also gives a
small, nontrivial perturbation neighborhood around every
such large base flow. This is a classical structured-data
regularity mechanism, not a new all-data theorem.

## 1. A rank-three exact balance

On the unit three-torus write X_j=2*pi*x_j and define

\[
 U_B=(\sin X_3+\cos X_2,\
      \sin X_1+\cos X_3,\
      \sin X_2+\cos X_1).                       \tag{1}
\]

Direct differentiation gives div U_B=0,
curl U_B=2*pi*U_B, -Delta U_B=4*pi²*U_B,
and ||U_B||_2²=3. Its wavevector support spans three
independent directions. Because
(v·grad)v=(curl v)×v+grad(|v|²/2),

\[
 B(U_B,U_B)=\mathbb P[(\operatorname{curl}U_B)
                       \times U_B]=0.          \tag{2}
\]

For every real amplitude A, with lambda=4*pi², the exact
unforced solution is therefore

\[
 b_A(x,t)=A e^{-\nu\lambda t}U_B(x).
                                                        \tag{3}
\]

Its kinetic energy 3A² can be arbitrarily large, although
its complete nonlinear driver remains zero. This is a
fully three-dimensional *structured* balance, not a
statement that arbitrary large data are regular.

## 2. NS25-T1 — a quantified perturbation neighborhood

Take any smooth mean-zero divergence-free perturbation v_0,
and solve with initial datum u_0=A U_B+v_0. Write
u=b_A+v. The exact perturbation equation is

\[
 \partial_t v-\nu\Delta v
 +B(b_A,v)+B(v,b_A)+B(v,v)=0,\qquad v(0)=v_0.
                                                        \tag{4}
\]

Let W_v=||grad v||_2²/2, V_v=||Delta v||_2².
Integration by parts, divergence-free transport, Bernstein
for the smooth fixed base, and mean-zero Poincare for v
give an absolute constant c_1 such that

\[
 \left|\langle-\Delta v,
       B(b_A,v)+B(v,b_A)\rangle\right|
 \le a_A(t)W_v,\quad
 a_A(t)=c_1|A|e^{-\nu\lambda t}
                      \|U_B\|_{W^{2,\infty}}.
                                                        \tag{5}
\]

For clarity, the b_A·grad v term loses only grad b_A
after integrating the leading transport derivative; in
v·grad b_A, a derivative lands on v or on b_A.
The latter is bounded using
||v||_2<=(2*pi)^(-1)||grad v||_2.

The remaining self-source obeys the standard 3D
Sobolev/Young estimate, for another absolute c_0,

\[
 \begin{split}
 |\langle-\Delta v,B(v,v)\rangle|
 &\le c_0' W_v^{3/4}V_v^{3/4}\\
 &\le\tfrac{\nu}{4}V_v+c_0\nu^{-3}W_v^3.
 \end{split}                                           \tag{6}
\]

The first line uses ||v||_6<=C||grad v||_2 and
||grad v||_3<=C||grad v||_2^(1/2)
||Delta v||_2^(1/2). Thus

\[
 W_v'+\tfrac{3\nu}{4}V_v
 \le a_A(t)W_v+c_0\nu^{-3}W_v^3.
                                                        \tag{7}
\]

Poincare at the first nonzero torus eigenvalue lambda
gives V_v>=2*lambda*W_v. Set

\[
 R_\nu=\nu^2\sqrt{\frac{3\lambda}{4c_0}},
 \qquad I_A=\int_0^\infty a_A(t)dt
      =\frac{c_1|A|\|U_B\|_{W^{2,\infty}}}
                   {\nu\lambda}.              \tag{8}
\]

While W_v<=R_nu, (7) implies
W_v'<=(a_A(t)-3*nu*lambda/4)W_v.
Therefore the explicit sufficient condition

\[
 \boxed{W_v(0)e^{I_A}<R_\nu}                   \tag{9}
\]

bootstraps W_v<R_nu at every finite time. Standard H1
continuation then makes the perturbed smooth solution
global. The perturbation need not obey a planar symmetry
or another Beltrami constraint. For each arbitrarily large
A there is a nonempty, though potentially exponentially
small, H1 neighborhood satisfying (9).
For example, `v_0=epsilon*(1,-1,0)*cos[2*pi*(x_1+x_2+x_3)]`
is divergence free and is not confined to any one of the base
wavevector planes. Any sufficiently small nonzero `epsilon`
satisfies (9) for a fixed chosen `A`.

## 3. Interpretation and limits

The exact base is a zero of the **projected nonlinear driver**,
a stronger condition than zero instantaneous M. NS-18's
active zero shows why that distinction is essential.
The perturbation theorem establishes a large-amplitude
fully 3D positive calibration beyond the small-full-
critical-norm class of NS-12; it depends on proximity
to a special decaying field. The bootstrap is a standard
energy method and does not settle the behavior of generic
large data, the NS-23 high-pass source gate, or any Clay
alternative.

For prior structured-data and stability context, see
[Lei, Lin and Zhou, *Structure of Helicity and Global Solutions
of Incompressible Navier-Stokes Equation*](https://arxiv.org/abs/1505.00142)
and [Burczak and Zajączkowski, *Quantitative robustness of
regularity for 3D Navier-Stokes system in homogeneous Sobolev
spaces*](https://arxiv.org/abs/1409.3485). The explicit
periodic ABC-type base and elementary neighborhood estimate
above are presented as a calibration, not a priority claim.

| Claim | Status |
| --- | --- |
| Rank-three zero-driver base (1)–(3) | Exact curl/Laplacian identities |
| Stable perturbation neighborhood (4)–(9) | Written H1 energy bootstrap; standard structured-data mechanism |
| Uniform neighborhood size for all large data | Not asserted |
| Global regularity of arbitrary 3D data or blowup | Open |
