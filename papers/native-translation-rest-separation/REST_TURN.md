# RTR-1 — The source turn, a supplied rest rate, and the finite transport defect

9 December 2026. This note follows the exact signed envelope
[R35](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md)
and its complete observer
[R36](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md)
at the pinned source revision. The [CGR-1 audit](../native-cut-gram-cone/THEOREM.md)
derives a *massless* leading \(2+1\) Clifford equation from that source and
shows why a local Gram determinant is not generally particle rest mass. Here
we ask exactly which **additional** on-site turn can open a rest frequency in
the same selected leading carrier. The answer fixes a direction, not a rate
or a physical mass.

## 1. Fixed source and pair-local uniqueness

R36.3's pairing-isometric observer identifies each complete sixteen-role
coefficient with \((a,b)\in V\oplus V\), where \(V\) is its eight-role plus-cut
target. R36.5–R36.6 give the inherited actions

\[
H=\begin{pmatrix}I&0\\0&-I\end{pmatrix},\qquad
K=\begin{pmatrix}0&I\\I&0\end{pmatrix},\qquad
J=KH=\begin{pmatrix}0&-I\\I&0\end{pmatrix},
\quad H^2=K^2=I,\quad J^2=-I.
\tag{RTR.1}
\]

They obey \(\{H,K\}=\{J,H\}=\{J,K\}=0\), with \(H,K\) self-dagger
and \(J\) anti-dagger. R35.2 and R36.6 fix the leading symbol
\[
A(k)=\frac{k_x+k_y}{2}H+\frac{k_x-k_y}{2}K,
\qquad A(k)^2=\frac{k_x^2+k_y^2}{2}I.
\tag{RTR.2}
\]

**Pair-local classification.** Let a real, shift-independent linear
operator \(M\) on \(V\oplus V\) anticommute with both \(H\) and \(K\).
Then
\[
M=J\otimes B
 =\begin{pmatrix}0&-B\\B&0\end{pmatrix}
\tag{RTR.3}
\]
for a linear \(B:V\to V\). Moreover \(M^\dagger=-M\) if and only if
\(B^\dagger=B\). In the **uniform pair-local scalar class**
\(M\in\operatorname{Mat}_2(\mathbb R)\otimes I_V\), one necessarily has
\(M=gJ\) for a real scalar \(g\). Thus the source supplies the unique
uniform algebraic *direction* \(J\), but (RTR.1)–(RTR.2) do not assign
its scalar coefficient or require it to occur in the original continuation.
Allowing a non-scalar internal \(B\) creates further possible algebraic
sector rates and demands a separate source compatibility test.

**Proof.** Anticommutation with \(H\) makes both diagonal blocks of
\(M\) vanish. Write its off-diagonal blocks as \(X,Y\). Anticommutation
with \(K\) forces \(Y=-X\); setting \(B=-X\) gives (RTR.3).
Taking its dagger gives \(M^\dagger=-M\) precisely when
\(B^\dagger=B\). In the scalar subclass \(B=gI_V\). \(\square\)

## 2. An explicitly changed finite continuation

Let \(Z\) be **R35's actual** pairing-preserving, finite-support envelope
step, transported through R36's complete observer when using (RTR.1).
It satisfies
\[
Z(1,1)=I,\qquad Z+Z^\dagger=2I-L_*,\qquad
L_*=(Z-I)^\dagger(Z-I)\geq0.
\tag{RTR.4}
\]
The source-selected origin is therefore gapless. For an **independently
supplied** native completed angle \(\theta\), define a different step
\[
W_\theta:=\operatorname{Exp}_\Sigma(\theta J)Z
 =(c_\theta I+s_\theta J)Z,
\quad c_\theta=\operatorname{Cos}_\Sigma\theta,
\quad s_\theta=\operatorname{Sin}_\Sigma\theta.
\tag{RTR.5}
\]
The turn is on-site, so \(W_\theta\) has the same spatial support bound
as \(Z\); it is pairing preserving because \(J^\dagger=-J\).
It is not the unmodified R35/R36 continuation.

