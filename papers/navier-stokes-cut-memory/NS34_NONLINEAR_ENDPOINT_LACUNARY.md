# NS-34 — A fixed-energy nonlinear endpoint obstruction in a planar class

9 December 2026. This stage upgrades the *linear* NS-31/32
multiscale endpoint stress test to an **actual unforced
Navier–Stokes** family. It changes the packet weights so the
quadratic small-scale transport remainder is smaller than
each packet's linear signal. Every solution in the family is
globally smooth and independent of `x_3`. The result rules out
an **energy-only** positive-middle-strain endpoint allowance;
it is neither a singularity nor a solution of the all-data
three-dimensional continuation problem.

## 1. A period-uniform microscopic perturbation lemma

Let `T_L^2` be a square torus of side `L>=1`, and fix viscosity
`nu>0`. A 2D3C field `U=(V_1,V_2,Theta)`, independent of the
third coordinate and with divergence-free horizontal part,
solves the unforced two-dimensional Navier–Stokes equation for
`V` and a passive advection-diffusion equation for `Theta`.
Let `P` project the two horizontal components onto planar
solenoidal fields and leave the vertical component unchanged.

**Lemma (positive-time quadratic remainder).** There are
`eta_nu,C_nu>0`, independent of `L`, such that for smooth
initial `U_0=g+h` satisfying

\[
 \|g\|_{C^3(T_L^2)}\le\delta,\qquad
 \|h\|_{L^2(T_L^2)}\le\varepsilon,\qquad
 \delta+\varepsilon\le\eta_\nu,                   \tag{1}
\]

the actual smooth 2D3C evolution obeys

\[
 \sup_{1/2\le t\le1}
 \|\nabla[U(t)-e^{\nu t\Delta}U_0]\|_\infty
 \le C_\nu(\delta+\varepsilon)^2.                \tag{2}
\]

Both `g` and `h` have divergence-free horizontal parts.

Here is the semigroup proof, including the endpoint split needed
for (2). For `0<t<=1`, periodic heat and Oseen kernels obey
period-uniform bounds

\[
 \|e^{\nu t\Delta}h\|_8\le C_\nu t^{-3/8}\|h\|_2,
 \quad
 \|e^{\nu t\Delta}P\nabla\cdot F\|_q
 \le C_\nu t^{-1/2-(1/p-1/q)}\|F\|_p
                                                        \tag{3}
\]

for the pairs `(p,q)=(4,8),(8,8),(4,infinity),(8,infinity)`;
in the last two cases the exponent is respectively `3/4`
and `5/8`. The periodic kernels are periodizations of their
plane kernels; their integrable differentiated Oseen tails
give constants uniform for `L>=1` and `t<=1`. For the first
pair `(4,8)`, the exponent is `5/8`.

First solve with low datum `g` alone, writing the solution
`G`. The `L^infinity` Oseen bound with `t^(-1/2)` kernel,
its differentiated equation, and a small-data fixed point
give

\[
 \sup_{0\le t\le1}\|G(t)\|_{C^2}\le C_\nu\delta.
                                                        \tag{4}
\]

Set `H=U-G`. The mild equation for `H` has heat input `h`,
quadratic terms `H*H`, and cross terms `G*H`, `H*G`, each
with the Oseen operator in (3). In the norm

\[
 \|H\|_X=\sup_{0<t\le1}t^{3/8}\|H(t)\|_8,        \tag{5}
\]

the `H*H` estimate is the finite beta integral

\[
 t^{3/8}\int_0^t(t-s)^{-5/8}s^{-3/4}\,ds=C,
                                                        \tag{6}
\]

and the cross estimate is bounded by
`C*delta*t^(3/8)*int_0^t(t-s)^(-1/2)s^(-3/8)ds
 <=C*delta`. Thus contraction for (1) yields
`||H||_X<=C_nu*epsilon`. In particular `||H(t)||_8<=C*epsilon`
for `t>=1/8`. Restart at `t_0=1/8`. Commuting a derivative
to each product, a weighted `L^8` gradient fixed point gives

\[
 \sup_{t_0<t\le1}(t-t_0)^{1/2}\|\nabla H(t)\|_8
 \le C_\nu\varepsilon.                            \tag{7a}
\]

