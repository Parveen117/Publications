# QG-H63 — A first nonzero local quantum normal–normal bracket

8 December 2026. H59 proved the standard **classical** local 3+1 ADM bracket for MG's conditional Einstein sector; H61/H62 gave positive quantum spaces for *global quadratic* constraints. To test something genuinely spatially varying at the operator level, take a minimal off-shell Fourier datum that retains a longitudinal and a transverse-trace metric variation. Its leading nonzero local bracket survives quantization on one explicit dense domain. This is a controlled coefficient identity, not a representation of the full nonlinear constraint algebra.

## 1. H63-T1: the two-coordinate off-shell ADM tangent

On the marked unit flat \(T^3\), let \(k=2\pi n\ne0\), \(c(x)=\cos(kx)\), \(\kappa_g>0\), \(\Lambda=0\). Select the exact finite-\(\epsilon\) diagonal data

\[
 q=\operatorname{diag}(1+\epsilon u c,1+\epsilon t c,1+\epsilon t c),
 \quad
 \pi^{ij}=\epsilon\operatorname{diag}(p c,r c,r c),
                                                               \tag{H63.1}
\]

with sufficiently small \(\epsilon\) for positive metric. These are **off-shell** canonical data, not TT perturbations or a claimed physical scalar graviton. The ADM symplectic one-form pulled back to this chart is

\[
 \int\pi^{ij}\delta q_{ij}d^3x
   =\epsilon^2\left(\frac p2\,\delta u+r\,\delta t\right).
 \quad P_u=p/2,\quad P_t=r.
                                                               \tag{H63.2}
\]

After dividing the common tangent-action factor \(\epsilon^2\), \(\{u,P_u\}=\{t,P_t\}=1\). This normalization is declared; the unrescaled physical action would have \(\hbar_{\rm eff}=\hbar_{\rm phys}/\epsilon^2\).

## 2. H63-T2: the two perturbative lapse coefficients

Write \(H[N]\) for H59's full Hamiltonian generator. The unit-lapse term starts at second order. Its ADM kinetic coefficient is obtained from \(\int c^2=1/2\):

\[
 2\kappa_g\!\int c^2
  \left[p^2+2r^2-\frac12(p+2r)^2\right]dx
  =\kappa_g\left(\frac{p^2}{2}-2pr\right)
  =\kappa_g(2P_u^2-4P_uP_t).
                                                               \tag{H63.3}
\]

For completeness, put \(A=1+\epsilon u c\), \(B=1+\epsilon t c\). The **exact** diagonal-curvature density obeys

