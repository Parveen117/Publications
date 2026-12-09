# NS-8 — Arbitrarily delayed low readings from smooth rank-three data

9 December 2026. Continuation of [NS-7](NS7_RANK_THREE_QUARTET.md).
The previous example distinguishes a second low time derivative.
Here, for **each specified finite derivative depth**, a separate
smooth rank-three pair first becomes distinguishable at the next
derivative. This is an observer nonclosure theorem on finite jets,
not a singularity construction or a uniform statement about one
fixed datum as the depth tends to infinity.

## 1. NS8-T1 — a finite-support frequency-leaf lemma

For a smooth unforced periodic Navier–Stokes solution with
trigonometric-polynomial initial support `S` in Fourier space,
the `r`-th time derivative at `t=0` is a trigonometric polynomial
supported in sums of at most `r+1` elements of `S`:

\[
 \operatorname{supp}\widehat{u^{(r)}(0)}
 \subseteq\bigcup_{1\le m\le r+1}
 \{\xi_1+\cdots+\xi_m:\xi_j\in S\}.            \tag{1}
\]

**Proof.** The statement is immediate for `r=0`. The differentiated
Leray equation reads

\[
 u^{(r+1)}(0)=\nu\Delta u^{(r)}(0)
 -\sum_{j=0}^r\binom{r}{j}
   B(u^{(j)}(0),u^{(r-j)}(0)).                  \tag{2}
\]

Viscosity preserves frequency; a bilinear term adds at most
`(j+1)+(r-j+1)=r+2` initial frequencies. Induction proves
(1). The zero Fourier mode is conserved: its nonlinear
coefficient has the returned-frequency factor `k=0` and vanishes.
QED.

## 2. NS8-T2 — no finite low jet determines the next one

Fix any integer `M>=1` and `L>=2`. On the unit three-torus put

\[
 p=(M,1,0),\qquad q=(M^2+1,M,0),\qquad
 s=(0,0,L),\qquad a=(1,-M,0).                     \tag{3}
\]

The wavevectors `p,q,s` are independent: the planar determinant
of `p,q` is `-1`, while `s` points in the third direction.
Moreover `p·a=0`, `q·e_3=0`, and `s·e_1=0`. For nonzero real
`A,B,D` and signs `sigma=+1,-1`, let

\[
 u_0^\sigma=Aa\cos(2\pi p\cdot x)
   +\sigma Be_3\cos(2\pi q\cdot x)
   +De_1\cos(2\pi Lx_3).                       \tag{4}
\]

These are real analytic divergence-free data with rank-three
wavevector support and the same full initial kinetic energy:

\[
 \|u_0^+\|_2^2=\|u_0^-\|_2^2
 =\tfrac12\{A^2(1+M^2)+B^2+D^2\}.          \tag{5}
\]

Let `P_1` retain `|k|<=1`. For both signs, **every** low time
derivative through order `M-1` is zero:

\[
 \boxed{P_1u^{\sigma(r)}(0)=0\qquad(0\le r<M).} \tag{6}
\]

At order `M`, the coefficient at `k=e_1` is instead

\[
 \boxed{\widehat{P_1u^{\sigma(M)}(0)}(e_1)
       =\frac{\sigma B}{2}(-\pi iA)^M e_3\ne0.} \tag{7}
\]

The source in the exact low equation has the same delayed
activation: `R_1^(r)(0)=0` for `0<=r<M-1`, while
`R_1^(M-1)(0)=-P_1u^(M)(0)`. This follows by differentiating
NS-1 (3); the low velocity, its Laplacian and the low/low
nonlinearity have no earlier contribution. For `M=1` the first
range is empty and the source is already active at time zero.

Thus the two fields have identical low jets of orders
`0,...,M-1` and opposite first nonzero low jets at order `M`.
For sufficiently short positive physical time,

\[
 P_1u^+(t)-P_1u^-(t)
 =\frac{2BA^M\pi^M}{M!}
  t^M\cos(2\pi x_1-M\pi/2)e_3+O(t^{M+1}).      \tag{8}
\]

