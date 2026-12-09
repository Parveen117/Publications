# NTR-2 — Localization cost of the complementary cut

9 December 2026. The [translation/current separation](THEOREM.md) proves
that the exact R35 source can move a plus-cut packet into its complementary
R36 reading while preserving total matching. This note quantifies that
exchange for two **selected finite-support packet families**. The source is
[R35's nine-term Laurent continuation and positive defect](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md)
with the [R36 complete observer and exact observed block
law](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md).
No apparatus localization or quantum uncertainty relation is assumed.

## 1. The exact hidden-cut block

On the unwrapped component-address plane, the complete R36 observer maps
the sixteen-role field to a pair \((a,b)\) in \(V\oplus V\), where
\(V=\operatorname{im}P\) is the eight-role plus cut. Its exact one-step
continuation is \(\mathcal M=\mathcal O Z\mathcal D\). Let
\(M_{21}=-PJZP\) denote its plus-to-complement block, including component
shifts. R35.2 gives \(Z\) support within
\(\{-1,0,1\}^2\), and R36.18 gives its observed first Laurent jet:

\[
M_{21}(1+p,1+q)=\tfrac12(p-q)I_V
 \pmod{(p,q)^2}.
\tag{NTR2.1}
\]

Write \(M_{21}=\sum_{i,j=-1}^{1}C_{ij}S_x^iS_y^j\); coefficients may be zero.
When used as full sixteen-role matrices below, set
\(C_{ij}=-PJZ_{ij}P\), which extends the \(V\to V\) block by zero
off the plus-cut space.
Equation (NTR2.1) says exactly

\[
\sum_{i,j}C_{ij}=0,\qquad
\sum_{i,j}iC_{ij}=\tfrac12 I_V,\qquad
\sum_{i,j}jC_{ij}=-\tfrac12 I_V.
\tag{NTR2.2}
\]

For a finite plus-only initial field \(a_0\), the hidden reading after
one step is \(b_1=M_{21}a_0\). The observed map is a matching isometry.
Consequently, for \(N=\|a_0\|^2\) and the total signed
principal-current component \(\mathcal S=\sum_z(j_x+j_y)\),

\[
\mathcal S_0=N,\qquad
\mathcal S_1=N-2\|b_1\|^2.
\tag{NTR2.3}
\]

This is the native exchange between two retained readings, not measured
momentum transfer.

## 2. NTR2-T1: every one-address packet pays a positive complement cost

Take \(a_0(z)=\delta_{z,0}e\), \(b_0=0\), with **any**
\(e\in V\setminus\{0\}\), and set \(N=\|e\|^2\).
The nine possible outgoing hidden coefficients are \(v_{ij}=C_{ij}e\).
Their distinct component addresses give
\(\|b_1\|^2=\sum_{i,j}\|v_{ij}\|^2\), independent of the chosen shift
orientation. By (NTR2.2),

\[
\sum_{i,j}iv_{ij}=\tfrac12e,\qquad
\sum_{i,j}jv_{ij}=-\tfrac12e.
\tag{NTR2.4}
\]

Define the comparison ledger \(w_{ij}=(i-j)e/12\).
On the \(3\times3\) support square,
\(\sum i^2=\sum j^2=6\) and \(\sum ij=0\). Therefore
\(\sum\|w_{ij}\|^2=N/12\), while (NTR2.4) gives
\(\sum\operatorname{Re}\langle v_{ij},w_{ij}\rangle=N/12\).
Expanding nine positive matching squares yields the **exact identity**

\[
\boxed{\|b_1\|^2
 =\frac{N}{12}+
 \sum_{i,j=-1}^{1}
 \left\|C_{ij}e-\frac{i-j}{12}e\right\|^2
\ \geq\ \frac{N}{12}.}
\tag{NTR2.5}
\]

This is the orthogonal two-moment bound in direct native square form.
It is optimal **from the stated support and first-jet moments alone**;
the actual R35/R36 coefficients can make the residual strictly positive.
By (NTR2.3),

\[
\boxed{\mathcal S_0-\mathcal S_1=2\|b_1\|^2
\geq \frac{N}{6},\qquad \mathcal S_1\leq\frac56N.}
\tag{NTR2.6}
\]

The result uses one exact finite source step and an arbitrary nonzero
plus-cut role vector. It is not a small-phase or plane-wave approximation.

### Full source coefficients strengthen the bound to a cut-contrast reversal

The nine **actual** R35/R36 Laurent coefficients give more than the
support-and-jet lower bound. In the source's exact rational role adapter,
define on the complete coefficient space

\[
Q=\sum_{i,j=-1}^{1} C_{ij}^{\dagger}C_{ij},\qquad
T=128Q-81P.
\tag{NTR2.7}
\]

Direct exact multiplication of the pinned R35 parity-block rule and R36
observer yields

\[
P^{\dagger}=P,\quad P^2=P,\quad Q=PQP,\quad
T^{\dagger}=T,\quad T^2=50P,\quad
\operatorname{rank}P=8,\quad \operatorname{tr}T=0.
\tag{NTR2.8}
\]

The [standalone exact-rational finite-source replay](certificates/NTR2_finite_source.py)
constructs the nine sixteen-role coefficients from the pinned source
formulas and checks (NTR2.8), finite unitarity and the R35 native
coefficient ledger. It is a transcription with source pins and frozen
summary crosschecks, not an execution of the original full upstream
Node/R18–R36 verification chain. The identity (NTR2.8) is the finite
coefficient claim that can be audited independently in the script.

For any \(e\in V=\operatorname{im}P\), (NTR2.8) gives
\(\|Te\|^2=50\|e\|^2\). Cauchy–Schwarz therefore proves the
**source-specific stronger inequality**

\[
\boxed{\|b_1\|^2=\langle e,Qe\rangle
\geq\frac{81-5\sqrt2}{128}N>\frac12N,
\qquad
\mathcal S_1\leq\frac{-17+5\sqrt2}{64}N<0.}
\tag{NTR2.9}
\]

Thus an exactly one-address, plus-only packet becomes
**complement-dominated after one native source block** for every
nonzero plus-cut role vector. This is an exact native current-contrast
reversal, not a particle mass, observed transition probability or
universal cost of every cut. The real completion of (NTR2.8) has
\(Q|_V\) eigenvalues \((81\pm5\sqrt2)/128\), each fourfold,
but (NTR2.9) needs only positivity and the displayed square identity.
As one reproducible rational witness, taking \(e=P\mathrm{coord}_0\)
gives \(N=3/4\), \(\|b_1\|^2=31/64\), and
\(\mathcal S_1=-7/32\) from \(\mathcal S_0=3/4\).

## 3. NTR2-T2: spreading a selected packet reduces the cost

Choose a unit \(e\in V\). For an integer \(M\geq1\), put \(a_M=e/M\)
on the \(M\times M\) square \(0\leq x,y<M\), zero elsewhere, and
\(b_M=0\). Thus \(\|a_M\|^2=1\). With
\(\Delta_i=S_i-I\), the scalar-shift positive cost of R35.1 is

\[
L_*=(Z-I)^\dagger(Z-I)
=\tfrac12(\Delta_x^\dagger\Delta_x+
          \Delta_y^\dagger\Delta_y)
-\tfrac1{16}(\Delta_x^\dagger\Delta_x)
              (\Delta_y^\dagger\Delta_y).
\tag{NTR2.10}
\]

The unwrapped boundary of the square has \(2M\) nonzero unit-shift
differences in each direction, each of squared size \(1/M^2\), and
four nonzero double differences at its corners. Hence

\[
\|\Delta_x a_M\|^2=\|\Delta_y a_M\|^2=\frac2M,
\qquad
\|\Delta_x\Delta_y a_M\|^2=\frac4{M^2},
\]
\[
\boxed{W(a_M):=\langle a_M,L_*a_M\rangle
=\|(Z-I)a_M\|^2
=\frac2M-\frac1{4M^2}.}
\tag{NTR2.11}
\]

The second readout \(-PJ\) is a norm contraction and kills an input in
\(V\): \((-PJ)a_M=0\). Therefore

\[
\boxed{0\leq\|M_{21}a_M\|^2
=\|(-PJ)(Z-I)a_M\|^2
\leq W(a_M)=\frac2M-\frac1{4M^2}\longrightarrow0.}
\tag{NTR2.12}
\]

Its total signed-current contrast obeys
\[
0\leq \mathcal S_0-\mathcal S_1
=2\|M_{21}a_M\|^2
\leq\frac4M-\frac1{2M^2}.
\tag{NTR2.13}
\]

At \(M=1\), the localization bounds (NTR2.5) and (NTR2.9) are the
informative side. As \(M\) grows, the explicit finite step cost
(NTR2.11) controls the
hidden reading through the packet boundary. The exact source still has
finite-support corner amplitudes, so this vanishing *norm fraction* is
not an exact causal-front theorem.

## 4. Scope of the relation

These two packet calculations expose a source-specific relation between
address localization and loss of one cut's readout. The lower bound is
for a **single-address, plus-only** packet; the upper bound is for an
**equal-amplitude square** packet. Neither is a universal inequality
between position and physical momentum, nor a derivation of
\(\hbar\), measurement disturbance, collapse, inertial mass or gravity.
Changing the address schedule, observer cut, source continuation or
packet shape changes the problem and requires a new proof. An operational
uncertainty claim would additionally need calibrated rods and clocks,
physical preparation/readout maps and independently measured conjugate
observables.
