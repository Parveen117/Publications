# ES-34–36 · Must orientation return with the records?

**24 December 2026 · Finite contacts and smooth comparison**

[ES-31–33](COLLECTIVE_SCREEN.md) derive the contact update, the closest-axis choice and an exact signed readout of its curvature. We now let the transport rule vary. During four identical AB contacts the source records return exactly. Even so, **every continuous local transport of the specified kind reverses the marker on at least one preparation**. Which preparation reverses it can depend on the law.

## ES-34 · A collective test for any number of records

Let $w_j\in\mathbb R^2$ be the centered records, $S=\sum_j w_jw_j^\top$, $M=\operatorname{tr}S>0$. Suppose all pairs can be tested. For every unordered triple $i<j<k$ take one curvature component $C_{ijk}$ with contacts $ij,jk$ in that order, as in ES-32. With $d_{ijk}=\det[z_i-z_j,z_k-z_j]$,

$$
\boxed{\sum_{i<j<k} C_{ijk}^2
=\frac{m\,\det S}{4M^2}\le\frac m{16},\qquad
\sum_{i<j<k}\frac{d_{ijk}^2}{2}=\frac m2\det S.}
$$

**Proof.** Form the real matrix with rows $(1,w_{jx},w_{jy})$. Its Gram matrix is $\operatorname{diag}(m,S)$ since the records sum to zero. Its three-row minors are the signed determinants above up to sign. Cauchy–Binet gives the second formula. Divide by $2M^2$ for the first and bound the product of the two eigenvalues of $S$ at fixed trace. Equality in the upper bound requires equal eigenvalues, achieved for example by a regular polygon for $m\ge3$.

Thus **all** these components vanish exactly for records on one affine line. This is a condition on the responses at a preparation. It does not assert that the whole connection is flat. The sum is over specified contacts and is not a basis-independent norm on the entire tangent space. If only a sparse graph can be tested, vanishing can hide a turn. On the path with records $(1,0,0,i)$ both available triples have a zero contrast although the records are noncollinear. For a connected graph with every edge contrast nonzero, collinearity propagates through consecutive incident edges if all their responses vanish.

## ES-35 · A finite return theorem independent of closest-axis alignment

Use three centered records in the $b_0,d_0$ basis of ES-33. Prepare $n_0(p)=\sqrt{1-p}\,b_0+\sqrt p\,d_0$ for $0\le p\le1$ and apply the same positive AB contact four times. A representative at cut $j$ is

$$
n_j(p)=\sqrt{1-p}\,b_0+i^j\sqrt p\,d_0,\qquad P_j=n_j n_j^\dagger .
$$

In particular $n_4=n_0$. The mean, scale and all original coordinates return. This repeats AB and leaves C as a reference. The alternating AB, BC word of [IF-2](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/WINDING.md) has a different source return. For the closest-axis rule each step contributes $(1-p-ip)/|1-p+ip|$ relative to the shown representatives. The carried marker returns multiplied by

$$
\boxed{H_4(p)=\frac{(1-p-ip)^4}{((1-p)^2+p^2)^2}.}
$$

| Contrast share $p$ | Finite marker return $H_4$ | Original records |
|---|---|---|
| $0$ | $1$ | Unchanged |
| $1/5$ | $(161-240i)/289$ | Unchanged |
| $1/4$ | $(7-24i)/25$ | Unchanged |
| $1/2$ | $-1$ | Unchanged |
| $3/4$ | $(7+24i)/25$ | Unchanged |
| $1$ | $1$ | Unchanged |

The replacement $R\mapsto-R$ conjugates these values. The continuous lift of the angle is $\gamma_4(p)=-4\arg(1-p+ip)$ with the first-quadrant choice. Its derivative is $-4/((1-p)^2+p^2)$, and the angle runs from $0$ to $-2\pi$. This is one negative winding **as the preparation varies**. At a fixed preparation a single four-cut run gives just one phase. A full winding cannot be read from that one phase.

### What survives other choices?

Take **any** rule mapping the input unit axis to a unit axis on the next screen, defined continuously for every ordered pair of nonorthogonal screens on this two-mode family. Require that a common rotation of the incoming axis rotates the answer by the same angle and that a stationary screen leaves the axis unchanged. The rule receives the two screens and the axis alone. No optimality, unitary covariance, prescribed phase correction or smooth interpolation of a physical trajectory is required.

