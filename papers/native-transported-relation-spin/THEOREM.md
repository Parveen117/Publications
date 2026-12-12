# QG-H255 — The relation that travels and the sign it leaves in the next response

12 December 2026

Two histories have the same incoming geometry and scalar calibration
along an entire path. Their added field potentials return to the
same value as each other and their incident field derivatives vanish
at arrival. When the **same crossing relation** is transported through
the two histories, the resulting transverse spin curvatures have
opposite signs. At a specified setting their magnitudes are at least
$1/8$ in the marked coordinates.

The calculation is local and classical in H254's conditional model.
With a reference input, a spin contrast measures the native
return defect of the two orders. A separate two-level measurement
tests the linear part of the transport. The setting giving the strongest classical sign bound
is blind in that measurement.

## 1. What crosses the shared role

Use [H254 (1)–(5)](../native-common-calibration-mixed-law/THEOREM.md).
Call the specified path along $u$ the earlier relation $AB$.
The crossing relation $BC$ is represented by the $v$ derivative
transported along that path. The initial $v$ data are given on the
other incident axis at the common corner. We measure the resulting
$v$ derivative at arrival. No operation after arrival is assumed
to alter the incident data.

Choose a parallel left frame along the path, $\alpha_u=0$, by
integrating the compensating rotation with fixed initial marking.
The earlier relation supplies $\rho,z,w$. The crossing relation
has area increment $c=\rho_v$ and two complex readings
$Y=\sqrt{\rho}\,(Z,W)^{\mathsf T}$. The two entries stand for
four real numbers. Since $\rho_{uv}=0$, $c$ is constant along $u$.

**H255-T1.** The transmitted response has the form

$$
 \begin{aligned}
 Y'&=K(w)Y+c\,b,\qquad
 K(w)=\tfrac12\begin{pmatrix}0&-w\\\bar w&0\end{pmatrix},
 \qquad b=-\frac{z}{2\sqrt\rho}\binom10,\\
 Y_{\rm out}&=U Y_{\rm in}+c\,d,\qquad U\in SU(2),\\
 U'&=K(w)U,\quad d'=K(w)d+b,\quad U(0)=I,\quad d(0)=0 .
 \end{aligned}                                                   \tag{1}
$$

To see this, differentiate $\sqrt\rho$ in H254 (5). Its derivative
cancels the terms proportional to the earlier expansion $s$.
The remaining matrix is traceless and skew Hermitian. Thus
$(U^\dagger U)'=0$ and $(\det U)'=0$. Two crossing probes with
the same $c$ have exactly conserved separation in the $Y$ norm.
For successive path segments the record composes by

$$
 (U_2,d_2)\circ(U_1,d_1)=(U_2U_1,\ U_2d_1+d_2).
$$

The two real controls $w=1,i$ give generators $J/2,-iX/2$ where
$J_{21}=1=-J_{12}$ and $X$ exchanges the two entries. Their
commutator supplies the third direction $i\operatorname{diag}(1,-1)/2$.
This is the full $\mathfrak{su}(2)$ algebra acting on **shape and
the additional channel**. The algebra arose from the exchange rule.
It supplies no identification with weak isospin, a Yang–Mills gauge
field or a quantized spacetime.

A change of initial marking by a constant rotation $\theta$ in
the parallel frame acts on $Y$ by
$D=\operatorname{diag}(e^{2i\theta},e^{i\theta})$.
Then $U\mapsto D U D^{-1}$ and $d\mapsto Dd$. Compare records
in a common marking. For arbitrary endpoint frames include the
endpoint frame changes before interpreting (1).

**How much of the path is needed?** At fixed endpoint area, with full
access to $Y$ and independently chosen corner data, the pair $(U,d)$
is a complete record for all crossing responses. At $c=1$ the input
zero returns $d$. Subtract this output from the response to $(1,0)$
to get the first column $(a,b_1)$ of $U$. Its second column must be
$(-\bar b_1,\bar a)$. Hence equal outputs on these two tests give
equal responses to every input, and conversely. The zero input here
means zero shape and field slopes with a nonzero area slope. These
calibration tests allow general smooth incident data. The specific
one-column example below uses a single fixed crossing probe.

## 2. Two indistinguishable incident endpoints

Work on $0\le u\le1$, write $T=1+u$, and choose the cuts

$$
 C(u,0)=\operatorname{diag}(T,1),\qquad
 C(0,v)=\operatorname{diag}(1,1+v),\qquad \psi(0,v)=0 .
                                                                    \tag{2}
