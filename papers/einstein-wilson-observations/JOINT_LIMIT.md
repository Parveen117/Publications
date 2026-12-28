# One joint limit for local Wilson observations and a scaling obstruction

[Overview](README.md) · [Uniform gap](UNIFORM_GAP.md) · [Plaquette survival](SURVIVAL.md) · [Sources](SOURCES.md)

[YM66, T3–T4](../yang-mills-certified-benchmark/YM66_LOCAL_VACUUM_LIMIT.md)
removed distant face couplings to identify a single local vacuum and heat
history in an earlier Hamiltonian window. We use its spatial comparison idea
directly on the Wilson cylinder of [U1](UNIFORM_GAP.md). Our statement is
restricted to bounded multiplication readouts. It does not include every
bounded operator on a local Hilbert space.

## J1. A common spatial buffer for every positive time step

Assume $|\theta_p|\le1/100$ and $0<\varepsilon\le1/100$ as in U1.
Give the link graph an edge for each pair of distinct links on a common
allowed elementary spatial face, even when its coupling vanishes. For a
bounded measurable representative $F$ of a finite list of link-time coordinates use
pointwise suprema and let
$\mathcal O(F)=\sum_{i,t}\delta_{i,t}F$. Delete any set of allowed spatial faces
at every time of the finite free-end cylinder. Let $D$ be the link-graph
distance from the spatial support of $F$ to the links incident to the
deleted faces. An empty deletion gives zero error.

**Claim.** The original and deleted expectations, on the cylinder or in
the corresponding vacua, differ by at most

$$
\mathcal O(F)\frac{b_* Q_0^D}{1-Q_0},\qquad
Q_0=\frac{4016}{6125},\qquad b_*=\frac{251}{1225}.
$$

**Proof.** With fixed exterior, delete one field contribution at one time
in the conditional law of a column. U2–U3 bound the resulting change of
a test function by the sum of its coordinate oscillations times
$(\eta\varepsilon/2)D(t-s)$, using $D(\cdot)$ for the temporal kernel
of U3. The argument holds at every intermediate field during deletion.
Sum over the finitely many changed faces and times. At most four faces are
incident to a link and $\sum_u D(u)\le2m/(1-p)$. Thus the direct change
cost vector $b$ vanishes off the affected columns and satisfies

$$
0\le b_{i,t}\le 4(\eta\varepsilon/2)\,2m/(1-p)\le b_* .
$$

