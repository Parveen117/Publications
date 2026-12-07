# QG-H52 — An exact vacuum-overlap control for the joint geometry gap

8 December 2026. H50 gives a volume-uniform gap for each selected finite-link matter operator, and H51 has a dimension-independent free geometry Poincaré gap plus a positive fixed-volume joint gap. Neither fact alone forces a **volume-uniform joint** gap. An exact two-label positive model below has both sector gaps fixed, a nonzero joint energy, entangled unique ground states and a vacuum-overlap defect bounded away from zero, while its joint gap closes exponentially in the number of matter factors. This is a logical control on a possible inference, **not** a counterexample to the actual local H51 Hamiltonian.

## 1. H52-T1: positive matter fibers with fixed gaps

Let \(\mathcal K_N=L^2(SU(2)^N,d\mathrm{Haar})\), \(N\ge1\), and \(W(g)=\tfrac12\operatorname{Tr}(g)\in[-1,1]\), so \(\int W=0\) and \(\int W^2=1/4\). For \(0<\eta<1\), set

\[
 v(g)=\frac{1+\eta W(g)}{\sqrt{1+\eta^2/4}}>0,
 \qquad h_{0,N}=1,\quad h_{1,N}=v^{\otimes N},
 \quad s_N=\langle h_{0,N},h_{1,N}\rangle
   =q^N,\quad q=(1+\eta^2/4)^{-1/2}\in(0,1).
                                                        \tag{H52.1}
\]

Both \(h_{i,N}\) are normalized and strictly positive. For fixed \(\delta,\Omega>0\), let \(P_{i,N}=|h_{i,N}\rangle\langle h_{i,N}|\), \(K_{i,N}=\delta(I-P_{i,N})\), and on a two-label geometry register define

\[
 \mathsf H_N=K_{0,N}\otimes|0\rangle\langle0|
  +K_{1,N}\otimes|1\rangle\langle1|
  +\Omega I\otimes(I-\sigma_x).
                                                        \tag{H52.2}
\]

Each matter fiber has the **exact** volume-independent gap \(\delta\), and the isolated geometry switch has gap \(2\Omega\). The semigroup

\[
 e^{-tK_{i,N}}=e^{-\delta t}I
       +(1-e^{-\delta t})P_{i,N}
                                                        \tag{H52.3}
\]

is positivity improving for \(t>0\). The full positive two-label switch is positivity improving as well, so the coupled ground is unique and strictly positive at each finite \(N\). The projector fibers are deliberately nonlocal in their \(N\) group variables; they are not the Yang–Mills/H38 electric-plus-plaquette Hamiltonian.

## 2. H52-T2: exact joint spectrum and exponentially closing gap

Suppress \(N\) and write \(s=s_N\), \(a=\sqrt{(1+s)/2}\), \(b=\sqrt{(1-s)/2}\). The orthonormal matter vectors \(u=(h_0+h_1)/\sqrt{2(1+s)}\), \(w=(h_0-h_1)/\sqrt{2(1-s)}\) obey \(h_0=au+bw\), \(h_1=au-bw\). In the two invariant spaces spanned respectively by \(\{|+\rangle u,|-\rangle w\}\) and \(\{|+\rangle w,|-\rangle u\}\), where \(|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2\), the joint operator has matrices

\[
 H_{\rm even}=
 \begin{pmatrix}\delta b^2&-\delta ab\\-\delta ab&\delta a^2+2\Omega\end{pmatrix},
 \qquad
 H_{\rm odd}=
 \begin{pmatrix}\delta a^2&-\delta ab\\-\delta ab&\delta b^2+2\Omega\end{pmatrix}.
                                                        \tag{H52.4}
\]

On the orthogonal matter complement the eigenvalues are \(\delta\) and \(\delta+2\Omega\). Put \(D=\delta^2+4\Omega^2\). The lowest even and odd levels are

\[
 E_{\rm even}=\frac{\delta+2\Omega-\sqrt{D+4\delta\Omega s}}2,
 \quad E_{\rm odd}=\frac{\delta+2\Omega-\sqrt{D-4\delta\Omega s}}2.
                                                        \tag{H52.5}
\]

For \(0<s<1\), \(E_{\rm even}<E_{\rm odd}\le\min(\delta,2\Omega)\), and all other levels are higher. Therefore the **exact** coupled spectral gap is

