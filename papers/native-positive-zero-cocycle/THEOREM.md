# QG-H128 — Finite transport of the active zero and the squared-constraint gate

9 December 2026. H127 gives a clock-free factorization test for supplied finite recognition arrows. H87 supplies a separately admitted classical Einstein–Maxwell arrow for one chiral matter relation. Here its **positive zero reading** is transported exactly between two observation slices, including the moving metric weight. The result also isolates what the positive square loses: it detects the balanced sector but is an irregular defining constraint and does not retain the signed channel. H89's quantum mode algebra adds a distinct obstruction to setting every chiral reading to zero as an operator equation. None of these statements derives the spacetime chart or solves the gravitational constraints.

## 1. The relation and its positive reading have different jobs

Use H87's selected positive x-reduced Einstein–Maxwell chart with smooth lapse \(N\), x-shift \(\xi\), longitudinal metric \(A>0\), Maxwell canonical pair \((\alpha,\pi)\), fixed coupling \(e^2>0\), orientation \(\sigma=\pm1\), and \(u=\partial_x\alpha\). Keep both

\[
s_\sigma=e^2\pi-\sigma u,
\qquad
\mathcal Z_\sigma=c(A)s_\sigma^2,
\qquad c(A)=\frac1{2e^2\sqrt A}>0.
\tag{H128.1}
\]

The signed \(s_\sigma\) is the **classical relation** whose vanishing defines the selected chiral branch; \(\mathcal Z_\sigma\) is its nonnegative reading. At any point with \(s_\sigma=0\) and \(u\ne0\), H87 gives a positive Maxwell Hamiltonian density \(h_{\rm EM}=u^2/(e^2\sqrt A)>0\). The zero is therefore active, and its positive reading is not the electromagnetic energy or the total gravitational Hamiltonian constraint.

## 2. H128-T1: exact finite observation-arrow cocycle

H87.8 yields, for \(w=\sigma N/\sqrt A-\xi\),

\[
\partial_t s_\sigma+\partial_x(ws_\sigma)=0.
\tag{H128.2}
\]

Take two selected classical chart slices \(t_0,t_1\) on a smooth interval. Let \(X_{10}(a)\) be the characteristic endpoint map, \(\dot X=w(t,X)\), \(X(t_0,a)=a\), and assume \(J_{10}(a)=\partial_aX_{10}(a)>0\). The field relation and its positive shadow obey

\[
s_1(X_{10}(a))=\frac{s_0(a)}{J_{10}(a)},
\qquad
\boxed{\mathcal Z_1(X_{10}(a))
=K_{10}(a)\mathcal Z_0(a),\quad
K_{10}(a)=\frac{\sqrt{A_0(a)}}{\sqrt{A_1(X_{10}(a))}\,J_{10}(a)^2}>0.}
\tag{H128.3}
\]

For a third slice and composable characteristic arrows \(X_{20}=X_{21}\circ X_{10}\), the Jacobian chain rule makes the metric factor a **multiplicative cocycle**:

\[
K_{20}(a)=K_{21}(X_{10}(a))K_{10}(a).
\tag{H128.4}
\]

**Proof.** Differentiate \(s(t,X(t,a))\partial_aX(t,a)\) using (H128.2) and \(\partial_t\partial_aX=(\partial_xw)(t,X)\partial_aX\); the terms cancel. Substitute \(s_1=s_0/J_{10}\) into (H128.1), and multiply/divide by \(c(A_0)\) to obtain (H128.3). Under composition, \(J_{20}(a)=J_{21}(X_{10}(a))J_{10}(a)\); the intermediate \(\sqrt{A_1}\) cancels, proving (H128.4). No constant-metric or homogeneous-wave approximation is used. \(\square\)

This is a physical-source-selected **classical comparison arrow**: its velocity comes from H87's Maxwell equation and the chosen moving Einstein chart, before examining the measured wave. The finite endpoint formula composes without treating arrow count or lambda-tower depth as elapsed seconds. Its construction nevertheless uses the separately admitted classical chart time \(t\); no clock-free primitive has been mapped to \(N,A,\xi\). Positivity of \(K\) preserves the zero set, and \(\mathcal Z\) alone suffices to propagate its **own** reading in this special source-free linear sector. The cocycle says nothing by itself about equality of two differently routed physical observations or a quantum constraint algebra; those are H127.4 and H70/H108's independent gates.

