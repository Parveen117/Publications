# QG-SDR-1–4 — Śūnya dyadic tidal reconstruction and the missing interaction selector

31 December 2026. Additive, conditional observer mathematics in the actual H271–H273 marked diagonal moment sector and a separate exact H201 selector test. Uses SCME's principle of retaining a positive refinement ledger and URC's source-fibre test. The two gravity sectors are not identified; neither supplies the unrestricted quantum evolution. No new foundational axiom, metric prescription or physical force is introduced.

## 0. Scope and sources

Keep [H271](H271.md), [H273](H273.md), [H201](../native-interaction-sector-selector-gap/THEOREM.md) unchanged. Continue to assume the H271 supplied real, zero-winding marked moment flow and initial box; in particular in log area u=log r,

    s'=p,  p'=-F/2,  F=r E_m,   F'=r(E_m+p A_m),
    7/8<=p<=5/4,  1/2<=E_m<=29/16,  8/5<=A_m<4,
    1<=r<=17/16,  19/10<=F'<=153/16.

The lower bound follows from the positivity and monotonicity of A_m and E_m in the supplied H271 flow; E_m denotes the moment and is not the fluid energy. The upper bound is H273 (7). Use the same correct local marked frame, same nonzero probe and fixed endpoint B at u_B. The interval is within H271's admitted area box. All subintervals inherit the bounds regardless of their initial values. Let h_0<=log(17/16)<1/16 and h_j=2^(-j) h_0.

## SDR-1. Positive dyadic endpoint comparison ledger

Define d(h)=[s(u_B)-s(u_B-h)]/h and

    a(h)=s(u_B-h/2)-(s(u_B)+s(u_B-h))/2,
    e(h)=2 d(h/2)-d(h)=d(h)-4a(h)/h.

Since p'=-F/2<0, a(h)>0, d(h)>=p_B and

    d(h)-d(h/2)=2a(h)/h>0,
    d(h_0)-p_B=sum_(j>=0) 2a(h_j)/h_j.                      (1)

Proof: the difference is algebraic; continuity of p gives convergence of d(h_j) to p_B. This is an exact telescoping, positive refinement budget for the *same* source history, not a heat semigroup on gravity.

H273's tent comparison improves (1). Apply its cumulative weight B(t) to the subinterval ending at u_B; its direct formula yields

    e(h)-p_B = integral_0^h K_h(x) F'(u_B-x) dx,             (2)
    K_h(x)=
      x/2 - 3x²/(4h),          0<=x<=h/2;
      (h-x)²/(4h),            h/2<=x<=h;
      0,                     x>h.

Indeed H273 gives h²/4 times the integral over t of B(t)F', with B(t)=t² on [0,1/2] and (1-t)(3t-1) on [1/2,1]. Set x=h(1-t). K_h is nonnegative and its integral is h²/24. For each fixed x>0 it increases with h: on the first branch its derivative is 3x²/(4h²); on the second branch it is (1-x²/h²)/4; the pieces agree at h=2x and start from zero at h=x. Therefore K_h-K_(h/2)>=0 pointwise. In particular

    e(h_j) >= e(h_(j+1)) >= p_B,
    e(h_0)-p_B = sum_(j>=0) [e(h_j)-e(h_(j+1))],            (3)
    (19/10) h_j²/32 <= e(h_j)-e(h_(j+1)) <= (153/16)h_j²/32.

The last estimate integrates K_h-K_(h/2), whose mass is h²/32. At each depth the exact interval is

    e(h_j)-(51/128)h_j² <= p_B
      <= e(h_j)-(19/240)h_j².                              (4)

Equation (3) identifies an observed *positive* dyadic curvature budget with a tail that scales quadratically, including strict lower and upper bounds from the actual supplied moment flow. Reading one old bracket as zero is not proof that the unseen tail vanishes; the ledger requires the newly acquired comparisons.

For normalized tide Y=1-p_B², transform the interval monotonically after intersecting with [7/8,5/4]. If the interval lies strictly above 1 then Y<0; strictly below 1 gives Y>0; otherwise abstain. Intersect the intervals over sampled depths, not by presuming their reported centers are exact. With exact readings every nonzero tidal sign is eventually certified by (4); Y=0 cannot be certified by a strict sign rule.

## SDR-2. Noise-aware adaptive scale: a quantitative compatible-history diameter

For one subinterval of exact log-area width h, use H273's three measured half-traces z=cosh L, x=cosh(L/2+a), y=cosh(L/2-a). Assume every actual compatible history lies within absolute error epsilon of each reported reading, without independence. L=s(B)-s(B-h), n=x-y, q=sqrt(2(z-1)), U=n/q=sinh a. The midpoint location is exact in this theorem (H273's separate placement budget remains available).

Consider any two actual compatible histories indexed 1,2. The inherited model floor gives
q_i>=7h/8, sinh L_i>=7h/8; |z_1-z_2|<=2epsilon, |n_1-n_2|<=4epsilon. Hence

    |L_1-L_2| <= 16epsilon/(7h),
    |q_1-q_2| <= 16epsilon/(7h).

Use F<=493/256<2, so a=h² M/16<=h²/8 under H271's normalized tent weight, and |U_i|=sinh a_i<=2a_i<=h²/4 (a_i<=1/2048). Subtraction of the exact quotients gives

    |U_1-U_2| <= 32epsilon/(7h)+32epsilon/49,
    |a_1-a_2| <= |U_1-U_2|.

For e=(L-4a)/h, use h<=1/16 to infer

    |e_1-e_2| <= (144/7+8/49)epsilon/h² < 21epsilon/h².

