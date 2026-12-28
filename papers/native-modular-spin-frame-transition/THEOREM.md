# QG-H189 — Modular re-marking preserves spin curvature but requires frame transitions

10 December 2026. H187 identifies the selected transverse spin
curvature with half the oriented hyperbolic area of determinant-one
transverse shape. H180 optionally identifies marked torus shapes by
\(SL(2,\mathbb Z)\). The two statements can be combined locally:
the curvature two-form descends to the modular orbifold. A
parallel-vector phase on a quotient loop additionally requires the
action of every re-marking on the transverse orthonormal frame.
The modular fundamental-domain area \(\pi/3\) does not itself
quantize the spin phase. An exact family of cusp loops makes this
boundary explicit.

## 1. Marked shape connection and modular transformation

Use H187's upper-half-plane shape chart and orientation,
\[
 z=\chi+iv,\quad v>0,\qquad
 S(z)=\frac1v\begin{pmatrix}1&\chi\\
                 \chi&\chi^2+v^2\end{pmatrix},
 \quad
 \Omega_{\mathbb H}=\frac{d\chi\wedge dv}{v^2}.
                                                        \tag{H189.1}
\]
The positive oriented upper-triangular orthonormal frame
\[
 E(z)=\begin{pmatrix}\sqrt v&-\chi/\sqrt v\\
                     0&1/\sqrt v\end{pmatrix},
 \qquad E^{\mathsf T}SE=I,\quad \det E=1                 \tag{H189.2}
\]
gives the transverse spin connection coefficient
\[
 \boxed{\quad \omega=\frac{d\chi}{2v},\qquad
 d\omega=\frac12\Omega_{\mathbb H}.\quad}              \tag{H189.3}
\]
Indeed the transverse Levi-Civita connection in this frame is
\(E^{-1}(dE+\tfrac12S^{-1}dS\,E)=\omega J\), where
\(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
A positive scale \(G=\rho S\) adds no transverse spin curvature;
the displayed frame and connection are for its normalized shape.

Let \(R=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)
\in SL(2,\mathbb Z)\) act on marked transverse coordinates by
congruence. Then
\[
 S(z_R)=R^{\mathsf T}S(z)R,\qquad
 z_R=\frac{b+d z}{a+c z},\qquad
 v_R=\frac{v}{|a+c z|^2}.                              \tag{H189.4}
\]
The target area form is invariant. The frame and connection
transform by the *nontrivial transition rotation*
\[
 \boxed{\quad
 E(z_R)=R^{-1}E(z)\exp(\theta_R(z)J),\quad
 \theta_R(z)=\arg(a+c z)\pmod{2\pi},
 \qquad
 \gamma_R^*\omega=\omega+d\theta_R,\qquad
 \gamma_R(z):=z_R.\quad}                              \tag{H189.5}
\]
The last equation is local in a chosen smooth branch of the
argument, and globally specifies a \(U(1)\) transition function
\((a+c z)/|a+c z|\). Its exterior derivative gives the same
\(\tfrac12\Omega_{\mathbb H}\) in every chart.

**Proof.** Equation H189.4 follows by multiplying the two matrices
and reading \(S_{11}=1/v\), \(S_{12}=\chi/v\). The columns of
\(R^{-1}E(z)\) and \(E(z_R)\) are two positive oriented orthonormal
frames of \(S(z_R)\); their relative rotation is obtained from
the first column and equals \(\arg(a+c z)\). The connection gauge
law then gives H189.5. Directly,
\(dz_R=dz/(a+c z)^2\) and \(v_R=v/|a+c z|^2\), so
\[
 \gamma_R^*\!\left(\frac{d\chi}{2v}\right)
  -\frac{d\chi}{2v}
   =\operatorname{Im}\frac{c\,dz}{a+c z}
   =d\arg(a+c z).
\]
Alternatively the transformations
\(T:z\mapsto z+1\) and \(S_0:z\mapsto-1/z\) generate
\(PSL(2,\mathbb Z)\). For \(T\), \(\omega\) is unchanged;
for \(S_0\), direct differentiation gives
\(S_0^*\omega-\omega=d\arg z\). Composition proves the local law
for every \(R\), while \(R=-I\) supplies the constant central
rotation discussed below. \(\square\)

