# PSB-1–5 — Moving prime-block signed seam balance and logarithmic cancellation

29 December 2026 (IST). Exact continuation of PCO-T1–5 at Publications
PR #370, pinned predecessor 9a85c22f902f5f4d8b5cca2d071b69bfed3425a3.
Retains actual prime signs and factorial/Möbius transport of PSC-T2–5.
No RH proof, no new zero verification and no replacement of the source.

## Scope and imported input

PCO-T5 establishes global weighted variation convergence of the typed
change current, but integrating its primitive costs a power of the seam
scale. PCO-T4 shows fixed finite prime blocks cannot beat arbitrary-sign
growth. We now let the prime block grow with the seam, keep the actual
Möbius signs, and derive a **prime-only exact complementary block** and
its complete fixed-order inverse-logarithm asymptotic. This identifies
signed cancellation to all logarithmic orders, not to a power scale.

Use the existing PCO notation E(x)=psi(x)-x+1 for x>=1, zero for x<=1,
B(x)=integral_1^x E(t)t^(-3/2)dt (zero below 1), J(u,v)=B(v)-B(u),
factorial F, primitive G, finite-prime objects F_P,G_P in PCO.
The quantitative classical prime number theorem supplies, for every
fixed A>0, as X tends to infinity,

    psi(X)-X = O_A(X/(log X)^A),
    pi(X)-Li(X) = O_A(X/(log X)^A).                   (I)

