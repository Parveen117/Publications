# SDIM-1–7 — Śūnya diagonal information and optimal critical-tail transport

31 December 2026 IST. Stacked continuation of [PRC-1–8, PR #417](https://github.com/Monty-Dabas/Publications/blob/8c68b8c815867f6a21530548d44f22b9f9058fd4/papers/rh-primitive-recognition-cancellation/THEOREM.md).
RH remains open. No new foundational or prime-correlation assumption.

**Result.** Diagonal balance is the unique maximum of a specified normalized
observer/observed response at every scale. Its loss is an exact Cayley
coordinate of the critical-tail amplification at any right zero. On the
actual two-seed arithmetic module, the optimal exact-prefix residual is a
unique backward orbit of a contractive recognition semigroup. Its squared
norm grows by an exact nonnegative complementary-memory ledger. Primitive
depth and prefix growth can be separated in this *optimal* residual with
a uniform quantitative error. Multiplicity at any right zero forces
additional powers of logarithmic growth. These results do not show that
the actual residual vanishes.

## 0. Frozen source and notation

Use [TPR](../layered-shunya/prime-gamma-flux/TWO_PATH_ANALYTIC_RECOGNITION.md)
for the actual carrier C=L²([1,infinity),dx/x²), e=1, the unitary Hardy map
Tf(s)=s integral f(x)x^(-s-1) dx, Re s>1/2, and the original closed
two-seed module V, with TV=J H² for the actual Riemann Blaschke factor J
(no singular factor). Write P=P_V, Q=I-P, W=ran Q, q=Qe.
[RRG](../rh-recursive-recognition-gate/THEOREM.md) proves
ell=-(I-C_Q)q, q=0 iff RH. [PRT](../rh-prime-recursive-transport/THEOREM.md)
supplies the actual primitive indicator w_N, N=2^n, H=N/2,
||w_N-e||²<=1/(H+1), and its character transport. PRC supplies the
exact finite b_d repair, signed Möbius coefficient c_N=mu*a_N and
critical all-log bound (10). The [source-faithfulness contract](../layered-shunya/prime-gamma-flux/SHUNYA_SOURCE_FAITHFULNESS.md)
does not grant a bounded input or identify two different metrics.
[Prime winding](../prime-winding-geometry/THEOREM.md) and
[zero-mode bridge](../zero-winding-bridge/THEOREM.md) already give
normalized reflected Euler-state overlap and its actual-mode comparison.
The two-cut complement and retained energy here use the original
positive C norm, not a signed Weil form. The new scalar balance is a
specified comparison functional, not an axiom about actual zeros or
physical information. Standard Hilbert geometry and complex analysis
are used only on the admitted carrier.

## SDIM-1. The unique diagonal maximum and exact loss

For x>1 and real sigma, define U=x^sigma, V_obs=x^(1-sigma).
Their preserved product is x. Divide the two-response vector by its
Euclidean norm after taking square roots, i.e. form
v=(sqrt(U),sqrt(V_obs))/sqrt(U+V_obs). Its squared overlap with the
unit diagonal ray h=(1,1)/sqrt(2) is (1+I)/2, where

    I=2 sqrt(U V_obs)/(U+V_obs)=sech(delta log x), delta=sigma-1/2.
    D=1-I²=(U-V_obs)²/(U+V_obs)²=tanh²(delta log x).     (1)

Thus I<=1, with equality iff sigma=1/2, by the squared difference
identity; the same statement applies to the indicated binary-ray
overlap, not an arbitrary information measure. The signed normalized
response d=(U-V_obs)/(U+V_obs) preserves the side of the cut;
D=d² discards it. With p=U/(U+V_obs), binary Shannon entropy
-p log p-(1-p)log(1-p) is also uniquely maximized at p=1/2 by strict
concavity. These are distinct, explicitly chosen comparisons with the
same diagonal maximizer, not an inference that every observer must
choose one. At sigma=1/2, U=V_obs=sqrt(x). For fixed delta!=0, I->0 as
x->infinity; for delta=c/log x the exact transition is sech(c).
For x1,x2>0 and the same delta the signed losses compose by

    d(x1 x2)=(d(x1)+d(x2))/(1+d(x1)d(x2)).               (2)

This is the tanh addition formula and follows directly from multiplying
the two response ratios. It retains the mark unlike D alone.
At delta=0 every increment is balanced and at any nonzero delta
the refinement exhibits a nonzero signed loss. The scalar maximization
does NOT assert that an analytic zero is a maximizing state.

## SDIM-2. Exact bridge to actual Euler winding and PRC tail loss

For a prime p and 0<sigma<1 take the reflected Euler amplitudes
r=p^(-sigma), t=p^(-(1-sigma)). Their product is 1/p.
The loss in the frozen normalized prime-ladder geometry is

    d_p^wind=(r-t)²/(1-1/p)²
             =4p D(p)/[(p-1)²(1-D(p))].                 (3)

Indeed D(p)=(r-t)²/(r+t)² and (r+t)²-(r-t)²=4/p.
The local squared EMK turn is 4 arcsin² sqrt(d_p^wind)
as in the frozen winding result. This identifies the scalar diagonal
loss with each actual prime's reflected radial loss, not the signed
prime source with a positive winding norm.

For a>=0, put R=exp(a) and use TPR's isometry
(S_a f)(x)=exp(a/2) f(exp(-a)x) on x>=exp(a), zero before.
Its Hardy multiplier is theta_a(s)=exp[-a(s-1/2)].
At a hypothetical right zero rho=1/2+delta+i gamma, delta>0,

    |theta_a(rho)|²=exp(-2a delta)=(1-d(R))/(1+d(R)).
    |theta_a(rho)|^(-2)=(1+d(R))/(1-d(R)).               (4)

Here d(R)=+sqrt(D(R)) because this is the right half-plane.
For any exact prefix repair F in V, r=w_N-F supported on [R,infinity),
write r=S_a g. The actual evaluation Tg(rho)=theta_a(rho)^(-1)Tw_N(rho),
since TF(rho)=0. Cauchy–Schwarz gives exactly the PRC lower bound
in diagonal-loss coordinates:

    ||r||² >= (2 delta/|rho|²)|Tw_N(rho)|²
                  (1+sqrt(D(R)))/(1-sqrt(D(R))).       (5)

This connects the observer balance to a *necessary* retained-source
energy, not to a proved upper bound. On the critical line evaluation
is not a bounded C functional; do not substitute delta=0 into (5)
to prove anything about boundary zeros. For an off-line zero, the
loss tending to one has precisely the same exponential-in-a mechanism
as PRC's polynomial-in-R obstruction. Equation (3) is a separate,
exact relation of losses; no identification of vector carriers.

## SDIM-3. Minimum exact-prefix completion on the original module

For h=e or w_N and a>=0, define the affine admissible set
A_a(h)={r in C: supp r subset [exp(a),infinity), Qr=Qh}.
Equivalently h-r is in V and agrees with h below exp(a). It is closed.
It is nonempty: for w_N take PRC's exact K_(N,X) with integer
X>=max(2,ceil(exp(a))-1). For e choose N with H>=X, so the identical
finite Möbius prefix repair also agrees with e. At a=0 use r=h.
No assumption of zero residual is required.

Let r0 be any such residual. Since S_a is an isometry onto the
tail space, let f=S_a* r0 and define the compressed shift

    B_a=Q S_a|_W.

V is invariant under S_a, hence Q S_a P=0 and
Q S_a=B_a Q. Therefore g_a(h)=Q f belongs to W and
B_a g_a(h)=Qh. It is independent of r0: B_a is injective.
To see this, if g in W and B_a g=0, then theta_a Tg is in J H².
The nonvanishing theta_a has no zeros in the domain, so Tg has
each zero of J with the required multiplicity. Hardy factorization
then gives Tg in J H² (J is purely Blaschke). Thus g in V intersect W
is zero. This argument includes J constant (W={0}); it assumes no
surjectivity or bounded inverse of B_a.

For every feasible f, its W projection is this same g_a, and
||f||²=||g_a||²+||P f||². Conversely S_a g_a is feasible, so
there is a unique minimum-norm exact-prefix residual and exact value:

    r_a*=S_a g_a, E_a(h)=||g_a(h)||²,
    g_a(h)=Q S_a* (h-K_(N,X))                          (6)

where the last formula uses any admissible repair, including the
PRC repair valid for h on the prefix. It does not compute the actual Q.
No enlargement of the source space, arbitrary prime label addition,
or assumption of a norm-attaining finite arithmetic coefficient vector
is made: the minimizer belongs to the closed module. This is the
orthogonal minimum rather than a claim about the canonical finite K.

## SDIM-4. Recursive complementary-memory law with exact sign

Compression and invariance give B_(a+b)=B_a B_b=B_b B_a and
||B_a||<=1. Thus by injectivity,

    g_a(h)=B_b g_(a+b)(h),  g_0(h)=Qh.
    E_(a+b)(h)-E_a(h)=||P S_b g_(a+b)(h)||² >=0.       (7)

The second identity is the Pythagorean theorem for S_b isometric.
It is an exact incremental positive ledger along a fixed source h.
For a partition 0=a0<...<ak,

    E_ak(h)=||Qh||²+
        sum_(j=1)^k ||P S_(aj-a(j-1)) g_aj(h)||².       (8)

All finite terms are genuine retained-source observations. B is a
contractive *forward* map; the required exact-prefix g is a backward
orbit on its range, not a forward contraction to zero.
In particular norm preservation of a full shift does not eliminate
the complementary term or bound the backward orbit. A geometric
recursion on a different carrier cannot be substituted for (7).

Using PRC (5), with e and Te=1 in place of w_N, nonzero right
displacement forces E_a(e) exponential in a. Conversely if RH holds
W={0}, E_a(e)=0 for every a. Thus, for the actual closed module,

    RH iff E_a(e) bounded on a cofinal sequence a->infinity
       iff liminf_(a->infinity) log(max(1,E_a(e)))/a=0. (9)

Proof of the converse implication: any right zero would give the
strictly positive lower exponent 2delta in (5); symmetry covers left
zeros. As another consequence, any upper bound on the accumulated
ledger (8) uniformly along a cofinal sequence would suffice.
No unconditional boundedness of the ledger is obtained.

## SDIM-5. Separating actual primitive depth from critical growth

For integer X>=2, R=X+1, a=log R, N>=2X (power of two), h=e and
h=w_N agree below R. Their actual PRC coefficients are mu on
1<=d<=X. Use exactly the same finite repair K for both. Difference
of (6) and the contraction Q S_a* give

    ||g_a(w_N)-g_a(e)|| <= ||w_N-e|| <= 1/sqrt(H+1).
    |sqrt(E_a(w_N))-sqrt(E_a(e))| <= 1/sqrt(H+1).       (10)

No constant grows with X. This concerns optimal energy at the same
cut, not the naive inverse of B_a applied to an arbitrary small
quotient perturbation. The proof requires equality of the prefix;
it is invalid when H<X. In particular increasing the Lambda-tower
depth beyond 2X cannot hide any polynomial blow-up of the actual
minimum e residual. Choose for example N(X) the least power of two
>=2X. The optimized primitive growth gate along this sequence is
equivalent to (9). PRC's uniform actual full-tail bound transfers
to e by taking N to infinity at fixed X with common K, or to the
minimum energies directly. Hence unconditionally for all fixed A,

    E_log(X+1)(e) <= C_A X/(1+log X)^A.                 (11)

The optimum is not evaluated by this upper bound. The exact open
problem is control of the actual projections in (8), or an explicit
subpolynomial majorant using finite arithmetic repairs.

## SDIM-6. Multiplicity-sensitive obstruction

If rho is an actual hypothetical right zero of order m>=1,
all derivatives of TF through order m-1 vanish at rho.
The tail representation gives, for k=m-1,

    (Tg)^(k)(rho)=exp[a(rho-1/2)]
              sum_(j=0)^k binom(k,j) a^(k-j) (Th)^(j)(rho).

For fixed rho, derivative evaluation is bounded on C, either by
the finite integrals of x^(-2 Re rho)(log x)^j or Cauchy's formula
on a compact disk in Re s>1/2 with TPR evaluation bounds. Denote
its norm by C_(rho,k)>0. For h=e, Te=1, so the polynomial is
exactly a^k. For h=w_N, Tw_N and its fixed-order derivatives
converge to 1 and its derivatives on compact sets as N->infinity
by the full-norm convergence and Cauchy's formula. Along any
cofinal joint sequence a,N->infinity the leading coefficient
tends to 1 and all lower coefficients stay bounded. Hence
eventually, uniformly over any admissible repair of that source,

    ||r|| >= (1/(2 C_(rho,k))) exp(a delta) a^(m-1).     (12)

For e one can remove the factor 1/2, for all a>0.
This strengthens the one-value obstruction by multiplicity and
is not a measurement or assertion of any such zero. The original
proof target remains the subpolynomial upper bound, not showing
the degeneracy of a hypothetical source by finite controls.

## SDIM-7. Negative controls and precise unresolved bridge

(i) The entire real polynomial ((s-1/2-delta)^2+gamma^2)
((s-1/2+delta)^2+gamma^2), e.g. delta=1/4,gamma=2, is invariant
under s->1-s and conjugation, with four off-diagonal zeros.
The comparison (1) still uniquely maximizes on the diagonal.
Reflection symmetry plus a maximizer is insufficient for zero selection.

(ii) In the actual one-seed arithmetic module V2, the auxiliary cutoff
zero s*=1+2 pi i/log 2 (PRT-7, PRC-6) supplies the same tail attenuation,
and every exact-prefix w32 repair has norm >(107/1792)sqrt(X+1).
Its actual finite prefix is recoverable recursively but the critical
norm diverges. Auxiliary cutoff zeros are NOT claimed to be zeta zeros.
Replacing V by V2 is solely a negative control, not the actual target.

(iii) Even an abstract contractive scalar compression with multiplier
3/5 has a backwards compatible orbit (5/3)^j q. Its norm grows despite
exact forward source compatibility. A positive loss ledger gives a
lower bound; it cannot imply that the ledger is bounded.

**Open bridge.** It remains to prove from actual prime arithmetic
and the original source either a subpolynomial bound on (8)/(11), or
that every actual completed-source zero maximizes the diagonal
comparison (1). The latter implication without a proof would be RH
itself. We have not shown either. No improvement on q's numerical bound,
no claimed actual zero evaluation or independent review. The finite
exact Python controls test scalar balance, actual local prime identity,
prefix/Möbius identities, and modeled recurrence/multiplicity arithmetic;
they do not evaluate the unknown projection Q, prove analytic
asymptotics, or certify RH. Frozen PRC, PRT and RRG bytes unchanged.

Replay from this directory: python3 -B verify.py --check and
python3 -OB verify.py --check.
