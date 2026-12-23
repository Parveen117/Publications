# EFE-13 · When does a positive response select a Lorentz cone?

[Original coefficient map](TRANSLATION.md) · [Observer law](SELECTION.md) · [Exact checks](signature.py)

**Question.** Can a cut lose one response direction exactly when the corresponding reading becomes null? Ask this before choosing the number of labels or writing down a determinant. On a full complex Hermitian response space, the requirement selects **two labels** and a quadratic form of signature $(-+++)$. For three or more labels there is a sharp finite discrepancy. A separate coframe is still necessary to interpret the result as spacetime.

## 1. Which data are admitted?

Use the [QG-1 and QG-2 represented quarter-turn](../uncut-cut-measurement/QUANTUM_EMK_LOCAL_GEOMETRY.md) on a real carrier with $H>0$, $Z^2=-I$ and $Z^\top H=-HZ$. For $n\ge2$ response columns $Y$ take

$$
G=Y^\top H Y,\qquad A=-Y^\top H ZY,\qquad Q=G+iA .
$$

In an orthonormal basis paired by $Z$, this is the complex Gram matrix of the columns. We assume a carrier of complex dimension at least $n$, access to all such columns and retention of both quadratures. Then every positive semidefinite Hermitian matrix occurs by taking a square root. Their **real linear span** is the space of signed readings, since adding a large multiple of the identity makes any Hermitian matrix positive.

The invariant of [IN1](../native-common-cone-limit/sources/IN1.md) and [CGR-T5](../native-cut-gram-cone/THEOREM.md) already gives the two-label determinant. [R36, equations 36.13–14](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) supplies a real current. Admitting the extra quadrature on this particular carrier needs its own justification. Here we test the number of labels and the information needed to infer the quadratic form.

**New hypothesis to test.** A real homogeneous quadratic form $q$ on the span describes the interval. Normalize $q(O)=-1$ at $O=I_n/n$. Every singular positive reading should obey $q(Q)=0$. This is a conjectured link between loss of a channel and causal propagation. Positivity alone gives no such rule. Trace one is a calibration section for the proof. The span retains the variable overall intensity.

## 2. A finite obstruction with an exact optimum

For singular positive readings of trace one define the worst absolute error $E(q)=\sup |q(Q)|$. Then

$$
\boxed{\min_{q(O)=-1} E(q)=\frac{(n-1)^2-1}{(n-1)^2+1}.}
$$

**Proof.** In any one orthonormal basis take the pure records $P_i=e_i e_i^\dagger$ and the complementary records $C_i=(I-P_i)/(n-1)$. They are all singular and both groups average to $O$. Since $C_i-O=-(P_i-O)/(n-1)$, the linear terms about $O$ cancel on averaging. With $m=(n-1)^2$ this gives

$$
\overline{q(P)}-m\overline{q(C)}=m-1 .
$$

The triangle inequality gives the lower bound using just these $2n$ records. For attainment set

$$
q_*(Q)=-(\mathrm{tr}\,Q)^2+
\frac{2n(n-1)}{1+m}
\left[\mathrm{tr}(Q^2)-\frac{(\mathrm{tr}\,Q)^2}{n}\right].
$$

On the prescribed boundary the eigenvalues are nonnegative, sum to one and at most $n-1$ are nonzero. Thus $1/(n-1)\le\mathrm{tr}(Q^2)\le1$ by Cauchy–Schwarz and positivity. At the endpoints the displayed form takes the two opposite extremal values, proving equality. It is negative on the identity line and positive on traceless directions, so requiring nondegeneracy leaves the optimum unchanged.

For $n=3$ the discrepancy is $3/5$, increasing thereafter. With true center normalization and a known absolute error $\delta$ on each measured $q$, all $2n$ reported magnitudes strictly below $3/5-\delta$ exclude every candidate $n\ge3$ for which the complete test was run. This is a test of the joint hypotheses. It needs an independent interval readout. Computing $q_*$ from the same data cannot validate the physical identification.

**Why the full boundary matters.** For every $n$, the form $\mathrm{tr}(Q^2)-(\mathrm{tr}\,Q)^2$ vanishes on every pure record. For $n>2$ the complements detect its failure. A source limited to rank-one preparations cannot use this argument to exclude those larger spaces.

## 3. Two labels, one time sign and a reverse map

Write $Q$ in signed coordinates

$$
Q(X)=\frac12
\begin{pmatrix}t+x&y+i z\\ y-i z&t-x\end{pmatrix},\qquad
X=(t,x,y,z) .
$$