The factor $\varepsilon$ here cancels the growth of the temporal block.
Let $K,K'$ be the original and modified random-column redraws, and $d$
the number of links. Then
$\|(K'-K)F\|_\infty\le\delta(F)^\top b/d$.
Iterate the expectation identity of U5 using the unweighted inequality
of U4. With $A=(1-1/d)I+C/d$ the sum is bounded by

$$
\delta(F)^\top \sum_{j\ge0} A^j b/d
=\delta(F)^\top(I-C)^{-1}b
=\delta(F)^\top\sum_{k\ge0}C^k b .
$$

The remainder vanishes by the unweighted contraction. Each factor $C$
moves at most one edge in the spatial graph. On the support of $F$ the
terms with $k<D$ vanish. The rest sum to the stated bound by the row
sum $Q_0$. Temporal padding as in U5 gives the vacuum version. All constants
are independent of the number of intermediate time steps.

## J2. Unique limits for local words

Fix an infinite spatial face profile in this coefficient range. Consider
centered periodic or open cubes agreeing with the profile on every fixed
interior cube eventually. Observation supports remain fixed in the interior.
Use the vacuum at each finite volume and step. A word consists of fixed
bounded gauge-invariant multiplication functions $F_0,\ldots,F_k$ at
successive times with integer gaps $n_j\ge0$. Write
$R_\varepsilon=T/\lambda_0$ and take the expectation

$$
\langle h_\varepsilon,F_0 R_\varepsilon^{n_1} F_1
\cdots R_\varepsilon^{n_k} F_k h_\varepsilon\rangle .
$$

As the spatial side tends to infinity and $\varepsilon\downarrow0$ at
**arbitrary relative rates**, if $n_j\varepsilon\to s_j\ge0$ for each
$j$, this word has one limit independent of the sequence. In this paragraph
the boundary in time has already been sent to the vacuum at each pair
of parameters. The result includes simultaneous insertion times.

**Proof.** Regard the word as a product of functions in a padded cylinder.
For real inputs the total oscillation is bounded by
$2\sum_j|\operatorname{supp} F_j|\prod_i\|F_i\|_\infty$,
where the support size counts spatial links. This bound survives coincident
times. For complex inputs apply the comparison to real and imaginary parts.
Choose a fixed interior open cube and delete all faces not entirely on its
links. The remaining cylinder factors into the open cube and independent
outside chains, so J1 bounds the change in the word uniformly in step, volume
and temporal padding. Increasing the cube makes its buffer distance to the
observation tend to infinity. One graph move changes link midpoint by at
most one lattice unit, and the cube can be placed away from the periodic seam.

At that **fixed** open cube use T2–T4. The arguments there use the free
product Casimir and a bounded multiplication potential, with $v$ replaced by
$\sum_p|\theta_p|$. They require no translation symmetry. They give norm
resolvent convergence of the logarithmic transfer to $A=K-V$, convergence
of the simple ground projection and ground energy, and norm convergence
of each positive-time centered heat operator. Choose positive vacuum
vectors, so the vector convergence follows from projection convergence.

For a gap tending to zero, strong convergence to the identity suffices.
Indeed cut off the spectrum of the centered Hamiltonian above a fixed
energy by a continuous compactly supported function equal to one near zero.
Cutoff operators converge in norm by the resolvent comparison and scalar
continuous functional calculus. For a fixed vector choose the cutoff large
enough to make its limiting omitted norm arbitrarily small. On the retained
energies the exponentials tend uniformly to one, and on the remainder the
difference has norm at most two. Thus the centered heat factors tend strongly
to the identity. Products of finitely many uniformly bounded, strongly
converging factors converge strongly by telescoping on each fixed vector.

Consequently each fixed interior word has a single Hamiltonian limit.
To compare two possible sequences, use the same interior cube for both,
take their limits there and bound the two exterior errors by J1. Sending
the buffer distance to infinity makes the difference vanish. The same
estimate makes a single sequence Cauchy. This proves existence and
uniqueness for the specified words.

## J3. Spectral consequence for the plaquette

Take a homogeneous $0\le\theta\le1/100$. [S1–S6](SURVIVAL.md) supply
tightness along every such joint sequence for the spectral measures of
$Wh_\varepsilon$ in the variable $E$ of the centered logarithmic transfer.
J2 fixes their mass and each positive-time Laplace transform. Indeed,
for $s>0$ choose integer times approaching $s$ in step units. The functions
$e^{-n\varepsilon E}$ converge uniformly on $E\ge0$ to $e^{-sE}$, by
first truncating at large energy. Two candidate limits push forward under
$x=e^{-E}$ to finite measures on $[0,1]$ with identical power moments
including degree zero. Uniform polynomial approximation gives equality
on continuous functions and hence equality of measures. The map is
injective with measurable inverse on $(0,1]$. Tightness plus this uniqueness
gives weak convergence of the full sequence.

The resulting local measure has

$$
\nu((0,16/125))=0,\qquad
\nu((2,4))\ge13143/62500,\qquad
C(1/4)-C(1/2)\ge7/300 .
$$

The first assertion follows by weak convergence on the open interval
using U1. The other two follow from S6's moment estimates on the limit
itself. Centering changes only the stationary mass. This is a unique
local spectral law for the stated spatial lattice and observable.
No assumption of an infinite-volume trace or a unique continuum field
is used.

## J4. What happens if the spatial lattice is now refined?

The calibration in
[YM77, equations 1–3](../yang-mills-certified-benchmark/YM77_PHYSICAL_SMEARING_AND_CONTINUUM_SURVIVAL.md)
takes the Hamiltonian scale $\kappa_a$ and coupling $\theta_a$ to satisfy
$\kappa_a\sqrt{\theta_a}=c/a$ for fixed $c>0$ and spatial spacing $a$.
The following is a **conditional test of that calibration**. If applied
to the Wilson transfer, one Hamiltonian step corresponds to physical
duration $\varepsilon/\kappa_a$. Suppose the trajectory stays in
$0<\theta_a\le1/100$ and $0<\varepsilon_a\le1/100$. Then

$$
\operatorname{gap}\,[\kappa_a(H_a-E_{0,a})]
\ge \frac{16}{125}\kappa_a
\ge \frac{32c}{25a}.
$$

Let $f_a,g_a$ be vacuum-orthogonal vectors with norms bounded by a fixed
polynomial in $1/a$. For any fixed positive physical time $s$ the absolute
value of their centered heat matrix element is bounded by

$$
\|f_a\|\|g_a\|\exp(-32cs/(25a))\longrightarrow0 .
$$

This follows directly from the spectral theorem. It also holds for integer
step separations with physical durations tending to $s>0$, using $s/2$
eventually. No fixed bounded positive physical energy band can retain
mass on this path. Spatially averaging a polynomial number of bounded
plaquettes with polynomial coefficients still meets the norm hypothesis,
even after centering. This time-domain obstruction complements the distance
estimate in [YM65, T6](../yang-mills-certified-benchmark/YM65_SPATIAL_RESPONSE_LOCALITY.md).

The interval $(2,4)$ in J3 uses **Hamiltonian** energy units at fixed
spatial spacing. Those energies are rescaled in J4. There is no contradiction.
A trajectory retaining a finite physical excitation under the YM77 calibration
must escape at least one of the uniform-window assumptions. This argument
does not decide what happens when $\theta_a$ grows, nor establish relativistic
reconstruction or the four-dimensional continuum mass gap.