Both actual p_B values are e minus a remainder in [0,(51/128)h²] from (2); the difference of two such remainders is at most the interval width, not twice that width. Thus

    diameter(p_B of compatible histories)
         <= 21epsilon/h² + (51/128)h².                       (5)
    diameter(Y) <= (5/2) [21epsilon/h²+(51/128)h²].

The absolute-error bound presumes a common correctly marked coordinate, same exact spacing and true subinterval midpoint. It does not certify that the compatible set is nonempty, and does not apply to unmodeled frame or location errors.

Let A=21, B=51/128, h_*=(A epsilon/B)^(1/4) for epsilon>0. If h_*<=h_0, select the largest dyadic h_j<=h_*. Then h_*/2<h_j<=h_* and

    diameter(p_B) <= 5 sqrt(A B epsilon).                   (6)

If h_*>h_0 choose h_0 for this two-term bound and report (5). This gives a rigorously derived sufficient noise-aware adaptive depth and O(sqrt(epsilon)) compatible-history diameter. It is neither an optimal lower noise bound nor a claim of instrument feasibility. Finer is not always better: the truncation budget decreases quadratically, but absolute half-trace errors amplify as inverse square. Epsilon=0 is handled by convergence in SDR-1. This connects the adaptive recognition idea with a concrete measurable curvature/response target, without supplying new gravity dynamics.

## SDR-3. H201 sharp interaction minimum: distinguish balance, presence and strength selection

Separate, in H201's analytic marked null-sector family, retain a,b nonzero and pq=-1/2 at the sharp mixed-cut Frobenius minimum. Write p=t, q=-1/(2t) and positive directional focus readings

    x=R_uu/(partial_u log rho)^2=t²,
    y=R_vv/(partial_v log rho)^2=1/(4t²),   xy=1/4.

These are H201's marked normalized readings, not a quantum Hamiltonian or the physical excitation energy. Define
J=x+y, d=(x-y)/(x+y). Exact multiplication gives

    J>=1,   J²(1-d²)=1,  d=tanh(log(2t²)),
    x=(1+d)/(2 sqrt(1-d²)), y=(1-d)/(2 sqrt(1-d²)).          (7)

The equality J=1 is equivalent to d=0 and x=y=1/2, a strictly positive balanced presence. The old sharp cut norm, however, is a²b²/2 for every t≠0, and neither its equality nor the common incoming traces force d=0. Even the auxiliary scalar J cannot select the mark: t=1 and t=1/2 both have J=5/4 and opposite d=±3/5, identical old sharp cost and curvature, and different directional normalized focusing. H201's third Gram jet (G_uuv)_11=a²b(t²-3)/2 separates their magnitudes. Electromagnetic sign t -> -t is still invisible to the metric.

Precisely, an independently supplied bound J<=1+epsilon, epsilon>=0, would imply

    |d|<=sqrt(1-(1+epsilon)^(-2)),

and exact J=1 would select balanced focusing. Neither the new upper bound with epsilon tending to zero nor the selector minimizing J is derived from the old cut record. Minimizing J is an additional physical choice unless a source law proves it. This is the exact SCME-style separation of a minimum cost, zero imbalance and nonzero balanced presence on a *real gravity model* with its pre-existing supplied equations.

## SDR-4. Consequences for the native selection gate

H201 explicitly supplies actual local vacuum and electrovac germs with identical incoming cut traces. All deterministic functions of just that trace (including arbitrary ordered dyadic refinements or heat filtering of that same record) agree on those histories. This follows by function composition, the source-fibre test of URC-1/4; a new response measured in the interior is a different input. The H201 sharp family gives the stronger old-trace + complete corner-two-jet obstruction even after selecting the Frobenius minimum. Equation (7) exhibits the precise additional marked focusing information needed to distinguish direction within that family. SDR-1/2 show how a distinct admitted sector can recover a signed response by acquiring new marked readings at an error-aware depth. This is an inverse/measurement prescription, not a dynamical selection law between the sectors.

In the declared two-case observation space for the t=1 and t=1/2 sharp-family witnesses, the visible symmetric direction sees the common total focus J=5/4 but the signed mark response diag(3/5,-3/5) maps it into the hidden antisymmetric direction. The [AEG-1 missing-response Gram](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md) is therefore (9/25)P. Exactly one additional linear direction is sufficient and necessary on this marked two-case diagnostic, not for general gravity state reconstruction. In both the NS49 control and this H201 control the unsigned old observation is identical, the complementary source response has strictly positive Gram, and rank-one repair is exact. Neither rank calculation selects the physical value of the mark.

The missing physical input is still a source-selected metric interaction, calibration and full coupled quantum constraint algebra. Neither SCME's positive partition nor SIMP's arithmetic trace constitutes that input. The exact finite certificate checks kernel masses/monotonicity, polynomial moment identities, rational noise constants and H201's balanced-pair identities/collisions. It does not replay old certificates, solve actual coupled gravity dynamics, or claim experimental observations.

Pinned inputs: H271/H273/H201 on Publications main ba6a2bb8ac083f33fbbc3331863f3b0feef70f41; [SCME](https://github.com/Monty-Dabas/Publications/blob/2b8fd32f417e64a03b298e93530c9a252029964c/papers/shunya-complementary-minimum/THEOREM.md); [SIMP](https://github.com/Monty-Dabas/Publications/blob/11fefaedd5ac0e5b9eb39cc75d86d8528d3a28f2/papers/shunya-intrinsic-minimum/THEOREM.md); [URC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5c68d0486a47deceb52abfe1d1ad64af63433788/calculus/00-recognition-residue/UNIVERSAL_RECOGNITION_CALCULUS.md) and [DEG](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5c68d0486a47deceb52abfe1d1ad64af63433788/calculus/04-emk-connection/DYNAMIC_RECOGNITION_GEOMETRY.md) at their exact review heads. All original source files remain unchanged.
