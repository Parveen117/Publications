# Shift commutator, typed variation and finite sample reconstruction

9 December 2026. Companion development to [N1–N6](THEOREM.md) and the [typed EMK carrier V1–V4](../emk-typed-vector-factor-calculus/THEOREM.md). Those theorems and their certificates are unchanged. The results below are exact statements about a declared finite sample carrier; they do not identify a physical curvature, a Nyquist detector or an Onsager reciprocity law.

## 1. A signal-sensitive replacement and its exact meaning

Use the same `n >= 2`, `z in C^n`, `P = diag(z)`, `S e_k = e_(k+1 mod n)`, `M = PS` and Frobenius norm as N3. For `z != 0` set

    V_n(z) = ||[M,S]||_F^2 / ||M||_F^2.                  (S1)

**Theorem S1 (shift identity and sharp spectral bounds).** With cyclic subscripts,

    V_n(z) = sum_k |z_(k+1) - z_k|^2 / sum_k |z_k|^2
           = 2 - 2 Re C_1/E,
    E = sum_k |z_k|^2,  C_l = sum_k conjugate(z_k) z_(k+l).

If `hat z_m = n^(-1/2) sum_k z_k exp(-2 pi i mk/n)`, then

    V_n(z) = sum_m 4 sin^2(pi m/n) |hat z_m|^2 / sum_m |hat z_m|^2.  (S2)

Consequently `0 <= V_n <= 4`, with sharp upper bound `4` when `n` is even and `4 cos^2(pi/(2n))` when `n` is odd. `V_n = 0` exactly for nonzero constant vectors. For `z=0`, the ratio is **undefined**, even if a regularized engineering score is assigned a value.

Proof. `SPS^(-1)` is the diagonal matrix with entries `z_(k-1)`, and `[PS,S]=(P-SPS^(-1))S^2`. Right multiplication by the unitary `S^2` preserves Frobenius norm and `||PS||_F^2=E`, giving the first identity. Expanding edge squares gives the correlation formula. The cyclic shift is diagonal in the unitary DFT basis and `|(exp(2 pi i m/n)-1)|^2=4 sin^2(pi m/n)`; Parseval proves (S2), including the sharp extrema and kernel. This is the standard cycle-graph Laplacian Rayleigh quotient, expressed in the existing `M=PS` typing. It is not a newly discovered spectral law.

At `n=4`, constant `(1,1,1,1)`, alternating `(1,-1,1,-1)` and localized `(1,0,0,0)` give respectively `V_4=0,4,2`. Their old N3 squared commutator is `2` in all three cases. Thus (S1) resolves a concrete *sample variation* blindness of N3, not an aliasing or physical-curvature blindness.

The score is unchanged by a common nonzero complex scale, a cyclic translation, and conjugation or reversal of the sample order. Relative phase can matter: `(1,1,0,0)` gives `1`, while `(1,-1,0,0)` gives `3`, although both have the same sample intensities. This is a normalized, order-sensitive measurement; it does not recover absolute amplitude, global phase or a full vector.

## 2. Frames, transport and the EMK type boundary

On the operator carrier `C^n`, a *simultaneous* unitary reframe `M'=G M G^(-1)`, `S'=G S G^(-1)` leaves (S1) unchanged. For arbitrary invertible `G`, transport a positive Hermitian metric as `H'=G^(-*) H G^(-1)` and use `||A||_(HS,H)^2=tr(H^(-1) A* H A)` for endomorphisms: cyclicity of trace proves the same invariance. This operator conjugation must carry the diagonal sample subalgebra too. An arbitrary mixing of sample coordinates does not keep `P' = diag(Gz)` in the originally fixed `S` representation.

For an explicitly *typed* extension on the cyclic sample graph, take vertex fibers `W_k`, positive metrics `H_k`, states `z_k in W_k` and declared edge maps `U_k:W_k -> W_(k+1)`. Define, for nonzero denominator,

    V_(U,H)(z) = [sum_k ||z_(k+1) - U_k z_k||_(H_(k+1))^2]
                 / [sum_k ||z_k||_(H_k)^2].           (S3)

Under independent invertible vertex frames `G_k`, take `z'_k=G_k z_k`, `U'_k=G_(k+1) U_k G_k^(-1)` and `H'_k=G_k^(-*) H_k G_k^(-1)`. Each target-fiber residual and norm has the same value before and after the change, proving **Theorem S2 (typed covariance)**. The scalar common-metric choice `U_k=1` reduces to (S1). A local rephase of the samples while incorrectly *holding* `U_k=1` changes the observable: `z=(1,1,1,1)` has score zero, whereas the local signs `(1,-1,1,-1)` have bare score four. Transporting `U'_k=-1` retains score zero. The edge maps and metrics are supplied data, not inferred from `z` or from a physical EMK connection.

