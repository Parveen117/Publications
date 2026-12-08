# QG-H129 — Two directional readings recover finite normal and shift displacements in a selected chart

9 December 2026. H128's finite Maxwell arrow uses the combination \(w_\sigma=\sigma N/\sqrt A-\xi\) of the ADM lapse, longitudinal metric and shift. This packet asks exactly what an observer can reconstruct from one or both directional transports. One direction has a one-dimensional blindness; two tagged directions recover two **finite displacement combinations** on a constant chart. An uncalibrated clock and an unread metric leave exact degeneracies. These are identifiability results for a separately admitted Maxwell/ADM comparison model, not a derivation of lapse, spacetime or quantum gravity from native cuts.

## 1. H129-T1: one direction is blind; two directions separate rates only in the classical chart

Use H87's source-free Maxwell canonical equations on a smooth positive background \(A>0\). At fixed chart data define \(\nu=N/\sqrt A\) and signed off-balance relations \(s_\pm=e^2\pi\mp\alpha'\). Their characteristic velocities from H87.8 are

\[
w_+=\nu-\xi,\qquad w_-=-\nu-\xi.
\tag{H129.1}
\]

The single-direction linear reading \((\nu,\xi)\mapsto w_\sigma=\sigma\nu-\xi\) has rank one and kernel \((\delta\nu,\delta\xi)=(r,\sigma r)\). Jointly, the two readouts have rank two and give

\[
\boxed{\nu=\frac{w_+-w_-}{2},\qquad
\xi=-\frac{w_++w_-}{2}.}
\tag{H129.2}
\]

**Proof.** The matrix \(\begin{pmatrix}1&-1\\-1&-1\end{pmatrix}\) has determinant \(-2\). One row has the displayed kernel; the inverse gives (H129.2). \(\square\)

This is a rank statement for the **declared two-parameter chart**. It counts two independent real directional readings as sufficient for \((\nu,\xi)\) when those velocities have actually been inferred. It does not count all physical observer channels, recover \(A\), or assume one scalar chiral zero reveals a velocity. A perfectly balanced relation \(s_\sigma\equiv0\) is an identically zero probe of its own characteristic motion; a tagged nonzero signal or a different readout is necessary.

## 2. H129-T2: finite arrows recover displacements before seconds

On a fixed homogeneous positive ADM background over a selected classical chart interval of coordinate length \(\tau>0\), let \(A,N,\xi\) be constants and put recognizable, nonzero tagged profiles in both \(s_+\) and \(s_-\). H87.8 gives the exact finite endpoint maps

\[
X_\pm(a)=a+d_\pm,\qquad
d_\pm=(\pm\nu-\xi)\tau.
\tag{H129.3}
\]

From the two **finite** displacements alone, define

\[
\boxed{D_{\rm normal}=\frac{d_+-d_-}{2}=\nu\tau,
\qquad D_{\rm shift}=-\frac{d_++d_-}{2}=\xi\tau.}
\tag{H129.4}
\]

Their meanings are relative to the chosen x coordinate and source/observer preparation; they are not already invariant proper distances. The measurement need not divide by a vanishing interval. If a clock later supplies \(\tau\), (H129.4) yields \(\nu,\xi\), and a separately calibrated longitudinal metric \(A\) yields \(N=\sqrt A\,\nu\). For every \(c>0\), however,

\[
(\nu,\xi,\tau)\longmapsto(\nu/c,\xi/c,c\tau)
\tag{H129.5}
\]

leaves both endpoint displacements exactly unchanged. Also, with no independent \(A\) reading, \(N/\sqrt A\) does not determine \(N\) and \(A\) separately. These are **identifiability obstructions**, not a claim that a physical clock or metric can never be built. H86's thermo-to-ADM chart provides a selected locally invertible map for \(A\) once its source channel is observed; it explicitly leaves the lapse as an independent multiplier.

**Proof.** On the constant chart, each continuity equation \(\partial_t s_\sigma+w_\sigma\partial_xs_\sigma=0\) translates a tagged profile by \(w_\sigma\tau\). Adding and subtracting the two exact endpoint displacements gives (H129.4). Substitution proves (H129.5). \(\square\)

## 3. H129-T3: why this still does not identify quantum gravity

The two currents are linearly related to the underlying Maxwell data, \(s_++s_-=2e^2\pi\) and \(s_--s_+=2u\). Tagging their motions on one prescribed background requires a preparation/reading contract. In a **single nonzero balanced chiral branch**, one of these signed defects is zero; the two-tag protocol is then unavailable without an additional probe or another preparation. The fixed-background calculation cannot be imported unchanged into a generic backreacting off-null Einstein–Maxwell sector: H87.14 warns that transverse anisotropic stress can leave the selected y-z-symmetric reduction.

For inhomogeneous \(A,N,\xi\), the characteristic maps and H128's positive-defect cocycles still exist on an admitted smooth patch, but two endpoint maps alone need not reconstruct each point of a time-dependent velocity history. Neither (H129.2) nor (H129.4) determines the transverse metric \(B\), gravitational momenta, local Hamiltonian/momentum/Gauss constraints, or a quantum physical state. An ADM coordinate relabeling can change \(N,\xi,A\); physical interpretation requires a covariant observer and the H127 two-path gate. The full 3+1 Einstein–Maxwell correspondence, if claimed, needs a derived source-to-coframe/constraint map and its local quantum algebra, not merely these longitudinal characteristic readings. [Source and review map](SOURCE_MAP.md).
