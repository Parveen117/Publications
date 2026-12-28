# Wilson transfer | A quantitative comparison with the YM93 Hamiltonian

[Overview](README.md) · [Plaquette survival](SURVIVAL.md) · [Pressure](PRESSURE.md) · [Sources](SOURCES.md)

How much of an energy separation survives a change of the time step?
We compare the two operators on the **same** gauge-invariant space. The
Hamiltonian limit of the Wilson transfer is classical. The purpose here is
an explicit error budget for transferring the bound in
[YM93 §5](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md).
The comparison below uses its gap as a stated input. The [survival proof](SURVIVAL.md)
does not require that gap.

## T1. Measure, time and representation

Take a periodic spatial cube of side $N\ge4$, unit spatial spacing, one
positively oriented link per edge, normalized product Haar $\Phi$ on
$SU(2)^{3N^3}$ and the invariant subspace of $L^2(\Phi)$ under site gauge
transformations. The group is the round three-sphere of radius two. Let

$$
K=-\Delta,\quad W_p=\tfrac12\operatorname{Tr}U_p,\quad
V=\theta\sum_{p\ {\rm spatial}} W_p,\quad A=K-V,\quad
v=3N^3\theta,\quad c=1+4v,\qquad\theta\ge0.
$$

Each unoriented plaquette occurs once. Use positive time step $\varepsilon$,
temporal coupling $\beta_t=2/\varepsilon$ and spatial coupling
$\beta_s=\varepsilon\theta$. These are **anisotropic** parameters. In these
Hamiltonian time units the normalized single-step transfer is

$$
M=e^{\varepsilon V/2},\qquad T_\varepsilon=M P M,\qquad
P=\bigotimes_e P_{\beta_t},\qquad
P_\beta(x,dy)=\frac{e^{\beta\,{\rm Re}(x^{-1}y)}}{Z_\beta}\,d\Phi_e(y).
$$

Here real part means the scalar quaternion component, equal to half the trace.
To see the kernel, split the spatial action equally between the two slices.
For fixed time links, the temporal plaquette traces are inner products of the
lower spatial links and the upper links transformed by those site variables.
Change variables on the upper slice by that gauge action. Haar is invariant,
and both the spatial factor and an invariant test function are unchanged.
Integrating over the time links therefore acts as gauge projection, the identity
on our space. The product kernel commutes with this projection by centrality.
The removed positive constants per step shift every energy equally. No extra
normalization is made when comparing absolute energies below.

The full product operator has continuous strictly positive kernel and is
compact self-adjoint. Its top eigenfunction is strictly positive and simple
by the positivity-improving compact operator theorem, hence gauge invariant
by uniqueness. Strict positivity of all convolution multipliers is shown next,
so $T_\varepsilon$ is injective and positive as an operator.
Define $H_\varepsilon=-\varepsilon^{-1}\log T_\varepsilon$ by spectral
calculus on the invariant space. Zero can be an accumulation point of the
transfer spectrum. The logarithm is generally unbounded.

## T2. A bound on every electric mode

Write $\beta=\beta_t$. At spin $j$ put $n=2j+1$. The one-link eigenvalue
is $I_n(\beta)/I_1(\beta)$. Indeed the class angle density is proportional
to $\sin^2 t$, the character is $\sin(nt)/\sin t$, and the normalized
multiplier divides the weighted character integral by $n$ times the weight
integral. Product-to-sum and $I_{n-1}-I_{n+1}=2nI_n/\beta$ give the ratio.
We use the ordinary modified Bessel functions and Peter–Weyl decomposition.
All multipliers are positive. The Casimir is $j(j+1)$ in this metric.

For integers $l\ge1$, let $u_l=I_{l+1}/I_l$ and $a=l+1/2$.
By the integral formula for $\beta^{-l}I_l$ and its logarithmic derivative,
$u_l$ is the mean of $z$ for density proportional to
$e^{\beta z}(1-z^2)^{l-1/2}$ on $[-1,1]$. Thus $0<u_l<1$ and
$u_l'$ is its variance. Integrating the derivative of
$e^{\beta z}(1-z^2)^{l+1/2}$ gives

