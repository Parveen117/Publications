# QG-H90 — Co-moving balance observations and conserved chiral area

8 December 2026. H89 found that H87's active Maxwell null balance
has a nonzero current algebra, so an observer cannot impose every
quantum balance mode as an exact operator zero. H86's thermo chart
also moves the local characteristic coefficient with its metric.
This packet supplies an exact observer-transport rule on a specified
smooth **classical background**. Fixed Fourier readings mix when
the thermo reference varies, whereas co-moving test functions carry
the balance and preserve their antisymmetric current pairing.
It gives a precise meaning to moving observation points in this
selected Maxwell/ADM sector. The background geometry and continuum
evolution are admitted, not derived from prime labels or native
record rotation.

## 1. H90-T1: an exact co-moving observer law

On an x-circle of length \(L\), or with boundary flux controlled,
take a prescribed smooth positive ADM coefficient \(A(t,x)>0\),
lapse \(N(t,x)>0\), shift \(\xi(t,x)\), the source-free
H87 Maxwell sector and one orientation \(\sigma=\pm1\).
The balance density and its characteristic velocity are
\[
s_\sigma=e^2\pi-\sigma\alpha',\qquad
v_\sigma(t,x)=\frac{\sigma N}{\sqrt A}-\xi,\qquad
\boxed{\partial_t s_\sigma+\partial_x(v_\sigma s_\sigma)=0.}
                                                            \tag{H90.1}
\]
Let \(X_t(x_0)\) solve
\(\partial_tX_t(x_0)=v_\sigma(t,X_t(x_0))\),
\(X_0(x_0)=x_0\), and write
\(J_t(x_0)=\partial_{x_0}X_t(x_0)>0\).
Then the exact density transport is
\[
\boxed{s_\sigma(t,X_t(x_0))J_t(x_0)=s_\sigma(0,x_0).}
                                                            \tag{H90.2}
\]
It preserves the classical balanced zero set, but also retains
every nonzero perturbation with its full Jacobian factor.
No redefinition of vacuum as a point or a limit is used
in these relations.

