# H244. Reading the shape radius and spin cost through quantum matter transitions

In H235 the helical loop's opposite phase preparations give an energy sum proportional to the squared spatial gradient of the metric shape. Here the same quantity appears in the probability of a matter polarization transition during the *coupled* area-clock evolution, with no phase insertion. Higher transitions read higher radial moments. The required inputs are a known occupation, circular polarization, a common preparation of the radial wavefunction when several experiments are compared, and a calibrated clock momentum.

## 1. The preparation and its physical detector

Fix H234's nonzero helical winding \(k\), quantum normalization \(\eta=\hbar/(2\pi)\), area clock \(u=\log\rho\), nonzero momentum \(\lambda\), positive coupling \(\kappa\), and allowed **even** total Maxwell occupation \(n\ge2\). In its principal-axis radial representation let \(b_1,b_2\) be the two matter oscillator annihilators and put
\[
 L=-i(b_1^\dagger b_2-b_2^\dagger b_1),\qquad D=b_1^\dagger b_1-b_2^\dagger b_2 .
\]
The possible helicities \(l\) of \(L\) are \(n,n-2,\ldots,-n\). The spectral projectors of \(L\) commute with the compact residual rotation; in the full equivariant coordinates each radial vector carries the factor \(e^{-i\phi L/2}\). Circular polarization of even occupation is therefore admissible without an external vector marking. The sign of helicity refers to the chosen transverse orientation. Work initially with a normalized smooth radial function \(f(r)\) supported in a compact annulus in \(0<r<\infty\). Prepare \(\Psi_0=f\otimes|l=n\rangle\) at \(u_0\), with radial scalar product of measure \(2\pi\sinh r\,dr\). The extra angular phase in the physical lift is understood. The radial packet is free data in this quantization.

In H234's Hamiltonian \(H_\lambda=-\lambda/2-B_n(u)/\lambda\) the only term changing the eigenvalue of \(L\) is
\[
 H_{\rm turn}(u)=-\frac{e^u\eta |k|}{2\kappa\lambda}\,\sinh r\,D .
\]
The shape kinetic energy, its angular term proportional to \(L^2/\sinh^2r\), and the remaining radial potentials preserve each helicity. In circular components \(D=b_+^\dagger b_-+b_-^\dagger b_+\), with consistent phases for the two circular basis states. One application changes \(l\) by two. The helicity detector at \(u_0+\delta\) is its ordinary fixed spectral projection in H234's radial data coordinates. It is a relational observable on solutions by the same propagator prescription as H235.

## 2. Exact leading probability for any allowed helicity change

Let \(P_m(\delta)\) be the probability of finding \(l=n-2m\) after the actual area-clock evolution from \(u_0\), for \(1\le m\le n\). Then
\[
 \boxed{\quad
 \lim_{\delta\to0}\frac{P_m(\delta)}{\delta^{2m}}
 =\binom{n}{m}
  \left(\frac{e^{u_0}|k|}{2\kappa |\lambda|}\right)^{2m}
  \int_0^\infty\sinh^{2m}r\, |f(r)|^2\,2\pi\sinh r\,dr .
 \quad}                                                      \tag{1}
\]
The coefficient uses the initial radius distribution but no derivatives of \(f\), instantaneous eigenstate assumption, frozen metric or externally driven shape path.

**Proof.** On the compact support in the interior all coefficients in the radial Hamiltonian and their clock derivatives are smooth. Construct the ordinary Taylor coefficients \(v_0=\Psi_0,v_1,\dots,v_m\) recursively from
\[
 i\eta(j+1)v_{j+1}=\sum_{a=0}^{j}\frac{H_\lambda^{(a)}(u_0)}{a!}v_{j-a} .
\]
They are smooth tests with the same compact support in the radial variable, in the appropriate equivariant domain. The residual after substituting the polynomial through degree \(m\) in the evolution equation is \(O(|\delta|^m)\) in norm. Variation of constants with H234's unitary propagator gives a norm Taylor error \(O(|\delta|^{m+1})\); this controls all projected amplitudes. Each factor \(H_\lambda^{(a)}\) changes helicity by at most two while costing at least \(a+1\) powers of time. Reaching \(l=n-2m\) first at order \(m\) requires \(m\) copies of the undifferentiated lowering part of \(H_{\rm turn}(u_0)\). In \(D^m|n,0\rangle_{+,-}\) the coefficient of \(|n-m,m\rangle_{+,-}\) is \(\sqrt{m!\,n!/(n-m)!}\). Dividing by the Taylor factorial \(m!\) and taking the squared norm gives (1). For finite \(\delta\) the probability is the displayed coefficient times \(\delta^{2m}\) with an \(O_f(|\delta|^{2m+1})\) error at fixed parameters. ∎