## 2. H189-T1: local curvature descends, vector holonomy needs a bundle

Since modular re-markings are orientation-preserving hyperbolic
isometries, H187's local identity
\(d\omega=\tfrac12\Omega_{\mathbb H}\) descends as an orbifold
two-form. But \(\omega\) is not a global scalar one-form on the
coarse shape quotient: different lifts differ by
\(d\theta_R\), and a quotient loop must include its frame
transition when its lifted endpoints differ by \(R\).

The central matrix \(R=-I\) acts trivially on every \(S(z)\)
and therefore on the shape quotient. In H189.5 it has
\(\theta_{-I}=\pi\): it changes transverse vector components by
a half-turn and multiplies their complex phase by \(-1\).
Thus the shape configuration quotient alone does not specify a
transverse-vector bundle or its parallel transport. One must say
whether the central re-marking and its vector action are retained
in an associated orbibundle, or whether the observable identifies
vectors up to sign. This is a representation choice, not a new
curvature or a topological prediction.

For the vector representation in H189.5, suppose a lifted path
\(\gamma\) starts at \(z\) and ends at \(z_R\), with endpoint
coordinate components identified back to the starting marking by
\(R\). H147's parallel-vector sign then gives
\[
 \operatorname{Hol}_R(\gamma)
 =\exp\!\left(i\theta_R(z)-i\int_\gamma\omega\right).
                                                        \tag{H189.5a}
\]
Indeed a transported vector has end-frame components
\(\exp(-J\int_\gamma\omega)u_0\), while
\(R E(z_R)=E(z)\exp(\theta_R(z)J)\). The added endpoint angle is
necessary for the result to be invariant under a smooth rotation
of the local frame. This formula presupposes the specified vector
representation of \(R\); the shape quotient by itself does not
select one.

## 3. H189-T2: finite cusp loops have continuously varying phase

For every \(v\ge1\), take the horizontal path
\[
 \gamma_v(t)=t+iv,\qquad -\tfrac12\le t\le\tfrac12.
                                                        \tag{H189.6}
\]
Its endpoints are identified by \(T=
\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\).
For this generator \(a+c z=1\), so the frame transition in
H189.5 is the identity. H147's parallel-vector convention gives
the exact quotient-loop angle and phase
\[
 \boxed{\quad\Theta_T(v)=-\int_{\gamma_v}\omega=-\frac1{2v},
 \qquad \operatorname{Hol}_T(v)=e^{-i/(2v)}.\quad}   \tag{H189.7}
\]
For example the phases at \(v=2\) and \(v=3\) are
\(e^{-i/4}\) and \(e^{-i/6}\), respectively. The loops are in
the same cusp homotopy class but enclose different signed
hyperbolic areas. The strip between them has area
\(1/2-1/3=1/6\), and their angles differ by \(-1/12\),
exactly one half that area with H187's sign.

H180's fundamental domain has hyperbolic area \(\pi/3\), but
its paired sides are not a single marked contractible loop.
The transition rotations and the actual loop geometry enter
parallel transport. Equations H189.5–7 therefore exclude an
inference of a universal or quantized phase \(e^{-i\pi/6}\)
from the domain area alone. They also do not decide whether
the optional modular identification is physically correct.

The cusp paths are configuration-space quotient loops; no sourced
spacetime solution or physical observer is asserted to traverse them.
These are classical geometric statements about the supplied
transverse shape and a specified vector representation. They do
not derive a native cut-to-metric law, quantize H187's connection,
or supply H179's operational loop outside its marked reduced
sector. [Sources and exact checks](SOURCE_MAP.md).
