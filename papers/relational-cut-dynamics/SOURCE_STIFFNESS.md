# RCS-T1–6 — Source-selected curvature stiffness and interaction

29 December 2026 IST. Continuation of [RCD-T1–7](THEOREM.md) using
[Layered Shunya T3/T5](../layered-shunya/THEOREM.md) and
[LDC-T1](../native-layer-depth-compatibility/THEOREM.md).
No physical interaction strength or RH assertion is made. The
response identification below is a new explicit constitutive choice:
use the inherited squared-turn *increment* as the quadratic cost
operator, in its native dimensionless normalization. Its numerical
coefficients are then determined by the source, not fitted to an
interaction. Ordinary parallel sums and trace averages are standard.

## T1. The native directional response is positive definite

For a certified strictly positive source bank of size N+1, let X_N=I-Y_N
and E:V_N -> V_(N+1) be the acquired isometric embedding. Define

    F(x)=4 arcsin^2(sqrt(x)),
    A_N = E* F(X_(N+1)) E - F(X_N),
    beta_N = h_N/h_(N-1).

Here h_N are the monic source Schur norms, and A_N in this note
denotes the curvature increment, NOT the moment pencil block of ILC.
Layered T5 proves A_N>0 by strict cyclicity and Tr A_N>4 beta_N/3.
In particular the source quadratic response q_N(v)=<v,A_N v>
has no zero-stiffness direction on the old fibre. This is a
full-direction response, unlike the rank-one raw quadratic defect
whose sole nonzero eigenvalue is beta_N. The word "stiffness" refers
only to the coefficient of the declared native quadratic cost, not to
a measured force constant. The Hessian of q_N is 2 A_N.

For completeness, if X_(N+1) has blocks X_N,B,B*,d, the resolvent
defect is t² M_t^-1 B s_t^-1 B* M_t^-1 with M_t=I-t X_N,
s_t=1-td-t² B* M_t^-1 B. Insert this in the positive integral
F(x)=2 integral integral [(1-tx)^-1-1] du dv/(uv),
t=4u(1-u)v. A zero quadratic response would imply
B*X_N^j v=0 for every j by analyticity; cyclicity forces v=0.
Its trace exceeds the integral of t² beta_N, i.e. 4 beta_N/3.
The response is intrinsic under acquired isometric coordinate changes.

## T2. Interaction without scalar reduction

Let two admitted sources supply positive operators A and B on a common
finite real/complex Hilbert response fibre (a comparison isometry must
be provided; distinct depths do not canonically have identical fibres).
For observed responses x,y and complementary memory m, declare the
quadratic cost to be the sum of the source curvature costs,

    V=<x-m,A(x-m)>+<y-m,B(y-m)>.

Completing the square, without commutativity, gives

    m_*=(A+B)^-1(Ax+By),
    K=A-A(A+B)^-1 A=(A^-1+B^-1)^-1,
    V=<x-y,K(x-y)>+<m-m_*,(A+B)(m-m_*)>.

Indeed put d=x-y and w=m-y. Then minimization of
<d-w,A(d-w)>+<w,Bw> gives w_*=(A+B)^-1 A d.
The coefficient is A(A+B)^-1 B, whose inverse is
B^-1(A+B)A^-1=A^-1+B^-1. It is self-adjoint positive although
the product representation need not look symmetric. If
ell_A I<=A<=u_A I and ell_B I<=B<=u_B I, inversion reverses order
(as seen by congruence with the positive square root), yielding

    ell_A ell_B/(ell_A+ell_B) I <= K
       <= u_A u_B/(u_A+u_B) I.

No fixed scalar interaction is necessary on a specified common fibre.
A complementary residual must be retained to recover arbitrary m.
This minimization does not prove instantaneous hidden memory in nature.

## T3. Unique unbiased scalarization, with its precise extra condition

For a source of old dimension N define

    a_N = Tr A_N / N > 4 beta_N/(3N).

This is the unique scalar agreeing with the mean source cost per unit
direction in an isotropic ensemble, since for any random unit v with
E[v v*]=I/N, E[q_N(v)]=Tr A_N/N. Equivalently it is uniquely selected
by requiring the scalar cost to agree with the average of q_N on
every orthonormal basis. It is the minimizer over real a of
||A_N-aI||_HS², by expansion about Tr A_N/N.
It is not claimed to equal q_N on each direction unless A_N=a_N I.
For two source fibres, possibly of different dimensions, use their
scalar responses in the common RCD comparison carrier with unit
quadratic cost normalization. Then

    a=a_N(source 1), b=a_M(source 2),
    kappa = a b/(a+b).

This yields the RCD commutator action and conservation theorem without
a free fitted scalar strength, under the isotropic projection and
instantaneous memory hypotheses. One could instead retain full
directionality T2; its matrix/vector cost does not automatically
give the scalar RCD commutator equation. In particular normalized
trace does not generally commute with parallel summation.

### T3a. Universal depth attenuation for the normalized response

