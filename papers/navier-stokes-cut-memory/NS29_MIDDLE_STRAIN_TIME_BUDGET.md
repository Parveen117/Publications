# NS-29 — A time-integrated middle-strain gate at a fixed cut

9 December 2026. NS-28 gives an endpoint condition: the positive
middle eigenvalue of the unresolved strain stays uniformly small
in spatial `L^(3/2)`. Here the same signed determinant yields a
scale-critical *time-integrated* condition for every `q>3/2`.
The full-field middle-eigenvalue criterion is prior work (Miller);
this is its fixed-cut insertion in the NS-26 source ledger.

## 1. NS29-L1 — absorb the high-pass strain source

Use NS-26's smooth periodic unforced solution, one fixed `N>=1`,
`w=Q_Nu`, `W_w=||grad w||_2^2/2`, `V_w=||Delta w||_2^2`, and
`L_N(t)=||lambda_2^+(S(w(t)))||_(L^q)`. Let

\[
 q\in(3/2,\infty],\qquad
 \theta={3\over2q}\in[0,1),\qquad
 p={1\over1-\theta}={2q\over2q-3},
 \quad p=1\text{ if }q=\infty .                 \tag{1}
\]

In particular `2/p+3/q=2`. The determinant identity, Holder,
the mean-zero torus Gagliardo–Nirenberg inequality and Young give

\[
 \begin{split}
 \mathcal M(w)
 &\le C L_N\|S(w)\|_{2q/(q-1)}^2\\
 &\le C_q L_N W_w^{1-\theta}V_w^\theta\\
 &\le {\nu\over2}V_w
       +C_q\nu^{-\theta/(1-\theta)}L_N^p W_w.
 \end{split}                                               \tag{2}
\]

At `q=infinity`, the second step is simply
`M(w)<=C L_N W_w`, and the last inequality holds with
no negative power of `nu`. For finite `q`, the interpolation
is between `S(w)` in `L^2` and `L^6`; its exponent is
`3/(2q)` because `1/[2q/(q-1)]=1/2-1/(2q)`.
No high-pass autonomous PDE is used.

Subtracting the actual viscous term, not an estimated surrogate,
yields

\[
 \Gamma_N\le- {\nu\over2}V_w
  +C_q\nu^{-3/(2q-3)}L_N^pW_w,
                                                        \tag{3}
\]

with exponent zero in the `q=infinity` case.

## 2. NS29-T1 — integrable geometric history continues the flow

The exact NS-26 ledger has `W'+nu V_v=Gamma_N+H_low+C_N`.
Its low return has an energy-paid finite absolute integral,
and `|C_N|<=A_N W`, where `A_N` is finite at fixed `N`.
Since `W_w<=W`, (3) gives

\[
 W'\le |H_{\rm low}|+
 \left(A_N+C_q\nu^{-3/(2q-3)}L_N^p\right)W.
                                                        \tag{4}
\]

Consequently, if for **one fixed finite cut** and one
`q in (3/2,infinity]`,

\[
 \boxed{\int_0^{T_*}
   \|\lambda_2^+(S(Q_Nu(t)))\|_{L^q}^{p}\,dt<\infty,}
                                                        \tag{5}
\]

then Gronwall bounds `W` and the standard `H^1` criterion
extends the solution through a proposed finite maximal time.
Equivalently, finite-time breakdown would require divergence
of (5) for **every** fixed cut and **every** such `q`.
At the critical endpoint `q=3/2`, the interpolation uses
only `V_w`; NS-28's uniform viscosity-smallness condition
applies, while this Young argument gives no arbitrary
finite time-integral condition there. This endpoint
distinction is part of the gate.

## 3. A fixed-energy concentration stress test

Take the NS-15 concentrated positive-source family and its
common rescaled interval `0<=s<=delta`. Its rescaled `H^6`
continuity permits a smaller positive `delta` on which the
positive middle eigenvalue stays bounded below in spatial
`L^q` for any **one fixed finite** `q>3/2`. Indeed,
`M(U)>0` implies `lambda_2^+(S(U))` is nonzero, and the
rescaled solutions stay close to the seed on that interval.
For physical `t=ell^(-5/2)s`, the exact concentration
change of variables then yields

\[
 \int_0^{\delta\ell^{-5/2}}
  \|\lambda_2^+(S(u_\ell(t)))\|_{L^q}^{p}dt
 \gtrsim_{U,q,\delta}
 \ell^{p(5/2-3/q)-5/2}
 =\ell^{3/[2(2q-3)]}\longrightarrow\infty.
                                                        \tag{6}
\]