\[
 \boxed{\Delta_N=\frac{\sqrt{D+4\delta\Omega q^N}
                 -\sqrt{D-4\delta\Omega q^N}}2
  =\frac{4\delta\Omega q^N}
         {\sqrt{D+4\delta\Omega q^N}
          +\sqrt{D-4\delta\Omega q^N}}.}
                                                        \tag{H52.6}
\]

In particular,

\[
 \frac{2\delta\Omega}{\delta+2\Omega}q^N
 \le\Delta_N\le\delta q^N,\qquad
 \Delta_N\sim\frac{2\delta\Omega}{\sqrt{\delta^2+4\Omega^2}}q^N
 \quad(N\to\infty\text{ with fixed }\delta,\Omega).
                                                        \tag{H52.7}
\]

The lower bound uses each square root in (H52.6) being at most \(\delta+2\Omega\). For the upper bound, the denominator is at least \(4\Omega\): at fixed \(\delta,\Omega\) the sum decreases with \(s\in[0,1]\), and at \(s=1\) it equals \(2\max(\delta,2\Omega)\). Thus even increasing the bare label-switch rate with \(N\) cannot make this particular model's gap exceed \(\delta q^N\).

## 3. H52-T3: energy frustration, entanglement and the missing input

The two-label projection average has

\[
 \overline P_N=\tfrac12(P_{0,N}+P_{1,N}),\quad
 \lambda_N=1-\|\overline P_N\|=\frac{1-q^N}{2}
 \longrightarrow\frac12.
                                                        \tag{H52.8}
\]

The joint ground energy remains positive and tends to a positive constant,

\[
 E_{\rm even}\longrightarrow
 \frac{\delta+2\Omega-\sqrt{\delta^2+4\Omega^2}}2>0.
                                                        \tag{H52.9}
\]

The even ground is entangled for every finite \(N\): the nonzero off-diagonal \(-\delta ab\) in (H52.4) makes both \(|+\rangle u\) and \(|-\rangle w\) components present, with independent \(u,w\). Yet the first excited odd state becomes exponentially close. A large average-vacuum projection defect is therefore an **energy-frustration** certificate, not a joint-gap certificate. What closes this exact gap is the small cross-geometry transition overlap \(s_N\), which (H52.8) deliberately does not lower-bound.

For a two-label design of precisely the form (H52.2), a uniform lower bound \(s_N\ge s_*>0\) would give the explicit joint-gap lower bound \(2\delta\Omega s_*/(\delta+2\Omega)\). In H51's many-coordinate local model the relevant replacement is a quantitative coupled conductance or transport estimate across the actual metric-vacuum bundle; a bare fiber gap, a geometry kinetic gap and H41's projection defect cannot be substituted for it. H52 does **not** establish exponential closing in H51, nor a no-go theorem for local quantum gravity. It identifies an exact obstruction to a shortcut in the proof programme.

**Later resolution for the selected bare local operator.** [H53](../native-local-metric-ym-joint-uniform-gap/THEOREM.md) exploits the locality absent here to give a direct uniform joint-gap proof at small coupling. H52 continues to show why that proof cannot rest only on the separate sector gaps and projection defect.

- [H50](../native-full-spd-local-ym-uniform-gap/THEOREM.md): genuine fixed-spacing volume-uniform full-SPD Yang–Mills matter gap.
- [H51](../native-local-spd-quantum-metric-field/THEOREM.md): selected local metric-coordinate joint model and its open uniform joint-gap gate.
- [H41](../native-shape-vacuum-overlap-bound/THEOREM.md): average projection defect bounds selected joint **energy**.
- [Zanardi–Paunković, ground-state overlap and quantum transitions](https://doi.org/10.1103/PhysRevE.74.031123): prior overlap context, not a source for the elementary spectrum above.
- [Laumann et al., scaling of first-order transition gaps](https://arxiv.org/abs/1202.3646): prior examples of exponentially small many-body gaps in distinct local models.

Review the rank-two positive semigroup, even/odd block decomposition, ordering relative to the orthogonal complement, both bounds in (H52.7), and the difference between an averaged projection defect and a **lower** bound on the transition overlap. The finite matrix regression checks the exact formula; it is not a simulation of H38 or H51.
