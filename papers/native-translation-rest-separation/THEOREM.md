# NTR-1 — Translation charges and the moving cut current

9 December 2026. This note follows the retained sixteen-role signed envelope
[R35.1–R35.5](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md)
and its bijective paired observer
[R36.3–R36.6](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md).
The [CGR-1 cut-Gram audit](../native-cut-gram-cone/THEOREM.md) shows that a
local current deficit is not generally a conserved rest mass. Here we check
the more basic identification of the **current itself** with a conserved
translation charge. One exact finite-support source step already separates
them. The result is about native counts and matching, not laboratory momentum.

## 1. Native source and typed charges

Let \(\mathcal F_{\mathrm{fin}}\) be finitely supported sixteen-role fields
on the unwrapped component-address plane, with the source-derived positive
matching. Write \(S_x,S_y\) for the commuting unit component shifts. R35.2
constructs a finite Laurent continuation \(Z(S_x,S_y)\), supported within
one component step in each direction, with \(Z^\dagger Z=I\). It therefore
commutes with both shifts. R35.1 gives the positive **scalar-shift** defect

\[
L_*=(Z-I)^\dagger(Z-I)
 =\tfrac12(\lambda_x+\lambda_y)-\tfrac1{16}\lambda_x\lambda_y,
\qquad \lambda_i=(S_i-I)^\dagger(S_i-I).
\tag{NTR.1}
\]

For any finite field \(f\), define the norm, shift overlaps, and finite
step defect

\[
N(f)=\langle f,f\rangle,\qquad
B_i(f)=\langle f,S_i f\rangle,\qquad
W(f)=\langle f,L_*f\rangle=\|(Z-I)f\|^2.
\tag{NTR.2}
\]

The native real matching makes \(B_i\) a real, possibly signed overlap.
These objects are well defined for finite-support fields; no plane-phase
normalization is being assumed.

**NTR-T1 (exact finite-source conservation).** For every \(n\geq0\),
\(f_n=Z^nf_0\) satisfies

\[
N(f_n)=N(f_0),\qquad B_i(f_n)=B_i(f_0),\qquad W(f_n)=W(f_0).
\tag{NTR.3}
\]

**Proof.** A polynomial in commuting shifts commutes with each shift and
with every scalar shift polynomial, including \(L_*\). Consequently
\(Z^\dagger S_i Z=S_i\) and \(Z^\dagger L_* Z=L_*\), while
\(Z^\dagger Z=I\). Apply these identities to the three pairings in
(NTR.2), then iterate. All supports remain finite at every finite \(n\).
\(\square\)

If the **separately admitted earned-phase completion** is used, its central
\(\iota\) obeys \(\iota^\dagger=-\iota\). In that extension only, one may
take the odd shift quadrature

\[
D_i=\frac{S_i-S_i^\dagger}{2\iota},\qquad D_i^\dagger=D_i,
\quad \langle Z^nf,D_i Z^nf\rangle=\langle f,D_i f\rangle.
\tag{NTR.4}
\]

This is an exact *native phase/translation* charge in its declared
adapter. Its orientation depends on the shift convention. Equation
(NTR.3) requires only the original matching; (NTR.4) does not install a
physical momentum observable or a laboratory action scale. The phase
completion and selected probes are those used in R35.3; a primitive
Hilbert-space momentum operator has not been assumed.
For an original real finite-support field its odd-shift expectation
vanishes; a nonzero signed phase reading requires an admitted
phase-valued preparation in the completed adapter. The delta packet
below is not claimed to carry a nonzero odd-shift charge.

## 2. NTR-T2: one exact step changes the total principal current

R36.3's source-derived \(P=(I+H_c)/2\), \(J=K_cH_c\) give a complete
pair \(a=Pf,\ b=-PJf\), inverse \(f=a+Jb\). At every address R36.5 has

\[
\rho=\|a\|^2+\|b\|^2,\qquad
j_x+j_y=\|a\|^2-\|b\|^2.
\tag{NTR.5}
\]

The exact observed continuation \(\mathcal M=\mathcal O Z\mathcal D\)
has lower-left block \(M_{21}=-PJZP\), by R36.4. The first Laurent jet
in R35.2, transported through R36.18, is

\[
\mathcal M(1+p,1+q)
=I+\tfrac12(H_o+K_o)p+\tfrac12(H_o-K_o)q
\pmod{(p,q)^2},
\quad
(M_{21})(1+p,1+q)=\tfrac12(p-q)I_V\pmod{(p,q)^2}.
\tag{NTR.6}
\]

