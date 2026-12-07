# QG-H50 — A uniform finite-link gap for local full-SPD metric tensors

8 December 2026. H49 used independent link heat to close a volume-uniform matter gap for constant diagonal spatial metrics. H38's general off-diagonal electric form is still a product heat **over vertices**: each vertex owns its three outgoing links, and all electric cross terms stay inside that three-link block. Its rooted magnetic Gram potential is a bounded smooth interaction of at most four neighboring vertex blocks. An explicit coarse heat-kernel bound for the three-link block and YM82's local oscillation contraction therefore give a conservative positive spectral gap **uniform over finite lattice volume and uniformly elliptic local SPD coefficients** at fixed spacing and sufficiently small plaquette coupling. The resulting fixed-spacing SU(2) matter theorem does not prove a coupled quantum-gravity gap or continuum Yang–Mills mass gap.

## 1. H50-T1: vertex-block carrier and local interaction budget

Take H38's periodic cubic SU(2) graph with side \(L\ge4\), original untruncated link Hilbert space \(\mathcal K=L^2(SU(2)^E)\), and a possibly vertex-dependent real symmetric coefficient \(C(v)\) satisfying the **uniform** bounds

\[
 0<mI\preceq C(v)\preceq MI<\infty,
 \qquad \rho=M/m,\qquad\theta\ge0.
                                                        \tag{H50.1}
\]

Assign the three outgoing links \((v,1),(v,2),(v,3)\) to one vertex block \(G_v=SU(2)^3\). H38's electric form is exactly the sum of independent block generators

\[
 L_C=\sum_v L_{C(v)}^{(v)},\qquad
 L_{C(v)}^{(v)}=\sum_{a=1}^3\sum_{i,j=1}^3
 C_{ij}(v)E_{v,i}^aE_{v,j}^a,
 \quad L_{C(v)}^{(v)}\succeq m L_0^{(v)},
 \quad L_0^{(v)}=\sum_iL_{v,i}.
                                                        \tag{H50.2}
\]

Different vertex blocks act on disjoint link variables and commute. Positivity follows by diagonalizing \(C(v)\) in the spatial index for each color \(a\); this is a real sum-of-squares diffusion, uniformly elliptic on the compact connected group \(G_v\). It preserves Haar and has a smooth positive symmetric heat kernel. Internal vertex gauge transformations commute with the full H38 operator, while individual right link translations commute with each free block generator.

Group H38's rooted magnetic potential by its anchor vertex:

\[
 F_v(U)=\theta\sum_{m,n,a}C_{mn}(v)b_{v,m}^a(U)b_{v,n}^a(U),
 \qquad V_C=\sum_vF_v.
                                                        \tag{H50.3}
\]

Each rooted elementary plaquette at \(v\) uses only outgoing-link blocks at \(v\) and two of \(v+e_1,v+e_2,v+e_3\). Consequently \(F_v\) depends on **at most four** blocks, and a given block at \(x\) appears only in \(F_x,F_{x-e_1},F_{x-e_2},F_{x-e_3}\). Since \(\sum_m|b_{v,m}|^2\le3\),

\[
 0\le F_v\le3\theta M,\qquad
 \omega_v:=\tfrac12\operatorname{osc}(F_v/m)
      \le\frac32\theta\rho,qquad
 s:=\max_x\sum_{v:x\in\operatorname{supp}F_v}\omega_v
      \le6\theta\rho.
                                                        \tag{H50.4}
\]

The support/incidence bounds do not depend on \(L\) or on how \(C(v)\)'s eigenvectors rotate from vertex to vertex. After a harmless scalar shift, \(A_C/m\) is a product vertex-block diffusion minus bounded centered four-block interactions, exactly the carrier needed for YM82's weighted oscillation comparison.

## 2. H50-T2: explicit uniform coarse heat minorization

Divide each block generator by \(m\), so \(\widetilde L_v=L_{C(v)}^{(v)}/m\succeq L_0^{(v)}\). The free block gap above its Haar constant is at least \(3/4\). The operator is invariant under independent **right** translations on the three links; hence its symmetric heat-kernel diagonal is constant and equals \(\operatorname{Tr}e^{-\widetilde L_v}\). By the min–max principle,

\[
 k_1^{(v)}(x,x)=\operatorname{Tr}e^{-\widetilde L_v}
 \le\operatorname{Tr}e^{-L_0^{(v)}}
 =\left[\sum_{n\ge0}(n+1)^2e^{-n(n+2)/4}\right]^3
 \le\left(\frac{1+q}{(1-q)^3}\right)^3<45^3,
 \quad q=e^{-1/2}<2/3.                           \tag{H50.5}
\]

For \(u\ge1\), split the heat kernel into half-time, middle-time and half-time factors. Cauchy–Schwarz, the diagonal bound, and the free gap give

\[
 |k_u^{(v)}(x,y)-1|
 \le(45^3-1)e^{-3(u-1)/4}.
                                                        \tag{H50.6}
\]

At \(u\ge21\), the right side is below \(1/20\) (indeed \((45^3-1)e^{-15}<1/20\)). Thus **for every** admissible \(C(v)\), block and graph volume,

