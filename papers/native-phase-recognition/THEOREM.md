# NPR-1–8 — Native phase-recognition normal form, exact rank law, and compact phase coupling

30 December 2026. Recognition Kernel Framework, Publications.

## Result

The RCG/IRH/ORDC/JCR chain already recovers conjugate source orbits and
one scalar phase witness. The next question is whether **the entire
phase-bearing recognition carrier and its finite-depth complexity**
can be recovered from the positive joint readings, without knowing a
new response, adding a phase tag, or assuming RH.

Yes, for the existing native source and comparison protocol. Clearing
the already known denominator in the native cut gives a bounded
skew-adjoint response K. Its square is the negative JCR discriminant.
The cyclic representation of the full native cut algebra has an exact
two-sector normal form

    L²(rho; R) + L²(D rho; R),
    K(p,q)=(-D q,p).

Here rho is the JCR joint absolute orbit distribution and D its
nonnegative phase polynomial. This identifies the full real
conjugacy-preserving source representation up to seed-preserving
isometry, not a marked orientation of each individual conjugate mode.

At each finite depth the new phase recognition rank is exactly the
rank of a computable weighted Gram matrix of joint absolute words.
Its limiting rank counts distinct nonreal conjugate orbits (not zero
multiplicities). The even and phase rank budgets add exactly under
RCG's retained graph change. The actual phase response is trace class,
with explicit tiny bounds from JCR's existing high-mode estimates,
although its rank is not thereby constrained to zero or even to be
finite. No physical activation or numerical RH decision is inferred.

## Frozen antecedents and inherited domain

