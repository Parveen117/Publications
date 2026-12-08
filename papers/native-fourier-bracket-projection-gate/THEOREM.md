# QG-H64 — An exact cubic obstruction to the one-cosine ADM pullback

8 December 2026. H63 found the first nonzero local normal–normal *operator coefficient* on a one-cosine off-shell chart. A necessary stress test is whether pulling the exact ADM Hamiltonians onto that chart preserves the next bracket coefficient. It does not. The failure is an algebraic projection artifact with a computable coefficient, not a failure of H59's full classical algebra or a new physical anomaly theorem.

## 1. H64-T1: exact pullback and its symplectic form

Retain H63's marked unit \(T^3\), \(k=2\pi n\ne0\), \(\kappa_g>0\), \(\Lambda=0\), \(c=\cos(kx)\), and exact finite-\(\epsilon\) chart

\[
 q=\operatorname{diag}(A,B,B),\quad
 A=1+\epsilon u c,\quad B=1+\epsilon t c,\quad
 \pi^{ij}=\epsilon\operatorname{diag}(p c,r c,r c).
                                                               \tag{H64.1}
\]

For fixed nonzero \(\epsilon\), its pulled-back canonical one-form is \(\epsilon^2[(p/2)du+r\,dt]\). With the H59 canonical Poisson convention this gives

\[
 \{u,p\}_{\rm red}=\frac2{\epsilon^2},
 \qquad\{t,r\}_{\rm red}=\frac1{\epsilon^2}.
                                                               \tag{H64.2}
\]

No claim that this finite Fourier submanifold is preserved by the exact ADM flow is made.

The diagonal kinetic density, with \(P=\epsilon p c\), \(R=\epsilon r c\), is exactly

\[
 \mathcal H_K
 =\kappa_g\left[\frac{A^{3/2}}B P^2-4\sqrt A\,PR\right].
                                                               \tag{H64.3}
\]

The curvature density is H63.4. Its unit-lapse integral has the exact identity