Indeed `grad heat(t-t_0)H(t_0)` has the required bound;
the `H*grad H` term is estimated by the `L^4`-to-`L^8`
Oseen exponent `5/8` times `(s-t_0)^(-1/2)`; its beta
integral is finite. The `G*grad H` term uses the
`L^8`-to-`L^8` exponent `1/2` with the same integrable
time weight. Their coefficients are `O(epsilon)` and
`O(delta)`, respectively, so the differentiated map is a
contraction for (1). Restart the *undifferentiated* mild
equation at `t_0` to obtain `||H||_infinity<=C*epsilon`
for `t>=1/4`: use `H*H in L^4` and the integrable
`L^4`-to-`L^infinity` exponent `3/4`, and use the cross
products in `L^8` with exponent `5/8`.
Finally restart the differentiated equation at `t_1=1/4`.
For `t>=3/8` the initial heat term is bounded by the
positive gap. In the integral, `H*grad H` lies in `L^4`
with bounded norm after (7a), and the cross derivatives
lie in `L^8`; both Oseen exponents just stated are less
than one. This proves

\[
 \sup_{1/4\le t\le1}\|H(t)\|_\infty
 +\sup_{3/8\le t\le1}\|\nabla H(t)\|_\infty
 \le C_\nu\varepsilon.                            \tag{7}
\]

The restarts use only the positive-time `L^8` bound and
`C^2` background bound; they do not assume any uniform
initial derivatives of `h`.

Finally use the exact Duhamel equation for `U-heat(U_0)`.
The `G*G` contribution to its gradient is `O(delta^2)`
by (4), commuting one derivative to the product and
integrating the `t^(-1/2)` Oseen kernel. For `H*H` and
the cross products, split the time integral at `s=3/8`.
For `s<=3/8` and `t>=1/2`, differentiated Oseen smoothing
is bounded at the positive gap `t-s>=1/8`;
`||H(s)||_8<=C*epsilon*s^(-3/8)` makes the
quadratic source integrable as `s^(-3/4)` and the cross
source integrable as `s^(-3/8)`.
For `s>=3/8`, (4) and (7) bound one derivative of each
product by `C*(delta+epsilon)^2`; commute it into the
source and integrate the `t^(-1/2)` Oseen kernel.
This yields (2) with no dependence on `L` or on
`||h||_(C^m)`.

## 2. Quadrant packet and slower divergent weights

Use the explicit NS-32 packets

\[
 F_s=s(v_s,\theta_s),\qquad
 s_j=4^{-j},\qquad
 a_j={1\over j\log(j+1)},\qquad j\ge j_0\ge3.
                                                        \tag{8}
\]

Define `f_n=sum_(j=j0)^(j0+n-1) a_j F_(s_j)` and
`gamma_n=sqrt(E_0)/||f_n||_2`. NS-32's positive Fourier
Gram form and geometric off-diagonal bound apply with the
new coefficients, so fixed numbers `0<gamma_*<=gamma_n<=gamma^*`
exist. The actual initial data `gamma_n*f_n` have
`||gamma_n*f_n||_2^2=E_0` for every `n`.

For a selected included scale `j`, set `ell_j=sqrt(s_j)` and
rescale horizontally and in time:

\[
 U_{n,j}(y,\tau)=\ell_j u_n(\ell_j y,s_j\tau),
 \qquad y\in T_{1/\ell_j}^2.                       \tag{9}
\]

This solves the same 2D3C equation with the same `nu`.
Split its initial data into low packets `k<j` and the
tail `k>=j`, denoted `g_(n,j)` and `h_(n,j)`.
The heat-kernel derivative bounds

\[
 \|\nabla^m F_s\|_\infty\le C_m s^{-(m+1)/2},
 \qquad m=0,1,2,3,                                  \tag{10}
\]

give

\[
 \delta_j:=\|g_{n,j}\|_{C^3}
 \le C\gamma^*\sum_{k<j}a_k
     (s_j/s_k)^{1/2}=O(a_j)                    \tag{11}
\]

uniformly in `n`. For the tail, planar `L^2` is invariant
under (9), and the nonnegative, rapidly decaying Gram
pairings of NS-32 yield

