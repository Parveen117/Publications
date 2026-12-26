# Isotropic pressure | An explicit sufficient region for Truth Mines #1247

[Overview](README.md) · [Sources](SOURCES.md)

This section uses the **ordinary isotropic** periodic four-dimensional SU(2)
Wilson integral. It does not identify its coupling with the small Hamiltonian
parameter of [T4](TRANSFER.md). Truth Mines
[#1188](https://github.com/tomato414941/truth-mines/pull/1188) already gives
a stronger direct spectral statement in the strong-coupling region below.
We check a *different premise*, the pressure smallness used by
[#1247](https://github.com/tomato414941/truth-mines/pull/1247).
This exercise gives no extension of the known strong-coupling spectral range.

## P1. The direction of the required inequality

Put $P(t,L)=\log Z(t,L)/(tL^3)$, and let
$D(t,L)=2\log Z(t,L)-\log Z(2t,L)$ at the same coupling.
The exact identity $D/L^3=2t[P(t,L)-P(2t,L)]$ cancels every term independent
of the time extent. Therefore controlling each pressure to additive accuracy
$\delta$ only gives error $4t\delta$ here. The one-loop asymptotic in
[#1286](https://github.com/tomato414941/truth-mines/pull/1286) alone does
not give exponential accuracy in $t$ at fixed coupling.

The external [pressure criterion](https://github.com/tomato414941/truth-mines/blob/6486c63b75a802d232115d0734c098c5aef347d0/TruthMines/ThermalPressure/Gap.lean)
assumes $a,\beta>0$ and

$$
\liminf_{t,L\to\infty}(t+2)e^{at}D(t,L)/L^3=0 .
$$

Its conclusion concerns the centered elementary spatial plaquette in some
even-time periodic weak limit. The interval $(e^{-a},1)$ is empty of spectral
mass, allowing a stationary atom. The separate
[thermal theorem](https://github.com/tomato414941/truth-mines/blob/6486c63b75a802d232115d0734c098c5aef347d0/TruthMines/ThermalPressure/Theorem.lean)
gives $D/L^3\ge c_\beta e^{-tE(\beta)}$ for large sizes. Thus its lower bound
rules out the premise for $a\ge E(\beta)$ and supplies no upper estimate at
smaller $a$.

## P2. A uniform finite-size pressure estimate

For $t\ge8$, $L\ge4$ and $0<q=18\tanh\beta<1$ we have

$$
0\le D(t,L)/L^3\le 96\beta t\,q^{\lfloor t/2\rfloor-2}.
$$

Hence the premise holds for every $0<a<-\tfrac12\log q$. This verifies it
uniformly in spatial size in this region.

**Proof of the comparison.** Use normalized Haar with weight
$\exp(\gamma\sum_p W_p)$ for $0\le\gamma\le\beta$. The optional action
constant cancels in $D$. A single link meets six plaquettes with three
other links each. If a neighbor changes and shares $m$ plaquettes, the
oscillation of the change of the one-link log density is at most $4m\gamma$,
since $|W_p|\le1$.

For two probability densities whose likelihood ratio ranges from $b$ to
$B$ with $b\le1\le B$, total variation is bounded by
$(B-1)(1-b)/(B-b)$ by the chord bound on $(x-1)_+$ and mean one.
The equal-density case gives zero. At fixed $B/b=R$ this expression equals
$(R+1-Rb-1/b)/(R-1)$ and is at most
$(\sqrt R-1)/(\sqrt R+1)$ by arithmetic–geometric mean. Thus the single-link
influence is at most $\tanh(m\gamma)\le m\tanh\gamma$ by the addition law.
Use the matrix of these last bounds. Its row sums are at most $q$.

Identify the two tori on the common slab of links whose starting times are
$-d,\ldots,d$, where $d=\lfloor t/2\rfloor-2$. All terms touching this
slab involve only times $-d-1,\ldots,d+1$, distinct on both tori.
Condition on arbitrary exteriors. Couple the two conditional Gibbs laws by
starting with their product and repeatedly updating one slab link at a time
by maximal coupling of its conditional densities. Each marginal stays
stationary because a conditional redraw preserves its Gibbs law. Maximal
coupling is obtained by sampling the common minimum density first and
the residual densities otherwise.

Write $p_i$ for the disagreement probability, setting it to one outside.
On updating $i$ its new value is at most $\sum_j C_{ij}p_j$ by changing
the neighboring inputs one at a time. Put $d_i=d+1-|s_i|$ on the slab for
starting time $s_i$ and zero outside. Since a neighbor differs by at most
one time step, $w_i=q^{d_i}$ satisfies $\sum_j C_{ij}w_j\le w_i$ inside.
If the largest positive excess of $p_i$ over $w_i$ is $A$, one update
gives excess at most $qA$ at that link and cannot increase the maximum.
After a full sweep the maximum is at most $qA$. Repetition drives the
excess to zero. This estimate on marginal expectations does not need
convergence of the couplings.

A plaquette based at time zero uses four links each at depth at least $d$.
The two expectations differ by at most $8q^d$ by the union bound and the
range of $W_p$. This is uniform over the exteriors and so holds after
averaging them. Translation invariance gives six plaquette orientations
per site. Differentiating the finite partition functions in $\gamma$ bounds
the difference of the normalized pressure derivatives by $48q^d$.
Integrate from zero, where both pressures vanish, and multiply by $2t$.

For the sign, the same kernel derivation as in [T1](TRANSFER.md) with
$\beta_s=\beta_t=\beta$ gives a periodic trace on the invariant space, up
to a constant to the power $t$. Indeed inserting the Haar projector at each
step integrates the time links around the cylinder, and the invariant
multiplication and central convolution commute with it. Positivity by T2
and the trace-class powers give $(\sum_i\lambda_i^t)^2\ge\sum_i\lambda_i^{2t}$.
Finally $q^{\lfloor t/2\rfloor-2}\le q^{-5/2}e^{t\log(q)/2}$, which proves
the asserted limit after any polynomial time factor in the stated interval.

**Scope check.** At $\beta=1/36$, $q\le1/2$ because $\tanh x\le x$ for
$x\ge0$. One may take $a=1/4$, since $e^{1/2}<2$. At $\beta=1$ the
row-sum argument fails. The test gives no large-$\beta$ pressure estimate,
no conclusion about the uniqueness of a continuum limit and no answer to
the full four-dimensional mass-gap question.