The initial kinetic energy remains fixed. For a **fixed**
Fourier cut `N`, the low strain `S(P_Nu_ell)` is uniformly
bounded in `L^infinity` by `C_N sqrt(E)`. Eigenvalues of
symmetric matrices are Lipschitz in the operator norm, so
`lambda_2^+(S(Q_Nu_ell))` retains the same lower-order
subtraction and divergence in (6). This prevents a universal
energy-only upper budget for (5) at any fixed finite `q`.

The stress test changes the datum with `ell`; it is not
a single blowup solution. At `q=infinity`, the concentration
exponent equals zero. The uniform rescaled `H^6` upper
bound and initial positive middle strain give an order-one
integral, also after any fixed high-pass cut. This test
does **not** rule out an energy-only bound for that endpoint.
Nothing here certifies (5) for arbitrary smooth data.

| Spatial norm `q` | Required time power `p` | Concentrated time integral at fixed energy |
| ---: | ---: | ---: |
| `2` | `4` | At least `c*ell^(3/2)` |
| `3` | `2` | At least `c*ell^(1/2)` |
| `infinity` | `1` | Bounded above and below by positive constants along this family |

The endpoint's scale neutrality makes it a precise **open
stress-test target within this concentration family**; it is not
evidence of a universal bound. Later NS-35/38/41 supply a
different multiscale family of actual nonlinear smooth flows
which **does** rule out an energy-only bound at `q=infinity`,
`p=1`, for every preassigned fixed high-pass cut. The
conditional continuation implication (5) remains valid.

## 4. The exact geometric exposure demanded by a putative breakdown

Let `C` be the fixed torus constant in NS-28 (2), and set
`Lambda_N(t)=||lambda_2^+(S(Q_Nu(t)))||_(L^(3/2))`.
NS-28 gives pointwise

\[
 (\Gamma_N)_+
 \le [C\Lambda_N-\nu]_+ V_w.                 \tag{7}
\]

By NS-26, a finite maximal smooth time would therefore require,
for **every fixed finite** `N`,

\[
 \boxed{\int_0^{T_*}
   [C\Lambda_N(t)-\nu]_+
   \|\Delta Q_Nu(t)\|_2^2dt=\infty.}          \tag{8}
\]

This is a necessary *weighted supercritical exposure*:
the positive middle-strain norm must exceed its viscosity
threshold at times carrying enough high-pass dissipation.
The implication is one-way because the upper bound (7) can
be strict, including cancellation of the signed source.
Energy gives an integral of `||grad u||_2^2`, not the
weighted high-pass `V_w` in (8). Neither (7) nor (8)
is a proof that such an exposure can actually persist.

## 5. What the kinetic-energy law pays at `q=2`

The `q=2` entry makes the remaining time-exponent gap
transparent. The periodic strain isometry and the energy
law imply, on any smooth interval and for every cut,

\[
 \begin{split}
 \int_0^T\|\lambda_2^+(S(Q_Nu))\|_2^2dt
 &\le\int_0^T\|S(Q_Nu)\|_2^2dt\\
 &=\tfrac12\int_0^T\|\nabla Q_Nu\|_2^2dt
 &\le {E\over4\nu}.
 \end{split}                                           \tag{9}
\]

NS29-T1 at this spatial exponent requires the **fourth**
time power, `int ||lambda_2^+||_2^4 dt`. The second-power
energy budget gives only the occupation bound
`|{t:||lambda_2^+||_2>a}|<=E/(4nu*a^2)`.
NS-15's smooth concentration family has an interval of
length `ell^(-5/2)` with the norm of order `ell`;
its paid second-power contribution is order `ell^(-1/2)`
while its fourth-power contribution is order `ell^(3/2)`.
This demonstrates the precise burst gap in this example;
it is not a trajectory with infinitely many such events.

Prior source: [E. Miller, middle-eigenvalue regularity
criterion](https://arxiv.org/abs/1710.05569).

| Claim | Status |
| --- | --- |
| Scale-critical high-pass estimate (1)–(4) | Written determinant, interpolation and Young proof |
| Conditional continuation (5) | Fixed-cut source ledger and Gronwall |
| Finite-`q` concentration obstruction (6) | NS-15 scaling with bounded low strain |
| Necessary weighted endpoint exposure (7)–(8) | NS-28 upper bound and NS-26 divergence |
| Energy-paid `q=2` second power versus required fourth (9) | Exact energy and strain identity, with NS-15 stress test |
| All-data time-integrated geometry budget | Open |