The distinction from the companion paper is exact: its triangle `F_012=U_02-U_12 U_01` compares two paths with a declared comparison edge and 2-simplex. A bare sample cycle supplies neither such a filled 2-simplex nor an independent comparison map; even when `n=3` its graph-theoretic triangle alone does not declare the R7 face data. Even a trivial loop product does not imply zero (S3): take four constant unit samples with `U_k=-1`; their holonomy is `1` while (S3) is `4`. Neither (S1) nor (S3) is automatically the R7 curvature tensor.

**Restricted zero specialization, not a full lambda construction.** A possible typed input packet records `(W_k,H_k,U_k,z_k)` together with any separately admitted ordered hierarchy, winding, memory and operator/compass channels. Its reading is (S3), with the remaining channels retained in the *full packet*, rather than equated to a number. On the restricted domain `W_k=C`, `H_k=1`, `U_k=1` and nonzero `z`, let `pi_0` forget those extra channels and retain the indexed scalar samples. Then the explicit compatibility equation is `pi_0(reading_packet) = V_n(pi_0(packet))`, by (S1) and (S3). This equation proves only the declared scalar specialization; it does not construct a general lambda/compass operator carrier, its hierarchy maps, or an admissible cut. Such a native lift and a physical zero-reading remain open obligations.

## 3. Phase, complementary measurements and a reconstruction gate

The signed normalized first-lag reading `I_1=Im(C_1)/E` complements the real part fixed by (S1). For `z_+=(1,i,-1,-i)` and `z_-=(1,-i,-1,i)`, both have `V_4=2` and unit intensities, yet `I_1=+1` and `-1`. A global phase remains invisible to every `C_l`. The full complex lag family is still incomplete: cyclic autocorrelations determine only `|hat z_m|^2`, since

    C_l = sum_m |hat z_m|^2 exp(2 pi i ml/n).           (S4)

In fact `x=(1,i,2,0)` and `y=(1,0,2,-i)` have **all** the same cyclic correlations `(C_0,C_1,C_2,C_3)=(6,-i,4,i)`, but are not global-phase multiples or cyclic translations of each other. Their indexed intensities already differ. Thus adding signed current or even every aggregate lag does not make the sample observer separating.

**Theorem S3 (a sufficient finite reconstruction packet).** Suppose the indexed intensities `a_k=|z_k|^2` and both indexed edge quadratures are measured:

    d_k^0 = |z_(k+1)-z_k|^2,
    d_k^(pi/2) = |z_(k+1)-i z_k|^2.

Then the indexed complex edge coherence is determined exactly by polarization:

    g_k = conjugate(z_k) z_(k+1)
        = [a_k+a_(k+1)-d_k^0]/2
          + i [a_k+a_(k+1)-d_k^(pi/2)]/2.           (S5)

If the graph induced by the nonzero samples using these measured edges is connected, the packet determines `z` up to **one** common phase. Select a root with positive-real amplitude `sqrt(a_r)` and propagate along a spanning tree: for an oriented measured edge from known parent `p` to child `j`, set `z_j=g_(p,j)/conjugate(z_p)` (or use the conjugated reverse-edge coherence). Remaining cycle coherences check consistency. Conversely, when this support graph is disconnected, independently rotating its components preserves all these measurements. For instance, `(1,0,1,0)` and `(1,0,i,0)` have identical intensities and adjacent quadratures. Adding measured coherences from one nonzero reference to every nonzero component repairs this finite phase ambiguity. This theorem assumes coherent calibrated measurements of both quadratures and exact indexed readings; it never reconstructs an unrestricted continuum signal.

Finite polarization and graph phase propagation are standard discrete mathematics. The repository-specific work is the explicit source/target typing, a complete separating packet criterion and its gates next to N3 and V1–V4; there is no priority claim for phase retrieval itself.

## 4. Sampling refinement and the aliasing no-go

