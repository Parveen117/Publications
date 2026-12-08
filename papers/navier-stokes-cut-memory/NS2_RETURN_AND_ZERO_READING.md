# NS-2 — Hidden-pair return and the active zero reading

8 December 2026. Continuation of [NS-1](THEOREM.md). The following
statements concern smooth, unforced incompressible Navier–Stokes flow
on the unit three-torus. Fourier energy estimates and cancellations
are established PDE methods. Their source-resolved use in this
programme makes no novelty claim for the general methods, and proves
neither global regularity nor an admissible blowup.

## 1. NS2-T1 — return geometry and its complete source bound

Use NS-1's velocity `u`, physical time `t`, viscosity `nu>0`, Fourier
cut `P_N` (`N>=1`), low field `u_N=P_Nu`, and high field `h_N=Q_Nu`.
Write `b_N=P_{N<|k|<=2N}u` and `d_N=P_{|k|>2N}u`. The nonlinear
Fourier coefficient is

\[
 \widehat{B(u,u)}(k)=2\pi i\,\mathbb P_k
 \sum_{p+q=k}(\widehat u(p)\cdot q)\widehat u(q),
 \qquad \mathbb P_k=I-\frac{k\otimes k}{|k|^2}\quad(k\ne0).
                                                        \tag{1}
\]

At `k=0`, set `P_0=I`. Since `p.û(p)=0`, the factor in (1) is
**exactly** `û(p).k`: a pair of enormous, nearly opposite hidden
wavevectors returning to a low frequency is weighted by the **returned
frequency**, not by an input frequency. At `k=0` the nonlinear
source vanishes and the spatial mean is conserved.

Split the exact source from NS-1 (2) into

\[
 R_N^{LH}=P_N\{B(u_N,h_N)+B(h_N,u_N)\},\quad
 R_N^{HH}=P_NB(h_N,h_N),\quad R_N=R_N^{LH}+R_N^{HH}.
                                                        \tag{2}
\]

Then

\[
 \boxed{R_N^{LH}=P_N\{B(u_N,b_N)+B(b_N,u_N)\},
 \quad P_NB(u_N,d_N)=P_NB(d_N,u_N)=0.}           \tag{3}
\]

There is **no finite upper input frequency** for `R_N^{HH}`:
arbitrarily remote opposite pairs can return at a nonzero low `k`.
With
`K_N=(sum_{k in Z^3,0<|k|<=N}|k|²)^(1/2)`, the full source satisfies

\[
 \boxed{\|R_N^{HH}\|_2\le2\pi K_N\|h_N\|_2^2,
 \quad\|R_N^{LH}\|_2\le4\pi K_N\|u_N\|_2\|b_N\|_2,} \tag{4}
\]

\[
 \boxed{\|R_N\|_2\le2\pi K_N
 (2\|u_N\|_2\|b_N\|_2+\|h_N\|_2^2)
 \le4\pi K_N\|u\|_2^2.}                         \tag{5}
\]

**Proof.** If input `p` and output `k` both obey `|p|,|k|<=N`,
then their other input `q=k-p` obeys `|q|<=2N`; this proves (3),
including the reversed ordering. For fixed `k`, Cauchy–Schwarz and
Parseval give

\[
 \sum_{p+q=k}|\widehat v(p)|\,|\widehat w(q)|
 \le\|v\|_2\|w\|_2.                              \tag{6}
\]

Apply `û(p).q=û(p).k` and the contraction `P_k`. The high/high
coefficient is at most `2*pi*|k|*||h_N||²`; each of the two
mixed coefficients is at most
`2*pi*|k|*||u_N||*||b_N||`. Sum squares over low `k` for (4).
Finally `b_N` is part of `h_N` and `2ab<=a²+b²`, whence
`2||u_N||||b_N||+||h_N||²<=2||u||²`. QED.

This is a **fixed-observer** bound: `K_N<=N*(2N+1)^(3/2)` grows with
`N`. It supplies no all-scale estimate or positive flux sign.

## 2. NS2-T2 — every fixed observer is time controlled

The unforced energy identity gives `||u(t)||_2<=||u_0||_2` on a
smooth interval. Applying (1) and (6) to the **whole** nonlinear
source, with all hidden pairs present, gives

\[
 \|P_NB(u,u)\|_2\le2\pi K_N\|u_0\|_2^2.       \tag{7}
\]

The projected equation and
`||Delta u_N||_2<=4*pi²*N²*||u_N||_2` imply

