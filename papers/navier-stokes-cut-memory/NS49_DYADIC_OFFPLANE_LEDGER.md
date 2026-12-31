# NS-49 — Śūnya dyadic off-plane compensation and the ultraviolet continuation gate

31 December 2026. Additive continuation of NS-48 using the actual periodic Navier–Stokes equation, not a model of its nonlinearity. SCME-3's heat partition is applied to the existing off-plane field; URC-4 motivates retaining the entire source-pair ledger under refinement. No new foundational premise, no closure of global regularity or blowup.

## 1. Source, conventions and exact partitions

Use the smooth mean-zero, unforced, divergence-free periodic solution, viscosity nu>0, initial squared kinetic norm E and fixed Fourier cut N of [NS-48](NS48_ONE_CHANNEL_OFFPLANE_GATE.md). Set b=Q_N(I-P_0)u, A=-Delta on the mean-zero solenoidal torus, and F=-P_Leray((b dot grad)b). F is the instantaneous *pure* off-plane self-driver; it need not lie in the cut. It is not the complete evolution of b. On smooth times,

    <b,F>=0,   M(b)=<A b,F>,   V_b=||A b||².

The first equality is periodic integration by parts. The second follows by taking curl of F, pairing with curl b, and integrating the vorticity advection term, giving precisely the stretching M of NS42 (3).

For a fixed anchor tau_0>0 let tau_k=2^k tau_0 and define on lambda>0

    G_tau(lambda)=(1-exp(-tau lambda))/(tau lambda),
    p_k(lambda)=(1-exp(-tau_k lambda))²/(2 tau_k lambda).
    p_k=G_tau_k-G_(2 tau_k),  sum_(k in Z) p_k=1.

