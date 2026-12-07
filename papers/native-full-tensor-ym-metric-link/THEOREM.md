# QG-H38 — A full spatial metric tensor on untruncated SU(2) links

8 December 2026. H37 identified the full classical electric/magnetic coefficient tensor C=q/sqrt(det q), but H36's orientation-by-orientation plaquette traces did not implement off-diagonal magnetic contractions. This packet selects a concrete finite-graph **gauge-invariant positive form** for all entries of a symmetric positive C. At C=I it reduces, up to a scalar energy shift, to YM82's pure-quadratic plaquette Hamiltonian with its fixed-spacing volume-uniform gap. General metric coefficients define self-adjoint compact-resolvent Hamiltonians; a coupled volume-uniform gap away from the isotropic point is not proved.

## 1. H38-T1: electric and magnetic cross terms

Take YM82's periodic cubic SU(2) graph of side L>=4. At each vertex v, denote its three **outgoing** links by (v,i). Their self-adjoint left electric generators E_{v,i}^a, a=1,2,3, have Casimir sum_a(E_{v,i}^a)^2=L_{v,i}=-Delta_{v,i} in YM82's spin-half normalization. The right endpoint gauge action commutes with these left generators. Let C(v) be a selected real symmetric positive 3-by-3 matrix with eigenvalues in [c_-,c_+] for some 0<c_-<=c_+<infinity. A rod-frame metric may supply C(v)=q(v)/sqrt(det q(v)) from H37 at selected vertices.

On the common electric first-order form domain define

\[
 \mathfrak e_C[\psi]
 =\sum_{v,a,i,j}C_{ij}(v)
     \langle E_{v,i}^a\psi,E_{v,j}^a\psi\rangle.
                                                        \tag{H38.1}
\]

For each v, orient the three elementary plaquette holonomies based at v in planes (23),(31),(12), labelled m=1,2,3, and write U_{v,m}. Set the Hermitian traceless flux matrix and its real Pauli components to

\[
 B_{v,m}=\frac{U_{v,m}-U_{v,m}^\dagger}{2i}
          =\sum_a b_{v,m}^a\sigma_a,
 \quad |b_{v,m}|^2
       =\tfrac12\operatorname{Tr}(B_{v,m}^2)
       =1-W_{v,m}^2\le1.                         \tag{H38.2}
\]

For a selected theta>=0, use the nonnegative multiplication potential

\[
 V_C(U)=\theta\sum_{v,m,n}C_{mn}(v)
       \sum_a b_{v,m}^a(U)b_{v,n}^a(U)
 =\frac\theta2\sum_{v,m,n}C_{mn}(v)
       \operatorname{Tr}(B_{v,m}B_{v,n}).       \tag{H38.3}
\]

The off-diagonal m≠n terms are the missing local cross-orientation magnetic contractions. Rooting the three loops at the same vertex makes the color inner product well defined; no unrelated plaquette matrices are multiplied without a common gauge frame. C positive and the b vectors real imply

\[
 c_-L_E\preceq\mathfrak e_C\preceq c_+L_E,
 \quad0\le V_C\le3\theta c_+|\Lambda|I.
                                                        \tag{H38.4}
\]

Here the first inequalities are quadratic-form comparisons and |Lambda| is the vertex count. Both terms are invariant under every local internal SU(2) gauge transformation: the outgoing electric color triples and the rooted B matrices rotate by the same adjoint action at v, while right-endpoint transformations leave the left electric generators alone. C is an external spatial tensor, not a color matrix.

Define A_C by the closed form e_C+<psi,V_C psi> and K_C=A_C−E_0(C)I. Positivity and (H38.4) give a uniformly elliptic second-order operator plus bounded real multiplication on the compact finite-link manifold, with the electric form domain H¹ and compact resolvent. Its heat semigroup is positivity improving, so the normalized ground h_C is unique, strictly positive and internally gauge invariant. K_C is nonnegative. All claims here concern each **finite** graph with the original untruncated link L² space.

## 2. H38-T2: exact YM82 pure-quadratic base

At the unit flat metric C(v)=I, the cross electric terms disappear and each plaquette appears once in (H38.3):

\[
 A_I=L_E+\theta\sum_p(1-W_p^2)
    =\bigl[L_E-\theta\sum_p W_p^2\bigr]
       +\theta|\mathcal P|I.                 \tag{H38.5}
\]

The scalar shift cancels in K_I. This is exactly YM82's homogeneous Phi_p(w)=theta w² operator, not merely a finite-matrix approximation. Its oscillation half-width is a_p=theta/2 and the four-plaquette link influence is s=2theta. Therefore for 0<=theta<1/4000, YM82 supplies