$$

The cut columns on the two axes change independently. Their free
separable extension is of the one-way type in H205. At $v=0$,
$\rho=T$, $s=z=1/T$ and $\alpha_u=0$. At the corner the common
crossing data are $c=1$, $Y_{\rm in}=(-1,0)^{\mathsf T}$.
The additional field on the first axis is specified below.

Choose a smooth real bump $h_j$ of integral one in each of the
two disjoint slots $(0,1/2)$ and $(1/2,1)$, supported away from
the ends. For a real control angle $\gamma$ set

$$
 \mu_j=\int_0^1 u h_j(u)\,du,\qquad
 f_j=2\gamma(h_j+\mu_j h_j').
$$

Integration by parts gives $\int f_j=2\gamma$ and $\int u f_j=0$.
The changes of sign within a pulse are allowed. At any given slot
only its polarization is switched between the two histories.

| History | Slot 1 | Slot 2 |
| --- | --- | --- |
| $+$ | $w=f_1$ | $w=i f_2$ |
| $-$ | $w=i f_1$ | $w=f_2$ |

Along the first axis take $\psi_u=C^{\mathsf T}w$ in real columns.
Both histories give $\psi(1,0)=(2\gamma,2\gamma)^{\mathsf T}$ since
$\int T f_j=\int f_j$. All positive-order
$u$ derivatives of $\psi$ on this axis
vanish near arrival. In H254 (2) the pure stretch cancels and

$$
 M_u=-T |w|^2/2,\qquad M_v(0,v)=0 .
$$

Thus both paths have the **same** $C,G,\rho,M$ along the entire first
axis with common $M(0,0)$, the same pointwise incident intensity
$|w|^2$, the same potential at the endpoint and the same incoming
second axis. The internal polarization histories differ. Equality
of the complete crossing state would preclude the proposed signal.

### Existence on the whole comparison strip

The result needs a solution near the entire finite first axis.
In H254 (7) write $P=(G,\beta)$ and
$P_{uv}=\Phi(P,P_u,P_v)$ with $\beta=\psi/\sqrt2$.
On positive $G$ the right side is smooth and linear in $P_v$ when
$P,P_u$ are fixed. For each candidate curve $P(\cdot,v)$ solve

$$
 \partial_u Q=\Phi(P,P_u,Q),\qquad Q(0,v)=\partial_v P(0,v).
$$

On the compact $u$ interval this linear ordinary differential equation
defines a locally Lipschitz map of $P$ in the $C^k$ norm for any
fixed integer $k\ge1$. Indeed the coefficient depends smoothly on
$P,P_u$ in $C^{k-1}$. The integral equation and Grönwall bound the
solution and differences in sup norm, then differentiation of the
equation bounds the remaining derivatives through order $k$.
Solve $\partial_v P=Q[P,v]$ locally in that Banach space with the
specified first axis, taking $k\ge3$. The second boundary values are
preserved by the initial condition for $Q$. Positivity persists on
a sufficiently thin strip by compactness. The area is $1+u+v$,
so the two expansion slopes stay nonzero. H254 gives a common $M$
by integration. This uses no assumption of small pulse angle and
gives no uniform lower bound on the strip width.

## 3. A signed gravity comparison

Write $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$,
$Z_0=\operatorname{diag}(1,-1)$ and let $a=\cos\gamma$, $b_0=\sin\gamma$.
The two homogeneous pulse matrices from (1) are
$R=aI+b_0J$, $S=aI-i b_0 X$. With the sign of the history denoted
by $\sigma=\pm1$,

$$
 U_+=SR,\qquad U_-=RS,\qquad
 U_\sigma=a^2I+a b_0(J-iX)-\sigma i b_0^2 Z_0 .
$$

The imaginary first entry of $U_\sigma Y_{\rm in}$ is
$\sigma\sin^2\gamma$. The translation in (1) is present. Its
unitary integral bound is

$$
 \|d(1)\|\le\int_0^1\frac{du}{2(1+u)^{3/2}}=1-\frac1{\sqrt2}.
                                                                    \tag{3}
$$

For the marked Gram, $(G_v)_{12}=T\,\operatorname{Im}Z
=\sqrt T\,\operatorname{Im}Y_1$ on this axis. In the geometry of
H187 the signed transverse spin curvature coefficient is

$$
 \mathcal F_{uv}=\tfrac12\operatorname{Im}(\bar z Z)
 =\frac{(G_v)_{12}}{2T^2}.
$$

The first equality uses $H(1),H(i)$ in that order for the oriented
tracefree tangent plane. It also follows by conjugating
$-[G^{-1}G_u,G^{-1}G_v]/4$ into the orthonormal frame.
Here $\mathcal F$ denotes the **metric** two-form coefficient.
The native ordered matrix product in (1) has its own definition.

**H255-T2.** At the common arrival $(1,0)$,

$$
 \boxed{\quad \sigma\,\mathcal F_{uv}^{(\sigma)}
 \ \ge\ \frac{\sin^2\gamma-1+1/\sqrt2}{4\sqrt2} .\quad}       \tag{4}
$$

In particular $\gamma=\pi/2$ gives
$\mathcal F_{uv}^{(+)}\ge1/8$ and $\mathcal F_{uv}^{(-)}\le-1/8$.
Equivalently the signed off-diagonal derivatives obey
$(G_v^{(+)})_{12}\ge1$ and $(G_v^{(-)})_{12}\le-1$.
This is a bound at a marked event for (2), independent of the
pulse shapes satisfying the moment tests. Reading a derivative from
finite spacing needs a separate error budget. The scalar coefficient
depends on the chosen area labels. The sign persists under positive
independent relabellings with fixed orientation.

For example, perturb the specified $w$ at fixed incoming Gram.
With $\epsilon=\frac12\int_0^1|\delta w|\,du$, variation of
constants bounds the change in $Y_{\rm out}$ by
$\epsilon(2-1/\sqrt2)$ since the ideal intermediate norm is at
most $1+\int\|b\|$. If this is less than the numerator of (4),
the sign persists. Matching of the two calibration and potential
records must still be checked separately for perturbed pulses.

## 4. Reading a native return defect from metric responses

The sign test above uses one fixed crossing input. What can we infer
about the transport itself if that input can also be varied? Use the
return defect from [QG-R1, R7a](../native-relative-curvature/THEOREM.md).
First we compare two paths. We then specify the four links and the
reference needed to discuss the native area.

Keep the first-axis geometry in (2), its parallel frame, the same
marking at both ends and the area labels. Allow two arbitrary smooth
first-axis field histories, denoted by $+$ and $-$. For each history
permit new crossing data with $c=1$, $Y_{\rm in}=\eta\in\mathbb C^2$.
For example, take

$$
 C(0,v)=\sqrt{1+v}\exp\!\left(\tfrac{\log(1+v)}2 H(\eta_1)\right),
 \qquad \psi(0,v)=v\eta_2
$$

using real columns for the potential as before. The determinant is
$1+v$ and (1) of H254 gives the required slopes. The scalar
calibration on that axis follows from H254 (2) for each preparation.
The input $\eta=-e_1$ recovers the original second axis. The input
$\eta=0$ changes both columns and goes beyond a one-column cut.

For history $\sigma$ compare the spin at $(1,0)$ to the zero-shape,
zero-field reference at the **same** area slope. Write

$$
 \begin{aligned}
 f_\sigma(\eta)&=\mathcal F^{(\sigma)}_{uv}(\eta)
                 -\mathcal F^{(\sigma)}_{uv}(0)
                =\frac{\operatorname{Im}(U_\sigma\eta)_1}{4\sqrt2},\\
 L(\eta)&=f_+(\eta)-f_-(\eta),\qquad
 P=U_-^\dagger U_+,\qquad
 \chi_{\rm ret}=\frac{1-\operatorname{tr}(P)/2}{2}.
 \end{aligned}                                                   \tag{5}
$$

The subtraction removes the *individual* shift of each history,
even when $d_+\ne d_-$. Each preparation defines a separate
solution with its own incident data.

**H255-T3.** For these matched paths we have

$$
 \boxed{\quad
 \chi_{\rm ret}
 =8\sum_{\eta\in\{e_1,ie_1,e_2,ie_2\}}L(\eta)^2
 =8\max_{\|\eta\|=1} L(\eta)^2 .\quad}                           \tag{6}
$$

**Proof.** Put $D=U_+-U_-$. Every $P\in SU(2)$ obeys
$P+P^\dagger=\operatorname{tr}(P)I$. Hence
$D^\dagger D=4\chi_{\rm ret}I$ and likewise
$DD^\dagger=4\chi_{\rm ret}I$. The four imaginary parts
$\operatorname{Im}(D\eta)_1$ in (6) read the two imaginary and
two real parts of the first row. Their squared sum is
$4\chi_{\rm ret}$. This is also the squared norm of the real linear
functional on the unit sphere. Apply the factor in (5). $\square$

Thus one scalar metric derivative in five preparations per path
(including the reference) recovers the dimensionless defect. For
the two slots of section 2 only two preparations per path are needed.
Indeed $D=-2i\sin^2\gamma\, Z_0$, so

$$
 \boxed{\quad
 f_\sigma(-e_1)=\frac{\sigma\sin^2\gamma}{4\sqrt2},
 \qquad 32\,f_\sigma(-e_1)^2=\chi_{\rm ret}=\sin^4\gamma .\quad} \tag{7}
$$

This predicts the signed contrast at a specified polarization order.
The defect by itself loses that sign. At $\gamma=\pi/2$ it equals
one. The unreferenced bound (4) remains applicable when the extra
crossing preparation is unavailable.

### Which native comparison is being made?

Use the two-mode representation of QG-R1 for the homogeneous
responses. The two generator matrices $J,-iX$ square to $-I$ and
anticommute. Take the edges $x,x+$ to be $R$ and $y,y+$ to be $S$,
and use identity reference links in this common frame. These are
links of **the response differences** from (5). They form a cell
of the two pulse orders, distinct from an infinitesimal $u,v$ cell
of a spacetime. This choice of links and reference is part of the
comparison. It gives $P_\square=S^\dagger R^\dagger S R=P$.
Simultaneous changes of vertex frames on the links and reference
conjugate this product at the base, preserving its trace.

The four QG-R1 scalar readings in order are
$\cos\gamma,\cos\gamma,\cos^2\gamma,1-2\sin^4\gamma$.
When $\sin\gamma\ne0$, R2 and R7 give

$$
 \mathcal A^2=\frac{16\sin^4\gamma}{(1+\cos\gamma)^4},\qquad
 \mathcal I_{\rm ret}=\frac{(1+\cos\gamma)^4}{16},\qquad
 32 f_\sigma(-e_1)^2=\mathcal A^2\mathcal I_{\rm ret}.            \tag{8}
$$

At $\gamma=\pi/2$ the loop is $-I$. The R2 loop chart fails
there, while R7 gives the finite density $1/16$. When $\sin\gamma=0$, the area vanishes or the edge chart fails.
Equation (6) still applies, with no density assigned.
The defect alone does not specify the comparison area.

Equations (6)–(8) relate two separately defined readings using the
chosen histories, calibration and metric identification. They yield
no universal conversion between native curvature and Riemann
curvature. A physical measurement of the crossing derivatives and
independent preparation of the references are additional tasks.

## 5. An optional quantum receiver has a different optimum

Suppose a calibrated two-level carrier implements the **linear part**
$U_\sigma$ of (1). A difference of classical responses at common $c$
also isolates this linear map. The affine shift itself is outside this
unitary receiver. To model a coherent quantum test requires a physical
encoding of the two components, their relative phase and an analyzer.
A classical unitary matrix alone supplies none of these devices.

At $\gamma=\pi/2$ the two unitaries differ by an overall sign.
Every isolated input density matrix then gives identical output
density matrices. The classical signed derivative test retains its
reference and is sensitive to this change.

Instead choose the common unit column
$\xi=(1,e^{i\pi/4})^{\mathsf T}/\sqrt2$. Multiplication gives

$$
 \langle U_+\xi,U_-\xi\rangle=1-2\sin^4\gamma .
$$

This overlap equals $1-2\chi_{\rm ret}$ for the chosen pulses and input.
Indeed $\xi$ has equal Pauli $X$ and $iJ$ expectations and zero
$Z_0$ expectation. The traceless part of $U_+^\dagger U_-$ lies
in the complex span of $X-iJ$ and $Z_0$. At
$\sin^2\gamma=1/\sqrt2$ the two output vectors are orthogonal.
The fixed projector onto $U_+\xi$ therefore has ideal probabilities
one and zero, respectively. At that same setting (4) gives the
positive signed bound $(2-\sqrt2)/8$.

This second experiment is conditional on an added quantum receiver.
The histories use chosen incoming potential profiles. A selection
of those profiles from the free cuts and quantization of the coupled
constraints remain open.

[Sources and controls](SOURCE_MAP.md) · [Three-history test](../native-three-history-shape-test/THEOREM.md)