R36.6 supplies an exact, **nonzero** finite-source defect
\[
D:=JZJ^\dagger-Z^\dagger\ne0,
\qquad \|D(\epsilon k)\|\le176\epsilon^2K_1^2,
\quad K_1=|k_x|+|k_y|,
\tag{RTR.6}
\]
under the same \(0\le\epsilon K_1\le1/2\) phase regime as R35.5.
Its constant and first phase jets vanish. The following identity retains
the **actual** finite transport rather than replacing it by its leading
Clifford symbol:
\[
\boxed{W_\theta+W_\theta^\dagger
 =c_\theta(2I-L_*)+s_\theta DJ,}
\tag{RTR.7}
\]
\[
\boxed{L_\theta:=(W_\theta-I)^\dagger(W_\theta-I)
 =2(1-c_\theta)I+c_\theta L_*-s_\theta DJ\geq0.}
\tag{RTR.8}
\]
The extra \(DJ\) is self-dagger and is nonzero as a finite source
operator whenever \(s_\theta\ne0\); no universal scalar dispersion
formula for \(W_\theta\) is inferred from R35's \(L_*\). At zero phase,
\[
W_\theta(1,1)=c_\theta I+s_\theta J,\qquad
L_\theta(1,1)=2(1-c_\theta)I=4\operatorname{Sin}_\Sigma^2(\theta/2)I.
\tag{RTR.9}
\]
This is a rest **quasifrequency at the selected origin** when the turn is
nontrivial; it is not a proof of a global finite-band gap. The first-order
law remains \(\psi_{n+1}=W_\theta\psi_n\); its exact second-order
consequence is \(\psi_{n+1}-2\psi_n+\psi_{n-1}=-L_\theta\psi_n\).

**Proof of (RTR.7)–(RTR.8).** Using \(J^\dagger=-J\), expand
\(W_\theta^\dagger=Z^\dagger(c_\theta I-s_\theta J)\).
Then \(JZ-Z^\dagger J=DJ\), and (RTR.4) gives (RTR.7).
Unitarity gives \(L_\theta=2I-W_\theta-W_\theta^\dagger\), proving
(RTR.8) and its positivity. At \((1,1)\), (RTR.4) and (RTR.6) set
\(Z=I,D=0\), giving (RTR.9). If \(s_\theta\ne0\), \(DJ\ne0\) follows
because \(J\) is invertible and \(D\ne0\). \(\square\)

## 3. Controlled leading rest shell, with the rate visible

Fix a real \(g\), and scale the *new* angle as \(\theta=\epsilon g\).
Let \(Z_\epsilon=Z(\operatorname{Exp}_\Sigma(\iota\epsilon k_x),
\operatorname{Exp}_\Sigma(\iota\epsilon k_y))\),
\(W_{\epsilon,g}=\operatorname{Exp}_\Sigma(\epsilon gJ)Z_\epsilon\),
and \(G_g(k)=\iota A(k)+gJ\). Then
\[
\boxed{G_g(k)^2=-\left(\frac{|k|^2}{2}+g^2\right)I.}
\tag{RTR.10}
\]
The selected leading field consequently has a mathematical rest shell
\(\Omega^2=|k|^2/2+g^2\). With \(u=x+y,v=x-y\), it obeys
\[
(\partial_\tau+H\partial_u+K\partial_v)\psi=gJ\psi,
\quad\text{equivalently}\quad
(\Gamma^\mu\partial_\mu+g)\psi=0,
\quad(\Gamma^0,\Gamma^u,\Gamma^v)=(J,K,-H).
\tag{RTR.11}
\]
The formal boost of CGR-1 preserves (RTR.11) because \(g\) is a scalar
and its spin action transports the gamma matrices. The native current
continuity still holds for this **leading modified equation**, since
\(J\) is anti-dagger. This is the standard massive Clifford algebra
in a source-derived representation, with a newly chosen coefficient.

There is a quantitative relation to the exact new step. For
\(0\le\epsilon K_1\le1/2\) and integer \(n\ge0\),
\[
\boxed{\left\|W_{\epsilon,g}^{n}
 -\operatorname{Exp}_\Sigma(n\epsilon G_g(k))\right\|
 \le n\epsilon^2\left(89K_1^2+
                     \frac{|g||k|}{\sqrt2}\right).}
\tag{RTR.12}
\]
For fixed \(t\ge0\), putting \(n=\lfloor t/\epsilon\rfloor\) makes
the right side at most
\(t\epsilon(89K_1^2+|g||k|/\sqrt2)\); comparison with the target
at time \(t\) adds at most
\(\epsilon\sqrt{|k|^2/2+g^2}\) for event rounding.
The explicit finite-defect term in (RTR.7), under this same scaling, is
bounded by \(176\epsilon^3|g|K_1^2\), even though it is nonzero
as an exact operator in general.