Relative to normalized projection the rule differs by a continuous factor $f(P,Q)$ of modulus one with $f(P,P)=1$. The ratio is independent of the incoming axis by phase equivariance. Its contribution to the return is $\prod_{j=0}^3 f(P_j,P_{j+1})$. Every factor is a loop in $p$ based at one, since $P_j=P_{j+1}$ at $p=0,1$. To contract it, replace the second screen by the ray of

$$
\sqrt{1-p}\,b_0+i^j e^{is\pi/2}\sqrt p\,d_0,\qquad 0\le s\le1.
$$

The squared overlap with the first is $1-2p(1-p)(1-\cos(s\pi/2))\ge1/2$. The endpoints in $p$ remain stationary rays. At $s=0$ the factor is one. Hence all four correction factors have zero winding. The return for the alternative rule still has winding $-1$ and must hit $-1$ somewhere. Indeed a map omitting $-1$ would admit a continuous angle in $(-\pi,\pi)$ and have winding zero.

**Consequence for a static choice of axes.** At a reversing preparation, assign one axis to each of the four screens, returning to the same label at the end. The principal phase discrepancies of those labels with the transported labels sum to $\pi$ modulo $2\pi$. At least one has magnitude at least $\pi/4$. Choosing successive labels to distribute the discrepancy equally attains $\pi/4$. This bound refers to consistency with a given transport. It assumes no minimum angular step in nature.

**What changes the conclusion?**

- Use the whole source action as a separate instruction, $v'=T_{AB}v$. The marker always returns after four contacts. At $p=1$ the screen is stationary but the marker is actively turned by $i$. This fails the stationary-screen condition. Preserving handedness alone permits this choice.
- Restrict to one chart and reset to its section, preserving the incoming angle relative to that section. This gives path-independent comparison in the chart. It cannot cover both poles continuously. Allowing orthogonal jumps also destroys the unique nearest-axis prescription there.
- Two roles alone have only a single centered ray. Even when $K,L$ anticommute, no such family of centered screens remains. A third role supplies an internal reference.

### A bounded-error finite check

For the stated closest-axis law, $|\gamma'_4|\le8$. Sampling $p=0,1/4,1/2,3/4,1$ therefore bounds each true adjacent increment by $2$ radians. At exact settings, with a common reference at the identified endpoints and angular errors at most $1/2$ radian per sample, the lifted noisy increments have magnitude at most $3<\pi$. Taking principal differences therefore gives the correct winding, with the same endpoint used twice. The five values alone do not exclude an unobserved extra turn in a different model. Such a measurement needs a variation bound or finer independent calibration.

## ES-36 · Curvature forced somewhere, with no prescribed local density

For the smooth comparison let

$$
n(p,\theta)=\sqrt{1-p}\,b_0+\sqrt p\,e^{i\theta}d_0 .
$$

At each end of the cylinder all values of $\theta$ name the same ray. The quotient is the full sphere of centered three-record rays. For the closest-axis connection of ES-32, direct differentiation gives

$$
A_N=p\,d\theta,\qquad \mathcal F=dp\wedge d\theta,\qquad
H_{\rm smooth}(p)=e^{-2\pi i p}.
$$

Here $p,\theta$ are two independent parameters. A single trajectory has no local two-form of its own. The screen can instead be prepared at nearby values of $p$ and probed in angle. In these coordinates the AB flow is $\partial_\theta$ and the BC flow changes $p$ at rate $-C$. Therefore $\mathcal F(X_{AB},X_{BC})=C$, agreeing with the finite signed-gap test. The rotation of a parallel marker has the opposite sign to integrated connection curvature.

### The total is fixed by the overlap of the two charts

Allow any smooth local comparison linear in path velocity and equivariant in phase, so in a local representative its law is $\dot\alpha=-A(\dot P)$. When the representative is rotated by $e^{i\chi}$, the marker angle becomes $\alpha-\chi$ and $A$ changes to $A+d\chi$. Use the displayed representative near $p=0$ and $e^{-i\theta}n$ near $p=1$. These are regular in their respective complex ratio coordinates. On the overlap $A_S=A_N-d\theta$, for **every** such rule. Stokes on the two halves oriented by $dp\wedge d\theta$ gives