For \(n=2\) there are two outgoing channels. Writing \(g=e^{u_0}|k|/(2\kappa|\lambda|)\), the leading coefficients of the probabilities for \(l=0\) and \(l=-2\) are respectively \(2g^2\langle\sinh^2r\rangle\) at order \(\delta^2\) and \(g^4\langle\sinh^4r\rangle\) at order \(\delta^4\). Together they determine the variance of \(\sinh^2r\) for this initial state. Reversing the initial circular direction exchanges the helicity labels and gives the same moment coefficients.

### Two preparations with the same loop phase and different transition probabilities

As a dimensionless check choose \(k=1,\lambda=-1,\kappa=1,e^{u_0}=1,n=2\), with \(\eta=1\) in density units. In the flat radial measure \(dy=\sinh r\,dr\) let a normalized smooth probability packet be centered symmetrically at \(y=1\) and supported inside \((3/4,5/4)\). Prepare a second copy shifted to \(y+1\), with the same circular state. Every single-clock spatial-loop phase statistic agrees, since \(W=e^{-2\pi i y}\). Their means of \(\sinh^2r=y(y+2)\) differ by exactly \(5\), independent of the symmetric envelope. The coefficients \(\lim P_1(\delta)/\delta^2\) differ by exactly \(5/2\).