\[
 \int\sqrt q R\,dx
    =\int\frac{(B')^2}{2\sqrt A B}\,dx.
                                                               \tag{H64.4}
\]

Let \(F=H[1]\) and \(G=H[c]\) be the *exact full ADM functionals evaluated on* (H64.1), not their lowest-order truncations. Our witness is the point

\[
 u=t=r=0,\qquad p\ne0.
                                                               \tag{H64.5}
\]

Here the metric is exactly flat and the momentum is \(\epsilon p c\) in its \(xx\) component only. This is intentionally off shell.

## 2. H64-T2: all exact derivatives at the witness

At (H64.5), periodicity and \(\langle c^3\rangle=0\) give

\[
 (\partial_uF,\partial_tF,\partial_pF,\partial_rF)
       =(0,0,\kappa_g\epsilon^2p,-2\kappa_g\epsilon^2p).
                                                               \tag{H64.6}
\]

The curvature part of \(G\) has \(\partial_tG=-\epsilon k^2/(2\kappa_g)\). The kinetic part contributes the quartic cosine average \(\langle c^4\rangle=3/8\), because differentiating \(A^{3/2}/B\) supplies \(3\epsilon c/2\) or \(-\epsilon c\). Thus

\[
 (\partial_uG,\partial_tG,\partial_pG,\partial_rG)
  =\left(\frac9{16}\kappa_g\epsilon^3p^2,\,
       -\frac{\epsilon k^2}{2\kappa_g}
             -\frac38\kappa_g\epsilon^3p^2,\,
       0,0\right).
                                                               \tag{H64.7}
\]

These formulas are **exact at the point**, with no omitted higher powers of \(\epsilon\). The unit-lapse curvature derivative vanishes by periodic integration; the cosine-smeared curvature derivative in (H64.7) is the H63 linear term.

Using (H64.2), the bracket of the restricted functions is therefore

\[
 \begin{split}
 \{F,G\}_{\rm red}
 &=\frac2{\epsilon^2}(F_uG_p-F_pG_u)
   +\frac1{\epsilon^2}(F_tG_r-F_rG_t)\\
 &=\boxed{-\epsilon k^2p-\frac{15}{8}\kappa_g^2\epsilon^3p^3}.
 \end{split}                                                    \tag{H64.8}
\]

The first term is exactly H63's nonzero leading witness. The cubic term is nonzero for \(p\ne0\) and is independent of \(k\); it comes from the projected kinetic–kinetic part.

## 3. H64-T3: full bracket and missing mode cancellation

H59's **full**, off-shell ADM functional bracket has no kinetic–kinetic remainder:

\[
 \{H[1],H[c]\}_{\rm full}
       =D[v],\quad v^x=q^{xx}c'.
                                                               \tag{H64.9}
\]

At (H64.5), \(q=I\), so \(v^x=c'\) and all connection terms vanish. Consequently

\[
 D[v]=2\epsilon p\int_0^1c c''dx
        =\boxed{-\epsilon k^2p}
                                                               \tag{H64.10}
\]

**exactly**, with no cubic term. Therefore \(\{F,G\}_{\rm red}\ne\{H[1],H[c]\}_{\rm full}|_{\rm chart}\) at order \(\epsilon^3\). Restricting before bracketing did not define a Poisson subalgebra.

The mechanism is explicit. Although \(\pi^{xx}\) has only \(c\), its kinetic density contains \(c^2=(1+\cos 2kx)/2\). Full functional derivatives with respect to the zero and double-frequency canonical metric/momentum modes cancel the \(\kappa_g^2\epsilon^3p^3\) contribution between the two orderings of the kinetic bracket. The one-cosine pullback has \(\langle c^3\rangle=0\) and projects those derivatives away, while retaining the complementary \(\langle c^4\rangle=3/8\) contraction. Restoring zero and \(2k\) mode variations supplies the missing cancellation *at this order*. Products at subsequent orders can generate further harmonics; this does not prove finite closure.

To see the missing amount directly, at the witness write \(P(x)=\epsilon p c(x)\). The full unit-lapse kinetic derivatives with respect to the three diagonal metric entries are \(\kappa_gP^2(3/2,-1/2,-1/2)\); the cosine-lapse momentum derivatives are \(2\kappa_gcP(1,-1,-1)\). Their contraction integrates to
\[
 5\kappa_g^2\int cP^3dx
   =5\kappa_g^2\epsilon^3p^3\langle c^4\rangle
   =\frac{15}{8}\kappa_g^2\epsilon^3p^3.
                                                               \tag{H64.11}
\]
The opposite full contraction is identical, hence they cancel. The cosine-only pullback eliminates this first contraction because its \(c^2\) metric derivative has zero projection onto \(c\), producing exactly (H64.8)'s extra negative term.

## 4. Consequence for quantization and native geometry

H63's Schwartz-domain commutator is an exact representation of the **first coefficient** for its selected perturbative lapse scaling. H64 shows why extrapolating that operator equality to a full local quantum algebra on the same finite chart would be wrong: the underlying classical restricted brackets already disagree at cubic order. An operator ordering or a positive global TT/volume Hilbert space cannot by itself supply the discarded classical directions. A local regulator must retain the relevant mode products, modify its bracket with a proved reduction mechanism, or provide an independently closed native algebra.

The EMK tensor and measurement sources are useful as possible *different* carriers, with cut, return and clock data that ordinary rank-two metric projections may lose. They have not yet established a typed 3+1 map to these canonical fields or a local algebra passing H63's nonzero witness and H64's next-order cancellation. H24's spatial rods and the conditional normal-rate reconstruction in H63 remain readout inputs, not an EMK-derived dynamics. This is a concrete design gate, not a proof that native geometry must begin with a torus or ADM variables. [Source map](SOURCE_MAP.md).