\[
 \boxed{\|\partial_tu_N(t)\|_2
 \le4\pi^2\nu N^2\|u_0\|_2
 +2\pi K_N\|u_0\|_2^2.}                       \tag{8}
\]

For **each fixed finite `N`**, visible velocity is therefore
Lipschitz in physical time, with a constant from initial energy,
viscosity and cut depth. If the maximal smooth solution has a finite
endpoint, each `u_N` still has a limit there. The constants depend
on `N`, so this says nothing about a smooth limit of the full field.
Using standard local `H¹` continuation, a conditional necessary
consequence of a finite maximal time is

\[
 T_{max}<\infty\quad\Longrightarrow\quad
 \limsup_{t\uparrow T_{max}}\|\nabla Q_Nu(t)\|_2=\infty
 \quad\hbox{for every fixed }N.                     \tag{9}
\]

Indeed `||grad u_N||_2<=2*pi*N*||u_0||_2`; if the full `H¹`
norm stayed bounded, local theory would extend the solution.
This is a necessary condition, not a constructed singularity.

## 3. NS2-T3 — zero visible velocity, active hidden source

In NS-1 (6) set `A=0`, retaining the two high waves

\[
 u^\sigma(0)=B(1,-M,0)\cos(MX+Y)
 +\sigma C(1,-M-1,0)\cos((M+1)X+Y),
 \quad M\ge N+2,\quad BC\ne0.                       \tag{10}
\]

Put `alpha=pi*(2*M+1)*B*C`. The original exact calculation yields

\[
 u_N(0)=0,\quad \Pi_N(0)=0,\quad
 R_N(0)=\sigma\alpha\sin X\,e_2\ne0,\quad
 \partial_tu_N(0)=-R_N(0).                         \tag{11}
\]

For `E_N(t)=||u_N(t)||²/2`, smooth local evolution gives

\[
 \boxed{E_N'(0)=0,\quad E_N''(0)=\|R_N(0)\|_2^2
 =\alpha^2/2,\quad E_N(t)=\alpha^2t^2/4+O(t^3),} \tag{12}
\]

\[
 \boxed{\Pi_N'(0)=-\|R_N(0)\|_2^2=-\alpha^2/2,
 \quad\Pi_N(t)=-\alpha^2t/2+O(t^2).}             \tag{13}
\]

**Proof.** From the projected equation, `u_N'(0)=-R_N(0)`:
the low velocity and its Laplacian vanish. Differentiate
`E_N=||u_N||²/2` twice and `Pi_N=<u_N,R_N>` once. At zero these
derivatives are `||u_N'(0)||²` and
`<u_N'(0),R_N(0)>`, respectively. The unit-torus integral of
`sin²X` is `1/2`, yielding (12)–(13). QED.

The **zero reading** here means zero visible velocity and zero
instantaneous scalar flux. It does not mean an empty full fluid
state. The hidden relation carries a nonzero source. The two signs
in (10) have the same zero velocity, zero scalar flux and identical
quadratic low-energy growth, yet opposite first visible velocity
responses. Retaining the directed source distinguishes them.

## 4. NS2-T4 — lawful composition between cuts

For `N<M`, set

\[
 E_{(N,M]}=\tfrac12(\|u_M\|_2^2-\|u_N\|_2^2),
 \quad D_{(N,M]}=\|\nabla u_M\|_2^2-\|\nabla u_N\|_2^2.
                                                        \tag{14}
\]

Subtracting NS-1 (4) at `M` and `N` gives

\[
 \boxed{\partial_tE_{(N,M]}+\nu D_{(N,M]}
 =\Pi_N-\Pi_M.}                                    \tag{15}
\]

For `N<M<L`, the band energies and flux differences add exactly:
`(Pi_N-Pi_M)+(Pi_M-Pi_L)=Pi_N-Pi_L`.
This retains both transfer and viscous loss. It proves no sign,
mass gap or all-scale bound. Resolution composition is not physical
time composition or a thermodynamic TVSP/lambda identification.

## Status and next gate

NS2-T1–T4 are written results for smooth periodic solutions. A
single independent quadrature checks the explicit triad. The open
problem is to bound the **complete actual source** uniformly as
`N->infinity`, or construct an admissible singularity with every
native-domain requirement checked. A finite observer bound cannot
settle either target. The native operator/compass lift and physical
clock calibration remain separate construction gates.