\[
 \operatorname{gap}K_I\ge\gamma(\theta)
 :=\frac1{50}\log\left[\frac{1+\bigl(\frac12+2000\theta\bigr)^{-1}}2\right]>0
                                                        \tag{H38.6}
\]

uniformly over finite lattice volumes, on full and gauge-invariant link Hilbert spaces at fixed spacing. The same inequality is not inferred for arbitrary non-diagonal C(v), even though the operator exists and remains internally gauge invariant.

## 3. H38-T3: finite-volume metric-path stability

For a real-analytic finite-vertex path C_t of positive matrices with C_0=I, the electric forms have common H¹ domain and locally uniform ellipticity; the bounded magnetic potentials also depend analytically on t. Standard analytic-form perturbation gives a simple isolated ground branch and a positive first gap for sufficiently small |t| **at each fixed finite lattice**. This does not provide an L-independent radius. Likewise a two-level register comparing C_0 and C_t with a separately selected positive transition rate Omega has a unique product ground and gap min(gap K_I,2 Omega) at t=0; its finite-volume gap persists for small |t|. Whether its ground entangles depends on the actual vacuum tangent and is not asserted for every metric path.

## 4. H38-T4: a nonzero quadratic-vacuum metric response

Choose the same non-isometric flat torus pair q_0=I and q_t=diag(e^{2t},e^{-2t},1) as H36. Then C_t=diag(e^{2t},e^{-2t},1), so H38's cross terms vanish on this path and its diagonal plaquette potential has weights e^{2t},e^{-2t},1 on the (23),(31),(12) orientations respectively. Put Y_p=W_p²−1/4 and D_Y=sum_{P13}Y_p−sum_{P23}Y_p. YM82's fixed-volume analytic vacuum expansion at the pure-quadratic base is

\[
 h_{I,\theta}=1+\frac\theta8\sum_pY_p+O_\Lambda(\theta^2).
                                                        \tag{H38.7}
\]

Every Y_p has free electric eigenvalue 8, with contribution 2 from each of its four links. As in H36, direction exchange makes the derivative of the ground energy zero. The electric coefficient derivative acting on (H38.7) contributes theta D_Y, and differentiating the magnetic weights contributes 2 theta D_Y. Therefore

\[
 \boxed{\left.\frac d{dt}K_{C_t}h_{I,\theta}\right|_{t=0}
     =3\theta D_Y+O_\Lambda(\theta^2)\ne0}
 \quad\text{for sufficiently small }\theta>0
 \text{ at each fixed }\Lambda.                    \tag{H38.8}
\]

Distinct plaquette Y functions are Haar-orthogonal and each has norm squared 1/16, by YM82. Thus ||D_Y||²=L³/8, so the leading vector is nonzero and orthogonal to the isotropic vacuum after the ground-energy shift. For the two-label comparison

\[
 \mathsf H(t)=K_I\otimes|0\rangle\langle0|
           +K_{C_t}\otimes|1\rangle\langle1|
           +\Omega I\otimes(I-\sigma_x),\quad\Omega>0,
                                                        \tag{H38.9}
\]

the simple ground and positive gap persist for sufficiently small t at each finite lattice. The same two-branch resolvent calculation as in H36 now gives

\[
 S_L^{gs}(t)=\frac{t^2}{2}
 \left\|(K_I+2\Omega)^{-1}\dot K_I h_{I,\theta}\right\|^2
 +o_{\Lambda,\theta}(t^2)>0,                         \tag{H38.10}
\]

and the ordered, fixed-volume mixed susceptibility is

\[
 \boxed{\lim_{\theta\downarrow0}\lim_{t\to0}
   \frac{S_L^{gs}(t;\theta)}{t^2\theta^2}
   =\frac{9L^3}{16(8+2\Omega)^2}.}                  \tag{H38.11}
\]

At theta=0 the Haar vacuum is shared by all C_t and the register ground stays product. Equations (H38.8)–(H38.11) use the diagonal path inside the full-tensor family; they do **not** prove that every off-diagonal metric tangent entangles, nor a uniform-in-volume entanglement rate at fixed nonzero theta and t.

## 5. H38-T5: an explicit finite-volume sector gap window

Suppose every vertex coefficient satisfies (1−epsilon)I≼C(v)≼(1+epsilon)I with 0<=epsilon<1. The positive electric form and magnetic Gram potential obey term by term

