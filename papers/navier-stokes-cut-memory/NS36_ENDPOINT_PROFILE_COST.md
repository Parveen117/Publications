# NS-36 — Initial-scale cost of the nonlinear logarithmic endpoint

9 December 2026. NS-35 is a genuine nonlinear negative result for
an **energy-only** positive-middle-strain endpoint allowance.
Its complete initial profile changes with the family index.
This stage computes one explicit profile cost and records the
weight threshold of the microscopic quadratic-error method.
It does not strengthen the 3D continuation claim.

## 1. Exact gradient-energy scale of the packets

For the NS-32 packet `F_s=s(v_s,theta_s)`, Fourier Parseval
and (9) give, with `k` the planar Fourier index,

\[
 \|\nabla F_s\|_2^2
 =s^2(2\pi)^4\sum_{k\ne0}|k|^2
  \left({k_1^2k_2^2\over|k|^2}+4k_2^2\right)
  e^{-8\pi^2s|k|^2}.                               \tag{1}
\]

Gaussian annulus counting, as in NS-31/32, shows that
for sufficiently small `s`,

\[
 c s^{-1}\le\|\nabla F_s\|_2^2\le C s^{-1}.
                                                        \tag{2}
\]

All gradient cross pairings of two packets are
nonnegative: each Fourier coefficient in NS-32 (9) is
multiplied only by the positive factor `(2*pi)^2*|k|^2`.
With `H_n=sum_(j=j0)^m j^(-1)F_(4^(-j))`,
`m=j_0+n-1`, the last diagonal term and (2) imply

\[
 \|\nabla H_n\|_2^2\ge c{4^m\over m^2}.
                                                        \tag{3}
\]

For the reverse bound, the triangle inequality and
`||grad F_(4^(-j))||_2<=C*2^j` give

\[
 \|\nabla H_n\|_2
 \le C\sum_{j=j_0}^m{2^j\over j}
 \le C'{2^m\over m};                              \tag{4}
\]

the final estimate follows by splitting at `m/2` and
summing a geometric tail. Thus (3)–(4) match up to
constants. The passive reservoir `b` of NS-35 is even
in `y`, while the packet vertical scalar is odd in
`y`; their gradient pairing is zero by parity. Its
own gradient has `||grad b||_2^2=2*pi^2`.
Consequently the **exactly fixed-energy** NS-35 data
`f_n=rho*H_n+beta_n*b` satisfy

\[
 \|\nabla f_n\|_2^2
 =\rho^2\|\nabla H_n\|_2^2
     +2\pi^2\beta_n^2
 \asymp_{\rho,E_0}{4^m\over m^2}
 \quad(n\longrightarrow\infty).                    \tag{5}
\]

If `K_n=1+||grad f_n||_2`, then `log K_n` is comparable
to `m` and `log log K_n` to `log m`. NS-35 therefore
gives an explicit necessary growth test: a bound of the form

\[
 \int_0^T\|\lambda_2^+(S(u(t)))\|_\infty dt
 \le F(E_0,\nu,T,1+\|\nabla u_0\|_2)                \tag{6}
\]

valid for every smooth periodic datum would, **along this
particular family**, have to allow at least

\[
 F(E_0,\nu,T,K_n)\ge c_{E_0,\nu,T}\log\log K_n-O(1).
                                                        \tag{7}
\]

This is only a lower requirement on any such upper
allowance; it is not a matching estimate or an assertion
that a profile-dependent allowance is impossible.

## 2. Why the coefficient `1/j` is a threshold for this proof

In the NS-34 microscopic lemma, the nonlinear tail error at
the `j`th time window is controlled by a constant times the
**squared** `L^2` tail, while the heat signal is proportional
to the current weight `a_j`. A sufficient fixed-amplitude
condition for this *specific perturbation proof* is

\[
 \sup_{j\ge J}
 {\sum_{k\ge j}a_k^2\over a_j}<\infty,
 \quad\text{with the active amplitude chosen small enough}.
                                                        \tag{8}
\]

The low-packet `C^3` term also needs its squared size
small relative to `a_j`; geometric spacing and monotone
weights comparable on adjacent rungs ensure that part.
For `a_j=j^(-alpha)` with `1/2<alpha<=1`, the ratio in
(8) has order `j^(1-alpha)`. It is bounded at `alpha=1`
and grows for `alpha<1`. At `alpha>1`, the weight sum
converges, so no divergent endpoint follows from these
windows. The `1/j` choice is therefore the divergent
threshold within this **quadratic-tail argument**.

Failure of (8) for heavier weights is a limit of the
estimate, not proof that the actual nonlinear integral is
bounded or that stronger scale cancellations cannot work.
The NS-26 full high-pass net-source time budget remains
the separate all-data 3D gate.

| Claim | Status |
| --- | --- |
| Gradient cost (1)–(5) | Exact Parseval, positivity and geometric sums |
| Necessary profile growth (7) | Direct application of NS-35 along its family |
| `1/j` threshold of this perturbation proof (8) | Exact tail-sum comparison, no claim about other methods |
| All-data 3D regularity or blowup | Open |
