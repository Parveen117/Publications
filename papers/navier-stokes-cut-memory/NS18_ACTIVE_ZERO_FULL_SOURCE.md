# NS-18 — An active zero and an inactive zero in the full source

9 December 2026. A zero stretching reading need not mean that
nonlinear exchange is absent. Here two smooth unforced periodic
solutions start with the same kinetic energy, enstrophy, viscous
enstrophy loss, helicity and zero complete stretching source. Their source
derivatives differ. Both are globally smooth by explicit invariant
reductions. This is a classical fluid example of *dynamic balance*,
not a native identification of zero with a TVSP operator.

## 1. NS18-T1 — two exact zero-source initial states

Write X=2*pi*x_1, Y=2*pi*x_2 on the unit three-torus and put

\[
 u_{\rm quiet}(0)=(\sin Y,0,\sin Y),\qquad
 u_{\rm active}(0)=(\sin Y,0,\sin X).            \tag{1}
\]

Both are real, mean-zero, divergence-free and supported on the
unit Fourier shell. Their identical quadratic and cubic initial
readings are

\[
 \begin{split}
 \|u_{\rm quiet}(0)\|_2^2
 &=\|u_{\rm active}(0)\|_2^2=1,\\
 W_{\rm quiet}(0)=W_{\rm active}(0)
 &=\tfrac12\|\omega_0\|_2^2=2\pi^2,\\
 V_{\rm quiet}(0)=V_{\rm active}(0)
 &=\|\nabla\omega_0\|_2^2=16\pi^4,\\
 H_{\rm quiet}(0)=H_{\rm active}(0)
 &=\int u_0\cdot\omega_0=0,\\
 M_{\rm quiet}(0)=M_{\rm active}(0)&=0.
 \end{split}                                          \tag{2}
\]

The last line follows also from NS-11's one-shell energy
orthogonality. The quiet field is a shear depending only on x_2;
its x_2 velocity component vanishes. Its projected nonlinearity
B=0, and its helicity density vanishes pointwise. The active
field's helicity density has zero spatial mean.

For the active field the nonlinear term is already divergence
free and is exactly

\[
 B(u_{\rm active}(0),u_{\rm active}(0))
 =(0,0,2\pi\sin Y\cos X)\ne0.                 \tag{3}
\]

Its Fourier support has squared radius 2, and its L2 norm
squared is pi². NS-11's exact single-shell derivative formula
with initial squared radius 1 therefore gives

\[
 \boxed{M'_{\rm quiet}(0)=0,\qquad
 M'_{\rm active}(0)
 =\bigl(8\pi^2-4\pi^2\bigr)\pi^2
 =4\pi^4>0.}                                  \tag{4}
\]

For clarity, the viscosity terms in M'(0) vanish for both:
all initial modes lie on one Laplacian shell, M(0)=0, and
the derivative's viscous part is proportional to M(0).
Both fields also have the same initial W'=-nu*16*pi^4.
The nonlinear output (3) is orthogonal to the initial shell,
so their initial V' agree; consequently their W'' differ
by exactly 4*pi^4. Thus even the matching initial enstrophy
slope does not close the next source reading.

## 2. Both histories are globally smooth

For the quiet field, the exact solution is

\[
 u_{\rm quiet}(t)
 =e^{-4\pi^2\nu t}(\sin Y,0,\sin Y).            \tag{5}
\]

For the active field use the invariant ansatz

\[
 u_{\rm active}(x,t)
 =(a(x_2,t),0,\theta(x_1,x_2,t)),\quad
 a(x_2,t)=e^{-4\pi^2\nu t}\sin(2\pi x_2),
                                                        \tag{6}
\]

where theta solves the *linear* advection-diffusion equation

\[
 \partial_t\theta+a(x_2,t)\partial_{x_1}\theta
 =\nu(\partial_{x_1}^2+\partial_{x_2}^2)\theta,
 \qquad \theta(x_1,x_2,0)=\sin(2\pi x_1).       \tag{7}
\]

The horizontal equation is heat flow, pressure can be taken
constant, and theta is a passive scalar under a smooth
globally bounded shear. Differentiating (7) and using standard
energy estimates on each finite time interval gives smooth
global theta; its L2 energy is nonincreasing. Thus (6) is an
exact global three-dimensional Navier–Stokes solution
independent of x_3, even though M'(0)>0.

## 3. What this discriminates

The scalar record (E,W,V,H,M) at time zero is identical for the
two flows, but it does not determine the next M reading.
The single-direction shear has no nonlinear source; the active state
has a balanced zero with a nonzero subsequent response.
A source-preserving observer must retain a discriminant such
as the actual mode/polarization relation or B, instead of
equating M=0 with absence of dynamics. Even adding total helicity
to these scalar readings does not close the next response. A
closure retaining sufficient mode or geometry information is
not ruled out.

Positive M immediately after zero is compatible with global
smoothness in this invariant class. It supplies no all-data
bound, no singularity, and no native zero-specialization.

| Claim | Status |
| --- | --- |
| Equal initial readings (2) and distinct derivative (4) | Exact Fourier-shell algebra |
| Global solutions (5)–(7) | Explicit heat and linear advection-diffusion reduction |
| Universal positive-source control or admissible blowup | Not established |