**Proof.** Equation (RTR.2), \(J^2=-I\), and \(\{A(k),J\}=0\) give
(RTR.10). R35.5 proves
\(\|Z_\epsilon-\operatorname{Exp}_\Sigma(\iota\epsilon A(k))\|
\le89\epsilon^2K_1^2\). The two anti-dagger generators
\(B=gJ,C=\iota A(k)\) have norm-one exponentials. The two-term
Duhamel estimate gives
\[
\|e^{\epsilon B}e^{\epsilon C}-e^{\epsilon(B+C)}\|
 \le\frac{\epsilon^2}{2}\|[B,C]\|
 =\epsilon^2|g|\frac{|k|}{\sqrt2},
\]
because \([B,C]=2g\iota JA(k)\) and
\(\|A(k)\|=|k|/\sqrt2\). Triangle inequality yields the one-step
bound; telescoping \(n\) pairing-preserving powers yields (RTR.12).
The rounding estimate follows by integrating the unitary generator,
whose norm is \(\sqrt{|k|^2/2+g^2}\). Finally
\(|s_{\epsilon g}|\le\epsilon|g|\) and (RTR.6) give the cubic
bound. These are modewise completed phase estimates, not convergence of
an arbitrary finite-energy field. \(\square\)

### A complementary-reading control

The supplied turn can be confused with transverse propagation if only
the two channel intensities and a leading frequency are retained. Start
from \((a,b)=(e,0)\) with \(\|e\|=1\) in the earned complex adapter.
Compare the **selected** pair turns \(e^{\theta J}\) and
\(e^{\iota\theta K}\) at \(\cos\theta=3/5\),
\(\sin\theta=4/5\). The second is the massless leading transverse
generator with \(k_u=0,k_v=1\), not the changed rest continuation.
They give, respectively,

\[
(a_R,b_R)=(3e/5,4e/5),\qquad
(a_T,b_T)=(3e/5,4\iota e/5).
\tag{RTR.13}
\]

Both have \(\rho=1\), \((r_a,r_b)=(9/25,16/25)\), and the same
leading angular frequency. Yet the signed real overlap reading
\(t=j_x-j_y=2\operatorname{Re}\langle a,b\rangle\) is
\(24/25\) for the rest turn and zero for the transverse one; the
conditional imaginary quadrature \(w=2\operatorname{Im}\langle a,b\rangle\)
is zero and \(24/25\), respectively, under the declared pairing
orientation. Consequently the **real** Gram deficits are \(0\) and
\(576/625\), while both **complex** Gram determinants vanish. Two
complementary phase-referenced readings distinguish these histories;
intensity or frequency alone does not. These are algebraic selected
leading preparations, not an apparatus, a direct mass measurement or a
finite-\(Z\) replay. The [NTR1 rational certificate](certificates/NTR1_rest_turn.py)
checks this control.

## 4. Why an older identity-relative gap does not select mass

R35.0–R35.1's original block \(B\) has
\((B-I)^\dagger(B-I)=G\ge I\). At uniform component shifts
\(S_x=S_y=I\), \(G=I\), so its phase roots solve
\(\zeta^2-\zeta+1=0\). But at the staggered shifts
\(S_x=S_y=-I\), \(G=4I\), hence \(B+B^\dagger=-2I\) and
pairing preservation forces \(B=-I\). R35's signed, staggered
carrier \(Z=-\chi B\chi\) has \(Z(1,1)=I\) and the gapless
two-direction leading symbol (RTR.2). The identity-relative gap of
one carrier and the gapless origin of another are both true statements
about the *same source*. An inertial rest parameter cannot be inferred
from an unlabelled phase gap without a specified carrier, clock and
translation-generator observation.

The present addition is mathematically specific: the source selects
\(J\) as the only uniform pair-local anticommuting turn direction;
\(g\) is an independent rate, and \(W_{\epsilon,g}\) is an explicit
new continuation. [CCL-1](../native-common-cone-limit/THEOREM.tex)
already supplied a rest-turn rate in a separate \(1+1\) free walk and
separated its generator mass shell from a density determinant. Neither
that work nor the present \(2+1\) construction derives measured particle
mass, a universal laboratory speed, an exact finite Lorentz symmetry,
or a gravitational source. A physical claim needs a source-to-generator
map, calibrated rods/clocks/action units and a compatible conserved
coupling; see [CGR-1's physical gate](../native-cut-gram-cone/PHYSICAL_GATE.md).
