# QG-H83 — The first surviving Weyl contact term in the selected local Einstein chart

8 December 2026. H82 proves that retaining a growing canonical variation band repairs **each specified finite classical bracket coefficient at a zero-padded base**. It also identifies order five as the first place where polynomial degree no longer excludes a higher Weyl/Moyal contraction. Here the actual order-five contraction is computed. It survives for two different admitted lapse frequencies **even when the H82 classical padding rule is met**. This is an exact ordering defect of the selected finite Fourier/Weyl tangent-action model, not a theorem that quantum gravity or a different ordering has an anomaly.

## 1. Source and selected action

Use H68/H70/H82's x-dependent diagonal ADM chart on the unit three-torus, with real Fourier modes \(\mathcal E_L\), \(\Lambda=0\), \(\kappa_g>0\), and canonical coefficient brackets

\[
\{u(x),P(y)\}_L=\Pi_L(x,y),\qquad
\{t(x),R(y)\}_L=\tfrac12\Pi_L(x,y),\qquad
\Pi_L(x,y)=\sum_{m=-L}^{L}e^{2\pi im(x-y)}.             \tag{H83.1}
\]

The fields are coefficient variables for \(q=\operatorname{diag}(1+\epsilon u,1+\epsilon t,1+\epsilon t)\) and \(\pi=\epsilon\operatorname{diag}(P,R,R)\). The pulled-back **physical** one-form has an \(\epsilon^2\) factor; \(\hbar_{\rm eff}\) is H68's selected tangent-action value, not an independently derived physical constant. Weyl quantization acts on the common finite-dimensional Schwartz core. As in H82, define the *formal* order-\(n\) coefficient sum

\[
\mathfrak C_L^{(n)}(N,M)
=\frac{1}{i\hbar_{\rm eff}}
 \sum_{a+b=n+2}[\widehat H_a[N],\widehat H_b[M]],\qquad
\mathcal B_L^{(n)}(N,M)
=\sum_{a+b=n+2}\{H_a[N],H_b[M]\}_L.                    \tag{H83.2}
\]

This notation incorporates the classical \(\epsilon^{-2}\) symplectic bookkeeping. It is **not** a coefficient identity for the full fixed-\(\hbar_{\rm phys}\) quantum Hamiltonian.

## 2. H83-T1: exact third Moyal contraction

The only candidate at \(n=5\) is \(H_3\) against \(H_4\): a pair involving \(H_1\) or \(H_2\) has no third derivative. The purely geometric terms carry no momentum, while each kinetic monomial has two momenta; so the geometric/kinetic pairs also have no third contraction. From H70.2 and H82.2 the *kinetic* local polynomials, without their common \(\kappa_g\) factor, are

\[
\begin{split}
f_3&=(\tfrac32u-t)P^2-2uPR,\\
f_4&=(\tfrac38u^2-\tfrac32ut+t^2)P^2+\tfrac12u^2PR.
\end{split}                                                 \tag{H83.3}
\]

Write \(\Lambda_0=\partial_u\otimes\partial_P-\partial_P\otimes\partial_u+
\tfrac12(\partial_t\otimes\partial_R-\partial_R\otimes\partial_t)\) for the local canonical bidifferential contraction, acting between two independent copies of the variables before identifying their values. Direct differentiation gives

\[
\boxed{\Lambda_0^3(f_3,f_4)=\tfrac32(19P+6R).}        \tag{H83.4}
\]

Only terms with one coordinate and two momentum derivatives on \(f_3\) contribute. Every cross-position derivative pair carries one \(\Pi_L(x,y)\); three pairs produce \(\Pi_L(x,y)^3\). Define the finite, self-adjoint convolution

\[
(C_LF)(y)=\int_0^1 \Pi_L(x,y)^3F(x)\,dx.               \tag{H83.5}
\]

Antisymmetrizing the \((H_3[N],H_4[M])\) and \((H_4[N],H_3[M])\) contractions, and using
\([{\rm Op_W}(F),{\rm Op_W}(G)]/(i\hbar_{\rm eff})
={\rm Op_W}(\{F,G\}-\hbar_{\rm eff}^2\Lambda^3(F,G)/24+\cdots)\),
proves the **exact** order-five identity on the finite Schwartz core:

\[
\boxed{\mathfrak C_L^{(5)}(N,M)
=\operatorname{Op}_{\rm W}\!\left(
  \mathcal B_L^{(5)}(N,M)
  -\frac{\kappa_g^2\hbar_{\rm eff}^2}{16}
   \left\langle(19P+6R)\big[M(C_LN)-N(C_LM)\big]\right\rangle
  \right).}                                           \tag{H83.6}
\]

The displayed term is the **entire** higher Moyal correction at this coefficient order: \(H_3\) has total polynomial degree three, so contractions of fifth or higher order vanish. It is linear in the momentum variables and depends on the two lapse frequency channels.

## 3. H83-T2: a cutoff-independent low-frequency witness

For \(|m|\le L\), direct counting of three integers in \([-L,L]\) whose sum is \(m\) gives the eigenvalue

\[
C_Le^{2\pi imx}=c_L(m)e^{2\pi imx},\qquad
c_L(m)=3L(L+1)+1-m^2.                                 \tag{H83.7}
\]

Indeed, for \(0\le m\le L\), shift each of the three integers by \(L\) and use inclusion-exclusion:
\(c_L(m)=\binom{m+3L+2}{2}-3\binom{m+L+1}{2}\);
negative \(m\) follows by symmetry. This gives (H83.7) without an asymptotic approximation.

