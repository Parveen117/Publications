# QG-H249 — Indirect measurement by a travelling cut and its backreaction

12 December 2026

[H248](../native-moving-zero-passenger/THEOREM.md) builds a passenger
from successive moving projectors. With two quantum controls the same
transporter can read a joint phase hidden from both one-cut states.
We derive its disturbance and a sharp sensitivity bound for a specified
class of binary measurements. No intermediate measurement is needed.

## 1. A coherent version of the two excursions

Use H246's angle torus with uniform probability measure,
$\delta=b-a$, $p_j=-i\eta\partial_j$, $\eta>0$ and

$$
 H=p_a^2+p_b^2+U_0+4\kappa\sin^2\delta,\qquad
 i\eta\partial_s\psi=H\psi .
$$

The inertia is diagonal. Assume an ideal controlled interrogation
during which the free evolution can be neglected or separately
compensated. The two excursions act in sequence, first controlled
by $a$, then by $b$. No angle value is read into a classical register.
H248's periodic projectors define smooth multiplication operators for
each step. A passenger launched along the fixed first role returns to
the base sheet. There its state depends only on the difference angle,

$$
 \mathcal V\psi(a,b)=\psi(a,b)\phi(\delta),\qquad
 \phi(\delta)=H_bH_a e_1=(\cos\delta,\sin\delta)^{\mathsf T}.
$$

This is an isometry by pointwise normalization. Within the full
carrier the moving constraint annihilates the joint state after each
link, pointwise in $(a,b)$. A coherence-preserving implementation
with no additional route record is part of this model.

## 2. A terminal bit reads a force quadrature

**H249-T1.** The fixed H248 diagonal receiver with effect $(I+X)/2$
induces the following two multiplication amplitudes on the controls,

$$
 M_\pm(\delta)=(\cos\delta\pm\sin\delta)/\sqrt2,\qquad
 M_\pm^\dagger M_\pm=(1\pm\sin2\delta)/2.
$$

The effects sum to the identity. Writing $p_+$ for the terminal yes
probability, the transfer rate just before the ideal readout satisfies

$$
 \boxed{\frac{d\langle p_a\rangle}{ds}
       =4\kappa\langle\sin2\delta\rangle
       =4\kappa(2p_+-1).}
$$

This follows by differentiating the potential, since
$-\partial_a U=4\kappa\sin2\delta$. The inference needs an independently
tested Hamiltonian and strength. For example, H247's alternative
$U=\kappa D^2/4$ adds $-2\kappa\sin4\delta$ to this force.
The same passenger would miss that contribution.

For the phase pair of H246 let $\sigma=\pm1$. In the angle representation,

$$
 \psi_\sigma=\frac{e^{-i\delta}-i\sigma e^{i\delta}}{\sqrt2}
 =e^{-i\sigma\pi/4}(\cos\delta+\sigma\sin\delta).
$$

Their marginal states and entire energy distributions coincide, while
$|\psi_\sigma|^2=1+\sigma\sin2\delta$. Averaging the effects gives

| Preparation | Yes on the diagonal receiver | Yes on the second role | Initial first momentum slope |
| --- | --- | --- | --- |
| $\sigma=+1$ | $3/4$ | $1/2$ | $+2\kappa$ |
| $\sigma=-1$ | $1/4$ | $1/2$ | $-2\kappa$ |

For equal priors, guessing $+1$ on yes and $-1$ on no succeeds with
probability $3/4$. This is a property of this receiver. The original
joint phase states are orthogonal and an unrestricted joint measurement
could distinguish them perfectly. The deterministic order bit in H248
used two fixed trip orders at one angle, a different discrimination task.

## 3. What information returns to the source?

**H249-T2.** Ignoring the terminal outcome gives the reduced channel

$$
 \mathcal E(\rho)
 =\cos\delta\,\rho\,\cos\delta+\sin\delta\,\rho\,\sin\delta
 =\tfrac12(W\rho W^\dagger+W^\dagger\rho W),\qquad W=e^{i\delta}.
$$