Here \(H_o(a,b)=(a,-b)\), \(K_o(a,b)=(b,a)\), and \(V=\operatorname{im}P\).
Choose **any nonzero** \(e\in V\), and start with the finite-support field
\(a_0(z)=\delta_{z,0}e,\ b_0(z)=0\). The outgoing hidden reading is
\(b_1=M_{21}a_0\ne0\). Indeed, if its finitely many Laurent coefficients
all vanished on \(e\), then the \(p\)-derivative of
\(M_{21}(1+p,1+q)e\) would vanish, contradicting (NTR.6), where it is
\(e/2\).

The exact paired observer is a matching isometry and \(Z\) preserves its
norm. Hence, writing \(\mathcal S(f)=\sum_z(j_x(z)+j_y(z))\),

\[
\boxed{\mathcal S(f_0)=\|e\|^2,\qquad
\mathcal S(f_1)=\|e\|^2-2\|M_{21}\delta_0e\|^2
<\mathcal S(f_0).}
\tag{NTR.7}
\]

This is a strict one-step, **exact finite-source** counterexample; it
uses neither a leading smooth flow nor a nonnormalizable plane wave.
In particular the pair \((\sum j_x,\sum j_y)\) cannot be a universally
conserved translation charge. The proof does not require either component
separately to change, nor does it claim that every state has changing
current. The conserved quantities in (NTR.3) have different source types
from this quadratic role current.
The [NTR-2 coefficient audit](LOCALIZATION_COST.md) strengthens this
one-address result: every nonzero plus-cut seed becomes
complement-dominated after one exact source block, while a broad selected
square packet can make its hidden leakage arbitrarily small.

## 3. NTR-T3: controlled leading-mode current precession

The observed first generator in R36.18 is
\(\widetilde A(k)=\alpha H_o+\beta K_o\), where
\(\alpha=(k_x+k_y)/2\), \(\beta=(k_x-k_y)/2\). Choose a normalized
leading wave number \(\alpha^2+\beta^2=1\) and an internal unit vector
\(e\in V\). For the allowed finite-phase **leading-flow** mode with
initial pair \((e,0)\), R35.5 gives

\[
a(\tau)=(\cos\tau+\iota\alpha\sin\tau)e,\qquad
b(\tau)=\iota\beta\sin\tau\,e.
\tag{NTR.8}
\]

The common spatial phase has unit norm and cancels in bilinears. Put
\(s=j_x+j_y\), \(t=j_x-j_y=2\operatorname{Re}\langle a,b\rangle\).
Direct evaluation gives

\[
\boxed{\rho=1,\quad s=1-2\beta^2\sin^2\tau,\quad
t=2\alpha\beta\sin^2\tau,\quad
\mu_R^2=\rho^2-s^2-t^2=\beta^2\sin^2(2\tau).}
\tag{NTR.9}
\]

For \((k_x,k_y)=(7/5,1/5)\), \((\alpha,\beta)=(4/5,3/5)\).
At \(\tau=\arctan(4/3)\), \(s\) moves from \(1\) to \(337/625\),
\(t\) from \(0\) to \(384/625\), while \(\rho=1\) and
\(\mu_R^2=5184/15625\). This reproduces CGR-T4 by an explicit
precession law rather than a single endpoint.

For this fixed nonzero \(k\), either pure eigenband of the real symmetric
\(2\times2\) matrix \(\alpha H_o+\beta K_o\) has a **real** fixed
ratio between its two channels (including a zero-channel endpoint).
Thus each pure leading eigenband has \(\mu_R=0\), even with an arbitrary
internal vector; the nonzero deficit in (NTR.9) is generated by
interference of the two leading bands and the omitted imaginary overlap.
This statement is confined to the leading generator: the **exact** finite
\(Z(q)\) eigenprojectors have additional phase-dependent structure and
are not asserted to have zero real Gram deficit.

The wave profile in this section is a native completed phase probe, not a
finite global-norm field. Its bilinears are pointwise; (NTR.7) supplies
the independent exact global counterexample. Calling the oscillation a
measured particle effect would require a physical preparation and clock.

## 4. Interpretation and remaining gate

The complete observer's \(j\) is a velocity/transport **reading** in the
source count chart. It can change as retained role channels exchange,
even while exact source norm and translation overlaps stay constant.
The odd shift quadrature, when admitted, is a better **native candidate**
for a translation-generator reading, but a map from it to independently
measured momentum is open. R35's exact dispersion is nonlinear, and a
physical energy, conserved stress tensor, inertial mass, frame action and
rod/clock scale have not been derived here.

In particular neither \(W\) nor \(\langle D_i\rangle\) is a rest-mass
formula. R35's gapless \(Z(1,1)=I\) and [CCL-1's separately supplied rest
turn](../native-common-cone-limit/THEOREM.tex) remain distinct from the
state-dependent Gram determinant. A source-to-physical generator must
preserve these type distinctions, intertwine the exact finite dynamics,
and pass the independent calibration and negative controls recorded in
[CGR-1's physical gate](../native-cut-gram-cone/PHYSICAL_GATE.md).