In particular \(c_L(1)-c_L(2)=3\) for **every \(L\ge2\)**. Take
\[
N=\cos(2\pi x),\quad M=\cos(4\pi x),\quad
P=\cos(2\pi x),\quad R=u=t=0,                         \tag{H83.8}
\]
regarding the fields as a zero-padded \(\mathcal E_2\) base. Then
\[
M(C_LN)-N(C_LM)=3NM,\qquad
\langle PNM\rangle=\tfrac14.
\]
The H82 order-five classical padding condition is met for \(K=j=2\) by **any \(L\ge6\)**. At this base \(A=B=1\), so the exact continuum spatial generator \(D[(NM'-MN')/A]\) contains only order \(\epsilon^1\). H82.6 therefore gives \(\mathcal B_L^{(5)}=0\) at the padded base. Nevertheless, the Weyl symbol of the difference from the Weyl-quantized classical coefficient is

\[
\boxed{\left[
 \mathfrak C_L^{(5)}(N,M)
 -\operatorname{Op}_{\rm W}\big(\mathcal B_L^{(5)}(N,M)\big)
\right]_{\rm symbol,\ (H83.8)}
=-\frac{57}{64}\kappa_g^2\hbar_{\rm eff}^2\ne0,
\qquad L\ge6.}                                       \tag{H83.9}
\]

The bracket notation on the left means **evaluate the Weyl symbol at this phase-space datum**; it is not an instruction to set high quantum operators to zero. Because the correction is a nonzero linear polynomial in \(P,R\), it is also a nonzero operator on the finite common domain. Its coefficient on this low-frequency witness does not shrink merely by increasing the sharp Fourier pad. A normalized finite-mode Gaussian with mean momentum \(P=\cos(2\pi x)\), \(R=0\) gives the same expectation for the *difference operator*, since that operator is linear.

## 4. H83-T3: local form and a classical constraint-surface control

On *admitted* lapse modes \(\mathcal E_j\subseteq\mathcal E_L\), (H83.7) gives
\[
C_LF=\big[3L(L+1)+1\big]F+\frac{F''}{4\pi^2}.
\]
The common scalar multiple cancels in \(M(C_LN)-N(C_LM)\). With \(V=NM'-MN'\), its derivative is \(V'=NM''-MN''\), so (H83.6)'s additional symbol simplifies to the exact, cutoff-independent **fixed-chart** expression
\[
\boxed{\mathfrak M^{(5)}(N,M)
=\frac{\kappa_g^2\hbar_{\rm eff}^2}{64\pi^2}
 \left\langle(19P+6R)V'\right\rangle,\quad
 N,M\in\mathcal E_j,\ L\ge j.}                       \tag{H83.10}
\]
Here \(\mathfrak M^{(5)}\) denotes only the extra Moyal symbol, not a new physical diffeomorphism generator. The unit-circle coordinate and sharp spectral cutoff determine its coefficient; fixed-chart locality does not make it a generally covariant law.

There is a stronger control on the **classical constraint surface**. In (H83.8), replace the momentum datum by \(P=0,\ R=\cos(2\pi x)\), while keeping \(u=t=0\). The spatial metric is exactly flat and \(\pi^{ij}=\epsilon\operatorname{diag}(0,R,R)\). The ADM Hamiltonian density vanishes *pointwise* because
\(\pi^{ij}\pi_{ij}-\pi^2/2=2\epsilon^2R^2-(2\epsilon R)^2/2=0\); all momentum constraints vanish because \(\partial_j\pi^{ij}=0\). Thus every **classical** \(H[N]\) and \(D[\xi]\) is zero at this datum. But (H83.6) gives
\[
\boxed{\mathfrak M^{(5)}(N,M)\big|_{P=0,\ R=\cos(2\pi x)}
=-\frac{9}{32}\kappa_g^2\hbar_{\rm eff}^2\ne0,
\qquad L\ge6.}                                       \tag{H83.11}
\]
The full classical order-five bracket is zero here and H82 padding restores its finite-chart coefficient. Equation (H83.11) shows that the chosen bare-Weyl contact symbol is not simply a multiple of the **classical** diffeomorphism constraint on this chart. A point on the classical constraint surface does **not** supply a quantum state annihilated by constraint operators, so this is not a physical on-shell quantum anomaly theorem.

## 5. Recognition meaning and remaining gates

The term counts three canonical contraction paths through the retained band. The two lapse frequencies have different path multiplicities: their difference is \(2^2-1^2=3\), independent of the pad once the low modes fit. H82's **classical** memory rule retains enough variation channels to repair the ordinary Poisson bracket; H83 shows that this alone does not fix the selected Weyl ordering. One must specify and verify an ordering counterterm, a different regulator/representation, or a compatible source-derived operator law before calling the local quantum algebra closed. The frequency-square count does **not** derive a prime cycle, a universal vacuum structure or a new gravitational force.

The result uses the formal coefficient model, off-shell local diagonal data, the sharp Fourier projector and ordinary Weyl ordering. It neither establishes a regulator-independent anomaly nor rules out a physical quantum constraint algebra, a native recognition/coframe adapter, renormalized states, a Dirac quotient, gravitons or an experiment. The fixed-action scaling caveat of H68/H81/H82 remains decisive. [Source and verification](SOURCE_MAP.md).