\[
 (1-\epsilon)A_I\preceq A_C\preceq(1+\epsilon)A_I
 \quad\text{as quadratic forms}.                    \tag{H38.12}
\]

Let E_0(I) be the unshifted isotropic ground energy. The min–max principle and (H38.6) give

\[
 \operatorname{gap}K_C\ge
   (1-\epsilon)\gamma(\theta)-2\epsilon E_0(I).
                                                        \tag{H38.13}
\]

The normalized Haar constant is a trial state with zero electric energy and mean W_p²=1/4, so E_0(I)≤3 theta |P|/4. Hence a completely explicit, although volume-dependent, sufficient bound is

\[
 \boxed{\operatorname{gap}K_C\ge
  (1-\epsilon)\gamma(\theta)
      -\frac32\epsilon\theta|\mathcal P|>0
 \quad\text{if }\epsilon<
  \frac{\gamma(\theta)}{\gamma(\theta)+3\theta|\mathcal P|/2}.}
                                                        \tag{H38.14}
\]

This estimate holds also in the gauge-invariant subspace by the same form order, using the full-space isotropic gap as a lower input and the gauge-invariant Haar trial. For the diagonal q_t path, epsilon=e^{2|t|}−1 gives a concrete small-|t| window at each fixed L. The term proportional to |P| reflects the crudeness of comparing **unshifted** extensive energies; its growth does not prove that the true anisotropic gap closes at fixed t. A volume-uniform off-isotropic bound requires a sharper local or ground-state comparison.

**Later extension (H49).** The [weighted-link proof](../native-diagonal-anisotropic-ym-uniform-gap/THEOREM.md) supplies such a volume-uniform bound for constant **diagonal** C at small effective plaquette coupling, without using (H38.14). At the H49 stage the general off-diagonal/full-SPD case remained open.

**Further extension (H50).** The [vertex-block proof](../native-full-spd-local-ym-uniform-gap/THEOREM.md) gives a more conservative volume-uniform matter gap even for vertex-dependent full-SPD \(C(v)\) under uniform ellipticity and sufficiently small \(\theta M/m\). The coupled metric sector and continuum remain open.

There is one exact uniform off-isotropic control at **zero plaquette strength**. For theta=0, all C(v) share the constant Haar vacuum. The product-link free Casimir has first full-space gap 3/4, and (H38.4) yields

\[
 \boxed{\operatorname{gap}K_C\ge\tfrac34 c_-}
 \quad(\theta=0),                                  \tag{H38.15}
\]

uniformly in lattice volume, also as a lower bound after gauge-invariant restriction. Thus the metric cross-electric form itself is compatible with a uniform gap; extending that conclusion to nonzero local plaquette interaction remains the specific open step.

The later H49 extension resolves that step for the constant diagonal subfamily only.

## 6. Scope and next gate

This is a full-tensor, internally gauge-invariant finite-link *model choice*. The flux B uses sin of the SU(2) plaquette angle, not the unbounded Lie-algebra logarithm; near identity it has the desired small-curvature behavior, but the nonlinear potential is specifically 1-W² on the diagonal. H38 changes H36's pure-linear base to YM82's pure-quadratic base and derives its own metric-response coefficient. Gauge-covariant rooting removes an internal color-frame ambiguity; it does not produce a spatial diffeomorphism generator, canonical metric momentum, lapse, Hamiltonian constraint, Einstein equation or continuum YM mass gap. A uniform anisotropic gap and a justified matter–geometry backreaction remain open.

The H38 statement above is historical: H49 later closes the constant diagonal small-coupling matter-gap subcase, and H50 closes a uniformly elliptic full-SPD local-metric matter-gap subcase in a smaller window. Physically derived backreaction, joint geometry dynamics and continuum remain open.

- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): exact untruncated-link pure-quadratic gap region and normalization.
- [H37](../native-observed-metric-ym-coefficients/THEOREM.md): ideal metric-to-C inverse and classical Hodge duality.
- [H36](../native-ym-anisotropic-metric-response/THEOREM.md): earlier diagonal pure-linear response and fixed-volume entanglement.
- [H24](../native-relational-rod-observables/THEOREM.md): selected classical rod-frame qualification.

Review the left-electric gauge transformation convention, common plaquette root, positive Gram contraction, Casimir normalization, scalar shift in (H38.5), spin-one Y_p electric eigenvalue, factor one-half in the two-geometry entropy, and fixed-volume nature of off-identity gap stability. The construction is not a claim of new continuum Yang–Mills or quantum gravity.