- [RCG-1–7](https://github.com/Monty-Dabas/Publications/blob/c6d441444e28c83c5060cc1a952d15d643199ab4/papers/cut-recognition-generated-change/THEOREM.md):
  nested cut projection, linear graph representation and exact rank
  budget; its fixed graph slope is a convention.
- [IRH-1–8](https://github.com/Monty-Dabas/Publications/blob/c49cc18e168a3de17c3ca28e579a1fd946e0c630/papers/intrinsic-recognition-horizon/THEOREM.md):
  actual absolute source, infinitely many distinct positive readings,
  retained polynomial recognition and no finite complete cyclic bank.
- [ORDC-1–8](https://github.com/Monty-Dabas/Publications/blob/f0a5716d78d15ab781eacee055ed09e8fb12a2a7/papers/observer-response-distinction/THEOREM.md):
  least retained linear extension, residue support versus amplitude.
  Its self-adjoint commutator identity is NOT used for a skew source
  without checking the changed sign.
- [JCR-1–8](https://github.com/Monty-Dabas/Publications/blob/7b83f249e9c6717b93f24c0febd99f2e01f67141/papers/joint-cut-recognition/THEOREM.md):
  two-label orbit separation, phase polynomial, positive joint
  measure, conjugacy pair recovery, inherited verified-height count
  and high-mode estimates. These exact PR heads are pinned whether
  or not their integration into main has completed.

Use JCR's real Hilbert carrier H of conjugacy-preserving functions on
the actual canonical nodes, with its normalized positive absolute
pairing, seed e=1, and native cuts M_eta. Use labels 1 and 2. Write
z=C_1(mu)=u+iv, x=|z|², y=|C_2(mu)|², X=X_1, Y=X_2.
All x,y lie in [0,1), the pairing weights are positive and conjugate
partners have equal weights. Let rho be the joint orbit probability
measure. Put

    L(x,y)=9y+xy-9x-1,
    D(x,y)=36 x(1-y)²-L²
          =256xy-(1-9x-9y+xy)².

By JCR, L=6(1-y)u, D=36(1-y)²v², D>=0 on the admitted paired
source image, and D=0 precisely on real canonical modes.
Neither D>=0 on an arbitrary square nor signed source positivity
is a premise. All new operators and finite protocols below are
explicit constructions from these already available operations.

## NPR-1. The cleared native phase is an exact skew generator

Define the bounded real-linear multiplication operator

    K=6(I-Y)M_1-L(X,Y).

All factors commute. Pointwise K multiplies by i kappa, where
kappa=6(1-y)v is real and changes sign under conjugation. Therefore
K preserves H, K*=-K, and

    K²=-D(X,Y),     K*K=D(X,Y),     ||K f||²=<f,D(X,Y)f>.

The adjoint refers to the inherited real positive pairing: complex
conjugation of the multiplier - equivalently cancellation of the
opposite orbit contributions - changes i kappa to -i kappa.
No new sign convention about the physical cut is introduced.

Real even functions are sent into imaginary odd functions and vice
versa. For every even f, the magnitude of the outgoing complementary
response is exactly the D-weighted norm of f. In particular

    ||K e||²=int D d rho=Theta

is JCR's scalar witness, now the seed norm of the full phase operator.
K vanishes iff the odd sector is absent iff RH for this actual source.
We have not proved K vanishes; the operator identities are independent
of the truth of that last equality.

## NPR-2. Phase-complete source normal form

Use two real weighted spaces U=L²(rho) and V=L²(D rho), with
zero-norm functions identified in V. Each function of (x,y) is
pulled back to the nodes by the orbit map. Even functions have exactly
the U norm. For p in U, q in V define

    T(p,q)=p + i kappa q.

At a zero-D orbit the second term is zero regardless of the
representative of q. This map is well-defined on weighted equivalence
classes. Opposite conjugate weights cancel the cross term; on real
orbits it vanishes identically. Hence

    ||T(p,q)||²=int p² d rho + int q² D d rho.

If f is conjugacy preserving, its real part is even, and its
imaginary part changes sign between conjugate partners (zero at real
nodes). Set p=Re f and q=Im f/kappa on the nonreal orbits, an even
real function. At D=0 choose q=0. Since int D q² d rho is precisely
the squared imaginary norm, q belongs to V. This proves surjectivity
as well as isometry, even if 1/|kappa| is unbounded.

Under T, the seed is (1,0); X and Y multiply both components by x
and y; and

    T^(-1) K T(p,q)=(-D q,p).

This action is bounded: D is bounded (for example D<=36 using
x<1), so Dq is in U and p in V. It is skew-adjoint under the direct
sum weighted pairing and has square -D on both components.
This normal form is intrinsic to the measure and polynomial,
while the map back to a particular named conjugate partner still
uses its actual sign of kappa.

## NPR-3. Cyclic minimality and recovery of all native responses

The real polynomial words p(X,Y)e and K q(X,Y)e are dense in the two
sectors of NPR-2. For U this is JCR-3's orbit-indicator approximation.
The same bounded polynomial indicators converge in L²(D rho) by
dominated convergence, since the nonnegative D is bounded and rho
is finite; finitely supported orbit functions are dense in both.
Thus this two-sector space is the complete cyclic recognition space
for the source algebra generated by X,Y,K. In particular any closed
linear recognition containing e and invariant under X,Y,K equals H.

There is an exact uniqueness statement for this cyclic representation.
In any real Hilbert realization of these already derived commuting
operator identities, with symmetric X,Y, skew K, K²=-D(X,Y), and
the same seed joint moments, every polynomial word reduces to
p(X,Y)e+Kq(X,Y)e. Their scalar products are determined by

    <p e,p' e>=int p p' d rho,
    <p e,K q e>=0,
    <K q e,K q' e>=int q q' D d rho.

The middle identity holds because p(X,Y) K q(X,Y) is skew-adjoint.
The last follows from K*K=D. Quotienting null vectors therefore gives
an identical pre-Hilbert space; completion gives the unique isometry
of cyclic realizations, taking seed to seed and intertwining all
three operators. Extra noncyclic invisible components are not fixed.
This is a characterization within the inherited algebra, not an
assumption that every material system obeys those identities.

Recover M_1 from (X,Y,K) by the exact equation

    6(I-Y) M_1 = L(X,Y)+K.

Although I-Y need not have a bounded inverse, the displayed
quotient is a contraction on its initial dense domain of pairs
supported where y<=1-epsilon. Indeed on this region K is skew
and commutes with L, so

    (L+K)*(L+K)=L²+D=36 X(I-Y)².

The quotient thus has squared norm <f,Xf><=||f||² and extends
uniquely to the entire carrier as a contraction. This is exactly the
actual M_1 since it agrees pointwise on the dense domain. Density
uses y<1 at each source orbit. All other existing native cuts are
then recovered by the JCR fractional label law

    M_eta=(M_1+t I)(I+t M_1)^(-1),
    t=(eta-1)/(eta+1), |t|<1.

The inverse exists by the norm-convergent Neumann series.
Their full cyclic operator representation is determined by the
all-order positive joint moments alone (JCR-4 determines rho), with
the original anchor/normalization needed for original signed forms.
This does not determine an individual unmarked branch sign, absolute
scale, or an arbitrary noncyclic observer. It does not imply stable
finite-data recovery of high-mode phases.

## NPR-4. Finite recognition: a computable exact phase rank law

For integer n>=0 let I_n={(i,j):i,j>=0, i+j<=n} and define
r_(ij)=X^i Y^j e. Let U_n=span{r_alpha:alpha in I_n}, P_n its
projection, and V_n=K U_n, the finite odd subspace. Put H_n=(<r_alpha,
r_beta>) and S_n=(<K r_alpha,K r_beta>) in that fixed monomial list.
In terms of m_ij=<e,X^i Y^j e>,

    (H_n)_(alpha,beta)=m_(alpha+beta),
    (S_n)_(alpha,beta)=sum_delta D_delta m_(alpha+beta+delta).

D_delta are the nine integer coefficients of JCR-2. Both matrices
are positive semidefinite, even if the monomial list is redundant.
They require moments only through total degree 2n+4.
If R_n maps coefficient lists to the corresponding word vector, then
H_n=R_n*R_n and S_n=(K R_n)*(K R_n). For any finite list its Gram
nullspace is the kernel of the vector map; rank-nullity proves

    dim U_n=rank H_n,     dim V_n=rank S_n.

Because K U_n lies in the orthogonal odd sector, the outgoing residue
of K at P_n is E_n=(I-P_n)KP_n=KP_n. Retaining U_n and absorbing its
K images uniquely selects Q_n=Proj_(U_n+V_n), the least adequate
linear projection for this step. Its innovation B_n=Q_n-P_n is
Proj_(V_n)=support(E_n E_n*). Consequently

    rank(Q_n-P_n)=rank S_n,
    E_n* E_n=P_n D(X,Y) P_n.

Its nonzero squared singular amplitudes are exactly the positive
generalized eigenvalues of (S_n,H_n) after quotienting the nullspace
of H_n: on independent coordinates the operator is represented
by H_n^(-1) S_n. Nullspace(H_n) subset nullspace(S_n) because
a zero word has zero K image. No inverse of the raw possibly
singular H_n is asserted. This separates amplitude from rank.

RCG's graph change for P_n<=Q_n is exactly

    A_n=R diag(B_n,B_n),    A_n²=-diag(B_n,B_n),
    ||A_n||_HS²=2 rank S_n,
    ||J(Q_n)-J(P_n)||_HS²/4=rank S_n.

Here R is the RCG auxiliary two-leg quarter turn, NOT the operator
K itself. The skew-source commutator has a different sign from ORDC:
since P_n K P_n=0 and K*=-K, [K,P_n]=E_n+E_n*, symmetric, with
[K,P_n]²=E_n E_n*+E_n*E_n. The same outgoing support uniquely
determines the observer innovation, despite that changed sign.
This is a finite phase-only recognition step, not simultaneous
closure under X,Y or repeated K.

## NPR-5. Exact phase multiplicity and nonterminal even recognition

Let c be the number of distinct nonreal conjugate orbits, possibly
zero or infinite (each pair counts once, not its multiplicity).
The measure D rho has exactly those atoms. From NPR-4,

    r_n=rank S_n <= c,     r_n <= |I_n|,     r_n<=r_(n+1).

For any k distinct nonreal orbits a_1,...,a_k with coordinates
(x_j,y_j), the k real interpolation polynomials

    p_j(x,y)=prod_(i!=j)
        [(x-x_i)(x_j-x_i)+(y-y_i)(y_j-y_i)]
        /[(x_j-x_i)²+(y_j-y_i)²]

have degree at most k-1 and evaluate to delta_ij on these k points.
Their K images are linearly independent: evaluating a linear
combination at each selected nonreal orbit gives a nonzero kappa
times the corresponding coefficient. Therefore r_(k-1)>=k whenever
c>=k. For finite c>=1, r_n=c for all n>=c-1; for c=0, all r_n=0.
For infinite c, r_n>=n+1 and sup r_n=infinity. Equivalently

    sup_(n>=0) rank S_n = c.

This counts hidden phase ORBITS exactly from all-order positive joint
words, not from an extra supplied memory or orientation sign.
There is also a sharp finite **phase-completion** test, stronger than
a rank lower bound. Since the total-degree monomial list obeys
U_(n+1)=U_n+X U_n+Y U_n and K commutes with X,Y,

    V_(n+1)=V_n+X V_n+Y V_n.

If r_(n+1)=r_n, nested finite dimensions give V_(n+1)=V_n.
Then V_n is invariant under X and Y, so every subsequent V_m
equals V_n by induction. NPR-3 makes their closed union the entire
odd sector. The converse follows from that same nesting. Thus

    r_(n+1)=r_n iff V_n=H_odd iff r_n=c.

Two consecutive EXACT weighted Gram ranks certify complete phase
recognition, not merely an apparent plateau in scalar readings.
A finite rank value by itself only lower-bounds c unless this
criterion or another upper bound is known. A numerical tolerance
rank is not the exact rank in this test. It says nothing about
completion of the infinite even sector. In particular r_0 is 0
or 1, with r_0=0 iff Theta=0 (the unresolved JCR equality).

Meanwhile dim U_n>=n+1, since 1,Xe,...,X^n e are linearly independent
by IRH. So even if c=0 the actual absolute recognition hierarchy remains
nonterminal. Infinite even recognition alone cannot certify or refute
nonzero phase, and the two dimensions must not be conflated.

## NPR-6. Two independent recognition budgets compose without cancellation

The spaces U_n and V_n are separately nested. Let B_n be their odd
projection as in NPR-4 and write Q_n=P_n+B_n. For m>=n,

    Q_m-Q_n=(P_m-P_n)+(B_m-B_n).

Both terms are orthogonal projections onto mutually orthogonal
supports: the first lies in the even sector, the second in the odd.
Thus the RCG signed Cayley coordinate and chord budget on Q_n<=Q_m
split exactly:

    A_(n->m)=R diag(P_m-P_n,P_m-P_n)
             + R diag(B_m-B_n,B_m-B_n),
    ||A_(n->m)||_HS²/2
       =rank H_m-rank H_n + rank S_m-rank S_n
       =||J(Q_m)-J(Q_n)||_HS²/4.

Each part adds along any intervening nested levels, by the inherited
RCG orthogonality law. It is not asserted that the same total
response K was physically applied along these graph paths. The
projection P_n+B_n defines the combined recognition protocol;
it need not be K-invariant at finite n because D U_n may extend
beyond U_n. Density in NPR-3 implies Q_n -> I strongly on H.
No finite Q_n is complete because the even rank is unbounded.
The finite total graph supports do not converge in operator norm
to the infinite complete support, by IRH's nonzero residual
projection argument.

## NPR-7. Actual phase coupling is trace class, not necessarily finite rank

Use precisely JCR-7's anchor a=(121/2)^2, verified height T=3*10^12,
and inherited actual mode/count estimates. For gamma<=T, kappa=0.
For gamma>T the JCR estimates give

    |kappa|=6(1-y)|Im C_1| <= 162/gamma^5.

On each nonreal orbit K is the real two-dimensional skew matrix
[[0,-kappa],[kappa,0]] in the orthonormal even/odd coordinate pair
(the sign depends on which conjugate partner is represented). On
real orbits it is zero. Thus each nonreal orbit contributes two
singular values |kappa|, independent of the positive mass, and
rank(K)=2c for finite c (infinite otherwise). These values are
counted by the number of distinct canonical nodes; the inherited
zero count with multiplicities upper-bounds that number.

For any H>=T, truncate K to the finitely many orbits of height
gamma<=H, denoting the resulting finite-rank operator K_<=H.
Then

    ||K-K_<=H||_op <= 162/H^5,
    ||K-K_<=H||_1 <= 162 sum_(gamma>H) nu/gamma^5.

Here ||.||_1 is the trace (nuclear) norm, sum of singular values,
not the absolute-energy source pairing. Apply JCR's inherited
N(Y)<=Y log Y on dyadic shells (2^j H,2^(j+1)H]. Using log2<=logH,

    sum_(gamma>H) nu/gamma^5
      <= 2 log H / H^4 sum_(j>=0)(j+2) (2^-4)^j
      = 2 log H / H^4 * (2-r)/(1-r)^2
      < 5 log H / H^4,   r=1/16.

Indeed 2(2-r)/(1-r)^2=992/225<5. Therefore K is trace class
(in particular compact); its finite-height approximation has
explicit operator and trace norm error, and at the verified
threshold K_<=T=0,

    ||K||_op <= 162/T^5 < 10^-60,
    ||K||_1 < 810 log T/T^4 < 24300/T^4 < 10^-45.

Use JCR's log T<30. These are dimensionless inherited analytic
upper bounds, not actual computed phase values. Trace and operator
norm bounds do not use a lower bound on an off-line phase and
do not force exact zero. Arbitrarily small nonzero singular
values, even infinitely many summable ones, are compatible with
such bounds. These are bounds on the cleared K, not on the raw
imaginary multiplier with the clearing factor removed, and
certainly not on a physical force or material coupling.

This gives a rigorous separation: full (and potentially infinite)
phase rank can coexist with a compact, extremely weak amplitude.
RCG recognizes support rather than preserving those amplitudes
in its fixed graph slope; the finite Gram spectra retain them.

## NPR-8. Boundary controls and reproduction

- Real nodes only give D=0, K=0, rank S_n=0 at each depth, while
  independent real-node readings can continue forever. On a
  finite positive synthetic orbit set, the joint word rank and
  phase rank can differ by arbitrarily many real-node directions.
- A single nonreal conjugate orbit gives one phase innovation
  but two real-dimensional singular directions of the full skew
  K; multiplicity or positive mass changes the moment values
  without changing the phase orbit count. This is why rank is not
  a weighted norm and why counting raw nodes would be wrong.
- Tiny nonzero phases preserve a rank-one phase extension when
  all their amplitudes shrink, without a uniform recovery bound
  for phase orientation or for division by the clearing factor.
- The proof determines the cyclic source representation up to
  isometry; exchanging the names of conjugate partners does
  not change rho or D. It does not reconstruct a marked sign
  without that tag. Noncyclic invisible sectors remain free.
- The actual values of the finite moment matrices have not been
  computed exactly. NPR-5 is a symbolic rank identity, not a
  report that any actual nonzero phase has been found. No new
  xi zero data, signed positivity, RH proof, universal physical
  law, or derivation of physical time is claimed.

All universal claims are established by the written proofs; weighted
Gram ranks, rational complex operator algebra, orthogonal graph
costs, fractional reconstruction, interpolation and tail constants
are checked independently on exact rational controls. The controls
are synthetic examples satisfying the paired mode algebra, not
candidate alternative actual xi spectra. The check uses no
floating-point arithmetic or external library. Normal and optimized
runs must be byte-identical to the frozen JSON.

    python3.12 -B papers/native-phase-recognition/verify.py --check
    python3.12 -B -O papers/native-phase-recognition/verify.py --check

[Verifier](verify.py) · [Frozen certificate](CERTIFICATE.json).
