# SHDO-1–7 — Śūnya distinguished observer modular propagation and alias control

31 December 2026 IST · Author: Monty.

Continuation of [SHAR, PR #461](https://github.com/Monty-Dabas/Publications/pull/461),
head 2e88fdd4a133719ce1b7b955018634fb85c2c66c, pinned theorem
blob 257572506d8841569ec2e45d22e20b6b396b2c54, verifier
blob a805b9991c8496160a48a79c396fa6ce2b515ce0.
Frozen folded source, Lambda tower and dynamic cut unchanged.
No new foundation or equating an auxiliary phase with the EMK
observer tensor. **RH OPEN.**

## 0. Actual arithmetic and the distinguished direction

For z=t+iy, fixed t>0, use SHAR's genuine prime weights

    w_p(z)=log(p)/sqrt(p) exp[-log(p)^2/(4z)],
    P_theta(z)=sum_p w_p(z) exp(i p theta), theta modulo 2pi.

The distinguished P_0 is SHOC's true-prime sum P_1; the
subscript 0 now refers to the auxiliary phase angle.
All sums are absolutely and locally normally convergent.
The original discrepancy F=P_0-C+sqrt(pi z)/2 has the
exact vertical growth g(0)=d_*=sup_mu |Im mu|, possibly
infinite, because the continuous and square-prime terms
are O_t(sqrt(1+|y|)) on this line. Define

    g(theta)=limsup_(y->infinity) log^+|P_theta(t+iy)|/y.

By the frozen exact growth theorem RH iff d_*=0.
SHAR's actual diagonal mass estimate, with
a=t/[4(t²+y²)]=Re(1/(4z)), is

    D(z)=sum_p |w_p(z)|²,
    |D(z)-1/(4a)|<=5/sqrt(a e)<=5/sqrt(a).                   (1)

Equivalently the main term is (t²+y²)/t. The sharper
constant in (1) is exactly SHAR's 10/sqrt(2 a_SHAR e)
with a_SHAR=2a. From SHAR, almost every fixed theta
has polynomial growth along the whole vertical trajectory.
We now ask if exact arithmetic congruences can transfer
that result to theta=0.

## SHDO-1. Modular recognition identities on the actual prime source

For any integer m>=2, orthogonality of the m-th roots of
unity and absolute convergence give

    sum_(j=0)^(m-1) P_(theta+2pi j/m)(z)
       = m sum_(p divisible by m) w_p(z) exp(i p theta)
       = m w_m(z) exp(i m theta), if m is prime,
         0, if m is composite.                              (2)

The last equality uses prime support, not an equidistribution
assumption. All finite-prime terms on the right are uniformly
bounded in y since |exp(-log(p)^2/(4z))|<=1 for Re z>0.

For squarefree Q>=2 write U_Q for unit residues modulo Q,
phi(Q)=|U_Q| and mu_M(Q)=(-1)^k for its k distinct prime
factors (Möbius sign; not a folded mark). The Chinese
remainder theorem and the prime-modulus root sum give
Ramanujan's integer sum

    c_Q(n)=sum_(j in U_Q) exp(2pi i j n/Q)
       = product_(q|Q) [q-1 if q|n, otherwise -1].

Indeed the CRT parametrization j=sum j_q (Q/q)b_q mod Q
where b_q is inverse of Q/q mod q permutes the nonzero
characters in each q factor. In particular for prime p,
c_Q(p)=mu_M(Q) if p does not divide Q, and equals
mu_M(Q)(1-p) if p divides Q. Thus the exact shifted trace is

    sum_(j in U_Q) P_(theta+2pi j/Q)(z)
       = mu_M(Q) [P_theta(z)-sum_(p|Q)p w_p(z)e^(ip theta)]. (3)

This is a deterministic source recognition identity with
explicit finite-prime correction, valid for all z and theta.
It is not cancellation of the original P_theta by itself.

For each fixed Q and theta, if g(theta)>0, at least one
unit-index rotation has growth >=g(theta), in the extended
sense including infinity. Otherwise the finite triangle
inequality in (3) gives a strictly smaller limsup (the
finite correction is bounded). In particular each prime
modulus q has a nontrivial primitive angle of growth at
least d_* if RH fails. A countably infinite set of such
rational angles is compatible with an exceptional
measure-zero set in SHAR.

## SHDO-2. Recursive prime-modulus growth propagation

Let Q=q_1...q_k be squarefree with distinct primes.
Parametrize j mod Q by its CRT coordinates in the q_i.
For any fixed theta write g_j=g(theta+2pi j/Q).
For b>0 let S_b={j:g_j>=b}. In each coordinate fiber
(fix all coordinates except i), the angles form a
translated q_i-grid. Equation (2) shows that S_b
intersects such a fiber either in no points or at least
two points. If its intersection were a singleton j0,
all the other finitely many g_j are strictly below b;
isolating P_j0 in (2), whose right side is bounded,
forces g_j0<b, a contradiction.

A nonempty subset of a Cartesian product with this
0-or-at-least-two fiber property has cardinality at least
2^k. Induct on k: for k=1 immediate. For k>1 choose an
occupied point, and vary the first coordinate along its
fiber to find at least two occupied slices. Each nonempty
slice retains the fiber property in the remaining k-1
coordinates and hence has at least 2^(k-1) points.
Therefore

    g(theta)>=b>0  implies
      |{j mod Q:g(theta+2pi j/Q)>=b}| >=2^k.                (4)

In particular if d_*>0 then this holds at the distinguished
angle for every finite b with 0<b<=d_* (any b>0 if infinite).
The high-growth angles need not share simultaneous maxima
at each y: (4) is a statement about limsup growth rates.

The bound 2^k on cardinality is sharp for the abstract
fiber constraint. Use a tensor product of vectors (1,-1,0,...)
on the q_i coordinates; its support size is 2^k and every
coordinate sum is zero. Multiplying by an exponential
function of y realizes the corresponding rate pattern.
This is not the actual Gaussian prime source. The density
lower bound 2^k/Q is not a uniform positive measure bound.
No contradiction with almost-everywhere cancellation follows.

## SHDO-3. Exact modular alias energy and finite recognition rank

For arbitrary integer Q>=1 define actual residue sums and
discrete rotation energy

    A_r(Q,z)=sum_(p congruent r mod Q) w_p(z), 0<=r<Q,
    E_Q(z)=(1/Q) sum_(j=0)^(Q-1)|P_(2pi j/Q)(z)|².

Finite Fourier orthogonality yields the exact identities

    E_Q(z)=sum_(r=0)^(Q-1)|A_r(Q,z)|²
          =D(z)+2 Re sum_(p<l, p congruent l mod Q)
                         w_p(z) conjugate(w_l(z)).           (5)

Thus the difference from the continuous-angle energy
D is precisely the signed correlation of distinct primes
which collide under the residue observation. No positivity
of that difference is assumed. The terms are absolutely
summable for each fixed z. If Q divides Q', each coarse
residue is the sum of Q'/Q finer residues. Cauchy–Schwarz
gives E_Q<= (Q'/Q) E_Q', not monotonicity of E_Q itself.
This is an exact finite recursive refinement comparison.

After removing the primes dividing Q, at most phi(Q)
residues are occupied (also true for Q=1 with phi(1)=1).
Let A'_r and E'_Q be their sums and energy, and
B_Q=sum_(p|Q) w_p. Cauchy–Schwarz gives

    |P_0-B_Q|²<=phi(Q) E'_Q,
    |P_0|²<=Q E_Q.                                         (6)

For squarefree Q the bound with phi(Q) is sharp among
all complex vectors on the units, by identical nonzero
residue sums; (3) also gives an exact unit-rotation
reconstruction of the distinguished P_0. These are
finite recognition compression costs, not bounds on
actual E'_Q or E_Q independent of Q.

For any integer-valued Q=Q(y)>=1, (6) proves

    2d_* <= limsup_(y->infinity) log^+ E_(Q(y))(t+iy)/y
                     + limsup_(y->infinity) log Q(y)/y.      (7)

The nonnegative extended inequality uses
log^+ |P_0| and log^+ E_Q. In particular every grid
with log Q(y)=o(y) must have energy limsup growth
>=2d_*; if there exists such a grid for which that
energy is subexponential, RH follows. The converse for
a particular family is not asserted: nonzero rational
rotations may have additional growth. Q=1 merely
recovers the original pointwise problem. Thus the
subexponential-grid energy bound is a sufficient
distinguished observer transfer condition, not a new
assumption or established theorem about that energy.

## SHDO-4. Unconditional quantitative discrete-to-continuous energy

We give an actual arithmetic estimate for every Q>=8
without prime distribution in residue classes. Put

    a=Re(1/(4z))>0,  U=log Q,
    f_a(x)=log(x) x^(-1/2) exp[-a log(x)^2],   x>=1.

For x>=Q>=8>e², f_a is decreasing:
in u=log x its log derivative is 1/u-1/2-2a u<0.
Use representatives r=1,...,Q of residues. For the
tail n>Q, sum over n=bQ+r, b>=1. In each residue
the absolute tail of true primes is bounded by all
integers there, hence by sum_(b>=1) f_a(bQ)
<= f_a(Q)+Q^(-1) integral_Q^infinity f_a(x)dx.
Taking the l² norm of Q such residue bounds yields

    L(a,Q)=U exp(-a U²)
          + Q^(-1/2) integral_1^infinity f_a(x)dx
    ||A_tail||_2 <= L(a,Q).                                (8)

The same upper bound applies to the l² norm of the
tail with absolute coefficients (no intra-residue
cancellation). Therefore sum_(p>Q)|w_p|²<=L².

Set v=log x-1/(4a). Completing the square proves

    integral_1^infinity f_a(x)dx
      = integral_0^infinity u exp(u/2-a u²)du
      <= exp(1/(16a)) [sqrt(pi/a)/(4a)+1/a].

Indeed bound u by |v|+1/(4a) and extend the integral
to all real v. For 0<a<=1 the bracket is <=2 a^(-3/2).
So we can use the explicit bound

    L0(a,Q)=U exp(-a U²)
              +2 a^(-3/2) exp(1/(16a)-U/2).                 (9)

For primes p<=Q no two occupy the same residue.
Their vector A_head has squared norm D_head<=D.
The triangle and reverse triangle inequalities, and
D_tail<=L0², give the unconditional estimates

    sqrt(E_Q)<=sqrt(D)+L0,
    |E_Q-D|<=2 sqrt(D) L0+2 L0².                            (10)

Both apply even when actual phase correlations are
large; they use only true prime support, individual
Gaussian magnitudes, and integer residue spacing.

Consequently for z=t+iy and Q(y)>=8:

* If log Q(y)>=1/(8a)=(t²+y²)/(2t), then L0=O(a^(-3/2))
  uniformly in such Q (U exp(-aU²)<=a^(-1/2)).
  Thus E_Q=O_t((1+y)^6) by (1) and (10).
* If for some fixed delta>0, log Q(y)>=(1+delta)/(8a),
  then L0=O_delta(a^(-3/2)exp(-c_delta/a)) as a->0,
  with c_delta=min((1+delta)²/64,delta/16)>0.
  The first term follows because U exp(-a U²)
  decreases for U>=1/sqrt(2a), which holds for that
  range for sufficiently small a; evaluate at the
  lower threshold. The second follows directly.
  Equation (10) gives E_Q-D=O_delta(a^(-3)exp(-c_delta/a)).

This is full-trajectory uniform discrete-to-continuous
rotation energy convergence on sufficiently fine
quadratic-exponential grids, not finite numerical
evidence. At the coarser boundary it gives a polynomial
energy bound. However the cost sqrt(Q) of distinguished
evaluation in (6) is then itself quadratic-exponential.
It cannot yield the required subexponential point
bound. We have not proved that quadratic-exponential
Q is necessary; it is an unconditional sufficient
mesh scale from absolute magnitudes and spacing only.

## SHDO-5. Exact obstruction: a phase-erased actual-prime control

A much stronger negative control than arbitrary Fourier
polynomials is obtained by using the SAME genuine
prime labels and SAME Gaussian magnitudes, but deliberately
erasing the coefficient phases:

    V_theta(t+iy)=sum_p |w_p(t+iy)| exp(i p theta).

This is not the actual P_theta and does not preserve the
complex Gaussian rotation cocycle or the frozen spectral
identity. It is a diagnostic countermodel to an inference
using only prime support, congruences, magnitudes and
averaged energy. Each of (2)–(6), (8)–(10) holds with
the replaced coefficients, and the continuous-angle
energy is exactly the same D. The y-derivative also
has squared angular norm <= the actual derivative
energy in SHAR, since |d|w_p|/dy|<=|dw_p/dy|;
the weights never vanish, and termwise derivatives
converge locally normally. Thus SHAR's proof of
almost-every fixed-theta polynomial growth (via
the one-unit-interval derivative estimate and summable
exceptional measures) applies verbatim to V_theta.

But at the distinguished angle all terms are positive,
and SHPC/SHOC's elementary actual absolute-mass theorem
gives

    lim_(y->infinity) log V_0(t+iy)/y²=1/(4t).              (11)

For completeness SHPC showed log P_abs=1/(16a)+
O(log(1/a)) for the full von Mangoldt mass. On the
real heat time 1/(4a) the absolute squared-prime
mass in that sum is <=sqrt(pi/(4a))/2+5 by SHOC,
and higher powers have mass <20. Subtracting these
polynomially bounded positive terms leaves the
true-prime absolute mass with the same leading rate.
Since 1/(16a)=(t²+y²)/(4t), (11) follows.

This control has actual primes, actual magnitude dynamics,
the exact same continuous energy, polynomial almost-every
rotation growth, and every arithmetic congruence identity
and finite rank bound above, yet distinguished growth is
quadratic-exponential. Therefore these ingredients ALONE
cannot transfer the almost-every theorem to theta=0.
The missing information is the actual complex arithmetic
phase correlation (not merely the existence of phases,
prime support, recursive refinement, or magnitude bounds).
The control is not a zeta source and is not a counterexample
to RH or to a stronger theorem involving coherent phases.

## SHDO-6. Exact Python certificates and scope

Fresh rational and outward interval checks use the
pinned SHAR/SHPC/SAAI arithmetic routines. At actual
rational complex heat times, prime weights are computed
with two cutoffs and rigorous Gaussian tails, and
finite Fourier rotations (with outward rational pi,
trigonometric and square-root bounds) verify the
prime-modulus and unit-trace identities, residue versus
discrete Fourier energy, and point evaluation inequalities.
The phase-erased weights are computed independently
and enclose the same diagonal energy and greater
distinguished absolute mass.
Exact integer root-sum/CRT tensor checks certify the
0-or-at-least-two fiber construction and unit trace
coefficients on small squarefree moduli; the modulus
scaling thresholds are checked by rational comparisons.
These finite certificates support the implementation,
not a proof of the actual y->infinity growth.
Analytic bounds and exact series identities are above.

## SHDO-7. Remaining distinguished gate

The attempt to transfer almost-every rotation cancellation
by arithmetic modular recognition succeeds in propagating
hypothetical positive growth to exponentially many
rational directions as the number of moduli increases,
and in giving actual uniform energy estimates on sufficiently
fine grids. It fails to produce subexponential energy
on any useful subexponential-size grid, or pointwise
subexponential cancellation at theta=0. The phase-erased
actual-prime control identifies precisely why the
phase-blind approach is insufficient. The remaining
gate is the actual coherent phase alias cancellation on
a subexponential-size grid (sufficient), or the original
distinguished pointwise discrepancy growth zero
(equivalent). No claim that RH is close in quantitative
proof complexity, no new assumption or changed frozen
proof, no new verified height. RH OPEN.

Python 3.12.16 normal and optimized replay receipts agree byte for byte:
904 explicit checks (846 arithmetic/control and 58 pinned log-unit interval
domain checks). Remote CI was not run.
