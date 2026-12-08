# QG-H96 — The energy-variance gate behind a balanced coherent wave

8 December 2026. H95's coherent Maxwell wave has a vanishing mean
off-balance current and minimum current cost, while H87/H93's
classical gravity cancels its positive source in every initial
constraint. Does that make a physical quantum-gravity state? A
single smeared Hamiltonian constraint already provides an exact
answer for the **frozen-geometry** attempt: its mean vanishes after
the chosen normal ordering, but its variance is strictly positive
and knows more of the wave spectrum than H94's complete end-response
history. Exact quantum cancellation needs a joint gravitational
response with matched fluctuations, not just matched means.

## 1. H96-T1: a nonzero constraint variance at zero mean

Take H87's \(\sigma=-1\) compact smooth initial wave, its H93
development, and a finite x-cell of length \(L\) strictly containing
the support at \(t=0\). Only the *Maxwell* test-field regulator
has periodic boundary conditions; the classical gravitational
momentum tails are not periodized. On the \(t=0\) flat slice,
H87.16 gives the c-number gravitational constraint density
\(h_g=-u_0^2/e^2\). Its integral on the cell is \(-\mathcal I\),
where \(\mathcal I=\int u_0^2/e^2dx>0\).

Use H95's product of right-moving coherent states, with
normal-ordered matter mode Hamiltonians \(:H_n:\), and treat
the classical geometric term as a c-number. The one selected
unit-lapse constraint comparator is
\[
\widehat C_{\rm frozen}
=-\mathcal I\,I_{\rm op}+\sum_{n\ge1}:H_n:,\qquad
\langle\widehat C_{\rm frozen}\rangle=0.             \tag{H96.1}
\]
The sum is defined on the selected finite-excitation state;
one may first take a finite mode cutoff and then its convergent
state variance. For \(k_n=2\pi n/L\), set
\(E_n=k_n^2(A_{s,n}^2+A_{c,n}^2)/e^2\). H95 gives
\(\sum E_n=\mathcal I\), and the exact result is
\[
\boxed{
\operatorname{Var}(\widehat C_{\rm frozen})
=\hbar_*\sum_{n\ge1}k_nE_n
=\frac{\hbar_*}{e^2}\sum_{n\ge1}
k_n^3(A_{s,n}^2+A_{c,n}^2)
\ \ge\ \hbar_*\frac{2\pi}{L}\mathcal I>0.}          \tag{H96.2}
\]
In particular \(\widehat C_{\rm frozen}|\mathrm{coh}\rangle
\ne0\), though its expectation vanishes. A c-number gravitational
term, any constant ordering subtraction and the H95 minimum
off-balance cost leave this variance untouched.

**Proof.** Each \(H_n\) is two independent oscillators of frequency
\(k_n\). Their coherent occupations are Poissonian, with total
mean \(E_n/(\hbar_*k_n)\). Hence the energy variance in this mode
is \((\hbar_*k_n)^2 E_n/(\hbar_*k_n)
=\hbar_*k_n E_n\). Different modes factorize, giving the sum.
The smooth compact seed has rapidly decreasing Fourier
coefficients, so the \(k_n^3\)-weighted sum is finite. Every
\(k_n\ge2\pi/L\) and at least one \(E_n>0\). \(\square\)

The comparator tests only one global unit-lapse smear in a
particular regulator. It is sufficient to disqualify this
**fixed-geometry coherent product** as an exact Dirac state,
not to rule out a quantum Einstein–Maxwell state with a
dynamical gravitational sector.

## 2. H96-T2: all end responses can agree while the quantum gate differs

The finite-time H94 end histories depend on the compact wave
only through \(\mathcal I\) and the selected positive background
\(P_0\):
\[
P_-=P_0,\quad P_+=P_0-\mathcal I/2,\qquad
\mathcal P_{\perp,\pm}(t)
=10-\frac9{[7-6\sqrt{1-2\kappa_gP_\pm t}]^2}.       \tag{H96.3}
\]
Thus *every* end-response time derivative and finite-time
end reading agrees for two seeds with equal \(\mathcal I,P_0\),
even if their internal profiles differ.