For response columns $a,b$ the first two coordinates are the sum and difference of their squared $H$ norms. The other two are

$$
y=\tfrac12(\|a+b\|_H^2-\|a-b\|_H^2),\qquad
z=\tfrac12(\|a-Zb\|_H^2-\|a+Zb\|_H^2).
$$

For $n=2$, $q_*=-4\det Q=-t^2+x^2+y^2+z^2$. The positive cone picks $t\ge0$. When $\det G>0$, QG-2 gives $q_*=-4\det G(1-\chi)$ with $\chi=\det A/\det G$. The two readings $(1,0,0,\pm1)$ have identical real parts and $\chi=1$, yet opposite signed quadratures.

**Uniqueness from nine probes.** Write a general normalized form on $t=1$ as $-1+b^\top r+r^\top D r$, $D=D^\top$, $r=(x,y,z)$. Rank-one trace-one records are exactly $|r|=1$. Use $\pm e_i$ and $(3e_i+4e_j)/5$ for $i<j$. Zero readings on the six axes give $b_i=0$, $D_{ii}=1$. The last three give $D_{ij}=0$. Homogeneity then fixes the interval on the entire span. Nine are necessary for unrestricted normalized forms because nine coefficients remain. Fewer homogeneous constraints leave a perturbation, arbitrarily small even if the signature is fixed.

For errors of magnitude at most $\epsilon$ in the nine scalar values and exact calibration, each $b_i,D_{ii}$ has error at most $\epsilon$ by paired differences and averages. Each $D_{ij}$ has error at most $5\epsilon/2$. Indeed the mixed equation divides by $24/25$. The mixed reading contributes one error unit and the two axis pairs contribute $3/5$ and $4/5$ because each sum and difference uses the same two errors. These radii are sharp for separate coefficients by choosing error signs along the corresponding inverse row. They do not cover unknown directions or gain.

**Return to EFE-1.** Polarizing $q_*$ gives $\eta(X,X')$. Taking $E(X)=\sum_a X^a\gamma_a$ with the real [NP-1 matrices](algebra.py) yields

$$
E(X)^2=-4\det Q(X)\,I_4,\qquad X^a=\tau(\gamma^a E(X)).
$$

Thus the signed Hermitian record and vector-grade record recover one another in the chosen basis. Gram data do not recover the original columns uniquely. Real symmetric records alone yield $2+1$. The retained signed phase supplies the third spatial coordinate in the representation. The positive pairing and $Z$ act on the **carrier**, while the Lorentz form acts on the **reading space**. This respects the [GS-1 obstruction](../ugd-kahler-propagation/GEOMETRY_AND_SIGNATURE.md) to a Lorentzian compatible Kähler metric. The Hermitian determinant correspondence is classical, including its [Stokes realization](https://arxiv.org/abs/physics/9707016).

## 4. Why the cone does not yet give curved spacetime

A spacetime interpretation requires a smooth linear isomorphism $e_p:T_pM\to\mathrm{Herm}_2$ at every event. The metric is the polarization of $q_*\circ e_p$. This identification requires a matching dimension and a rule comparing neighboring records. Two limiting constructions expose the problem.

* **One state field.** If $e=dQ$ for a single smooth Hermitian reading field and is invertible, the four components of $Q$ are local coordinates. The resulting metric is flat. A fixed trace forces rank at most three. At a singular positive $Q$ even with varying trace, a kernel vector $v\ne0$ gives a nonnegative function $v^\dagger Qv$ with an interior minimum zero. Its first derivative vanishes, excluding full rank there as well.
* **Separate anchored experiments.** Choose any coframe and put $Y_p(h)=I+e_p(h)/2$ in complex coordinates for a tangent displacement $h$. The Gram response is $I+e_p(h)+e_p(h)^2/4$. Its first derivative at zero realizes exactly the chosen coframe. For example the coordinates of $e$ may be $(dt,e^{kt}dx,dy,dz)$, $k\ne0$. The second one-form is not closed. In the [EFE-1 convention](TRANSLATION.md) the resulting orthonormal component $R_{0101}=-k^2$ and the other five coordinate-plane values vanish.

The first construction rules out generic gravitational curvature. The second admits every local coframe and hence cannot decide dynamics. A physical law for how anchored measurements are compared, tested independently against [connection descent](CALCULUS.md), remains necessary. Neither the dimension of physical spacetime nor a universal propagation cone follows from a positive detector alone.