\[
 \frac{19}{20}\le k_u^{(v)}(x,y)\le\frac{21}{20}
 \quad(u\ge21),\qquad
 \epsilon=\frac45\le\left(\frac{19}{21}\right)^2.
                                                        \tag{H50.7}
\]

This all-representation-content estimate uses no spin truncation. It gives the same lower overlap for two endpoint-conditioned normalized block bridges with any common nonnegative future weight as YM82/YM53. The large time 21 is deliberately conservative to make the full-SPD free heat bound uniform in \(C(v)\).

## 3. H50-T3: block contraction, refinement and uniform gap

In the scaled time take \(0<h\le1\), \(r=\lceil21/h\rceil\), \(\ell=Jr\), and use the same centered hyperedge half-oscillations as YM82 T1. Endpoint disagreement costs at most \(r/\epsilon+4hsk^2\) for a block of \(k\) rows; one changed exterior vertex block at one row has the corresponding shared-hyperedge cost. Four-block support and four incidences per block give exactly YM82's weighted row-sum estimate

\[
 \alpha_{\rm block}\le\frac{2r}{\epsilon\ell}+20sh\ell
 \le\frac{2}{\epsilon J}+20s(22)J.
                                                        \tag{H50.8}
\]

With \(J=5\), put \(\bar\alpha=1/2+2200s\). If \(s<1/4400\), then \(\bar\alpha<1\), and \(R=(1+\bar\alpha^{-1})/2>1\) obeys \(R\bar\alpha=(1+\bar\alpha)/2<1\). YM82's temporal weight gives a vacuum-complement rate \((\log R)/110\) in scaled time. The explicit sufficient condition \(\theta\rho<1/26400\) from (H50.4) implies the strict gate. Using \(s_*=6\theta\rho\) instead of the possibly smaller exact \(s\) gives the conservative formula

\[
 \boxed{K_C\succeq
 m\frac1{110}
 \log\!\left[\frac{1+(\frac12+13200\theta\rho)^{-1}}2\right]
 (I-P_C)>0
 \quad\text{if }0\le\theta\rho<1/26400.}
                                                        \tag{H50.9}
\]

The inequality holds on the full link Hilbert space and after restriction to the gauge-invariant subspace. Its constant depends only on \(m,M,\theta\), never on \(L\) or the vertex profile \(C(v)\).

For clarity, the YM82 proof's remaining continuum-time gates also hold in this block carrier. Each \(F_v\) is smooth on the finite product group. For the centered sum \(B\), its carré-du-champ \(\Gamma_{\widetilde L}B\) is bounded at each fixed graph, even with the off-diagonal block coefficients. The form commutator and spectral-calculus argument of YM82-T2 (equation (18)) gives \(\|[e^{-u\widetilde L},M_B]\|\le C_{L,C,\theta}\sqrt u\). YM82's ordered insertion packets therefore converge in operator norm at each fixed graph; the prefactor need not be volume-uniform. The positive block heat kernels and bounded tilts yield a unique positive vacuum. Centered bounded full-row readouts are dense in its complement; the even-moment and \(X^*X/XX^*\) transfer carry the block rate to **all** complementary sources, not only one Wilson-loop correlation. Restoring time scale \(m\) gives (H50.9). These steps are essential: a local correlation decay alone would not establish the claimed spectral gap.

## 4. Consequences and boundary

H49 retains a wider explicit window for constant diagonal metrics because it uses one-link blocks and the exact orientation weights. H50 covers non-diagonal and vertex-dependent full SPD coefficients with uniform ellipticity in a smaller window. In particular, any spatial metric sample of H37 with eigenvalues giving \(mI\preceq C(v)\preceq MI\) feeds this **selected** finite-link operator's uniform matter gap when \(\theta M/m<1/26400\); the ideal information-channel and rod assumptions of H37 are unchanged.

This is still a finite-spacing strong-coupling-style criterion. It does not survive automatically on the physical YM76 weak-coupling continuum trajectory, derive local metric kinetic evolution, bound the joint quantum shape gap, represent gravitational constraints or identify a physical stress-energy law. The scalar matter vacuum shape force remains counterterm-dependent by H46. No representation cutoff or finite-matrix extrapolation is used in the analytic gap proof.

- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): full SPD electric cross terms and rooted magnetic Gram potential.
- [H49](../native-diagonal-anisotropic-ym-uniform-gap/THEOREM.md): stronger diagonal-specific volume-uniform window.
- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): weighted block contraction, nonlinear norm refinement and all-source spectral extraction.
- [YM53](../yang-mills-certified-benchmark/YM53_ANISOTROPIC_INTERACTING_GAP.md): compact SU(2) heat/bridge and admissible-support template.
- [H37](../native-observed-metric-ym-coefficients/THEOREM.md): ideal local spatial metric coefficient input.

Review the right-translation heat symmetry for cross electric terms, trace/min–max kernel bound, four-block incidence of rooted plaquettes, oscillation factor six, scaled block time 21, factor 2200 in \(\bar\alpha\), and all-source spectral transfer. The finite arithmetic tests check these constants and supports, not the untruncated spectral theorem.