$$
u_l'=1-2(a/\beta)u_l-u_l^2>0,\qquad
1-a/\beta\le u_l\le(1+a/\beta)^{-1}.
$$

For the upper bound take the positive quadratic root
$1/(\sqrt{1+(a/\beta)^2}+a/\beta)$. For the lower, $f=1-a/\beta$
is nonpositive until $\beta=a$ and thereafter is a strict subsolution since
$f'=a/\beta^2<a^2/\beta^2=1-2(a/\beta)f-f^2$. First contact from above
would contradict this strict derivative inequality.

For a tensor mode write $k=\sum_e j_e(j_e+1)$ and $p$ for the product of
its one-link multipliers. Telescoping each ratio into $u_l$ for
$1\le l\le 2j_e$ gives $\sum_{e,l}(l+1/2)/\beta=\varepsilon k$.
The product upper bound and $1-\prod u_l\le\sum(1-u_l)$ yield

$$
\frac{k}{1+\varepsilon k}\le K_\varepsilon(k):=\frac{1-p}{\varepsilon}\le k .
$$

In operator notation $K_\varepsilon=(I-P)/\varepsilon$.
Put $R_\varepsilon=(c+K_\varepsilon)^{-1}$ and $R=(c+K)^{-1}$.
The difference of reciprocal bounds is at most $\varepsilon$, since its
largest possible value at $k$ is
$\varepsilon k^2/[(c+k)(c+k+c\varepsilon k)]$.
Hence $\|R_\varepsilon-R\|\le\varepsilon$, including all large spins.

## T3. The logarithmic resolvent

**Claim.** For $\varepsilon c\le1/4$,

$$
\|(c+H_\varepsilon)^{-1}-(c+A)^{-1}\|\le4\varepsilon .
$$

**Proof.** Put $G=(I-T_\varepsilon)/\varepsilon$ and
$Z=(1+\varepsilon c)(e^{-\varepsilon V}-1)/\varepsilon$.
Direct multiplication gives $c+G=M(c+K_\varepsilon+Z)M$.
Since $\varepsilon v\le1/16$, $e^{\varepsilon v}\le16/15$ by the
geometric series. Thus $\|Z\|\le4v/3\le c/3$. Taylor's remainder yields
$\|Z+V\|\le\varepsilon cv+(2/3)\varepsilon v^2\le(7/6)\varepsilon cv$.

Write $U_\varepsilon=(c+K_\varepsilon+Z)^{-1}$, $U=(c+A)^{-1}$.
Multiplication on both sides verifies the exact identity

$$
U_\varepsilon-U=(I+R_\varepsilon Z)^{-1}
\big[R_\varepsilon-R-R_\varepsilon(Z+V)R\big]\,(I-VR)^{-1}.
$$

The two outer norms are at most $3/2$ and $4/3$ by Neumann series. The
middle norm is at most $(1+7/24)\varepsilon$. Consequently the difference
is at most $31\varepsilon/12$. Replacing $U_\varepsilon$ by
$M^{-1}U_\varepsilon M^{-1}$ costs at most
$(e^{\varepsilon v}-1)3/(2c)\le2\varepsilon/5$, by expanding one side
at a time. The sum is less than $3\varepsilon$.

Finally compare scalar resolvents for each transfer eigenvalue $\lambda$.
For $0<\lambda\le1$, set $a=1-\lambda$, $b=-\log\lambda$.
Then $a\le b\le a/(1-a)$, so the difference of the reciprocals with
denominators $c+a/\varepsilon,c+b/\varepsilon$ is at most
$\varepsilon$ (at $a>0$ use $1/a-1/b\le1$).
For $1<\lambda\le e^{\varepsilon v}$ the two denominators are at least
$c/2$, and $0\le\lambda-1-\log\lambda\le(\lambda-1)^2/2$.
Thus the difference is at most $2(16/15)^2(v/c)^2\varepsilon\le\varepsilon$.
The estimates extend to the accumulation point by continuity of the
reciprocals. Adding the bounds proves the claim. No commutation of $V$ and
the convolution was used.