These are imported standard unconditional results, not obtained by
this continuation; e.g. A. J. Hildebrand, Analytic Number Theory,
Chapter 5, Theorem 5.1 and surrounding discussion:
https://eclass.uoa.gr/modules/document/file.php/MATH717/04.%20%CE%92%CE%BF%CE%B7%CE%B8%CE%AE%CE%BC%CE%B1%CF%84%CE%B1/Analytic-number-theory-Hildebrand.pdf
(p. 142, quantitative PNT). Only the arbitrary fixed log-power
consequence is used; no RH bound is assumed. Use the Laurent expansion
at s=1 of zeta (NIST DLMF 25.2.4,
https://dlmf.nist.gov/25.2.E4). The previous PCO/PSC derivations,
Euler product and finite Möbius inversions are credited.

## PSB-T1. Moving recognition-complete block: all remaining letters prime

For any x>=2, 1<=r<=2, let y=sqrt(2x), P_y=product of primes <=y.
This finite block changes with x, but is not a fitted selector:
it is chosen exactly so no product of two omitted prime letters
can enter the seam [x,rx].

If 1<k<=rx and gcd(k,P_y)=1, then k is a prime p>y:
otherwise a composite k would have two prime factors counted
with multiplicity both >y and k>y^2=2x. Also rx/p<y for all p>y,
so the original PCO finite completion gives G_P(t)=B(t) on every
argument t<=rx/p (and below 1 both are zero).
Apply the exact PCO equation (7), including k=1. Define

    A(x,r)=G_(P_y)(rx)-G_(P_y)(x),
    H(x,r)=sum_(y<p<=rx) p^(-1/2) J(x/p,rx/p).

Since mu(p)=-1, the exact arithmetic relation is

    J(x,rx)=A(x,r)-H(x,r).                            (1)

No arbitrary signs or composite tails occur on the right.
In the unintegrated source, PCO-T2 equally implies on [1,rx]

    F_(P_y)(t)=E(t)+sum_(y<p<=t) E(t/p).              (2)

Integrate (2) with the actual half-rate t^(-3/2) and substitute
t=pv; this supplies an independent derivation of (1), including
all omitted-prime boundary contributions.

These identities are exact at finite x. They do not bound H by
absolute values or presume that E is nonnegative.

## PSB-T2. A prescribed terminal signed channel is strictly positive

For p in (x,rx], the lower argument x/p<=1 and 1<=rx/p<=2.
On [1,2], away from an irrelevant endpoint jump, E(t)=1-t.
Therefore B(z)=4-2(sqrt(z)+1/sqrt(z)) for 1<=z<=2 (at z=2
the jump has no effect on the integral). The terminal contribution
to H is nonpositive, and the actual correction -H carries it
with positive sign. Let

    L(x,r)= -sum_(x<p<=rx) p^(-1/2) B(rx/p).

For r>1, PNT implies

    L(x,r) ~ sqrt(x)/log(x) * c_term(r),

    c_term(r)=integral_1^r t^(-1/2)
                    [2(sqrt(r/t)+sqrt(t/r))-4]dt
             = 2sqrt(r) log(r) + 2(r-1)/sqrt(r)
                                  - 8(sqrt(r)-1) >0.  (3)

Indeed scale p=xt, use the ordinary PNT prime counting measures
(log x)/x sum delta_(p/x) on [1,r], which converge weakly to
Lebesgue measure there (by interval counts and continuous
approximation). The integrand is continuous and strictly
positive on [1,r), vanishing at t=r.
The elementary integrals in (3) yield the displayed coefficient.

For r=2 and x<p<=4x/3 one even has
-B(2x/p)>=10/sqrt(6)-4>1/16; the last strict inequality
follows by squaring 32/13>sqrt(6). Hence
L(x,2)>= number of primes in (x,4x/3]/(32 sqrt(x)).
This finite signed lower witness uses actual mu(p)=-1, not
adversarially chosen signs. In particular an absolute block
bound cannot force the RH subpower seam estimate.

## PSB-T3. Actual moving-block Mellin coefficients

Define, for 0<t<=r,

    f_r(t)=t^(-1/2) J(1/t,r/t),

and zero for t>r. It follows directly from (I) and the bound
E=0 below 1 that for each A>0, uniformly in 1<=r<=2,

    |f_r(t)| <= C_A/[t (1+|log t|)^A],
    |f'_r(t)| <= C_A/[t^2 (1+|log t|)^A]             (4)

for 0<t<=1/2, with derivative almost everywhere.
Proof: J is the integral between 1/t and r/t of E(v)v^(-3/2);
on this interval E(v)=O_A(v/(1+log v)^A). This bounds J
by C_A t^(-1/2)/(1+log(1/t))^A. Differentiating via the
absolutely continuous primitive B at its endpoints a.e. gives
J'(t)=(E(1/t)-(r)^(-1/2) E(r/t)) t^(-1/2)
(the formula follows from B'(v)=E(v)v^(-3/2)).
After multiplication by t^(-1/2) and differentiating that
factor, (4) follows. On [1/2,2] f_r is uniformly bounded and
Lipschitz because E and B' are bounded on the relevant compact
domain; near t=r it vanishes continuously. Hence moments of
every finite log order are absolutely integrable.

Let c_j(r)=integral_0^r f_r(t)(-log t)^j dt. An exact source
coefficient identity is obtained for real z>0:

    C_r(z)=integral_0^r t^z f_r(t)dt
          = [r^(z+1/2)-1]/(z+1/2) * D(1+z)/(1+z),
    D(s)=-zeta'(s)/zeta(s)-1/(s-1).                  (5)

To see this, integrate E(v)v^(-3/2) over v>=1 and
1/v<=t<=r/v. Fubini is justified by (4), or directly by
integrability of |E(v)|v^(-2-z). Integrating t^(z-1/2)
gives the factor [r^(z+1/2)-1]/(z+1/2) times v^(-z-1/2).
The remainder integral is D(1+z)/(1+z) by PSC-T4.
The Laurent pole of zeta at s=1 cancels in D; D is
holomorphic on a sufficiently small complex disk about s=1.
All real right derivatives at z=0 are legitimate in the
left integral by (4) with arbitrarily high A, so

    c_j(r)=(-1)^j C_r^(j)(0).                        (6)

This formula uses the analytic expression in (5) for the
derivatives at zero. It does NOT assert that the integral
representation is analytic for Re z<0 or that its absolute
log moments have the same bounds as the signed derivatives.
That distinction is critical for any future attempt at power
rather than logarithmic cancellation.

In particular from the Laurent expansion
zeta(1+z)=1/z+gamma_E-gamma_1 z+O(z^2),

    D(1)=-gamma_E, D'(1)=gamma_E^2+2 gamma_1,

    c_0(r)=-2 gamma_E(sqrt(r)-1),

    c_1(r)=2 gamma_E sqrt(r) log r
              -2(sqrt(r)-1)(gamma_E^2+2 gamma_1+3 gamma_E).  (7)

The gamma_1 convention is the standard first Stieltjes constant.
The coefficients are fixed by the actual prime-Gamma source,
not independent free parameters.

## PSB-T4. All fixed logarithmic orders of actual signed compensation

For each fixed integer m>=0, uniformly in 1<=r<=2, as x->infinity,

    H(x,r) = sqrt(x) sum_(j=0)^m c_j(r)/(log x)^(j+1)
                     + O_m(sqrt(x)/(log x)^(m+2)),

    A(x,r) = sqrt(x) sum_(j=0)^m c_j(r)/(log x)^(j+1)
                     + O_m(sqrt(x)/(log x)^(m+2)),

    J(x,rx)=O_m(sqrt(x)/(log x)^(m+2)).              (8)

**Proof, including the varying lower endpoint.**
By definition H=x^(-1/2) sum_(y<p<=rx) f_r(p/x).
Write R_pi(z)=pi(z)-Li(z), and apply Stieltjes integration:

    H = sqrt(x) integral_(y/x)^r
                    f_r(t)/(log x+log t) dt + Err_pi,

    Err_pi = x^(-1/2) [
       f_r(r) R_pi(rx) - f_r(y/x) R_pi(y)
          - integral_(y/x)^r R_pi(xt) f'_r(t) dt].    (9)

Here y=sqrt(2x), use (I) on the interval [y,rx] and
log(xt)>=(log x)/2. By (4) both sup t|f_r(t)| and
integral_0^r t|f'_r(t)|dt are bounded uniformly in r
(take A>1; extend by zero past r). Thus for every fixed N>0,
Err_pi=O_N(sqrt(x)/(log x)^N). The Stieltjes endpoint convention
is (y,rx] even when y is a prime.

On [y/x,r], log x+log t >=(log x)/2. The exact finite
geometric identity gives

    1/(ell+log t)
       = sum_(j=0)^m (-log t)^j/ell^(j+1)
          + (-log t)^(m+1)/(ell^(m+1)(ell+log t)),
    ell=log x.                                     (10)

The remainder's absolute integral against f_r is bounded by
2 ell^(-m-2) integral_0^r |f_r(t)| |log t|^(m+1)dt,
finite uniformly in r by (4) with A>m+2.
For each j<=m, extending the term to t=0 costs
O_A(ell^(j+1-A))/ell^(j+1)=O_A(ell^(-A)):
indeed log(x/y)=(log x-log 2)/2, and integrate
t^-1(1+|log t|)^(-A+j) on (0,y/x]. Choosing A sufficiently
large yields the first formula in (8).

The bound on J in (8) follows directly from (I) by integration
over [x,rx]. It is an imported classical rate, not a novel
improvement to PNT. Substituting J=A-H from (1) gives
the second expansion with exactly the same coefficients.
This is a signed cross-block balance at every fixed log order.

For instance at r=2 both A and H have the same nonzero leading
value -2 gamma_E(sqrt(2)-1) sqrt(x)/log x, and the actual
correction -H is positive at that leading scale.
The typed finite-prime current and the omitted prime-letter
current genuinely compensate. Terminal positive mass (3)
is just one portion of that actual correction, not its total.

## PSB-T5. Where the power-scale integration loss remains

The exact finite remainder decomposition (9) gives a direct
arithmetic target, without assuming sign positivity of a
current. Define

    Q(x,r)=A(x,r)-sqrt(x) integral_(y/x)^r
                          f_r(t)/(log x+log t) dt.

Then

    J(x,rx)=Q(x,r)-Err_pi.                           (11)

The two terms now contain only the original finite-prime
generator and the centered prime count. Their individual
bounds are smaller than sqrt(x) times every fixed inverse
logarithmic power by T4 and (9), but are not shown to be subpower.
The PCO global variation norm is insufficient; the new
decomposition derives the actual signed cancellation to all
logarithmic orders and exposes the exact remaining correlation.

The decisive missing estimate, equivalent by PSC-T4 to RH, is
for every epsilon>0 a uniform bound |Q-Err_pi|<=C_epsilon
x^epsilon. Neither (8) nor analyticity of the signed coefficient
function (5) proves this. In particular the constants in the
absolute log-moment bounds and in (I) can depend on the order;
one cannot set m proportional to log x in (8), or apply
Cauchy derivative bounds for signed moments to the absolute
Taylor remainder in (10). Exact scalar conservation also
does not give that inequality. No power-scale cancellation
is claimed.

## Replay scope and sources

Run verify_prime_signed_balance.py --check in the same
directory. Finite controls compute the actual prime sets and
symbolic radical / prime-log expressions using rational
coefficients: exact moving-block identities, direct factorial
versus typed-ledger primitive, rough support, actual terminal
sign/lower witnesses, finite geometric remainder and formal
Taylor coefficient controls. They are mathematical arithmetic
checks, not numerical evidence for RH or a proof of an
infinite asymptotic. The analytic proof above establishes the
general fixed-order theorem under the cited classical PNT.

Source lineage:
[PCO predecessor](https://github.com/Parveen117/Publications/blob/9a85c22f902f5f4d8b5cca2d071b69bfed3425a3/papers/layered-shunya/prime-gamma-flux/PRIME_CHANGE_OBJECT.md),
[PSC](PRIME_SEAM_COHERENCE.md),
[thin-seam closure audit](THIN_SEAM_CLOSURE_AUDIT.md).
All standard classical inputs credited; no independent priority
review, no altered integration PR #369 and no assertion of an
RH-equivalent premise as a newly proven axiom.