Let `f:[0,T]->C` be nonzero, continuously differentiable and periodic (`f(0)=f(T)`); sample `z_k=f(kT/n)` and put `h=T/n`. **Theorem S4 (refinement).**

    V_n(z) -> 0,
    V_n(z)/h^2 -> [integral_0^T |f'(t)|^2 dt]
                     / [integral_0^T |f(t)|^2 dt].  (S6)

Proof. On each sample interval `[kh,(k+1)h]`, including the final interval ending at `T`, the forward difference quotient converges uniformly to `f'(kh)` because `f'` is uniformly continuous on `[0,T]`; `f(T)=f(0)` identifies the last sampled endpoint. Numerator and denominator Riemann averages converge to their displayed integrals; the latter is positive. In particular a fixed-frequency tone `f(t)=exp(2 pi i mt/T)` has exact finite `V_n=4 sin^2(pi m/n)` and the rescaled limit `(2 pi m/T)^2`. A graph with a physical nonuniform sampling schedule or an untransported boundary requires its own discretization. For `f(t)=t/T` on `[0,T)`, the cyclic score is exactly `6/(2n-1)` for `n>=2`; its `h^(-2)` rescaling diverges because of the artificial wrap edge. Neither (S6) nor a threshold applied to raw `V_n` is a general refinement law without the stated model and boundary.

The exact finite refinement fixture uses `T=1` and `f(t)=t^2(1-t)^2`: direct polynomial integration gives `integral f^2=1/630` and `integral (f')^2=2/105`, hence the written limit is `12`. The certificate records its rational values at `n=4,8,16`; those three checks alone are not a proof of convergence.

**Theorem S5 (sample-only alias no-go).** On the `n` uniform times `kT/n`, the two distinct continuous signals `f_0(t)=1` and `f_n(t)=exp(2 pi i n t/T)` produce the same *entire* sample vector. Every observable calculated solely from these samples, including (S1), (S5) and every lag, has identical readings, although the continuum derivative-energy quotients are `0` and `(2 pi n/T)^2`. At resolution `2n`, the second tone becomes alternating (`V_(2n)=4`), but `f_(2n)` still aliases there. For finitely many uniform grids with common origin and counts `n_j`, a tone at any multiple of `lcm(n_j)` aliases the constant on all grids. Additional bandwidth, acquisition or signal-class evidence is indispensable; N1's finite-window no-go covers even arbitrary finite sample times for unrestricted bandlimited classes.

## 5. Conditional Onsager readout and admissible composition

The force/flux response `J=LX` in N2 belongs to a different carrier. If a *declared, calibrated* linear measurement `Q:V* -> C^n` is supplied, set `z=Q L X` and require `z!=0`. With `D=S-I`, (S1) becomes the quotient `||DQLX||^2/||QLX||^2`. Under `X'=GX`, `J'=G^(-T)J`, `L'=G^(-T)LG^(-1)` and `Q'=QG^T`, `z'=z`, so this **conditional** readout is frame consistent. It remains independent of the entropy statement `X^T L X=X^T L_s X` unless a constitutive or experimental relation is added.

An exact separation control uses `L_t=I+t[[0,1],[-1,0]]`, `X=(1,0)` and `Q(J_1,J_2)=(J_1,J_2,J_1,J_2)`. Entropy is `1` for every real `t`, but

    V_4(QL_t X) = 2(1+t)^2/(1+t^2),

giving `0,2,4` at `t=-1,0,1`. Neither the value nor a change of `V_4` tests Onsager–Casimir reciprocity. If a response map varies across observations, in a declared common force/flux trivialization the exact typed identity `J_(k+1)-J_k = L_(k+1)(X_(k+1)-X_k)+(L_(k+1)-L_k)X_k` (with `J_k=L_k X_k`) shows input and response variations mix. Differently framed observations must first be transported, and changing readout maps `Q_k` introduce additional terms. A physical bridge must declare how forces, fluxes, sampling, parity and reversal fields are measured.

For any partition of cycle vertices into arcs, its edge sum splits into internal edges **plus every crossing edge**. In the four-sample split `{0,1}|{2,3}`, `z=(1,1,-1,-1)` has zero internal edge energy but two crossing edges of energy `4` each, hence `V_4=8/4=2`. This sample-graph boundary bookkeeping is **not** the cross-factor commutator curvature memory in RKF12. A factorization is RKF12-admissible only at its independently specified complete hierarchy return, with ordered word, winding, memory and cross-factor ledger retained. A sample partition by itself supplies none of those gates.

## 6. Claim and evidence map

| Result | Proven scope | Exact certificate |
| --- | --- | --- |
| S1–S2 | Standard finite shift/Laplacian formulas and typed frame invariance with declared metrics/edges | Selected four-sample positive and negative controls, local phase reframe |
| S3 | Finite indexed phase recovery under measured coherent quadratures and connected nonzero support | Positive recovery and disconnected-support witness; aggregate-lag ambiguity |
| S4–S5 | Periodic `C^1` refinement; exact uniform-grid aliases and boundary counterexample | Rational finite refinement/alias fixtures, no numerical continuum-limit certification |
| Conditional response and seam ledger | Typed algebraic readout and required cycle crossing terms | `L_t` entropy/variation separation and seam countercontrol |
| Physical curvature, real Nyquist classification, Onsager–Casimir test, noise stability, admissible RKF cut from samples | No theorem or empirical evidence here | Open |

Reproduce the selected exact Gaussian-rational checks with `python3.12 papers/nyquist-onsager-matrix-audit/verify_variation.py --check`. This computational certificate checks examples; the general statements have the written proofs and hypotheses above. Source pins and the standard/native distinction are recorded in [SOURCE_MAP.md](SOURCE_MAP.md).