Indeed, summing $M_\pm\rho M_\pm^\dagger$ cancels the crossed terms.
In the angle kernel this multiplies the coherence between two points
by $\cos(\delta-\delta')$. The diagonal stays fixed. In particular the
unconditional instantaneous force at the same angles is preserved.

In Fourier labels $W$ sends $(n,m)$ to $(n-1,m+1)$ and its inverse
gives the opposite shift. The two branches preserve total momentum
exactly. Both individual mean momenta are unchanged. Each individual
variance rises by $\eta^2$ and the covariance drops by $\eta^2$.
The potential mean stays fixed. Hence on every finite-energy input,

$$
 \boxed{\Delta\langle H\rangle=2\eta^2 .}
$$

The identities follow by averaging the two shifts, first on finite
Fourier sums and then in the kinetic form norm. They apply to the
unconditional source state. Conditioning on a particular outcome
generally changes the angle distribution. The energy increase belongs
to the two-cut system in the given units. A complete physical account
would include the apparatus and its interaction energy.

## 4. Minimum disturbance for a calibrated binary response

**Contract.** Allow any smooth periodic isometry that keeps the angles
as controls, $\psi(q)\mapsto\psi(q)\chi(q)$ for $q=(a,b)$, with a
unit vector $\chi$ in a fixed finite-dimensional meter including any
unread auxiliary roles. Use a fixed binary projector $E$. Require the
probability law at every angle, for a chosen visibility $0\le\nu\le1$,

$$
 p(q)=\langle\chi,E\chi\rangle=(1+\nu\sin2\delta)/2 .
$$

Requiring just the two average probabilities in section 2 would be
weaker. We allow no later intervention on the source. The energy
comparison traces out the meter. At visibility below one this class
permits joint controls beyond the two separate excursions of H248.

**H249-T3.** On either $\psi_\sigma$ the minimum increase of the
source energy over this class is

$$
 \boxed{\Delta\langle H\rangle_{\min}
 =2\eta^2\big(1-\sqrt{1-\nu^2}\big).}
$$

The six-link passenger attains the full-visibility bound at $\nu=1$.

**Proof.** Each $\psi_\sigma$ is real up to one constant phase.
Differentiating the lifted wave function, the kinetic cross terms
vanish since $\operatorname{Re}\langle\chi,\partial_j\chi\rangle=0$.
The potential is unchanged, so

$$
 \Delta\langle H\rangle
 =\eta^2\int |\psi_\sigma|^2\sum_{j=a,b}\|\partial_j\chi\|^2\,d\mu.
$$

The binary probability derivative is
$2\operatorname{Re}\langle\partial_j\chi,(E-p)\chi\rangle$.
Since $\|(E-p)\chi\|^2=p(1-p)$, Cauchy–Schwarz implies

$$
 \|\partial_j\chi\|^2\ge
 \frac{(\partial_j p)^2}{4p(1-p)}
 =\frac{\nu^2\cos^2(2\delta)}{1-\nu^2\sin^2(2\delta)}
 =g_\nu(\delta).
$$

At $\nu=1$ use the bound 1 away from the isolated relative-angle
zeros of the denominator, which suffice for integration.
For $0\le\nu<1$ both derivatives attain equality simultaneously
with $\chi=(\sqrt p,\sqrt{1-p})$ and $E$ the first coordinate test.
At $\nu=1$ the signed, smooth vector $\phi$ and diagonal receiver
of section 1 have both squared derivatives equal to 1.

The factor $g_\nu$ is unchanged under $\delta\mapsto\delta+\pi/2$,
so the odd part $\sigma\sin2\delta$ averages away. With
$r=\sqrt{1-\nu^2}>0$ the remaining mean is

$$
 \overline{g_\nu}=1-r^2\overline{(1-\nu^2\sin^2 2\delta)^{-1}}
 =1-r .
$$

For the last step reduce the inverse mean to one quadrant and put
$t=\tan(2\delta)$ there. It equals
$(2/\pi)\int_0^\infty dt/(1+r^2t^2)=1/r$.
There are two derivative contributions, proving T3 including its
separately attained endpoint.

| Visibility | Yes on $\psi_+$ | Yes on $\psi_-$ | Minimum energy increase |
| --- | --- | --- | --- |
| $0$ | $1/2$ | $1/2$ | $0$ |
| $3/5$ | $13/20$ | $7/20$ | $2\eta^2/5$ |
| $1$ | $3/4$ | $1/4$ | $2\eta^2$ |

Randomly discarding a sharp reading afterward cannot undo the source
disturbance in T2. The intermediate optimum uses a changed interaction.

## 5. The cost of seeing the sources only in sequence

**H249-T4.** Suppose the complete meter visits A once and then B
once. Require $\chi(a,b)=V_b U_a\chi_0$ with $U_a,V_b$ smooth
unitaries on a fixed meter, each seeing only its own angle. Retain the
pointwise binary calibration of T3, with no subsequent joint operation.
Set $r=\sqrt{1-\nu^2}$. On either H246 preparation,

$$
 \boxed{\Delta\langle H\rangle_{\rm sequential}
 \ \ge\ \eta^2(\nu^2+1-r)
 =\Delta\langle H\rangle_{\min}+\eta^2 r(1-r).}
$$

**Proof.** At fixed $a$, unitarity of the second encounter makes
$\|\partial_a\chi\|^2=\|U'_a\chi_0\|^2$ independent of $b$.
It must therefore dominate the maximum of $g_\nu(b-a)$ over $b$,
which is $\nu^2$ at $b=a$. For $\partial_b\chi$ use the integrated
bound $1-r$ from T3. Add the two contributions. The same argument
with the visits exchanged gives the reversed-order bound.

For $0<\nu<1$ this is strictly greater than the joint-control optimum.
At $\nu=1$ the H248 construction attains both bounds. At zero signal
a stationary passenger suffices.

**An explicit weaker sequential meter.** Use orthonormal meter roles
$e_0,e_1,e_2,e_3$ and send

$$
 \chi=\alpha e_0+\beta(\cos2\delta\,e_1+\sin2\delta\,e_2),
 \qquad \alpha=\sqrt{(1+r)/2},\quad\beta=\sqrt{(1-r)/2}.
$$

Prepare $\alpha e_0+\beta e_1$. On the active pair $e_1,e_2$ use
$H_{2a}$ followed by $H_{2b}$, fixing the two other roles. Each
response can use H248 with doubled control angle. Read $(I+O)/2$
where $O$ exchanges $e_0,e_2$ and exchanges $e_1,e_3$. This is a
projector and $\langle O\rangle=2\alpha\beta\sin2\delta=\nu\sin2\delta$.
Each squared derivative is $4\beta^2$, giving an upper bound
$4\eta^2(1-r)$ on the minimum for separate visits.

For example, at visibility $3/5$ the joint minimum is $2\eta^2/5$,
while the sequential infimum lies between $14\eta^2/25$ and
$4\eta^2/5$. We do not determine the exact intermediate sequential
optimum. These comparisons keep all unread auxiliary systems in the
isometry. Reusing a source or providing a joint controller changes the
admissible class.

## 6. Scope

This is a conditional indirect measurement of a selected force
quadrature and a bound on its backreaction in H246's periodic model.
The proof uses that particular kinetic normalization, angle-preserving
coupling and receiver calibration. It supplies no universal energy cost
per bit, history authentication, spacetime metric, measured gravity
constant or local gravitational constraint algebra.

[Sources and checks](SOURCE_MAP.md)
