# NS-48 — The fixed-cut continuation gate reduces to one off-plane channel

9 December 2026. NS-42 wrote a sufficient split test with both a
planar positive net source and a pure off-plane positive net source.
NS-45 observes that the enstrophy transfer of the quadratic plane
return cancels when the two channels are recombined. There is a
further simplification: the **instantaneous** planar stretching
identity of NS-40, applied without assuming autonomous planar
evolution, pays its positive remainder as an energy-integrable
Gronwall coefficient. Thus only the pure off-plane compensated
self-source remains in a sufficient fixed-cut continuation test.
This is a more economical formulation of the open all-data gate,
not a proof that its one remaining integral is finite.

## 1. Exact cut/plane split and one-channel inequality

Let `u` be a smooth mean-zero unforced 3D periodic solution,
with viscosity `nu>0`, initial energy `E=||u(0)||_2²`,
and fixed finite Fourier cut `N>=1`. Write

\[
 v=P_Nu,\quad w=Q_Nu,\quad
 a=P_0w,\quad b=(I-P_0)w,
 \quad W=\tfrac12\|\nabla u\|_2^2,
 \quad V_f=\|\Delta f\|_2^2.
                                                        \tag{1}
\]

NS-42 (5) gives the exact source identity

\[
 \Gamma_N(u)
 =\mathcal M(a)-\nu V_a
  +\mathcal M(b)-\nu V_b+\mathcal D(a,b).
                                                        \tag{2}
\]

Let `Z_a=||grad_h a_h||_2²` and
`X_a=||grad_h a_3||_2²`. NS-40's **algebraic**
planar estimate (5), valid for every planar solenoidal
field at a single time, yields

\[
 \mathcal M(a)-\nu V_a
 \le\frac C\nu Z_aX_a-\frac\nu2 V_a
 \le\frac{2C}{\nu}\|\nabla a\|_2^2 W.
                                                        \tag{3}
\]

In the first inequality, the unused horizontal viscous
term is nonpositive and the scalar retains half its
viscous term, hence the weaker `-nu V_a/2` is valid.
For the last inequality use `X_a<=2W` and
`Z_a<=||grad a||²`. NS-42's Hilbert-valued
interpolation/Young estimate (7b) gives

\[
 \mathcal D(a,b)
 \le\tfrac\nu2 V_b
     +\frac C\nu\|\nabla a\|_2^2\|\nabla b\|_2^2
 \le\tfrac\nu2 V_b
     +\frac{2C}\nu\|\nabla a\|_2^2W.
                                                        \tag{4}
\]

Combine (2)–(4). With the **single residual**

\[
 \Xi_N^{\rm off}(t)
 :=\left[\mathcal M(Q_N(I-P_0)u(t))
       -\tfrac\nu2\|\Delta Q_N(I-P_0)u(t)\|_2^2\right]_+,
                                                        \tag{5}
\]

one obtains at every smooth time

\[
 \boxed{\displaystyle
 (\Gamma_N(u))_+
 \le\Xi_N^{\rm off}
      +\frac{C_*}{\nu}\|\nabla a\|_2^2W.}
                                                        \tag{6}
\]

The term `-nu V_a/2` can be retained for stronger
estimates but is discarded in (6). Importantly, `a`
may be driven by the off-plane Reynolds return. Only
the instantaneous algebraic identity is used; NS-40's
autonomous planar *time budget* is not imported.

## 2. NS48-T1 — conditional continuation with one residual

NS-26's exact fixed-cut ledger and paid low/mixed
channels give
`W'+nu V_v <= (Gamma_N)_+ + |H_N^low| + A_N W`, with
`A_N=C(1+N)^(5/2)*sqrt(E)` and
`int_0^T|H_N^low|dt<=C_N E^(3/2)/nu`.
The full kinetic-energy law and orthogonal projections give

\[
 \int_0^T\|\nabla a(t)\|_2^2dt
 \le\int_0^T\|\nabla u(t)\|_2^2dt
 \le E/(2\nu).                                  \tag{7}
\]

Insert (6) and use Gronwall. If a finite maximal smooth
time `T_*` existed and for **one** fixed `N`

\[
 \int_0^{T_*}\Xi_N^{\rm off}(t)dt<\infty,
                                                        \tag{8}
\]

then the precise Gronwall bound on every `t<T_*` is

\[
 W(t)\le
 \left[W(0)+C_N\frac{E^{3/2}}{\nu}
       +\int_0^{T_*}\Xi_N^{\rm off}(s)ds\right]
 \exp\!\left(A_NT_*+\frac{C_*E}{2\nu^2}\right).
                                                        \tag{8a}
\]

Hence `sup_(t<T_*)W(t)<infinity`, and standard periodic
`H¹` continuation would extend `u` past `T_*`.
Equivalently, any hypothetical finite smooth breakdown
requires

\[
 \boxed{\displaystyle
 \int_0^{T_*}\Xi_N^{\rm off}(t)dt=\infty
 \quad\text{for every fixed finite }N\ge1.}    \tag{9}
\]

**Whole-plane version without a radial cut.** Take `U=P_0u`
and `z=(I-P_0)u` directly in the full enstrophy identity,
instead of applying `Q_N`. The same instantaneous planar
bound and mixed Young estimate give

\[
 W'(t)
 \le\frac C\nu\|\nabla U(t)\|_2^2W(t)
   +\left[\mathcal M(z(t))
       -\tfrac\nu2\|\Delta z(t)\|_2^2\right]_+.
                                                        \tag{10}
\]

Since `int ||grad U||²<=E/(2nu)`, finiteness of the
single bracket's time integral up to a proposed finite
maximal time also suffices for **full** `H¹` continuation.
This is the direct `P_0` plane/complement criterion; it
does not assert any bound on the bracket for all data.
The radial-cut version (8) additionally locates the
residual behind every prescribed finite spatial observer.

This is a sufficient **one-channel** criterion. The
off-plane field `b` is not autonomous, and (5) is a
signed part of the *full* solution's ledger, not a
positive forcing assumption. NS-42 (20)–(22) gives
a fixed-energy family of actual smooth solutions on
shrinking intervals with an unbounded integral in (5)
across data, so no allowance based only on energy,
viscosity and horizon follows from (8). The complete
initial profile and ordered signed history may still
support an all-data estimate, or a distinct construction
could prove an admissible singular trajectory. Neither
is established here.

## 3. Corrected obligation

The plane return is real and derivative-sensitive:
NS-44/46 show large dynamic plane-force and signed
plane-transfer readings at fixed energy. NS-45 shows
the transfer cancels *between channels* in the full
enstrophy law. Equation (3) additionally pays the
planar self-source using only energy-integrable planar
enstrophy. Hence a separate positive planar-source
integral is **not** necessary in this sufficient
continuation test. What remains is (5) for one fixed
cut along each single smooth datum, not a uniform
energy-only bound across changing data.

| Claim | Status |
| --- | --- |
| One-channel inequality (2)–(6) | NS-42 exact split and mixed bound plus NS-40 instantaneous planar identity |
| Energy-paid coefficient (7) | Full kinetic energy and orthogonal projections |
| Conditional continuation (8)–(9) | NS-26 low/mixed budgets and H1 Gronwall |
| Whole-plane corollary (10) | Direct NS-42 plane split and energy-paid coefficient |
| Energy-only allowance for the residual | Refuted across smooth data by NS-42 short-time family |
| Complete-profile all-data bound or singularity | Not established |
