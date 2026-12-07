# QG-H33 — A gapped selected Yang–Mills/metric model that entangles

8 December 2026. H32 supplies a positive finite-spacing gap window for a bounded internally gauge-invariant plaquette coupling to a two-level metric register. The same nonconstant coupling creates actual matter–register entanglement from a product vacuum, at a computable short-time rate. Thus positive gap and quantum correlation coexist in the selected model. The register is still an externally chosen geometry reduction, and no Einstein–Yang–Mills field dynamics is derived.

## 1. H33-T1: strictly positive short-time entanglement coefficient

Retain YM82's finite periodic SU(2) lattice Hamiltonian K_Lambda with unique normalized strictly positive vacuum h_Lambda, and H32's real bounded gauge-invariant all-plaquette average F_Lambda. Let \(|+\rangle=(|0\rangle+|1\rangle)/\sqrt2\) and \(|-\rangle=(|0\rangle-|1\rangle)/\sqrt2\) be sigma_x eigenvectors. For Omega>0 and nonzero real epsilon satisfying H32's gap condition, use
\[
\mathsf H=K_\Lambda\otimes I
 +\Omega I\otimes(I-\sigma_x)
 +\epsilon F_\Lambda\otimes\sigma_z,
\quad
\Psi_0=h_\Lambda\otimes|+\rangle,\quad
\Psi_t=e^{-it\mathsf H}\Psi_0.
                                                        \tag{H33.1}
\]
Let rho_met(t) be the two-by-two metric-register reduced density matrix of this pure state, and let its linear entropy be
\(S_L(t)=1-\operatorname{Tr}\rho_{\rm met}(t)^2\).
Then
\[
\boxed{S_L(t)
=2\epsilon^2\,\operatorname{Var}_{h_\Lambda}(F_\Lambda)t^2
 +o_\Lambda(t^2),\qquad
\operatorname{Var}_{h_\Lambda}(F_\Lambda)>0.}     \tag{H33.2}
\]
The coefficient is strictly positive for every fixed finite lattice. Together with H32, the selected model has both a unique gapped ground sector and nonzero matter–metric-register entanglement generated at sufficiently small nonzero time. The coefficient is not asserted uniform under lattice-volume or spacing limits.

*Proof.* The uncoupled part annihilates \(\Psi_0\). Since sigma_z|+>=|->,
\[
\Psi_t=\Psi_0-it\epsilon F_\Lambda h_\Lambda\otimes|-\rangle
 +o_\Lambda(t)
                                                        \tag{H33.3}
\]
in Hilbert norm. Write \(Fh=f h+\eta\), where \(f=\langle h,Fh\rangle\), \(\eta\perp h\), and \(\|\eta\|^2=\operatorname{Var}_h(F)\). The term with f is a local first-order rotation of the metric qubit; the orthogonal \(\eta\otimes|-\rangle\) is the entangling amplitude. For a normalized bipartite pure state with this expansion, the smaller Schmidt weight is \(\epsilon^2\|\eta\|^2t^2+o(t^2)\), and linear entropy is twice it to leading order, proving (H33.2).

It remains to show the variance is nonzero. Positivity improvement in YM82 gives a vacuum density positive on the compact link configuration space. F_Lambda is a continuous nonconstant function: at identity links every plaquette trace is one, while changing one link to a nonidentity SU(2) element lowers the traces of incident plaquettes and hence their average. A nonconstant continuous function has strictly positive variance under a full-support positive vacuum. F and K preserve the internal gauge-invariant subspace, so the evolution does too. \(\square\)

## 2. Explicit simultaneous gap and entanglement window

Use H32's rational lower input \(\delta_0=7/2675\), and choose
\[
\Omega=\delta_0/2,\qquad
|\epsilon|=\delta_0/8.
                                                        \tag{H33.4}
\]
For every stated finite lattice, H32 gives a combined spectral gap at least
\(21/10700\), while (H33.2) has strictly positive coefficient
\[
\frac{\delta_0^2}{32}
 \operatorname{Var}_{h_\Lambda}(F_\Lambda).
                                                        \tag{H33.5}
\]
No lower bound on that variance uniform in lattice volume has been proved. The selected parameters are an existence witness, not a prediction of physical Yang–Mills or gravitational constants.

## 3. H33-T2: mean polarization and entanglement read different moments

For the same initial state and Hamiltonian, the metric sigma_y response is
\[
\boxed{\left.\frac d{dt}\langle I\otimes\sigma_y\rangle_{\Psi_t}
 \right|_{t=0}
=2\epsilon\langle h_\Lambda,F_\Lambda h_\Lambda\rangle.}
                                                        \tag{H33.6}
\]
Indeed the only nonzero initial commutator contribution is
\(i[\epsilon F\otimes\sigma_z,I\otimes\sigma_y]
=2\epsilon F\otimes\sigma_x\), whose expectation in h tensor |+> is the right side. The first metric polarization response samples the **mean** of F; the quadratic entanglement rate in (H33.2) samples its **variance**. Replacing F by its centered version F-fI can make (H33.6) vanish while (H33.2) remains strictly positive. A single mean register reading therefore does not certify or exclude the generated entanglement.

## 4. Boundary and dependencies

Entanglement here means between a genuine untruncated finite-lattice SU(2) link Hilbert space and a **selected two-level** metric label. It is not entanglement of a fully quantized 3+1 metric field, nor proof of a propagating graviton. The coupling is an all-plaquette average, not a derived local stress-energy or a diffeomorphism/Hamiltonian constraint. Its coherent short-time evolution is a Hamiltonian model choice. If epsilon=0, or if an unrelated F has the vacuum as an eigenvector, the quadratic entanglement coefficient vanishes.

- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): actual positive finite-lattice vacuum and gap.
- [H31](../native-ym-gravity-gap-transfer/THEOREM.md): metric transition rate is independent of the matter gap.
- [H32](../native-ym-metric-bounded-bridge/THEOREM.md): selected gauge-invariant bounded coupling and gap window.

Review the full-support vacuum argument, Schmidt factor two, domain of the short-time derivative and lack of a volume-uniform variance lower bound. Written analytic consequence with finite matrix regression.