The constants in this expansion and its valid local interval
may depend on `M,L,nu,A,B,D`; there is no uniform-in-`M`
analyticity or continuum-limit assertion.

**Proof of first appearance.** A frequency made from `m` initial
leaves in (4) is `alpha*p+beta*q+gamma*s` with
`|alpha|+|beta|+|gamma|<=m`. The only nonzero integer
frequencies in the `P_1` ball are `+/-e_1,+/-e_2,+/-e_3`.
Because `L>=2`, `e_3` is not in the integer span of these
initial waves. Solving the unimodular planar relation gives

\[
 e_1=q-Mp,\qquad
 e_2=(M^2+1)p-Mq.                            \tag{9}
\]

Consequently `e_1` requires at least `M+1` initial leaves,
and `e_2` requires `M^2+M+1`; their negatives have the same
counts. Apply (1) and mean conservation to prove (6).

At order `M`, reaching `e_1` uses exactly one `q` and `M`
copies of `-p`. Any `s` leaf must be accompanied by another
oppositely directed `s` to return to the zero third frequency,
which would require at least two extra leaves. The coefficient
at this order is therefore identical to that of the fixed
`x_1,x_2`-plane subproblem with `D=0`. In that subproblem,
`Aa cos(2*pi*p·x)` is a heat-decaying two-dimensional shear,
and the `e_3` component is a passive scalar. A shift of its
frequency `ell` by `-p` has nonlinear coefficient
`-pi*i*A*(a·ell)=-pi*i*A`, since `a·q=1` and `a·p=0`.
The unique shortest path takes `q` to `q-Mp=e_1` in `M`
such shifts. Viscosity and time differentiation of the decaying
shear do not shift frequency and would consume a derivative
order; neither enters the first nonzero coefficient. Starting
from `theta_hat(q)=sigma*B/2` gives (7), independently of
`nu` and of the added rank-three wave. Reality and Taylor's
formula give (8). QED.

For an arbitrary finite `J>=0`, take `M=J+1`. The pair then has
the **same initial energy and every observed jet through `J`**,
yet differs at `J+1`. Thus a purported universal law which
uses only a fixed finite low time jet, the energy and viscosity
cannot predict the next low jet for all smooth data. A complete
hidden source or a sufficiently rich history may of course
restore prediction; this theorem does not disprove such laws.

One may even keep the energy fixed **across all chosen depths**:
set `A=1/sqrt(1+M²)` and `B=D=1` in (4). Then (5) gives
`||u_0^sigma||²=3/2` for every `M` and both signs. The first
nonzero coefficient remains nonzero, but its magnitude is
`(pi/sqrt(1+M²))^M/2` and can be very small. This normalization
strengthens the finite-jet distinction without yielding a
uniform observable signal or a singular limit.

**Changed-claim checks.** Direct exact Fourier recursion from
(2) at `M=2,3`, with `L=2`, found the low `e_1,e_3` jet
sequence `(0,0,-1/2)` and `(0,0,0,i/2)` after normalizing
`A=B=pi=1`, matching (7). The same coefficients occurred at
zero and positive viscosity. These finite checks audit the
factor and phase; the leaf proof and unique-path argument cover
arbitrary finite `M`.

## 3. Boundary of the result

Each member (4) has a smooth local solution. The rank-three
third wave is too costly in frequency leaves to alter the
**leading** low return, although it can contribute at later
orders. The returned path at the leading order is an advected
scalar in a plane; it does not itself model a singular 3D
mechanism. No H1 continuation bound, admissible singularity or
positive all-scale time budget follows from observer delay.

| Claim | Status |
| --- | --- |
| Frequency-leaf bound (1)–(2) | Inductive exact identity |
| Arbitrary finite-jet distinction (3)–(9) | Written proof for each fixed `M` |
| Rank-three leading-coefficient audit for `M=2,3` | Exact finite checks |
| Global smoothness or blowup for all 3D data | Open in this programme |