## 3. H128-T2: a squared zero is a nonfaithful, irregular constraint

At fixed positive \(A\), the two signed off-balance relations \(s\) and \(-s\) have the same \(c(A)s^2\). More decisively, in the polynomial ring over the cut-field (or over the real chart scalars),

\[
(s^2)\subsetneq(s),\qquad s\notin(s^2).
\tag{H128.5}
\]

The strict inclusion follows by comparing polynomial degrees. The nonnegative readout thus identifies the same classical **zero locus** but cannot reconstruct the regular signed relation by multiplication with a polynomial coefficient. In the selected smooth chart, any alleged smooth identity \(s=L(s)s^2\) on a neighborhood would require \(L(s)=1/s\) away from zero; no coefficient smooth at zero satisfies it. This is an exact information-loss statement, not a claim that the positive reading cannot predict itself under the restricted transport (H128.3).

The loss is operational: at one positive \(A\), inputs \(s_0=r\) and \(s_0=-r\) for any \(r\ne0\) have the same \(\mathcal Z_0\), while (H128.3) transports their **signed** outputs to \(r/J_{10}\) and \(-r/J_{10}\). No map from \(\mathcal Z_0\) alone to the signed target relation can work on both inputs. Even *on* the balanced locus, the data \((\pi,u)=(\sigma r/e^2,r)\) and \((\sigma 2r/e^2,2r)\) both give \(\mathcal Z=0\) at the same \(A\) but have Maxwell energies \(r^2/(e^2\sqrt A)\) and \(4r^2/(e^2\sqrt A)\). The retained source amplitude is therefore indispensable for a dynamic-zero reading.

The regularity consequence is explicit:

\[
d\mathcal Z_\sigma\big|_{s_\sigma=0}=0,
\qquad
\frac{\partial s_\sigma}{\partial\pi}=e^2\ne0.
\tag{H128.6}
\]

Indeed, \(d(c s^2)=s^2dc+2cs\,ds\). The positive square has zero first variation throughout its classical balanced surface, even where the signed relation is a regular coordinate transverse to that surface. In a simple canonical comparison pair \(\{q,p\}=1\), \(p=0\) and \(p^2=0\) have the same zero locus, but \(\{q,p\}=1\) while \(\{q,p^2\}=2p=0\) on that locus. Treating the square **as the sole Hamiltonian generator** loses the regular generator's on-surface action. This is the standard irregular-constraint mechanism, here applied to H87's concrete balance density; it is no new general constraint theorem.

There is an additional, independent boundary: H89.2 computes a nonzero canonical bracket between nonzero Fourier readings of \(s_\sigma\), and H89.6 shows that their quantum operators cannot all annihilate a nonzero vector in the unreduced canonical representation. Thus retaining signed \(s_\sigma\) as a **classical defining relation** does not turn it into an extra first-class gauge constraint. The selected chiral sector must be reduced or consistently polarized before a quantum state is asserted. H89's un-subtracted positive mode cost has a regulator-dependent floor; it does not measure a cosmological constant.

## 4. What this changes in the native gravity programme

The admissible hierarchy for this branch is now explicit:

1. Keep the oriented recognition relation \(s_\sigma\), its source/target type and complementary channel.
2. Use \(\mathcal Z_\sigma\) as a positive **reading** of balance, transported by (H128.3), with its metric and observer factor retained.
3. Decide which chiral variables are second-class and reduce or polarize them as in H89 before interpreting a quantum minimum.
4. Separately derive an event-dependent native arrow from EMK/cut sources, with an adapter to the classical characteristic arrow, and establish the full local gravity/matter constraint and observation-square gates.

The first three points are conditional on H87/H89's admitted classical and finite-mode charts. The fourth is open. In particular, declaring \(\mathcal Z=0\) as a primitive universal vacuum equation would erase the regular signed channel, while declaring \(\widehat s\Psi=0\) for every unreduced mode contradicts H89's central algebra. A 3+1 spacetime reading remains a **derived correspondence target**, with H86/H87/H93 supplying selected classical tests. [Source and review map](SOURCE_MAP.md).
