# NS-14 — A typed finite-jet adapter and its exact factorization gate

9 December 2026. The earlier Navier–Stokes stages use a physical
Fourier/time chart. This note tests how much of that classical
chart can be transported into the programme's cut-record logic
without pretending that Fourier resolution or physical time is
the native TVSP lambda operator. The conclusion is a precise
finite-record obstruction, not a native fluid theory.

## 1. Declared chart, type and specialization

Fix viscosity `nu>0`, an integer Fourier cut `N>=1`, and a finite
time-jet depth `J>=0`. Let `X` be the set of smooth real
divergence-free periodic initial data with a smooth local
unforced solution. Let `V_N` be the finite-dimensional real
space of retained divergence-free Fourier fields. Define the
**classical time-jet module**

\[
 \mathscr J_{N,J}=V_N\otimes_{\mathbb R}
     \mathbb R[\tau]/(\tau^{J+1}),
 \quad E_{N,J}(u_0)
   =\sum_{r=0}^J\frac{P_Nu^{(r)}(0)}{r!}\tau^r.
                                                        \tag{1}
\]

The coefficients are vector fields, so (1) is a **module**, not
an unqualified multiplication algebra of fluid states. The
degree-zero observer and compatible truncations are

\[
 \varepsilon_0(E_{N,J}(u_0))=P_Nu_0,
 \quad\operatorname{trunc}_{J\to I}E_{N,J}=E_{N,I}
 \quad(I\le J).                                     \tag{2}
\]

Taking a derivative consumes a retained layer:
`partial_tau: J_(N,J+1) -> J_(N,J)`. It is not an
endomorphism derivation on a fixed truncated jet algebra;
the boundary monomial `tau^(J+1)` would be killed before
differentiation. These are the same **formal jet mechanics**
used by TLM-1, with a different declared source and type.

Here `tau` records derivatives with respect to **admitted
physical Navier–Stokes time**. It is not a primitive clock,
the TLM thermodynamic coordinate, Fourier radius, a TVSP
response, or an identified native lambda layer. No fluid
constitutive Hessian or physical TVSP calibration is supplied.

## 2. NS14-T1 — finite visible jets cannot predict the next one

Enrich the record by the admitted viscosity and the full initial
L2 energy, but **not** by an unresolved source:

\[
 \mathcal E_{N,J}(u_0)
   =(\nu,\|u_0\|_2^2,E_{N,J}(u_0)),
 \qquad R_{N,J+1}(u_0)=P_Nu^{(J+1)}(0).
                                                        \tag{3}
\]

For `N=1` and **every** finite `J`, there is no well-defined
function `F_J` on the image of `mathcal E_(1,J)` satisfying

\[
 \boxed{R_{1,J+1}=F_J\circ\mathcal E_{1,J}
 \quad\hbox{for every }u_0\in X.}                 \tag{4}
\]

**Proof.** Use NS-8 (4) with `M=J+1` and fixed `L=2`.
Choose `A=1/sqrt(1+M²)` and `B=D=1`, so both signs have
`||u_0||²=3/2`, even across different depths. NS-8 (6)
states that both low jets through `J` are identical and
zero; they also have the same `nu`. NS-8 (7) gives opposite
nonzero `(J+1)`-st retained derivatives. The two data lie
in the same fibre of `mathcal E_(1,J)` but have different
target readings. This contradicts (4). QED.

More generally, if a proposed finite matrix, spectrum or
TVSP-named record is **computed only from** the inputs (3),
it also has equal values on this pair and cannot predict the
target for both. This is an instance of the exact observer
factorization criterion in CRC-1: a prediction on a record
exists only if its target is constant on every record fibre.
It does **not** address a richer native record that actually
retains the hidden field, the full source, or other
source-generated information not factoring through (3).

## 3. Repair channel and unconstructed native bridge

NS-1's projected equation shows what the first repair must
carry at each depth. For example, when the low jets agree
through order `J`, their low/low and viscous terms agree
through that order; a difference at the next low derivative
is supplied by the `J`-th derivative of the complete
unresolved source `R_N`. In NS-8 this source derivative is
nonzero at precisely `J=M-1`. Retaining it distinguishes
the displayed pair, while advancing that source generally
requires additional hidden relations. No finite universal
closure length is asserted.

The older [CRC-1 theorem](https://github.com/Parveen117/Publications/blob/014b7b15c87dfeb50c64414e8ade81362931d2ad/papers/native-cut-record-completeness/THEOREM.md)
supplies the factorization criterion. [TLM-1](https://github.com/Parveen117/Publications/blob/014b7b15c87dfeb50c64414e8ade81362931d2ad/papers/native-tvsp-lambda-matrices/THEOREM.md)
specifies a different source-generated jet with a thermodynamic
Hessian, six TVSP responses and typed covariant layers. Neither
source furnishes a map from arbitrary fluid data to such a
constitutive source. A full native bridge would have to declare
that map, complementary channels, composition, pairing, units,
observer calibration and a proven zero-specialization
compatibility. Formulae (1)–(4) prove only the classical
adapter and its finite-record failure.

| Claim | Status |
| --- | --- |
| Classical jet module and specialization (1)–(2) | Exact typed definitions |
| Universal finite-visible-jet factorization (4) | Disproved for every fixed `J` |
| Repair by complete source for the displayed pair | Exact NS-1/NS-8 consequence |
| Full native TVSP/lambda lift and all-scale regularity | Open |