An exact continuum spectral comparison makes the missing
information explicit. Use the unitary Fourier transform of a
real, nonconstant \(\alpha_0\in C_c^\infty(\mathbb R)\). The
large-cell limit of (H96.2), with the Maxwell zero mode removed,
is the finite positive functional
\[
\mathcal V[\alpha_0]
=\frac{\hbar_*}{e^2}
\int_{\mathbb R}|k|^3|\widehat\alpha_0(k)|^2dk,
\quad
\mathcal I[\alpha_0]
=\frac1{e^2}
\int_{\mathbb R}k^2|\widehat\alpha_0(k)|^2dk.        \tag{H96.4}
\]
For any \(\lambda>0\), define another admitted compact seed
\(\alpha_\lambda(x)=\lambda^{-1/2}\alpha_0(\lambda x)\)
and keep the same \(P_0>\mathcal I/2\). Direct substitution gives
\[
\boxed{\mathcal I[\alpha_\lambda]
=\mathcal I[\alpha_0],\qquad
\mathcal V[\alpha_\lambda]
=\lambda\mathcal V[\alpha_0].}                       \tag{H96.5}
\]
Both H93 developments have identical *complete two-end*
H94 histories on their common short-time thermo patch, yet
their H95 coherent-state energy fluctuations differ whenever
\(\lambda\ne1\). Their local curvature profiles also differ.
This is an exact countercontrol to identifying a higher
response derivative at a fixed set of end observation points
with every independent spectral observation. Response order,
observation location and state fluctuation are different
indices; a source-specific map must relate them.

**Proof.** H94.4–H94.5 depend on the source only through the
two \(P\) endpoints. The Fourier scaling is
\(\widehat\alpha_\lambda(k)
=\lambda^{-3/2}\widehat\alpha_0(k/\lambda)\);
changing variables in the two integrals yields degrees zero
and one, respectively. For either fixed pair of seeds, take
the intersection of their positive H93/H86 short-time patches.
The large-cell expression is a limit of the regulated
test-Maxwell variance, not a global quantum state on the
nonperiodic gravitational spacetime. \(\square\)

## 3. H96-T3: necessary joint response for an exact quantum constraint

Let \(\widehat G,\widehat M\) be self-adjoint parts of a proposed
smeared gravity–matter constraint on a shared invariant domain,
with a normalized state satisfying
\((\widehat G+\widehat M)|\Psi\rangle=0\). Then the elementary
but unavoidable vector identity
\[
(\widehat G-\langle G\rangle)|\Psi\rangle
=-(\widehat M-\langle M\rangle)|\Psi\rangle
\]
implies
\[
\boxed{
\operatorname{Var}_\Psi G
=\operatorname{Var}_\Psi M,\qquad
\tfrac12\langle\{\Delta G,\Delta M\}\rangle_\Psi
=-\operatorname{Var}_\Psi M.}                        \tag{H96.6}
\]
If the matter distribution remained H95's coherent one in a
split with \(\widehat M=:H_m:\), its gravitational partner would
need the **same** positive variance (H96.2) and exact
anticorrelation. Frozen c-number geometry has zero variance
and fails the necessary condition. The identity alone supplies
neither such a joint state nor closure of the local quantum
constraint algebra. With an operator-valued metric the split,
ordering, domain and smearing must be defined afresh; H84's
covariance gate remains open.

## 4. Status

H96 closes one falsifiable *internal* shortcut: classical
mean cancellation and a quantum minimum-balance Maxwell state
do not by themselves solve the Hamiltonian constraint. It
identifies the exact positive fluctuation that a joint
quantum-gravitational response must accommodate and proves
that even a complete two-end thermo response history misses
the source's spectral depth. These are consequences of the
selected Einstein–Maxwell/thermo chart and chosen Maxwell
quantization; they do not identify native R29 fields with
Maxwell, predict a measured constant, construct a physical
Dirac state or solve quantum gravity. [Sources and checks](SOURCE_MAP.md).
