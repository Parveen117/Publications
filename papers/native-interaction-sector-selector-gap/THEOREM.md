# QG-H201 — Incoming-cut data do not select the interaction sector

10 December 2026. H199 conditionally lifts the classical characteristic
Einstein–Maxwell equations to a paired-cut matrix. The same complete
incoming *native cut traces* admit both a local vacuum interaction and
electrovac interactions with nonzero marked spin. Even an extra rule
that saturates H199's sharp mixed-cut norm bound leaves a continuous
one-parameter family with the same cut two-jet at the corner. The next
cut/Gram derivative detects its squared parameter in the specified
marked frame. This is an inverse-data and selector result for H199's
imported equations, not a derivation of those equations from R36.

## 1. Data and theorem

Retain H199's physical-null assignment, positive orientation,
relative-frame lift, and source-defined Gram \(G=C^{\mathsf T}C\).
Take \(0<|a|,|b|<1/2\) and write
\[
 \sigma=a\sin u,\quad\tau=b\sin v,\quad
 C(u,0)=\begin{pmatrix}1+\sigma&0\\0&1\end{pmatrix},\quad
 C(0,v)=\begin{pmatrix}1&\tau\\0&1+\tau\end{pmatrix}.
                                                               \tag{H201.1}
\]
These are the *entire* incident cut-matrix traces of H199.1, not merely
corner values. They are independent of the normalized incident Maxwell
strengths \(p,q\). H199.2 specifies the Maxwell axes once \(p,q\) are
chosen; H199.4 then determines the corresponding base conformal data.
For each finite real \(p,q\), H199's local analytic characteristic
argument gives an Einstein–Maxwell germ with (H201.1).

For all of these germs, the corner cut jets and marked spin satisfy
\[
 \begin{gathered}
 C=I,\quad C_u=a\begin{pmatrix}1&0\\0&0\end{pmatrix},
 \quad C_v=b\begin{pmatrix}0&1\\0&1\end{pmatrix},
 \quad C_{uu}=C_{vv}=0,\\
 C_{uv}=-\frac{ab}{2}\left[I+\left(\frac12+pq\right)
                 \begin{pmatrix}0&1\\1&0\end{pmatrix}\right],
 \quad \rho=\det C=1+\sigma+\tau,\quad
 (d\omega)_{uv}\big|_0=\frac{ab}{2}.                  \tag{H201.2}
 \end{gathered}
\]
The last quantity is nonzero. It is a marked transverse geometric
curvature, not an R36 operator commutator.

**Sector underdetermination.** For \(p=q=0\), the incident Maxwell
potential is zero and the unique local Maxwell solution is
\(\beta=0\). The full local metric is Ricci-flat, while the marked
spin in (H201.2) remains nonzero. For \(p,q\ne0\), the same complete
incoming native cuts admit an electrovac development with
\[
 R_{uu}(0)=p^2a^2,\qquad R_{vv}(0)=q^2b^2.                 \tag{H201.3}
\]
At the corner \(R_{uv}=0\), \(g_{uv}=-1\), and the only nonzero
transverse Ricci entries are \(R_{12}=R_{21}=-pqab\). Thus the
coordinate-independent Ricci contraction is
\(R_{\mu\nu}R^{\mu\nu}=4p^2q^2a^2b^2\). For the normalized Maxwell
field \(d(\beta_a dX^a)\), the oriented four-form is
\(F_\beta\wedge F_\beta=-2pqab\,du\wedge dv\wedge dX^1\wedge dX^2\)
at the corner. Both vanish in the vacuum case; for \(pq\ne0\) they
detect a real Maxwell sector. The physical Maxwell field has the
normalization factor declared in H199.2.

These are different marked physical developments. The vacuum and
electrovac cases need **different** incident Maxwell and base data;
there is no nonuniqueness claim for a fully specified characteristic
Einstein–Maxwell problem. Classical colliding-wave developments are
prior art; the point here is what H199's chosen native input does and
does not determine.