Define a co-moving observation function
\(f_t(X_t(x_0))=f_0(x_0)\), equivalently
\(\partial_t f_t+v_\sigma f_t'=0\), and the smeared
reading \(S_t[f_t]=\int f_t(x)s_\sigma(t,x)\,dx\).
Then
\[
\boxed{S_t[f_t]=S_0[f_0].}                              \tag{H90.3}
\]
This is an **observer/readout** rule, not a statement that
the physical Maxwell field itself is static.

**Proof.** H87.8 is (H90.1). Differentiate the flow Jacobian:
\(\partial_tJ_t=(\partial_xv_\sigma)(t,X_t)J_t\).
The product derivative of \(s_\sigma(t,X_t)J_t\)
vanishes by (H90.1), proving (H90.2). Change variables
\(x=X_t(x_0)\) in the smeared reading to obtain (H90.3).
\(\square\)

## 2. H90-T2: the current pairing survives a moving frame

H89's classical current pairing on fixed real smooth test functions is
\[
\Omega_\sigma(f,g)
:=\{S_\sigma[f],S_\sigma[g]\}
=2\sigma e^2\int_0^L f'(x)g(x)\,dx.                 \tag{H90.4}
\]
For *both* observation functions transported by the same
velocity in T1,
\[
\boxed{\Omega_\sigma(f_t,g_t)
=\Omega_\sigma(f_0,g_0).}                          \tag{H90.5}
\]
Thus the co-moving frame preserves not only each balance reading
but also the antisymmetric area between two readings. If
\(f_0,g_0\) are H89's normalized sine/cosine pair of wavenumber
\(k=2\pi n/L\), the preserved bracket is \(2\sigma e^2k\).
In a regular canonical quantization on this **prescribed
c-number background**, the commutator remains
\(2i\sigma\hbar_*e^2k\,I\) for the transported pair.
Its uncertainty-product lower bound from H89 remains
\(\hbar_*e^2k\) for those paired readings; the local
metric-weighted energy cost need not be time independent.

**Proof.** With
\(\dot f_t=-v_\sigma f_t'\) and
\(\dot g_t=-v_\sigma g_t'\),
\[
\frac{d}{dt}\int f_t'g_t\,dx
=-\int (v_\sigma f_t')'g_t\,dx
 -\int v_\sigma f_t'g_t'\,dx=0
\]
by periodicity or the stated boundary control.
The equal-time Poisson/commutator algebra is H89's
canonical matter algebra; a specified background
coefficient does not enter its central term.
\(\square\)

## 3. H90-T3: a thermo response mixes every fixed finite band

Use H86's regular reference with \(N=1,\xi=0\) and
one small selected thermo source profile
\(v_x(x)=\delta\cos(Kx)\), \(K>0\).
Since \(A=a(v_x)=1+(5/54)\delta\cos(Kx)+O(\delta^2)\),
\[
\boxed{v_\sigma(x)
=\sigma\left[1-\frac5{108}\delta\cos(Kx)\right]
+O(\delta^2).}                                    \tag{H90.6}
\]
Equivalently, for H86's fixed-entropy coordinate
\(P_{\rm th}=1-5v_x\), the selected reference susceptibility is
\(\partial_{P_{\rm th}}v_\sigma|_{v_x=0}=\sigma/108\).
It is a speed **coordinate response** within the selected
common-coframe action, not a derivation of physical \(c\).

For an initial complex test mode \(s_\sigma(0,x)=e^{ikx}\)
on a \(2\pi\)-periodic address, with integer \(k,K>0\),
the continuity law gives
\[
\begin{split}
\dot s_\sigma(0,x)
={}&-i\sigma k e^{ikx}\\
&+\frac{5i\sigma\delta}{216}
\big[(k+K)e^{i(k+K)x}+(k-K)e^{i(k-K)x}\big]
+O(\delta^2).
\end{split}                                             \tag{H90.7}
\]
The \(k+K\) coefficient is nonzero at first order.
The real sine/cosine pair behaves by linearity.
Hence a fixed one-mode H89 oscillator is not an
invariant sector for this moving thermo response.
Higher powers of the exact analytic \(a(\delta\cos Kx)^{-1/2}\)
generate further spatial layers; an exact fixed finite Fourier
band cannot be presumed. T1–T2 instead follow the
transported observer functions and preserve their
paired algebra without declaring higher layers zero.

**Proof.** Differentiate H86's \(a(v)\) at \(v=0\):
\(a_v(0)=5/54\). The first-order reciprocal-square-root
expansion gives (H90.6). Insert it and \(e^{ikx}\) into
\(-\partial_x(v_\sigma s_\sigma)\), then use
\(\cos(Kx)e^{ikx}
=(e^{i(k+K)x}+e^{i(k-K)x})/2\) to get (H90.7).
The exact transport statement itself is T1, independent
of this expansion. \(\square\)

## 4. What remains in quantum gravity

The co-moving readings and their current area survive a
specified time-dependent geometry exactly. H88's
Rosen wave has \(A=N=1,\xi=0\) in its displayed chart,
so \(v_\sigma=\sigma\) even though its transverse \(B\)
curves; its observation basis merely translates locally.
H90.6–H90.7 test a different inhomogeneous longitudinal
thermo source, not an additional Einstein–Maxwell solution.

In a fully coupled quantum theory \(A\) and its thermo
state map would themselves be operators or relational
data. The co-moving functions could then depend on
gravitational phase space, introducing mixed brackets
and domain questions beyond the c-number proof here.
One must also implement the infinite transported modes,
the Maxwell Gauss condition and H86's state-map
compensator while closing the ADM quantum algebra;
H84's covariance gate is still open. The exact
current-pairing conservation offers a concrete test for
such a construction, not its completion.
[Sources and checks](SOURCE_MAP.md).