This is the exact partition of [SCME-3](https://github.com/Monty-Dabas/Publications/blob/2b8fd32f417e64a03b298e93530c9a252029964c/papers/shunya-complementary-minimum/THEOREM.md), applied to the *supplied* Fourier Laplacian. It neither identifies the heat scale with physical time nor assumes the native Lambda tower equals the Navier–Stokes semigroup. The source is not replaced by a positive spectral measure.

Define the signed source, positive viscous budget and signed net slot

    m_k=<A p_k(A)b,F>,
    v_k=||p_k(A)^(1/2) A b||²,
    g_k=m_k-(nu/2)v_k.

Each smooth time has exact absolutely convergent sums

    sum m_k=M(b),   sum v_k=V_b,   sum g_k=M(b)-(nu/2)V_b.       (1)

For the signed sum, insert p_k^(1/2) on each side, apply Cauchy–Schwarz over k and Parseval to obtain sum |m_k|<=||A b|| ||F||. The second sum is spectral monotone convergence. All terms are instantaneous; physical time integration is separate. In particular NS48's residual is [sum g_k]_+, not sum [g_k]_+. Discarding sign is an upper bound, not an equality.

## 2. NS49-T1: Every fixed/coarse heat scale is paid by kinetic energy

Fix an anchor tau=tau_J. The exact operator identity A p_k(A)=(I-2 exp(-tau_k A)+exp(-2 tau_k A))/(2 tau_k), together with <b,F>=0, removes the unsmoothed contribution:

    m_k=<(-2 exp(-tau_k A)+exp(-2 tau_k A))b,F>/(2 tau_k).     (2)

For normalized Fourier measure on a fixed 3-torus and any s>0,

    ||grad exp(-s A)b||_infty <= C s^(-3/4) ||grad b||_2.    (3)

Indeed expand the mean-zero Fourier series, apply Cauchy–Schwarz to |k| |b_hat(k)| and exp(-s |k|²); the Gaussian sum over nonzero integer k is <= C s^(-3/2). For 0<s<=1 this follows by comparison of the one-dimensional sums with Gaussian integrals (then take the product). For s>=1 factor exp(-s |k|²)<=exp(-s/2)exp(-|k|²/2), whose squared sum is bounded by a constant times exp(-s); its square root is bounded by C s^(-3/4). Constants depend only on the fixed torus convention. Integration by parts in (2), using that smoothed b is divergence-free and that Leray may be moved onto it, now yields

    |m_k| <= C tau_k^(-7/4) ||b||_2² ||grad b||_2.           (4)

Kinetic energy gives ||b||²<=E and int_0^T ||grad b||²<=E/(2 nu) on every smooth interval, since all the cut projections commute with A. Sum the geometric series (independent of N) and integrate by Cauchy–Schwarz:

    int_0^T sum_(k>=J) |m_k| dt
      <= C' tau^(-7/4) E sqrt(T E/(2 nu)).                   (5)

The paid dissipation is even simpler. Telescoping gives

    sum_(k>=J) v_k = <A b,G_tau(A) A b>
                  <= tau^(-1)||grad b||²,
    int_0^T (nu/2) sum_(k>=J) v_k dt <= E/(4 tau).          (6)

Absolute convergence and Tonelli justify the exchanges. Hence the *entire signed coarse tail*, even measured by absolute variation, has the uniform-in-N bound

    int_0^T sum_(k>=J) |g_k| dt
      <= C' tau^(-7/4) E sqrt(T E/(2 nu)) + E/(4 tau).       (7)

In addition the signed coarse source is exactly
sum_(k>=J) m_k = <(I-exp(-tau A))b,F>/tau
               = -<exp(-tau A)b,F>/tau.
This identity is a separate cancellation check.

## 3. NS49-T2: Exact remaining ultraviolet gate

Define

    U_J(t)=sum_(k<J) g_k(t),   C_J(t)=sum_(k>=J) g_k(t).

Since x -> [x]_+ is 1-Lipschitz,

    |Xi_N^off(t)-[U_J(t)]_+| <= |C_J(t)| <= sum_(k>=J)|g_k(t)|.

By (7), on every proposed finite maximal smooth horizon T_* the integrability of Xi_N^off is **equivalent** to integrability of [U_J]_+, for every fixed J (and equivalent for any one J). The bound (7) holds uniformly as T increases to T_*; monotone convergence extends the absolute integral. Applying NS48-T1, any finite breakdown would require

    int_0^(T_*) [sum_(k<J) g_k(t)]_+ dt = infinity

for every fixed N and every fixed J. Conversely finiteness for one N,J suffices for H^1 continuation in the NS48 setting. The UV aggregate has the direct source-preserving formula

    U_J=<A(I-G_tau(A))b,F> -(nu/2)<A b,(I-G_tau(A)) A b>.

Each fixed slot is time-integrable, yet the signed finer-scale aggregate can remain unpaid. This locates the unresolved mechanism in the sum of the increasingly short heat scales of the *same* actual solution. It does not give an all-data upper bound, nor is moving the cut to shorter scales an automatic estimate. A stronger sufficient bound is int sum_(k<J)[g_k]_+ finite, but its necessity is not proved. Changing the anchor changes labels, not the total (1) or the criterion. None of the terms is a time-monotone energy on its own.

## 4. NS49-T3: Positive heat energy cannot encode the signed residual

Use the actual finite Fourier initial datum on the normalized 3-torus with b_hat(k1)=a1, b_hat(k2)=a2, b_hat(k3)=i a3, conjugate negative partners, and other coefficients zero:

    k1=(1,0,1),    a1=(1,0,-1)
    k2=(0,1,1),    a2=(1,0,0)
    k3=(-1,-1,-2), a3=(2,0,-1).

All k_j dot a_j=0, k1+k2+k3=0, all vertical frequencies are nonzero, all squared radii exceed 1. Thus b is real, solenoidal, mean-zero, and b=Q_1(I-P_0)b. The exact Fourier rule
F_hat(k)=-i P_k sum_(p+q=k)(b_hat(p) dot q)b_hat(q)
gives the real energy transfers at the positive k1,k2,k3 as -4,3,1 respectively (see exact verifier); the negative partners have the same transfers. The Leray projection drops out of each dot product with b_hat(k). Consequently

    ||b||²=16,    V_b=384,    M(b)=8,    M(-b)=-8.

At nu=1/64 the initial NS48 positive residuals are 5 and 0, respectively. Both data generate actual short-time smooth solutions by the same local theory used in NS42. All positive Laplacian spectral data of b and -b, even the complete dyadic v_k and SCME-type quadratic turn slots, coincide at the initial time; their signed source differs. This is not a claim of identical future histories, unbounded growth or singularity. It shows that even full instantaneous spectral energy alone cannot recover the signed residual. Any adapted observer must retain relevant source correlations, as in URC's source-fibre test, rather than simply add nonnegative energy readings.

### Finite AEG recognition repair for this paired control
On the **declared two-case observation space** R², use the orthonormal visible/hidden basis e=(1,1)/sqrt(2), f=(1,-1)/sqrt(2). All equal quadratic-energy readings are scalar operators in the case basis. The signed stretching response S=diag(8,-8) maps e to 8f. For P=|e><e|, the missing-response Gram of [AEG-1](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md) is P S (I-P) S P=64P. Therefore one additional common linear direction is necessary and sufficient for **this** two-case source reading. Repeating the old energy-only reading never supplies it. This is a finite diagnostic carrier built from actual initial data, not a claimed Hilbert representation of the whole nonlinear PDE or a universal memory lower bound.

## 5. Remaining gate and evidence

NS42's actual concentration obstruction already rules out an energy-only time allowance for the NS48 residual across changing smooth data. Equation (7) additionally shows that at any fixed heat scale the obstruction must occur in the UV aggregate, not a paid coarse channel. For a complete-profile theorem one still needs a signed source-specific bound on U_J along a single solution (or an admissible singularity construction); SCME/SIMP positive spectral preservation does not furnish this. No RH or YM consequence follows from the fluid identity.

The exact certificate checks the dyadic telescoping algebra at rational heat multipliers, full signed vs rectified ledger, and the actual trigonometric datum by integer complex convolution. It does not solve time evolution or verify the analytic PDE estimates by sampling. Source pins: NS48 and NS42 on Publications main at ba6a2bb8ac083f33fbbc3331863f3b0feef70f41; SCME #424 at 2b8fd32f417e64a03b298e93530c9a252029964c; SIMP #425 at 11fefaedd5ac0e5b9eb39cc75d86d8528d3a28f2 (distinct positive/signed observer scopes); [URC-4/6](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5c68d0486a47deceb52abfe1d1ad64af63433788/calculus/00-recognition-residue/UNIVERSAL_RECOGNITION_CALCULUS.md). Frozen sources unchanged.
