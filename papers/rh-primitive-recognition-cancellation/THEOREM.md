# PRC-1–8 — Primitive recognition cancellation and the exact critical Möbius shell

30 December 2026 IST. Stacked continuation of [PRT-1–8, PR #416, pinned head
8ce19edc18f1fd3a03a4fead45f86a61f082180b](https://github.com/Monty-Dabas/Publications/blob/8ce19edc18f1fd3a03a4fead45f86a61f082180b/papers/rh-prime-recursive-transport/THEOREM.md).
RH remains open.

**Result.** Actual primitive Möbius inversion gives a uniform signed
cancellation estimate at scale x/N relative to the untwisted Mertens
source. A source-preserving finite inverse matches the *entire* required
primitive prefix, with an exact arithmetic tail expression. Its full
critical squared norm is bounded by O_A(X/log^A X) for every fixed A,
uniformly in the recognition depth N. In the stronger-decay metric it
goes to zero. In the old critical quotient, however, any hypothetical
right zero forces every exact-prefix correction to have a polynomially
divergent norm. Consequently bounded critical energy of exact-prefix
repairs would suffice for the desired zero. A second attempt using the
actual finite Euler product exposes an explicit large prime bulk and
its oscillation inside the strip; the centered prime product must be
controlled rather than assumed stable. Neither attempt yet proves
the missing boundedness. No new foundational assumptions, no new zero
verification or improvement on the numerical bound for the actual gap.

## 0. Original source retained

Use PRT's C=L²([1,infinity),dx/x²), e=1, P=P_V, Q=I-P, q=Qe
and the exact RRG forcing ell=-(I-C_Q)q from
[RRG-1–7, PR #414](https://github.com/Monty-Dabas/Publications/blob/1187b95ad600398670cf79b8ff3f931a33f5558f/papers/rh-recursive-recognition-gate/THEOREM.md).
V is the original two-seed shift-generated space, not a rectangular
set of independently fitted prime moments. Write T for the unitary
Hardy transform, z=1-1/s. From
[TPR](../layered-shunya/prime-gamma-flux/TWO_PATH_ANALYTIC_RECOGNITION.md),
T V=J H² for the actual Riemann inner factor J. In particular every
b_d(x)=floor(x) mod d is in V for integer d>=2, since its transform
(1-d^(1-s))zeta(s) has the required zeros with multiplicities and is
H². J has no singular inner part by the inherited proof.
The zero-extension and marking below 1 remain unchanged.

For N=2^n, n>=2 put H=N/2, w_N(x)=1_(1<=floor(x) mod N<=H);
a_N(m)=1_(m=1 mod N)-1_(m=H+1 mod N) is its marked jump.
PRT proves that T w_N is the mean of the primitive Dirichlet L-functions
modulo N and ||Qw_N-q||<2sqrt(2)/N. In particular, at a hypothetical
right zero rho with |rho|<=R, |Tw_N(rho)-1|<15R/N^(3/2).
Use [ATC](../layered-shunya/prime-gamma-flux/ARITHMETIC_TOPOLOGY_SIGNED_CORRELATION.md)
for actual I=-mu and the classical all-log Mertens bound
M(x)=sum_(m<=x)mu(m)=O_A(x/(1+log x)^A), x>=1, for every fixed A>0.
Use [PML](../layered-shunya/prime-gamma-flux/PRIME_MASS_LOCAL_GENERATOR.md)
for the inherited all-log quantitative PNT. These classical
unconditional inputs were already stated in those frozen predecessors.
[SSFT](../layered-shunya/prime-gamma-flux/SHUNYA_SOURCE_FAITHFULNESS.md)
requires retaining the original source; no positivity of signed Weil
moments and no new prime-correlation assumption are used.
All constant terms, cut marks and complementary errors are retained.
No claim of historical priority for standard arithmetic tools.

## PRC-1. Actual primitive Möbius inverse, including every prime power

Let * be Dirichlet convolution, 1 the constant-one arithmetic function,
and delta its identity. Define

    c_N = mu*a_N,        S_N(x)=sum_(m<=x)c_N(m).

Since mu*1=delta, c_N*1=a_N. Taking marked primitives gives the two
exact finite divisor formulas

    w_N(x)=sum_(d<=x)c_N(d) floor(x/d),
    S_N(x)=sum_(d<=x)mu(d) w_N(x/d).                  (1)

Below H+1 the original a_N agrees with delta, so c_N(m)=mu(m)
for 1<=m<=H. No arbitrary correction coefficients have been fitted.

Using PRT's character identity at the coefficient level,

    c_N(m)=(4/N)sum_(chi primitive mod N)(mu*chi)(m).

For each chi, mu*chi is multiplicative and on every prime power
(mu*chi)(p^k)=chi(p)^k-chi(p)^(k-1) (chi(p)^0=1, k>=1).
This includes p=2, for which the value is -1 at k=1 and zero later.
In Re s>1 it gives the exact, absolutely convergent Dirichlet series

    C_N(s)=sum c_N(m)m^(-s)=Tw_N(s)/zeta(s)
          =(4/N)sum_chi prod_p (1-p^(-s))/(1-chi(p)p^(-s)).     (2)

Here and below Tw_N(s) denotes the transform in half-plane coordinates.
The signed Euler inverse is a quotient of real source factors;
it is not asserted to be analytic in the required open critical region.
The finite coefficient identities do not allow deleting a zero of the
denominator without proving the required numerator cancellation.

## PRC-2. Uniform primitive signed cancellation at the relative scale x/N

Set Y=x/N and L(t)=1+log(max(1,t)). From the second formula in (1),

    Delta_N(x):=S_N(x)-M(x)
      = -sum_(k>=0) [ M(x/(kN+H+1))-M(x/((k+1)N+1)) ].        (3)

For M(t)=0 below 1 the sum is finite. Indeed w_N(y)-1 is -1 on
[kN+H+1,(k+1)N+1) and zero otherwise for y>=1, and the
corresponding divisor interval is open at its lower endpoint.
This retains the entire oscillatory prime inverse, not just its mean.
In particular Delta_N=0 for x<H+1 and |Delta_N(x)|<=floor(x/(H+1))
<=2Y unconditionally by |mu|<=1.

The stronger uniform signed result is

    |Delta_N(x)| <= K_A Y/L(Y)^A       for every fixed A>0,    (4)

where K_A is independent of N and x. Proof: for Y bounded, use the
trivial 2Y estimate. For large Y split the sum over d in (1)
at D=sqrt(Y). The contribution d<=D has modulus at most D.
For d>D, use the disjoint intervals in (3), intersected with (D,infinity).
Their upper endpoints U_k=x/(kN+H+1) satisfy U_k<=Y/(k+1/2),
and only O(sqrt(Y)) of them exceed D. The lower endpoints of all
full intervals exceed D, and at most one interval is cut at D.
Thus the Mertens all-log bound with exponent A+2, applied at endpoints
>=D, bounds this part by

    O_A( L(Y)^(-A-2) * [sum_(k<=sqrt(Y)) 2Y/(k+1/2)+D])
       = O_A(Y/L(Y)^(A+1)).

Also D=O_A(Y/L(Y)^A), proving (4).
There is no averaging over N, replacement of mu by an independent
sign, nor assumption about primes in progressions.

Consequently S_N(x)=O_A(x/L(x)^A) uniformly in N: the M term
has that bound and Y/L(Y)^A <= O_A(x/L(x)^A), since the positive
function t/L(t)^A is eventually increasing and bounded on the
remaining compact region (for Y<1 use Y<=1). This is a genuine
uniform all-log signed primitive cancellation. It is not yet the
square-root cancellation required by the critical quotient.

## PRC-3. Exact normalized inverse response on the safe side

For Re s>=1, partial summation of (4) shows that
sum (c_N(m)-mu(m))m^(-s) converges, locally uniformly for s
in bounded closed subsets of that half-plane. In fact for 1<=sigma<=S,

    |sum (c_N(m)-mu(m))m^(-s)|
      <= |s| int_(N/2)^infinity |Delta_N(x)| x^(-sigma-1) dx
      <= const_S |s| N^(-sigma).                     (5)

Use x=Ny and (4) with any A>1. The integral on y>=1 is bounded by
int_1^infinity dy/[y L(y)^A], and on [1/2,1] it is bounded
uniformly for sigma<=S. Endpoint terms vanish. By the same uniform
all-log estimate, C_N(s) converges there and C_N(1)=0: take the real
limit s down to 1 in (2), Tw_N finite and zeta with simple pole.
The finite source normalization is therefore

    A_N(X):=sum_(d<=X)c_N(d)/d
            =O_A(L(X)^(-A)) uniformly in N.          (6)

This follows from the tail integral of S_N with a larger exponent.
It retains the complementary cutoff mass exactly in the next step.
Neither (5) nor the normalization (6) implies convergence of the
inverse for sigma>1/2; the new estimate concerns sigma>=1 only.

## PRC-4. Exact source-preserving inverse and its critical tail shell

For integer X>=2, b_1=0, define the canonical finite repair

    K_(N,X)(x)=sum_(d<=X) (c_N(d)/d)(b_(X+1)(x)-b_d(x)).
    r_(N,X)=w_N-K_(N,X).

All operands b_d belong to the original V and no source label
was promoted by fiat. By expanding b_d=m-d floor(m/d) on
the integer cells,

    K_(N,X)(m)=sum_(d<=X)c_N(d) floor(m/d)
                 -(X+1) A_N(X) floor(m/(X+1)).       (7)

Thus K=w_N for EVERY 1<=m<=X. The complementary memory r begins
at m=X+1, not at some fitted sample. From (1) and (7) the entire
actual critical tail is

    r_(N,X)(m)=sum_(k<=m/(X+1)) [
           S_N(m/k)-S_N(X)+(X+1) A_N(X)].             (8)

Proof: exchange the finite sum of c_N(d) floor(m/d) for d>X
with the integer k count, retaining the exact boundary X+1.
On the first shell X+1<=m<=2X+1 this simplifies to

    r_(N,X)(m)=S_N(m)-S_N(X)+(X+1) A_N(X).            (9)

In particular its increment between two cells is exactly the actual
signed primitive Möbius mass on that interval. Subtracting the mean
of this shell eliminates the cutoff scalar, not the fluctuating
signed mass. The exact squared tail energy is

    E_(N,X)=sum_(m>=X+1) |r_(N,X)(m)|²/[m(m+1)].

There is no hidden approximation in (8). The missing part of a
primitive cancellation theorem has been translated to an actual
arithmetical tail estimate with the original norm and cutoff mass.

## PRC-5. Uniform upper bound on the full tail; exact convergence in a weaker metric

A direct attempt to close the preceding gate with (4) and (6) yields
the following unconditional estimate of the entire critical tail,
not merely its value on the first shell:

    E_(N,X) <= K'_A X/L(X)^A for every fixed A>0,
                with K'_A independent of N.         (10)

Proof: for m>=X+1, (8), the uniform estimate on S_N, and (6) imply

    |r_(N,X)(m)| <= C_A m/L(X)^A * [1+log(m/X)].

Indeed the sum of S_N(m/k) is bounded by
C_A m/L(X)^A * sum_(k<=m/(X+1)) 1/k, while both repeated scalar
terms are O_A(X/L(X)^A) per k. Also

    sum_(d<=X)|c_N(d)| <= sum_(k<=X)|a_N(k)| floor(X/k)
                       <= X(1+log X).

Using |b_d|<=d-1 in the defining finite repair and (6)
therefore gives the global uniform bound |r_(N,X)(m)|<=C X L(X).
Split the energy at Z=ceil(X L(X)^B). The part X<m<=Z is at most
C_A² Z L(X)^(-2A)(1+log(Z/X))². The remaining part is at most
C² X² L(X)²/Z, since sum_(m>Z)1/[m(m+1)]=1/(Z+1).
For any desired log exponent choose B sufficiently large and then
A larger. This proves (10).

For the weaker metric C_1 with squared norm int_1^infinity
|r(x)|² dx/x³, tail support gives

    ||r_(N,X)||_(C_1)² <= E_(N,X)/(X+1)
                      = O_A(L(X)^(-A)).              (11)

Hence the exact source-preserving finite inverse converges to w_N
in that weaker metric, uniformly in depth N, with every fixed
logarithmic rate. Along any joint N(X)->infinity this also
approximates e in C_1. This convergence is genuine, but changing
x^-2 to x^-3 changes the observation topology; it cannot be used
to discard the critical residual. In the critical metric (10)
still grows with X and does not prove boundedness.

## PRC-6. Exact-prefix amplification: a weaker sufficient task than proving zero error

There is a new stronger obstruction for exact-prefix repairs. Let
F_X be ANY element of V (not necessarily (7)) that matches w_N
on all x in [1,X+1). Put r=w_N-F_X. For a hypothetical right zero
rho=beta+i gamma, beta>1/2, T F_X(rho)=0. The evaluation integral
starts only at X+1. Cauchy–Schwarz on this MOVING domain yields

    |Tw_N(rho)| <= |rho| ||r||_C
                        (X+1)^(1/2-beta)/sqrt(2 beta-1).

Thus every exact-prefix correction, in the original quotient, obeys

    ||r||_C >= |Tw_N(rho)| sqrt(2 beta-1)/|rho|
                       * (X+1)^(beta-1/2).           (12)

This strengthens TPR's fixed whole-line evaluation lower bound.
For any cofinal choice N=N(X)->infinity, PRT's primitive
mean estimate gives |Tw_N(rho)|>1/2 eventually, for each
hypothetical right zero. Its positive exponent in (12) forces
polynomial divergence at every such right zero, independently of
choice of exact-prefix coefficients.

In particular the following new weaker sufficient task would close
the requested original q and ell gates:

    N(X_j)->infinity, X_j->infinity,
    sup_j ||w_(N(X_j))-F_(X_j)||_C < infinity,
    F_(X_j) in V and exact on [1,X_j+1).              (13)

No norm-zero convergence is necessary. Direct source-faithful proof
without hypothetical zeros: the bounded residuals have supports
escaping to infinity and converge weakly to zero in C, by
Cauchy–Schwarz against the tail of every fixed C test vector.
But Qr_j=Qw_(N(X_j))->q strongly by PRT. Hence q=0, ell=0,
and RH by the frozen criterion. For a fixed N, the same proof
with bounded exact-prefix repairs gives Qw_N=0.
This is a genuine reduction in the *form of the requested
arithmetic estimate* (boundedness instead of vanishing error).
It does not supply (13) itself. In particular (10) is insufficient.
No conclusion that the specific canonical repairs converge under RH
is drawn; only a sufficient condition and polynomial obstruction
are asserted.

The polynomial lower bound gives an even weaker sufficient growth
condition than bounded energy: along ONE cofinal exact-prefix
sequence N(X_j)->infinity,

    liminf_j log(max(1,||w_(N(X_j))-F_(X_j)||_C))/log X_j = 0.

Indeed (12) forces the liminf to be at least beta-1/2 for every
hypothetical right zero beta>1/2. More generally if this exponent
is at most theta, no right zero can have beta>1/2+theta. This is
a quantitative relation between an explicit primitive inverse
growth exponent and a zero-free region. The unconditional (10)
only supplies exponent at most 1/2, not the required zero.
This is not a numerical improvement of the known zero-free region.

**Actual cutoff-zero negative control.** Use the one-seed space V2
of PRT-7, with cutoff zero s*=1+2 pi i/log 2, Re s*=1 and
|s*|<14. PRT-7 proves |Tw_32(s*)|>107/128. Exact-prefix
repairs even exist in this smaller module for every integer X:
recursively choose integer coefficients k_m, 1<=m<=X, in
F_X=sum_(m<=X) k_m D_m b2 so the next integer cell matches w_32.
D_m b2 starts on cell m with value one and vanishes earlier,
so this triangular construction works for the entire prefix.
All dilations remain V2, despite the growing coefficients.
Equation (12) with this auxiliary zero then proves for EVERY such
V2 repair, including the explicit triangular one,

    ||w_32-F_X||_C > (107/1792) sqrt(X+1).

This is an actual arithmetic example of exact increasing prefix
completion and forced divergent critical energy. No hypothetical
Riemann zero is used in the control. The auxiliary zero is NOT a
zero of zeta established by this argument.

## PRC-7. Second attempt: actual finite prime Euler sieve and its centered bulk

Consider the exact finite operator on C,

    U_X=prod_(p<=X)(I-D_p),      D_p f(x)=f(x/p).

Every factor is invertible as ||D_p||=p^(-1/2)<1 and preserves V;
it descends on C/V with inverse, by the convergent geometric series.
At any right zero rho, evaluation of Q U_X w_N is exactly
Tw_N(rho) E_X(rho), where E_X(s)=prod_(p<=X)(1-p^(-s)).
Thus multiplying by finitely many actual prime factors does not
annul a nonzero actual quotient vector. The raw growing prime
filter does not give the required uniform stability either.

For fixed s=sigma+i t with 1/2<sigma<1, quantitative PNT (already
used in PML) gives pi(u)=int_2^u dv/log v + O_A(u/log^A u),
by partial summation of theta(u)=u+O_A(u/log^A u).
Partial summation at fixed s then gives

    sum_(p<=X) p^(-s)
      = int_2^X u^(-s)/log u du + O_s(X^(1-sigma)/log² X)
      = X^(1-s)/[(1-s)log X]+O_s(X^(1-sigma)/log² X).

The second equality is integration by parts; the integrals of
u^(-sigma)/log² u are O_s(X^(1-sigma)/log² X) for sigma<1.
All k>=2 prime powers in the absolutely convergent log expansion
of E_X contribute O_sigma(1), since 2 sigma>1. Consequently

    log|E_X(s)|= -Re[X^(1-s)/((1-s)log X)]
                          +O_s(X^(1-sigma)/log² X).  (14)

For t!=0 choose real X increasing along log-X phases
where cos(arg(1/(1-s))-t log X) is +1 and -1. This proves
liminf |E_X(s)|=0 and limsup |E_X(s)|=infinity; more precisely
the limsup and liminf of log|E_X(s)| log X/X^(1-sigma) are
+1/|1-s| and -1/|1-s|. Real X is allowed as the prime cutoff;
rounding to integers does not change the asymptotic.
At a hypothetical right zero with nonzero gamma and any sufficiently
large fixed dyadic N, Tw_N(rho) is nonzero, so the evaluation bound
proves the quotient norms ||Q U_X w_N|| are UNBOUNDED along the
amplifying subsequence. The decaying subsequence is not a proof of
cancellation in the original norm. This is an actual all-prime
bulk obstruction, different from the fixed-prime residue wrap in
PRT. It invokes no conjectural prime distribution.

The natural Śūnya retention now splits this bulk explicitly, not by
deleting it. Define

    I_X(s)=int_2^X u^(-s)/log u du,
    Z_X(s)=E_X(s) exp(I_X(s)),
    B(u)=pi(u)-int_2^u dv/log v.

With B(2^-)=0, the exact analytic log chosen by the Euler series is

    log Z_X(s)= -X^(-s) B(X)
                -s int_2^X B(u)u^(-s-1) du
                -sum_(p<=X,k>=2) p^(-ks)/k.          (15)

All higher prime powers converge locally uniformly on Re s>1/2.
The remaining centered prime source, not the removed leading bulk,
must be controlled. The inherited all-log PNT only controls the
right side by a scale of order X^(1-sigma)/log^A X for
sigma<1, which does not imply local boundedness there.

A direct analytic closure attempt can be stated without assuming
stability: if the actual centered Z_X are locally bounded on
Re s>1/2, Montel provides an analytic subsequential limit Z.
On Re s>1 the absolutely convergent Euler product and bulk give
Z(s)=exp(I_infinity(s))/zeta(s). Write v=s-1, a=log 2.
The derivative of I_infinity(1+v)+log v is
(1-exp(-a v))/v, which extends to an entire function. Hence
I_infinity(1+v)+log v extends to an entire H(v) with its actual
constant fixed on real v>0. The identity theorem gives throughout
Re s>1/2

    (s-1) zeta(s) Z(s) = exp(H(s-1)) != 0.

There can then be no right zero and RH follows. No such local
boundedness has been proved by (15). This explicitly identifies
why bare Euler inversion or unproved centered stability would
beg the remaining arithmetic question.

## PRC-8. Evidence and gate ledger

Closed unconditionally: exact primitive Möbius coefficient and prime
power identities; uniform relative x/N signed cancellation; normalized
inverse on the safe half-plane; exact-prefix source-faithful finite
repair with exact critical-shell formula and full uniform log-power
estimate; convergence in C_1; polynomial obstruction (12) for ANY
exact-prefix correction and sufficient boundedness (13); actual
Euler bulk asymptotic and centered prime factorization.

Open: uniform bounded critical energy along a cofinal exact-prefix
sequence (13), actual centered prime boundedness in (15), Qw_N zero,
ell zero and RH. We have not evaluated actual right zeros, fitted
unknown spectral weights, improved the original bound on d, or
added a positivity or cancellation axiom. The first route's
uniform bound is (10), not (13). The second route's raw products
are not a substitute for the centered condition.

Exact Python uses integer and Fraction arithmetic for inverse divisor
and shell identities, tail rational enclosures and negative controls,
actual finite prime-product coefficient conservation and arithmetic
phase identities. The all-log estimates and asymptotic in (14) are
written deductions from inherited classical PNT inputs, not claims
of numerical verification. An auxiliary cutoff-zero control is
not taken as a zeta zero. See the separate certificate for scope.
Frozen RRG and PRT proof/certificate files remain byte-for-byte intact.

Reproduce: python3 -B verify.py --check; python3 -OB verify.py --check.
Independent written proof review and independent replay are pending.
