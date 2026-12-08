# QG-H76 — A Sobolev necessity gate from the uniform Fourier cascade

8 December 2026. H75 proves a nonzero finite-band next-coefficient defect for every \(K>j\) at a fixed lapse pair of frequency \(j\). The amplitude in that family can shrink with \(K\). We now quantify the regularity needed even to hope for **uniform** disappearance of this particular sharp-cutoff defect on classical phase-space balls.

## H76-T1: exact normalized witness and threshold

Use the standard inhomogeneous torus norm
\[
\|f\|_{H^s(T^1)}^2
 =\sum_{n\in\mathbb Z}(1+(2\pi n)^2)^s|\widehat f(n)|^2.
                                                               \tag{H76.1}
\]
Fix \(j\ge1\), \(N=\cos(2\pi jx)\), \(M=\sin(2\pi jx)\), and for every \(K>j\) put \(b=2\pi K\) and use H75's datum
\[
u=R=0,\quad t_K=T_K\cos(bx),\quad P_K=S_K\sin(bx),\qquad
T_K=\sqrt2(1+b^2)^{-s_t/2},\quad
S_K=\sqrt2(1+b^2)^{-s_P/2}.
                                                               \tag{H76.2}
\]
Here \(s_t,s_P\) are finite real indices; each datum is a smooth trigonometric polynomial regardless of their values. The sine and cosine each have two Fourier coefficients of magnitude \(1/2\), so (H76.1) gives **exactly**
\[
\|t_K\|_{H^{s_t}}=\|P_K\|_{H^{s_P}}=1.
                                                               \tag{H76.3}
\]
At (H76.2), H75.3–4 give the projected-minus-continuum next-coefficient defect
\[
\boxed{\Delta_K=\frac{b^2}{4}T_KS_K
 =\frac{b^2}{2}(1+b^2)^{-(s_t+s_P)/2}.}
                                                               \tag{H76.4}
\]
Consequently \(\Delta_K\sim \tfrac12b^{\,2-s_t-s_P}\). It diverges when \(s_t+s_P<2\), tends to \(1/2\) when \(s_t+s_P=2\), and this **one sequence** tends to zero when \(s_t+s_P>2\). Therefore a necessary condition for \(\mathcal A_K^{(2)}(N,M)\) to converge uniformly to zero over \((\mathcal E_K\cap B_{H^{s_t}})\times(\mathcal E_K\cap B_{H^{s_P}})\), with \(u=R=0\) and fixed lapses, is
\[
\boxed{s_t+s_P>2.}                                             \tag{H76.5}
\]
The condition is not claimed sufficient for all \(t,P\), much less the full four-field constraint algebra. The witness varies with \(K\), so failure of uniform-on-balls convergence does not imply failure at any fixed smooth \(t,P\).

## H76-T2: quantum and native boundary

The estimate is about values of a **classical polynomial defect symbol** on smooth finite-band data. Its Weyl operator contains unbounded canonical products on the finite Schwartz core; (H76.4) is neither its operator norm nor a bound on matrix elements for general quantum states. An all-mode Hilbert representation, embeddings between cutoffs, a common invariant operator domain, state-moment control, physical quotient and continuum scaling of \(\hbar_{\rm eff}\) have not been constructed. Negative Sobolev indices can make products in a nonlinear constraint undefined on the full spaces even though each witness (H76.2) is smooth. Native EMK coframe/clock/action and measurement maps remain separate gates. [Sources and limits](SOURCE_MAP.md).
