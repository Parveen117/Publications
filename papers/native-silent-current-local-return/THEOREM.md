# QG-H97 — A local quantum return after subtracting the silent floor

8 December 2026. H91 found a bare positive floor in the classically
silent null Maxwell constraint. H95 built an active coherent wave
which remains at that floor; H96 found a separate global energy
variance obstruction with frozen geometry. Perhaps subtracting the
silent floor would solve the **local** quantum constraint. This
packet tests that idea in the same selected periodic Maxwell
regulator. It does not: a normalized two-step Fourier reading of
the *normal-ordered* silent quadratic density creates a nonzero
pair of current quanta. Its vacuum commutator is exactly \(1/2\),
independent of the coherent active wave. The full current algebra
has the familiar \(c=1\) Virasoro extension. This is a concrete
matter-side target for a joint quantum gravity construction, not
a derivation of a gravitational anomaly or a new universal law.

## 1. H97-T1: identify the silent current on H93's wave

Use H93/H95's \(\sigma=-1\) orientation. At H87's flat initial
coframe \(A=B=1\), H91's classically silent null matter density is
\[
\mathcal L_+^m(x)
=\frac{j(x)^2}{2e^2},\qquad
j(x):=e^2\pi^y(x)+\alpha_x(x).                       \tag{H97.1}
\]
The exact H93 classical profile obeys \(j=0\) while the other
light-direction density and its source are nonzero. H89's
unreduced canonical quantum representation instead gives
\[
[\widehat j(x),\widehat j(y)]
=2i\hbar_*e^2\partial_x\delta_L(x-y),              \tag{H97.2}
\]
on the periodic **Maxwell** x-cell of length \(L\); the H93
gravitational background is not periodized. Fix the spatial
zero mode of \(j\) to zero and define
\[
k_n=\frac{2\pi n}{L},\quad
J_n=\frac{1}{\sqrt{4\pi\hbar_*e^2}}
\int_0^L e^{+ik_nx}\widehat j(x)\,dx,\quad n\ne0.
                                                            \tag{H97.3}
\]
The sign of the Fourier exponent orients the silent chirality:
\[
\boxed{[J_m,J_n]=m\delta_{m+n,0}I,\quad
J_n^\dagger=J_{-n},\quad J_n|0\rangle=0\ (n>0).}    \tag{H97.4}
\]
H95's balanced coherent displacement \(D_{\rm act}\)
commutes with *every* \(j\) reading, so its state
\(|\Omega_{\rm bal}\rangle=D_{\rm act}|0\rangle\)
is the same silent-current vacuum for (H97.4):
\(J_n|\Omega_{\rm bal}\rangle=0\) for \(n>0\),
even though the opposite chirality has positive wave energy.

**Proof.** H89.2 with \(\sigma=-1\) gives (H97.2).
Fourier integration of the derivative delta gives
\([J_m,J_n]=m\delta_{m+n,0}\). Equivalently, H95's
mode \((S_s,S_c)\) forms the positive-frequency
annihilator proportional to \(S_c+iS_s\), so the
two-oscillator ground state obeys the last equation
in (H97.4). H95.3 shows \(D_{\rm act}\) commutes with
both \(S\)'s in every mode. \(\square\)

## 2. H97-T2: exact two-step witness for the normal-ordered square

Normal order relative to the chosen H95 oscillator reference.
For the silent density define dimensionless modes
\[
\widehat L_n
:=\frac{L}{4\pi\hbar_*}
\int_0^L e^{+ik_nx}
:\frac{\widehat j(x)^2}{2e^2}:\,dx
=\frac12\sum_{r\in\mathbb Z}
:J_{n-r}J_r:,\qquad J_0=0.                           \tag{H97.5}
\]
On the dense finite-particle domain these obey
\(L_n^\dagger=L_{-n}\), \(L_n|\Omega_{\rm bal}\rangle=0\)
for \(n>0\), and \(L_0|\Omega_{\rm bal}\rangle=0\).
Nevertheless,
\[
\boxed{
L_{-2}|\Omega_{\rm bal}\rangle
=\tfrac12J_{-1}^{\,2}|\Omega_{\rm bal}\rangle,\quad
\|L_{-2}|\Omega_{\rm bal}\rangle\|^2=\tfrac12,\quad
\langle\Omega_{\rm bal}|[L_2,L_{-2}]
|\Omega_{\rm bal}\rangle=\tfrac12.}                  \tag{H97.6}
\]
Only the first silent current mode enters this vacuum
witness. A sharp matter cutoff retaining \(n=\pm1\)
therefore already reproduces its number; it does **not**
give the full Virasoro operator algebra at that cutoff.
Subtracting H91's constant silent cost changes \(L_0\)'s
reference but cannot remove (H97.6), since a c-number
subtraction commutes with everything.

**Proof.** In (H97.5), only the two-creation
term with indices \((-1,-1)\) survives on the vacuum
for \(n=-2\). As \([J_1,J_{-1}]=1\),
\(\langle0|J_1^2J_{-1}^2|0\rangle=2\).
The norm is \(2/4=1/2\), and the positive mode
annihilates the silent vacuum. The active coherent
displacement commutes with these operators, so the
same calculation holds on \(|\Omega_{\rm bal}\rangle\).
\(\square\)

More generally the full positive-energy current Fock
representation has the standard normal-ordered relation
\[
\boxed{[L_m,L_n]=(m-n)L_{m+n}
+\frac{m^3-m}{12}\,\delta_{m+n,0}I.}                \tag{H97.7}
\]
For \(m\ge2\), the central coefficient can be checked
without assuming (H97.7):
\[
\|L_{-m}|\Omega_{\rm bal}\rangle\|^2
=\frac12\sum_{r=1}^{m-1}r(m-r)
=\frac{m^3-m}{12}.                                  \tag{H97.8}
\]
The chosen positive-energy representation and normal
ordering are material assumptions. A different regulator
must repeat the computation; the two-step norm (H97.6)
is the minimal finite-mode check on this one.

## 3. H97-T3: consequence for the coupled constraint

At the **classical** H87 seed, the gravitational silent
density \(\mathcal L_+^g=h_g+d_g\) is zero, while the
active gravitational density cancels the active Maxwell
flux. If geometry is left a fixed c-number in the H95
test-field construction, its silent operator contribution
vanishes; even after subtracting the bare H91 floor,
\[
\widehat L_{-2}^{\,\mathrm{tot}}
|\Omega_{\rm bal}\rangle
=\widehat L_{-2}^{\,m}
|\Omega_{\rm bal}\rangle\ne0.                        \tag{H97.9}
\]
Thus the exact fixed-geometry coherent product fails a
**local** null constraint independently of H96's global
energy-variance failure. The \(c=1\) extension is a
standard property of a chosen free chiral Maxwell
polarization, not an established anomaly of the full
Einstein–Maxwell ADM operators. A viable joint
construction must specify how gravitational operators,
mixed metric–matter commutators, reduction or a changed
representation handle this local return while also
passing the \(H\)-\(H\), \(D\)-\(H\), \(D\)-\(D\) and Gauss
brackets on one domain. H91 warns that the null
combinations contain field-dependent \(1/\sqrt A\);
one cannot simply assign the gravity sector a guessed
opposite central charge from (H97.7).

The point for a relation-first zero is precise: the
classical null relation is active and can be represented
by a quantum minimum-balance state, but normal-ordering
its single zero reading does not erase the return
between distinct local observations. No physical
Dirac state or quantum gravity solution is claimed.
[Sources and verification](SOURCE_MAP.md).
