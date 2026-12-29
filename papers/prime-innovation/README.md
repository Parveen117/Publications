# Consecutive prime-power innovations and the negative part of the Riemann moment forms

29 December 2026 IST. [Definitions, completion and the finite certificate](FOUNDATION.md) · [Exact replay](verify.py) · [Certificate](certificate.json)

For the actual completed Euler–Gamma source at s=29, in the monomial coefficient metric of the linked construction, we obtain

    0 ≤ eta_X ≤ X^(−19/3) + 17·10^(−78)     (integer X ≥ 2).

The constant comes from an inherited finite-height verification. It bounds possible negativity, not a measured nonzero defect. The prime truncation contribution decays unconditionally. Whether the full eta_X tends to zero remains open. No positivity of the full moment functional, unverified zero locations, isotropic average or pointwise sign of an innovation is assumed.

## 1. Exact consecutive arithmetic and a failed monotonicity argument

Use the normalized f and f_X in FOUNDATION §3, and put h=−z. Compare consecutive cuts on a COMMON polynomial dimension before growing the bank. The increment f_n−f_(n−1) vanishes unless n=p^k. At such n it is

    −A_n g_t(h),    A_n = log(p) n^(−29)/(2 b q0),
    g_t(h) = exp(t(1−sqrt(1−h)))/sqrt(1−h),    t=b log n,  b=57/2.

This follows by subtracting the Euler terms. No prime powers are dropped or counted twice. The first three Taylor coefficients of g_t are 1, (1+t)/2, (3+3t+t²)/8 by expansion. The 2 by 2 Hankel determinant is (1−t−t²)/8 < 0 since log 2 ≥ 1/2. Thus the increment of H=Y+Z has both signs even at dimension two. Positive series stiffness cannot be applied directly to every innovation. A change of dimension is a separate operation.

## 2. A summable directional estimate, including growing dimension

On |h|=3/4, Re sqrt(1−h) ≥ 1/2, so Re s ≥ 59/4 and |2u| ≥ b. The elementary maximum of log x / x^(3/4) is 4/(3e)<1. Hence the modulus of a single innovation is ≤ (100/b)n^(−14). Summing over n>X costs ≤ 100/(13b) X^(−13) < X^(−13)/3. By Cauchy, the error at coefficient j is ≤ R^j X^(−13)/3, R=4/3. For any real Euclidean unit vector v of length m,

    |v' (Y_X−Y) v| ≤ R X^(−13)/3 (sum_i |v_i| R^i)^2,
    |v' (Z_X−Z) v| ≤ (1+R) X^(−13)/3 (sum_i |v_i| R^i)^2.

Cauchy–Schwarz bounds the square by (R^(2m)−1)/(R²−1). Since (1+R)/(3(R²−1))=1, both errors are ≤ R^(2m) X^(−13). With m=floor(8 log_2 X), R^12 < 2^5 implies R^(2m) ≤ X^(20/3). Hence both errors are ≤ X^(−19/3). This comparison keeps the Gamma and pole terms unchanged.

Write d_m=max(0,−lambda_min Y_m,−lambda_min Z_m) for the FULL source. Taking suprema of unit Rayleigh quotients gives

    |eta_X−d_m| ≤ X^(−19/3).                                      (1)

The same estimate holds uniformly for any superset of the retained prime powers. In particular, on a common m(X) all later cuts stay within twice the bound of the current reading. The moving dimension is handled by comparing with the nested full banks, whose d_m are nondecreasing by zero padding.

## 3. Completing the square before estimating the off-line tail

Use the paired expansion of FOUNDATION §3, with multiplicities nu, q0>1/100 and |delta|≤1/2. Import the verified height T=3·10^12 and N(t)≤t log t for t≥T as in [RHS §2](https://github.com/Parveen117/Publications/blob/2d3732955c69853fda89a4d65b2d606dc6b0ac89/papers/retained-head-strain/THEOREM.md) and [Platt–Trudgian](https://arxiv.org/abs/2004.09765). Count positive heights with multiplicity. For a unit coefficient polynomial P the two contributions are Re(U P(y)^2) with U=w y or w(1−y). Conjugate symmetry permits real parts term by term. The verified head contributes nonnegatively.

Above T set L=a+(gamma−i delta)^2, y=a/L, w=nu/(q0 L). The real parts of L and L−a are ≥ gamma²−1/4, and their imaginary parts have modulus ≤ gamma. Each argument has modulus ≤ 2/gamma. Thus the arguments of U, proportional to 1/L² or (L−a)/L², have modulus ≤6/gamma<1. In particular Re U≥|U|/2. Also |L|≥gamma², |y|≤a/gamma²≤1/2, |Im y|≤a/gamma³ and |U|≤2|w|.

Use the minimum-cost square completion underlying [RCS §2](https://github.com/Parveen117/Publications/blob/8646d35333355e97799fbd9bf920b2ae146a4faa/papers/relational-cut-dynamics/SOURCE_STIFFNESS.md). Here the minimized coordinate is the real polynomial reading, and the residual has a negative sign. Explicitly, U=A+iB and P(y)=r+is give

    Re(U P(y)^2)=A(r−Bs/A)^2−|U|² s²/A ≥ −2|U| s².

This uses only A>0 at that mode, proved above. It does not import positive EMK stiffness for an indefinite source. By factoring y^j−conj(y)^j and applying Cauchy–Schwarz,

    |s|² ≤ |Im y|² sum_{j≥1} j² (1/4)^(j−1)
         = (80/27)|Im y|² ≤ 4 a²/gamma^6.

Consequently the total possible negative part on either unit direction is at most

    1600 a² sum_{gamma>T} nu gamma^(−8)
    ≤ 12800 a² (log(T)/7+1/49) T^(−7) < 17·10^(−78).             (2)

Indeed write gamma^(−8) as the integral of 8 t^(−9) from gamma to infinity, sum and use the stated counting estimate. For the last comparison log T<30 follows from e>8/3 and (8/3)^30>T. The bound is uniform in degree. This is a bound in coefficient space, not in the inverse moment metric and not on the EMK operator norm itself.

## 4. What remains

Equations (1) and (2) imply existence of lim eta_X = sup_m d_m in [0,17·10^(−78)]. The sharper upper bound is X^(−19/3)+17·10^(−78). If a fixed polynomial has a negative full reading, subsequent arithmetic refinements retain that direction. If the limit is zero, all full forms are positive semidefinite and FOUNDATION §5 forces RH. T is fixed and cannot be sent to infinity. Removing the constant requires a new full-source estimate, for example domination of the sum of the negative residuals in §3 by the retained positive squares including the low head for every polynomial. The minimization alone does not prove this.

Run python -B verify.py --check from this directory. Rational controls check constants, identities and archived interval implications. They do not reverify the imported heights or prove infinite inequalities by sampling.