\[
 \varepsilon_j^2:=\|h_{n,j}\|_2^2
 \le C(\gamma^*)^2\sum_{k\ge j}a_k^2
 \le {C'\over j\log^2(j+1)}=o(a_j).           \tag{12}
\]

The `C^3` bound in (11) uses that, after rescaling,
the `m`th low derivative has the **smaller** factor
`(s_j/s_k)^((m+1)/2)` for `m>=1`. Since
`delta_j=O(a_j)`, also `delta_j^2=o(a_j)`.
The lemma applies for every sufficiently large `j`, with
constants independent of the family length `n`.

## 3. NS34-T1 — actual nonlinear endpoint divergence

For `tau` in `[1/2,1]`, the Stokes strain of the `j`th
packet in the rescaled variables is
`gamma_n*a_j*s_j^2*S(v_(s_j+nu*s_j*tau),
theta_(s_j+nu*s_j*tau))(0)`.
By NS-32 (5)–(6), its positive horizontal diagonal
entry is at least `c_nu*gamma_* a_j`; the vertical
off-diagonal has the opposite sign and at least the same
magnitude. Every other Stokes packet contributes to these
two entries with the **same respective signs**. Therefore

\[
 \lambda_2(S(e^{\nu\tau\Delta}U_{n,j}(0))(0))
 \ge c_\nu\gamma_* a_j.                          \tag{13}
\]

Apply the lemma and Weyl's eigenvalue inequality at the origin:

\[
 \lambda_2(S(U_{n,j}(\tau),0))
 \ge c_\nu\gamma_* a_j
      -C_\nu(\delta_j+\varepsilon_j)^2
 \ge {c_\nu\gamma_*\over2}a_j                 \tag{14}
\]

for all sufficiently large included `j`, all `n`, and
all `tau` in `[1/2,1]`. Restoring the spatial gradient and
physical clock gives, on
`I_j=[s_j/2,s_j]`,

\[
 \lambda_2^+(S(u_n(t),0))\ge c{a_j\over s_j},
 \quad
 \int_{I_j}\|\lambda_2^+(S(u_n(t)))\|_\infty dt
 \ge c' a_j.                                        \tag{15}
\]

The windows `I_j` are disjoint, and all sufficiently small
ones lie in any fixed `(0,T)`. Since
`sum_j 1/(j*log(j+1))=infinity`,

\[
 \lim_{n\to\infty}
 \int_0^T\|\lambda_2^+(S(u_n(t)))\|_\infty dt
 =+\infty,
 \qquad \|u_n(0)\|_2^2=E_0.                        \tag{16}
\]

Every `u_n` is an actual globally smooth, mean-zero,
unforced three-component periodic Navier–Stokes solution,
independent of `x_3`. In particular **no finite function of
only `E_0,nu,T` can bound this positive middle-strain
endpoint integral for all smooth Navier–Stokes data**.
This endpoint obstruction is compatible with the global
smoothness of every constructed flow; it does not challenge
a continuation criterion that depends on the complete
datum or the integral along **one** maximal trajectory.
NS-26's high-pass compensated-source gate remains open.

## 4. Semigroup audit: uniformity and the two restarts

Here are explicit details behind the positive-time lemma.
Let `K_t` be the plane kernel of `e^(nu*t*Delta) P div`,
with the tensor indices suppressed. Its Fourier multiplier
is `exp(-nu*t*|xi|^2)*i*xi_k*(I-xi*xi^T/|xi|^2)` on the
horizontal components and the usual differentiated heat
multiplier on the vertical component. Scaling gives

\[
 K_t(x)=(\nu t)^{-3/2}\Phi(x/\sqrt{\nu t}),
 \quad
 |\Phi(z)|\le C(1+|z|)^{-3};                 \tag{17}
\]

the differentiated horizontal Leray part has the same
integrable cubic tail as the third spatial derivative of
the two-dimensional Newton kernel. Its next derivative
has quartic decay. Periodizing `K_t` over the lattice
`L*Z^2` gives the torus Oseen kernel. The central lattice
cell has the whole-plane scaled `L^r` estimate; the sum
over all noncentral cells is bounded by the integrable
`|x|^(-3)` tail, uniformly for `L>=1`, `0<t<=1`.
Young's inequality therefore gives precisely

\[
 \|e^{\nu t\Delta}P\nabla\cdot F\|_q
 \le C_\nu t^{-1/2-1/p+1/q}\|F\|_p
                                                        \tag{18}
\]

for the four pairs in (3), without a factor involving
the torus area. The heat `L^2 -> L^8` estimate has
exponent `1/2-1/8=3/8` for the same reason. In (18),
`(p,q)=(4,8),(8,8),(4,infinity),(8,infinity)` give
the time exponents `5/8,1/2,3/4,5/8` respectively.

For transparency, write `B(A,B)` for the time convolution
of the Oseen operator with `A tensor B`. In the weighted
norm (5), its genuinely quadratic and mixed terms satisfy

\[
 \begin{split}
 \|B(H,H)\|_X
 &\le C\|H\|_X^2
   \sup_{0<t\le1}t^{3/8}
      \int_0^t(t-s)^{-5/8}s^{-3/4}ds
 \le C\|H\|_X^2,\\
 \|B(G,H)+B(H,G)\|_X
 &\le C\delta\|H\|_X
   \sup_{0<t\le1}t^{3/8}
      \int_0^t(t-s)^{-1/2}s^{-3/8}ds
 \le C\delta\|H\|_X.
 \end{split}                                          \tag{19}
\]

The first beta integral is constant in `t`; the second
is a constant times `t^(1/2)`. Thus the small-data
contraction yields `||H||_X<=C epsilon` with an absolute
smallness threshold depending only on `nu`.

At `t_0=1/8`, the `L^8` norm of `H(t_0)` is at most
`C epsilon`. Differentiating the *restarted* equation
and commuting the derivative onto each product, the
weighted `L^8` gradient norm in (7a) uses

\[
 \int_{t_0}^t(t-s)^{-5/8}(s-t_0)^{-1/2}ds
   =C(t-t_0)^{-1/8},
 \quad
 \int_{t_0}^t(t-s)^{-1/2}(s-t_0)^{-1/2}ds=C.
                                                        \tag{20}
\]

After multiplication by `(t-t_0)^(1/2)`, both are
bounded for `t<=1`. Their coefficients are respectively
`C epsilon` from `H*grad H` and `C delta` from
`G*grad H`; `grad G*H` is a bounded forcing term.
The `L^8` heat-gradient bound handles the initial
`H(t_0)`. This proves (7a) without reading `grad h`.

The `L^infinity` restart at `t_0` estimates `H*H` with
`(4,infinity)` and the mixed products with `(8,infinity)`;
both exponents are below one, so `||H||_infinity<=C epsilon`
for `t>=1/4`. At `t_1=1/4`, restart the differentiated
equation once more. Equation (7a) bounds `grad H` in
`L^8` uniformly on `[t_1,1]`; for `t>=3/8` the initial
heat-gradient term has a fixed positive lag. The same
two exponents, `3/4` and `5/8`, now yield the asserted
uniform `L^infinity` gradient estimate in (7).

Finally, for the desired gradient of `U-heat(U_0)` on
`[1/2,1]`, split Duhamel at `s=3/8`. On the early segment,
the twice-differentiated Oseen kernel has a fixed lag
`t-s>=1/8`; the `L^4` norm of `H*H` is bounded by
`C epsilon^2*s^(-3/4)`, and the `L^8` norm of the cross
products by `C delta*epsilon*s^(-3/8)`, both integrable.
On the late segment, move one derivative onto the
products and use (7); the remaining Oseen singularities
have exponents `3/4` and `5/8`, both integrable at `s=t`.
The `G*G` term is `O(delta^2)` by (4). This reproduces
(2) with all constants independent of `L` and of initial
high derivatives of `h`.

| Claim | Status |
| --- | --- |
| Positive-time quadratic microscopic remainder | Period-uniform small-data mild and smoothing proof (1)–(7) |
| Tail energy smaller than a single scale's signal | Exact Gram and summation (8)–(12) |
| Nonlinear endpoint divergence at fixed energy | Deduced from the proved perturbation lemma and (8)–(15) |
| All-data unforced 3D regularity or blowup | Not established |
