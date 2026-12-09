# NS-7 — A noncoplanar quartet behind an identical first observer jet

9 December 2026. Continuation of [NS-6](NS6_PLANE_RETURN_MEMORY.md).
The NS-6 delayed-return example remains in a single tilted
wavevector plane. Here the initial Fourier support spans all three
wavevector dimensions. The result is a local algebraic witness,
not a blowup or a uniform estimate.

## 1. Data and exact first-cut agreement

Work with smooth unforced incompressible Navier–Stokes on the unit
three-torus with `nu>0`. Write `e_j` for coordinate vectors and

\[
 \begin{array}{c|c|c}
 j&k_j&a_j\\ \hline
 1&e_1&e_2\\
 2&e_2&e_3\\
 3&e_3&e_2\\
 4&-e_1-e_2-e_3&e_1-e_2
 \end{array}                                          \tag{1}
\]

Every `k_j·a_j=0`; the four `k_j` cannot lie in one plane. For
real nonzero `A,B,C,D` and `sigma=+1,-1`, let

\[
 u_0^\sigma=Aa_1\cos(2\pi k_1\cdot x)
 +Ba_2\cos(2\pi k_2\cdot x)
 +Ca_3\cos(2\pi k_3\cdot x)
 +\sigma Da_4\cos(2\pi k_4\cdot x).            \tag{2}
\]

The `P_1` Fourier cut keeps the first three waves and hides the
fourth (`|k_4|=sqrt(3)`). For both signs,

\[
 \begin{split}
 P_1u_0^+=P_1u_0^-&=Aa_1\cos(2\pi x_1)
 +Ba_2\cos(2\pi x_2)+Ca_3\cos(2\pi x_3),\\
 R_1(u_0^+)=R_1(u_0^-)&=0,\\
 P_1\partial_tu^+(0)=P_1\partial_tu^-(0)
 &=\nu\Delta P_1u_0^\sigma.
 \end{split}                                          \tag{3}
\]

Indeed every mixed sum `k_4+/-k_j` has length at least `sqrt(2)`;
the single hidden wave self-advects to zero. Low/low sums of
distinct `k_1,k_2,k_3` also have length `sqrt(2)`, and each
single wave self-advects to zero. The entire first low jet is
therefore identical, as is the initial full kinetic energy

\[
 \|u_0^\sigma\|_2^2
 =\tfrac12(A^2+B^2+C^2+2D^2).                     \tag{4}
\]

## 2. NS7-T1 — a signed four-wave stretching response

Put `omega=curl u`, `S=(grad u+grad u^T)/2`,
`W=||omega||_2^2/2`, and
`M(t)=integral omega^T S omega`. No three initial nonzero
wavevectors in (1), with signs, sum to zero. Consequently
`M(0)=0` for either datum. A direct finite Fourier calculation,
with **all** interactions retained, gives

\[
 \boxed{M_\sigma'(0)=\pi^4\left(
 4A^2B^2+\frac43A^2D^2+\frac{44}{3}B^2D^2
 +8C^2D^2+4\sigma ABCD\right).}             \tag{5}
\]

The mixed term `4*sigma*A*B*C*D` uses all four noncoplanar
input wavevectors. The pair terms are unchanged when the
hidden fourth wave changes sign. With `A=B=C=D=1`:

\[
 M_+'(0)=32\pi^4,\qquad M_-'(0)=24\pi^4,
 \qquad M_+'(0)-M_-'(0)=8\pi^4.                \tag{6}
\]

The initial full enstrophy and its first time derivative are the
same for the two data: `M(0)=0` and viscous quadratic budgets are
even in `D`. Their **second** enstrophy derivatives differ by
`8*pi^4` in the unit-amplitude case. This is an acceleration of
the *source*, not a claim that full enstrophy increases: the
initial viscous term in `W'` is strictly negative.

**Auditable coefficient calculation.** Write
`B(u,v)=Leray[(u·grad)v]`. Then

\[
 M=-\langle-\Delta u,B(u,u)\rangle,
 \quad M'=-\langle-\Delta u',B(u,u)\rangle
 -\langle-\Delta u,B(u',u)+B(u,u')\rangle.     \tag{7}
\]

At `t=0` substitute `u'=nu*Delta u-B(u,u)` and the real cosine
coefficients `u_hat(+/-k_j)=amplitude_j*a_j/2` into NS-1 (5a)'s
complete Fourier convolution, with
`P_k=I-k*k^T/|k|²`. No initial cubic resonance exists, so every
term in `M'(0)` containing `nu` vanishes. In units of `pi^4`,
the six two-wave coefficients for pairs `(12,13,14,23,24,34)` are

\[
 (4,0,4/3,0,44/3,8).                            \tag{8}
\]

The only additional fourth-degree resonance involving four
distinct initial waves is `k_1+k_2+k_3+k_4=0` (and its negative);
its coefficient is `4ABCD`. There is no three-distinct-wave
quartic resonance. The pair ledger plus this fourth coefficient
gives (5). These rational coefficients were separately checked by
exact symbolic Fourier arithmetic (normalizing `pi=1`); the
displayed finite convolution proves the stated identity without
using a numerical flow simulation.

## 3. NS7-T2 — the next low reading distinguishes the pair

For unit amplitudes, differentiating the full projected equation
once more and retaining every generated intermediate mode gives

\[
 \boxed{P_1\partial_t^2u^+(0)-P_1\partial_t^2u^-(0)
 =-2\pi^2\{e_3\cos(2\pi x_1)
 +(2e_1+e_3)\cos(2\pi x_2)\}\ne0.}            \tag{9}
\]

The positive-frequency coefficient differences in (9), after
dividing by `pi²`, are `(0,0,-1)` at `e_1` and `(-2,0,-1)` at
`e_2`, and zero at `e_3`; reality supplies the negative
frequencies. The `nu*Delta u'` contribution cancels in this
sign difference because the first low derivatives agree.
The result was also checked with exact rational-complex Fourier
arithmetic at `nu=0` and at one positive `nu`; the proof is the
finite differentiation and convolution above.

This establishes a **second-order** observer distinction for a
rank-three source: the low velocity and its first derivative do
not determine its second derivative or the next full stretching
reading. It does not show that all finite memory lengths fail,
or that any of the smooth data form a singularity.

## 4. Remaining gate

The full cubic source is zero initially in this example, while
its first derivative remembers a noncoplanar four-wave relation.
Controlling this mechanism globally needs a time-integrated,
viscosity-aware bound on the sum over *all* resonant quartets and
higher generated histories. A finite witness and an exact
coefficient do not produce such a bound.

| Claim | Status |
| --- | --- |
| First low jet and energy agreement (3)–(4) | Exact smooth initial-data calculation |
| Rank-three mixed stretching term (5)–(8) | Exact finite Fourier algebra |
| Second low derivative difference (9) | Exact finite Fourier algebra |
| Uniform all-scale source budget | Open |
| Global regularity or admissible blowup | Not established |