**Sharp-cost residual family.** At the corner H199's area equation
implies \(\|C_{uv}\|_F\ge |ab|/\sqrt2\). In H199's relative-frame
convention the exact norm is
\[
 \|C_{uv}\|_F^2=\frac{a^2b^2}{2}
       \left[1+\left(\frac12+pq\right)^2\right].
\]
It is \(5a^2b^2/8\) in the vacuum example and reaches its lower
value \(a^2b^2/2\) precisely when \(pq=-1/2\). Minimizing this norm
would itself be an **added selector postulate**, not an R36 source law.
Let
\[
 p=t,\qquad q=-\frac1{2t},\qquad t\in\mathbb R\setminus\{0\}.
                                                               \tag{H201.4}
\]
Every such germ has identical entire incoming cut traces, identical
full second cut jet \(C_{uv}=-abI/2\), identical area and corner spin,
and exactly the minimal interaction norm. Nevertheless its marked
incident focusing data are
\[
 R_{uu}(0)=t^2a^2,\qquad R_{vv}(0)=\frac{b^2}{4t^2},
 \qquad R_{uu}R_{vv}=\frac{a^2b^2}{4}.                       \tag{H201.5}
\]
At the corner \(\partial_u\log\rho=a\) and
\(\partial_v\log\rho=b\). Hence the two directional ratios
\(R_{uu}/(\partial_u\log\rho)^2=t^2\) and
\(R_{vv}/(\partial_v\log\rho)^2=1/(4t^2)\) are unchanged by
separate smooth reparametrizations of the two null rays. The marked
pair, rather than an unmarked scalar, carries this distinction.
In this sharp family the corner Ricci contraction and normalized
Maxwell four-form are constant even as the two marked null focusing
components vary. These two corner invariants alone do not recover
\(|t|\) here.
Thus no function of this complete incoming cut trace and corner cut
two-jet alone can infer the strength ratio \(|p/q|\) within the stated
calibration family. The ratio of *coordinate* null components is tied
to the marked native null labels and is not claimed to be a scalar
under arbitrary null reparametrizations.

## 2. Where a selected cut response first records the strength

H199.3 chooses the symmetric relative acceleration of the interacting
cut frame. Differentiating
its mixed equation once along \(u\) and imposing (H201.4) gives
\[
 C_{uuv}(0)=\frac{a^2b}{8}
 \begin{pmatrix}
 2(t^2+1)&-(2t^2-1)\\
 -(2t^2-1)&-2(t^2-3)
 \end{pmatrix}.                                               \tag{H201.6}
\]
The source-defined Gram has a directly marked component
\[
 (G_{uuv})_{11}(0)=\frac{a^2b}{2}(t^2-3),\qquad
 t^2=3+\frac{2(G_{uuv})_{11}(0)}{a^2b}.                       \tag{H201.7}
\]
The cut frame can rotate under a different lift; (H201.7) is unchanged
even by a smooth local orthogonal rotation \(C\mapsto O(u,v)C\), because
\((OC)^{\mathsf T}(OC)=G\). Equation (H201.6) uses H199's particular
frame convention, whereas (H201.7) follows from its reduced classical
Einstein–Maxwell evolution, calibrated incident Maxwell data, and the
declared marked null/channel coordinates. The sign \(t\mapsto-t\) flips the
entire Maxwell field and leaves its stress, the metric and the cut
development unchanged. Hence the third Gram jet selects \(|p|\), not
the electromagnetic sign. For example \(t=1\) and \(t=2\) give the
same cut two-jet, while (H201.7) differs by \(3a^2b/2\).

To verify (H201.6), write \(A=C_u(0),B=C_v(0),X=C_{uv}(0)\) and
\(f=pae_1,k=qbe_2\). H199's Maxwell equation gives
\[
 k_u=f_v=-\frac{ab}{2}\,[p e_1+(q-p)e_2].
\]
The prescribed \(u\)-axis potential gives \(f_u=pa^2e_1\) at the
corner; the sine profile gives \(C_{uu}=0\). Differentiate H199.3
using these first jets and substitute \(q=-1/(2p)\). This yields
(H201.6). Differentiating \(G=C^{\mathsf T}C\) supplies the terms
\(2X^{\mathsf T}A+2A^{\mathsf T}X\) in addition to
\(C_{uuv}^{\mathsf T}+C_{uuv}\), giving (H201.7).

## 3. Selection gate

H199's norm criterion determines only the product \(pq\). One added
marked focusing datum, such as \(R_{uu}(0)>0\), fixes \(|p|\) within
(H201.4) by \(|p|=\sqrt{R_{uu}(0)}/|a|\); a choice of electromagnetic
sign fixes \(p\). Alternatively, in the chosen interaction law the
third Gram derivative (H201.7) fixes \(|p|\). Neither is presently a
native R36 axiom specifying a Maxwell polarization or an Einstein
interaction. This gives a precise target for a future native selection
law: it must distinguish the vacuum from nonzero Maxwell data, and
within the sharp-cost family it must supply the remaining strength
ratio or an equivalent higher cut response.

All statements are local near the analytic interaction corner. They
do not construct a global scattering solution, quantize the metric,
establish a physical detector, or infer classical Einstein–Maxwell
dynamics from native leading flow alone.

[Sources and exact verification](SOURCE_MAP.md)