## T4. Explicit transfer of the gap

Order the energies from the bottom with multiplicities on the physical space.
For $i=0,1$, $-v\le E_i(A)\le3+v$ by the trial space spanned by the constant
and a plaquette $W$ with $KW=3W$. Hence $c+E_i(A)\le4c$.
Both logarithmic and limiting resolvents are compact, the first because the
transfer eigenvalues tend to zero and the second by compact ellipticity.
Min–max changes each of the first two resolvent eigenvalues by at most
$4\varepsilon$. If $\varepsilon\le1/(32c)$ they remain at least $1/(8c)$,
while the reference values are at least $1/(4c)$. Inverting gives

$$
|E_i(H_\varepsilon)-E_i(A)|\le128\varepsilon c^2,\qquad
\operatorname{gap}H_\varepsilon\ge\operatorname{gap} A-256\varepsilon c^2 .
$$

Insert the [YM93](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md)
finite Hamiltonian inequality $d(\theta)=1/2-32\theta-520\theta^2\ge16/125$.
The ground state of $A$ is invariant by uniqueness. Restricting the full
gap to gauge-invariant vectors preserves the lower bound. Therefore

$$
0\le\theta\le1/100,\qquad
\varepsilon\le\frac1{4000(1+12N^3\theta)^2}
\quad\Longrightarrow\quad
\operatorname{gap} H_\varepsilon\ge\frac8{125}.
$$

This is an explicit sufficient time-step schedule. It is volume-dependent.
For example at $N=5,\theta=1/100$ the bound permits
$\varepsilon=1/1024000$. The gap is measured in the declared Hamiltonian
time units. The per-step transfer separation shrinks with the time step.

At fixed $N$, T3 also gives convergence of the simple vacuum projection by
isolating its resolvent eigenvalue with a contour and using the resolvent
identity there. For $n\varepsilon\to s>0$, $T_\varepsilon^n\to e^{-sA}$
in norm. Indeed apply $x\mapsto e^{-s(1/x-c)}$ extended by zero at zero to
the resolvents. These functions converge uniformly for times tending to $s$
on $[0,(c-v)^{-1}]$ by joint continuity on a compact positive time interval.
This justifies the time limit for bounded insertions at fixed volume.

**Further result.** [U1–U5](UNIFORM_GAP.md) give an independent gap
of 16/125 at steps up to 1/100 throughout this coupling range. The stronger
step range there concerns a gap estimate. It does not improve the error
bound for the full resolvent comparison above.

## T5. Boundary of the comparison

This is a vacuum transfer on a spatial lattice. To identify it with a periodic
time calculation first take the long temporal cylinder at fixed parameters.
The smooth integral kernel is Hilbert–Schmidt. In the normalized transfer
$T_\varepsilon/\lambda_0$ the remaining eigenvalues have supremum $r<1$,
so the trace norm of the remainder of its $m$th power is at most
$r^{m-2}\sum_{i>0}(\lambda_i/\lambda_0)^2$ for $m\ge2$.
Thus inserting a growing empty interval in the periodic trace gives the
vacuum expectation after normalization. No convergence speed uniform in all
parameters follows. Compare Truth Mines [#1484](https://github.com/tomato414941/truth-mines/pull/1484)
and [#1064](https://github.com/tomato414941/truth-mines/pull/1064).

Here $\beta_s/\beta_t=\varepsilon^2\theta/2$. Isotropy would require
$\theta=2/\varepsilon^2$, outside T4's window. T3 controls a shifted resolvent.
It does not transport the separate YM93 Schur memory inequality to arbitrary
Wilson couplings. Spatial continuum existence, relativistic reconstruction
and a full continuum gap remain open in this work.
