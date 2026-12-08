# NS-27 — The sharp energy/dissipation exponent for instantaneous stretching

9 December 2026. The NS-10 compact concentration construction
shows that positive vortex stretching can exceed viscous
enstrophy loss at fixed energy. This stage supplies the
corresponding **universal upper interpolation inequality**
and proves that its dissipation exponent cannot be lowered
in any energy-only power bound. The inequality is classical
Sobolev/Gagliardo–Nirenberg analysis; the sharpness test
uses the explicit positive-source family of this programme.
It is a pointwise-in-time calibration, not a continuation
theorem.

## 1. NS27-T1 — full-source upper inequality

For a smooth, mean-zero, divergence-free field f on the
unit three-torus, put

\[
 E_f=\|f\|_2^2,\qquad
 V_f=\|\Delta f\|_2^2,\qquad
 \mathcal M(f)=-\langle-\Delta f,
                   \mathbb P[(f\cdot\nabla)f]\rangle.
                                                        \tag{1}
\]

Hölder, Sobolev and interpolation on the mean-zero torus give

\[
 \begin{split}
 |\mathcal M(f)|
 &\le\|\Delta f\|_2\|f\|_6\|\nabla f\|_3\\
 &\le C\|\Delta f\|_2
       \|\nabla f\|_2^{3/2}
       \|\Delta f\|_2^{1/2}\\
 &\le C\|f\|_2^{3/4}\|\Delta f\|_2^{9/4}.
 \end{split}                                          \tag{2}
\]

In the last step
||grad f||_2²<=||f||_2||Delta f||_2 by integration
by parts. Equivalently,

\[
 \boxed{|\mathcal M(f)|
       \le C E_f^{3/8}V_f^{9/8}.}             \tag{3}
\]

This includes every Fourier interaction and can be
applied to f=u or to the high-pass field f=Q_Nu at a
smooth time. It does not presume a sign of stretching.

## 2. NS27-T2 — the exponent 9/8 is concentration-sharp

Take NS-10's fixed nonzero compact divergence-free U
with E_U>0, m_U=M(U)>0 and V_U>0. On the unit
torus set f_ell(x)=ell^(3/2)U(ell(x-x_*)).
Its exact change-of-variables identities are

\[
 E_{f_\ell}=E_U,\qquad
 V_{f_\ell}=\ell^4 V_U,\qquad
 \mathcal M(f_\ell)=\ell^{9/2}m_U.
                                                        \tag{4}
\]

Thus

\[
 \frac{\mathcal M(f_\ell)}
      {E_{f_\ell}^{3/8}V_{f_\ell}^{9/8}}
 =\frac{m_U}{E_U^{3/8}V_U^{9/8}}>0
 \quad\hbox{for every large }\ell.             \tag{5}
\]

For any p<9/8 and any fixed finite coefficient
C(E_U,nu), the asserted universal positive-source
bound M(f)<=C(E_U,nu)*(1+V_f^p) fails on (4):
the left grows like ell^(9/2) and the right like
ell^(4p). Hence 9/8 is the least possible exponent
within this **energy-only instantaneous power-law
class**. It does not say that (3)'s numerical
constant is optimal or that another dynamically
signed estimate cannot do better along solutions.

## 3. Why the correct upper bound does not close the gate

The exact full enstrophy law is W'+nu*V=M. Inserting
(3) gives the valid but nonclosing inequality

\[
 W'+\nu V\le C E^{3/8}V^{9/8}.                \tag{6}
\]

The right side grows faster than the linear viscous
term at large V. NS-10 demonstrates that this
superlinear behavior is genuine for smooth fixed-energy
initial states, while NS-15 shows a short-time integrated
version. NS-23/26 therefore retain the signed high-pass
balance rather than attempt to absorb (6) from energy
alone. The known small-critical-tail criterion and
large Beltrami balance are separate structured regimes;
nothing here bounds generic large-data evolution.

| Claim | Status |
| --- | --- |
| Full-source inequality (2)–(3) | Standard Sobolev interpolation, written here |
| Energy-only power exponent sharpness (4)–(5) | Exact NS-10 concentration scaling |
| All-data high-pass compensated time budget | Open |
| Global regularity or admissible blowup | Not established |