\[
 \sqrt q R=-\frac{2B''}{\sqrt A}
       +\frac{(B')^2}{2\sqrt A B}
       +\frac{A'B'}{A^{3/2}}.
                                                               \tag{H63.4}
\]

Periodic integration cancels the first and last terms by parts, leaving \(\int\sqrt q R=\int(B')^2/(2\sqrt A B)=\epsilon^2k^2t^2/4+O(\epsilon^3)\). Therefore

\[
 H[1]=\epsilon^2 H_0^{(2)}+O(\epsilon^3),\qquad
 \boxed{H_0^{(2)}=\kappa_g(2P_u^2-4P_uP_t)
                       -\frac{k^2t^2}{8\kappa_g}}.
                                                               \tag{H63.5}
\]

The linearized scalar curvature is \(R^{(1)}=-2t c''=2k^2t c\). For \(M=c(x)\), the first-order smeared Hamiltonian is

\[
 H[c]=\epsilon H_k^{(1)}+O(\epsilon^2),\qquad
 \boxed{H_k^{(1)}=-\frac{k^2t}{2\kappa_g}}.
                                                               \tag{H63.6}
\]

The longitudinal \(u\) cancels from that scalar curvature at first order, but its conjugate \(P_u\) remains essential to the bracket. In a single rescaled tangent action take the **selected local lapse \(M=\epsilon c\)**, so both \(H[1]/\epsilon^2\) and \(H[\epsilon c]/\epsilon^2\) have finite leading coefficients (H63.5) and (H63.6). Equivalently the following is a formal identity between the indicated coefficients for fixed \(M=c\); it is not an unsuppressed exact local operator.

## 3. H63-T3: nonzero classical bracket and exact operator coefficient

With H59's sign convention, the tangent Poisson bracket is

\[
 \{H_0^{(2)},H_k^{(1)}\}
   =-\frac{\partial H_0^{(2)}}{\partial P_t}
      \frac{\partial H_k^{(1)}}{\partial t}
   =\boxed{-2k^2P_u=-k^2p}.
                                                               \tag{H63.7}
\]

Independently, H59 gives \(\{H[1],H[c]\}=D[q^{-1}dc]\). At the flat base \(v^x=c'=-k\sin(kx)\); with \(\pi^{xx}=\epsilon p c\),

\[
 D[v]=2\int\pi^{xx}\partial_xv_x\,d^3x+O(\epsilon^2)
     =-\epsilon k^2p+O(\epsilon^2).
                                                               \tag{H63.8}
\]

The full bracket therefore matches (H63.7) at its first nonzero order. For the scaled lapse, both sides acquire one extra \(\epsilon\), as required by the tangent-action division. The calculation is off shell: imposing the linearized momentum constraint would remove \(p\) and make this witness zero.

Now choose \(\mathcal K=L^2(\mathbb R^2,du\,dt)\), \(\hat P_u=-i\hbar_{\rm eff}\partial_u\), \(\hat P_t=-i\hbar_{\rm eff}\partial_t\), and the **common invariant Schwartz domain** \(\mathcal S(\mathbb R^2)\). Quantize the polynomial coefficients by

\[
 \widehat H_0^{(2)}
  =\kappa_g(2\hat P_u^2-4\hat P_u\hat P_t)
       -\frac{k^2t^2}{8\kappa_g},\quad
 \widehat H_k^{(1)}=-\frac{k^2t}{2\kappa_g},\quad
 \widehat D^{(1)}=-2k^2\hat P_u.
                                                               \tag{H63.9}
\]

The momenta commute on this domain, so no mixed ordering choice enters. From \([\hat P_t,t]=-i\hbar_{\rm eff}\) follows the **nonzero exact coefficient identity**

\[
 \boxed{[\widehat H_0^{(2)},\widehat H_k^{(1)}]
                 =-2i\hbar_{\rm eff}k^2\hat P_u
                 =i\hbar_{\rm eff}\widehat D^{(1)}}
       \quad\text{on }\mathcal S(\mathbb R^2).
                                                               \tag{H63.10}
\]

This checks the first local bracket involving a nonconstant lapse in this selected finite Fourier chart. It does **not** check all smearings, field-dependent structure functions away from the flat base, higher-order operator terms, a physical quotient or an anomaly-free continuum.

## 4. H63-T4: why the mixed kinetic and the normal channel matter

If the \(-4\kappa_gP_uP_t\) DeWitt term is omitted while \(H_k^{(1)}\) and \(D^{(1)}\) are held fixed, the remaining \(P_u^2,t^2\) Hamiltonian commutes with \(H_k^{(1)}\); its bracket is zero for \(P_u\ne0\) where the H59 right side is nonzero. Likewise freezing the transverse-trace metric \(t\) **before varying** curvature erases \(H_k^{(1)}\). These are precise failure controls, not an argument that no alternative native dynamics can close the algebra: it would have to supply its own typed replacement and pass an equivalent nonzero test.

At the flat base and zero shift, the MG/ADM evolution law gives \(\dot t=-2\kappa_g N_0 p\) for a calibrated homogeneous lapse \(N_0>0\). Thus the classical right-side coefficient can be reconstructed as

\[
 D^{(1)}=-k^2p=\frac{k^2}{2\kappa_g N_0}\dot t.
                                                               \tag{H63.11}
\]

Two registered H24-type spatial metric readings at nearby slices **could conditionally** estimate the normal rate if the same rods are matched, lapse/shift and units calibrated, and MG evolution admitted. A single-slice metric reading cannot supply \(p\); an EMK cut/return statistic is not yet proved to implement that two-slice momentum channel. This conditional reconstruction is a concrete adapter target, not an apparatus theorem or an observed gravitational signal.

## 5. Boundary

The witness is a leading **off-shell** perturbative commutator on a declared kinematic domain. The nonconstant lapse is scaled by \(\epsilon\) to compare finite coefficients after the tangent-action rescaling; a fixed unsuppressed lapse has a different perturbation hierarchy. Imposing \(H_k^{(1)}=D^{(1)}=0\) removes this scalar/longitudinal witness instead of producing a new physical graviton. H61/H62's positive global TT/clock sectors therefore remain distinct. A full quantum gravity claim still needs the spatially varying constraints on a common 3+1 regulator/domain, their full structure-function algebra, positive physical quotient and an operational native geometry/clock map. [Source map](SOURCE_MAP.md).