Let t_1<=...<=t_(N+1) be eigenvalues of X_(N+1) and
r_1<=...<=r_N those of its compression. The min-max principle gives
t_i<=r_i<=t_(i+1). Since F is increasing,

    Tr F(X_(N+1))-Tr F(X_N) <= F(t_(N+1)) < pi².

The trace of A_N is this difference minus the new unit-direction
reading <e,F(X_(N+1))e>, strictly positive. Hence

    4 beta_N/(3N) < a_N < pi²/N,
    0 < kappa_(N,M) < pi²/(N+M).

The second follows by monotonicity of the scalar parallel sum.
It holds for two independently admitted transitions with the same
native normalization and the isotropic scalarization. Thus on any
infinite admitted positive tower the normalized scalar response
vanishes at least as O(1/N); this does not show operator-norm
decay of A_N, monotonicity of every scalar a_N, physical distance
decay, or the unconditional existence of that tower. In particular
the infinite actual Riemann-source case still requires RH-equivalent
all-depth positivity. This is trace dilution of a bounded total
innovation, not cancellation of the raw directional curvature.

## T4. Certified actual-source scalar readout

Let c_j be the archived complete prime-Gamma interval source at original
s=29 (anchor 3249/4). The existing Layered T4 gives 32 positive pivots
and 0<Y_N<I through N=8; the verifier independently replays them.
Let p_j be the monic source-orthogonal polynomials with norms h_j.
In the monic basis, multiplication by y compressed to V_N has diagonal
alpha_j=<y p_j,p_j>/h_j, lower diagonal 1, upper diagonal beta_j,
where beta_j=h_j/h_(j-1). This follows from self-adjointness against
lower-degree polynomials and comparing leading coefficients.
After conjugating X_N=I-Y_N by alternating signs, its monic matrix
has nonnegative entries: diagonal 1-alpha_j, lower diagonal 1,
upper diagonal beta_j. Positive diagonals follow from 0<X_N<I.
This matrix is diagonally similar to the orthonormal Jacobi matrix;
leading-block diagonal entries of its powers are therefore precisely
the compressed-power diagonal readings.

Write F(x)=sum_(k>=1) f_k x^k with f_1=4 and
f_(k+1)/f_k=2k²/((k+1)(2k+1)). All coefficients are positive.
For each k the diagonal power defect
d_(N,k)=sum_(i<N) [(X_(N+1)^k)_ii-(X_N^k)_ii] is nonnegative:
the extra nonnegative walks are exactly those visiting the new node.
At k=2 the defect equals beta_N. This assertion concerns the trace,
not positive semidefiniteness of every individual power defect.

For L>=2, S_(N,L)=sum_(k=1)^L f_k d_(N,k). Then

    S_(N,L) <= Tr A_N
      <= S_(N,L) + (pi²-sum_(k=1)^L f_k)
                      sum_(i<N)(X_(N+1)^L)_ii.

Proof: every omitted trace defect is nonnegative, and is bounded by
the compressed larger trace power. Since 0<=X_(N+1)<=I, X^k<=X^L
for k>=L; sum the positive coefficients, using F(1)=pi².
Use pi<22/7 for a rational upper bound. Outward fixed-grid interval
LDL and positive tridiagonal power arithmetic yield certified
enclosures, not floating approximations to eigenvalues. The
verifier also replays the inherited beta lower bound and its
monotone propagation to adjacent source-pair kappa values.
At these seven actual transitions the certified upper bound of each
next scalar stiffness lies below the preceding lower bound; all six
adjacent pair couplings likewise decrease in the finite test.
The seven transitions of the actual archived source are finite;
they do not re-evaluate omitted prime/Gamma tails or prove RH.

## T5. Identifiability and failure controls

A unit for the inherited turn-square cost has been retained. If all
source costs are multiplied by c>0, A_N, a_N, b_N and K or kappa all
scale by c, but the cut geometry and preservation identities remain.
Thus without a specified unit or constitutive identification, no
absolute physical strength follows from invariant zero cuts alone.
Furthermore q_N, the raw rank-one defect, and the full squared turn
are different choices of response. Their different traces give an
explicit nonuniqueness control unless the higher innovation cost
is selected. Scalarization hides anisotropy: two positive operators
with equal trace can have different parallel sums. No coupling across
unidentified source fibres is implied. In RCD physical inertia and
physical clock calibration remain open, and hidden memory need not
be at the minimum; retain RCD-T6 in the dynamic case.

## T6. Certificate and replay

Run python -B papers/relational-cut-dynamics/verify_source_stiffness.py --check
from the repository root. The verifier pins the archived Layered source
extract by SHA256, replays source positivity, reports rational decimal
enclosures for all seven normalized scalar stiffnesses and six adjacent
scalar pair couplings, and checks the noncommuting parallel-sum
identity and scalarization negative controls using exact rational
fixtures. The written proofs give the general finite mathematics;
the certificate provides finite source evidence, not empirical validation.