$$
\boxed{\int_{\rm sphere}\mathcal F=\oint_{p=1/2}(A_N-A_S)
=\int_0^{2\pi}d\theta=2\pi .}
$$

So no smooth phase connection covering this full family can be flat everywhere. For example adding $\lambda p(1-p)d\theta$ to both local forms is regular at the poles and changes the density to $1+\lambda(1-2p)$ while preserving the total. Smoothness at a pole follows because the vanishing factor cancels the radial denominator of $d\theta$ in the corresponding ratio coordinate. This example also shows why the local IF-10 identity uses the specified transport. The global result needs the full sphere of relative states, the specified phase identification and a regular comparison. It does not require a spacetime metric.

### Sampling a turn

For $N\ge3$ successive equal increments $2\pi/N$ of the relative angle, closest-axis alignment gives

$$
H_N(p)=\left(\frac{1-p+p e^{-2\pi i/N}}{|1-p+p e^{2\pi i/N}|}\right)^N .
$$

At $N=2,p=1/2$ the edges are orthogonal. For $N\ge3$ put $u=\pi/N$, $a=2p-1$. Factoring $e^{iu}$ from the positive overlap gives the unwrapped finite angle $-\pi-N\arctan(a\tan u)$. The smooth angle is $-\pi-\pi a$. Since the derivative in $t$ of $\arctan(a\tan t)-at$ is $a(1-a^2)\sin^2 t/(\cos^2 t+a^2\sin^2 t)$, integration gives

$$
|\gamma_N-\gamma_{\rm smooth}|
\le\frac{\pi^3 |a|(1-a^2)}{3N^2\cos^2(\pi/N)}.
$$

At $p=1/4$ four projections give $(7-24i)/25$ and smooth tracking gives $-i$. A measured difference here can reflect sampling alone.

## Replay from a measured triple

Run the following in Python from this directory. Only the initial acquisition reads the records. The four following comparisons receive the current scalar state and the marked axis. They are predictions conditional on the same contact law and no intervening kick.

```python
import sympy as s
from orientation import observe, carry

state = observe([[1, 0], [0, 0], [-1, 0]])
initial = s.Matrix([1, 0, -1])/s.sqrt(2)
axis = initial
for _ in range(4):
    state, axis = carry(state, axis, "AB")
print(state)
print(s.simplify((initial.H * axis)[0]))
```

The final state is $(1/4,1/4,0)$ and the relative axis is $(7-24i)/25$. The functions accept exact coordinates. The reconstruction checks exact feasibility and rejects off-surface inputs. Use `gap_bounds` for the separate bounded-error test on signed gaps. A noisy fitted trajectory would require a further estimator.

## How to test and interpret the result

Use three coherent two-component records with separately calibrated gains and relative axes. Hold one preparation fixed across the two signed AB interventions and record the unnormalized BC gaps. Withhold the third comparison for a direct test of the ES-33 recurrence. For the loop, carry a reference frame separately from the source and compare it with a held initial reference. Repeat with sign reversed and with direct source transport. Monitor full source return, leakage, common offsets and the availability of an external phase label. The alternative transport can erase the marker discrepancy even with identical final sources. None of these proposed trials is reported as measured data.

This geometry has classical precedents. The projective construction is the Hopf circle bundle on the two-mode family. Compare [Simon on holonomy](https://doi.org/10.1103/PhysRevLett.51.2167), [Aharonov and Anandan on cyclic ray evolution](https://doi.org/10.1103/PhysRevLett.58.1593), [Rabei et al. on overlap products and geometric phase](https://doi.org/10.1103/PhysRevA.60.3397) and [Ashtekar and Schilling on projective geometry](https://arxiv.org/abs/gr-qc/9706069). The EMK calculations here connect the signed contact measurements, IF-10 potential, closed three-reading updates and a finite winding obstruction. We make no literature-wide priority claim.

The observable is orientation relative to an initial axis. Reversing the contacts retraces the nearest-axis comparisons. No irreversible entropy production follows. [The gravity gate map](../../QUANTUM_GRAVITY_GATE_MAP.md) distinguishes screen curvature from a spacetime connection. A physical identification would need independent metric and clock observables, matter dynamics and a predicted relative acceleration tested against alternative receiver laws.

[Python implementation](orientation.py) · [Exact verification](verify_orientation.py) · [Reference record](orientation.json)