There is a finite-clock discrimination bound for chosen smooth envelopes. Put \(A(u)=-i H_\lambda(u)/\eta\), and let \(C_f=\sup_{|u-u_0|\le d_0}\|A'(u)\Psi_0\|+\sup_{|u-u_0|\le d_0}\|A(u)A(u_0)\Psi_0\|\). These finite numbers involve radial derivatives and integrations on the input support. The residual of \(\Psi_0+\delta A(u_0)\Psi_0\) gives a vector error at most \(C_f\delta^2/2\) by integration. Hence, with \(c_f=\|P_{l=n-2}A(u_0)\Psi_0\|\),
\[
 \big|\sqrt{P_1(\delta)}/|\delta|-c_f\big|\le C_f|\delta|/2 .
\]
For the two packets choose \(0<|\delta|\le d_0\) and \(|\delta|<2(c_2-c_1)/(C_1+C_2)\). Their probability intervals are disjoint in the model. This bound applies to probabilities estimated from repeated preparations; a single binary trial cannot distinguish overlapping outcome supports.

## 3. A quantitative equality between two different readouts

Let \(b_{u_0}\) be the form of the positive instantaneous operator \(B_n(u_0)\), as in H235. For the initial state above define the **sum** of the energy shifts on applying the spatial spin phase \(W\) and its inverse:
\[
 E_{\rm sum}=b_{u_0}[W\Psi_0]+b_{u_0}[W^*\Psi_0]-2b_{u_0}[\Psi_0].
\]
H235 gives \(E_{\rm sum}=\hbar^2 k^2\langle\sinh^2 r\rangle_f\). The independent matter detector therefore obeys
\[
 \boxed{\quad E_{\rm sum}
 =\frac{4\kappa^2\lambda^2\hbar^2}{n e^{2u_0}}
    \lim_{\delta\to0} \frac{P_1(\delta)}{\delta^2}.\quad}       \tag{2}
\]
The left side is an energy-form measurement after opposite phase insertions; the right side counts transitions of circular polarization after ordinary coupled evolution. They can be compared on repeated identical initial preparations. The factor of two would change if the average of the shifts replaced their sum. A laboratory identification still requires realizing the specified state, coupling, area clock and detector. Equation (2) is a prediction of this sector of the adopted gravitational action.

The fixed momentum can be replaced by a normalizable packet. Take a normalized compactly supported momentum profile supported away from zero on either branch, with the same radial and helicity state in every fiber. Use the probability measure of the chosen normalized physical packet (including its H237 weight). On this compact momentum support the Taylor residual bounds above are uniform because powers of \(\lambda\) and \(1/\lambda\) are bounded. A measurement that does not resolve momentum then obeys (1) with \(|\lambda|^{-2m}\) replaced by the known mean \(\mathbb E(|\lambda|^{-2m})\). In (2) replace \(\lambda^2\) by \(1/\mathbb E(|\lambda|^{-2})\). Unknown correlations between momentum and the initial radial packet would change that inference.

For a compactly supported radial distribution, repeated preparations at different even occupations with the *same* \(f\) allow arbitrarily high \(m\). The resulting moments of \(z=\sinh^2 r\) uniquely determine its probability law: polynomials are dense among continuous functions on any compact interval containing its support. Even if the support bound was not provided, the moment growth fixes an essential upper bound. Since \(z\) is one-to-one on \(r\ge0\), this distinguishes the radial probabilities of packets that have identical wrapped spin phase. Neither the phase of \(f\) nor a general excited matter density matrix is reconstructed by these leading moment probabilities. Recovering very high moments from finite time/count data can be ill conditioned; no feasible sample size is asserted.

## 4. The same moment hierarchy within one fixed two-quantum sector

There is a second protocol if ideal projective helicity filters can be applied repeatedly during one run. Keep \(n=2\) and begin at \(l=+2\). At clocks \(u_0+j\delta\), \(j=1,\ldots,s\), retain the branch with successively alternating outcomes \(0,+2,0,+2,\dots\). Let \(P^{\rm seq}_s\) denote the **joint** probability of all these outcomes on the same evolving state. Use the actual propagator between consecutive projections. For each fixed positive integer \(s\), with \(g=e^{u_0}|k|/(2\kappa|\lambda|)\),
\[
 \lim_{\delta\downarrow0}\frac{P^{\rm seq}_s}{\delta^{2s}}
       =(2g^2)^s\langle\sinh^{2s}r\rangle_f .
\]
To prove this, expand the entire branch-vector product in \(\delta\) through degree \(s\). The section 2 residual estimate can be used for each short propagator on each of the finitely many compact smooth coefficient vectors. Projection preserves those tests. The starting clock of each short step differs from \(u_0\) by \(O_s(\delta)\), so its first-order term uses the same \(H_\lambda(u_0)\) up to an \(O_s(\delta^2)\) correction. The zero-order term of every projected propagator between the two successive, orthogonal helicity sectors is zero. Exactly one product can contribute at total degree \(s\): a first-order helicity turn at each step. Its amplitude is \([i\sqrt2e^{u_0}|k|/(2\kappa\lambda)]^s \sinh^s r\,f\) in the last retained helicity. The vector error is \(O_{f,s}(\delta^{s+1})\) by the polynomial residual estimate, bounded projections and unitarity. This argument does not treat successive probabilities as independent or reset the radial envelope after a filter.

Consequently all moments of the compact radial probability law are also accessible in a **single fixed occupation sector** provided this sequential protocol can be realized on repeated copies. The probability for a long specified branch is of order \(\delta^{2s}\). No estimate uniform in the number of filters, nor a finite-data reconstruction guarantee, follows. Distinct initial radial phases with the same density have identical leading coefficients in both protocols.

All comparisons are on a reduced physical state space. In particular the circular matter excitation obeys the residual constraint together with its angular shape wavefunction. The result adds a conditional measurement protocol to H235 and H240; it does not supply an unrestricted spacetime detector or derive its matter action from native cut data.

[Sources and exact controls](SOURCE_MAP.md)
