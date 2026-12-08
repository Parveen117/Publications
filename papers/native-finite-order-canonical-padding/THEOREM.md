# QG-H82 — Finite-order canonical padding across the local Einstein bracket

8 December 2026. H81 gives the **sharp** \(K+j\) canonical padding for H70's next normal–normal bracket coefficient when base fields have Fourier band \(K\) and lapses have fixed band \(j\). The order of a bracket calculation is itself a recognition contract: a finite cut must retain the directions that its *variations* can reach, even when their base amplitudes vanish. This packet proves an **all-finite-order classical padding rule** for the same x-dependent diagonal 3+1 Einstein chart, and locates exactly how far the associated finite-mode Weyl commutator is protected by polynomial degree. No all-order quantum representation is inferred.

## 1. Exact local source and formal coefficient domain

Work on H68's unit three-torus with \(x=x_1\), \(\Lambda=0\), \(\kappa_g>0\). The invariant plane chart and its canonical one-form are

\[
q=\operatorname{diag}(A,B,B),\quad
\pi^{ij}=\operatorname{diag}(\Pi,\mathcal R,\mathcal R),\quad
\Theta=\langle \Pi\,\delta A+2\mathcal R\,\delta B\rangle ,
\]
\[
A=1+\epsilon u,\quad B=1+\epsilon t,\quad
\Pi=\epsilon P,\quad \mathcal R=\epsilon R.                \tag{H82.1}
\]

The exact H68 curvature density and H70 kinetic density give, before expanding,

\[
\begin{split}
\sqrt q\,{}^{(3)}R
&=-\frac{2B''}{\sqrt A}
  +\frac{(B')^2}{2\sqrt A B}
  +\frac{A'B'}{A^{3/2}},\\
H[N]
&=\left\langle N\left[
\kappa_g\epsilon^2\left(\frac{A^{3/2}P^2}{B}
                         -4\sqrt A\,PR\right)
-\frac{\sqrt q\,{}^{(3)}R}{2\kappa_g}
\right]\right\rangle .
\end{split}                                                 \tag{H82.2}
\]

For any fixed smooth \(u,t\), take \(\epsilon\) in a sufficiently small real interval so \(A,B>0\). Equivalently, work with the formal Taylor coefficients at zero; \(\epsilon\) is a post-cut tangent bookkeeping parameter, **not** the framework's lambda operator carrier or an elapsed time. Let \(H[N]=\sum_{r\ge1}\epsilon^r H_r[N]\). At every *finite* order \(r\), (H82.2) yields a local differential polynomial \(H_r[N]\) homogeneous of **total tangent-field degree \(r\)**: \(u,t\) and each of their spatial derivatives count one, and \(P,R\) count one. The kinetic monomials have momentum degree exactly two; curvature monomials have momentum degree zero.

The full smooth Einstein bracket imported by H59 applies to this invariant chart. Indeed the data and lapses are fixed by translations in \(y,z\) and the quarter-turn of the square \(y,z\) torus; the corresponding Hamiltonian variations are tangent to the fixed-point chart, and (H82.1) is its nondegenerate restricted one-form. Equivalently, the full off-shell bracket can be restricted after variation. The exact reduced shift generator is

\[
D[v]=\left\langle v(P_{\rm phys}A'+2\mathcal R B')
                   +2P_{\rm phys}A v'\right\rangle,
\quad P_{\rm phys}=\epsilon P,\quad
v=\frac{NM'-MN'}{A}.                                     \tag{H82.3}
\]

Thus \(\{H[N],H[M]\}=D[(NM'-MN')/A]\) for this x-dependent lapse family, with H59's sign convention. H68 and H70 explicitly check its first two nontrivial tangent coefficients.

## 2. H82-T1: an all-finite-order support rule

Let \(u,t,P,R\in\mathcal E_K\) and \(N,M\in\mathcal E_j\), with integers \(K\ge j\ge1\). For a chosen finite \(L\ge K\), **embed** the base fields in the canonical chart \(\mathcal E_L\) by zero-padding their higher coordinates. Take derivatives of the *full* coefficient functionals \(H_r[N]\) in all \(\mathcal E_L\) canonical directions before substituting that padded datum.

At the \(\mathcal E_K\) base, each functional derivative of \(H_r[N]\) is a sum of products of at most \(r-1\) base fields or their derivatives and one lapse or its derivatives. Integration by parts can move derivatives but does not enlarge Fourier support. Hence, for every one of the four canonical field derivatives,

\[
\operatorname{supp}\widehat{\delta H_r[N]}
 \subseteq\{|m|\le j+(r-1)K\}.                         \tag{H82.4}
\]

This bound is uniform over all base data and lapse coefficients in their stated bands. It also applies to \(r=1\), whose field derivative has support at most \(j\). No finite-\(\epsilon\) approximation is substituted for the exact local density.

The physical bracket's common \(\epsilon^{-2}\) symplectic factor means its order-\(\epsilon^n\) coefficient pairs the \(H_a,H_b\) gradients with \(a+b=n+2\). For any such pair put \(x=a-1,y=b-1\), so \(x+y=n\). An \(\mathcal E_L\) contraction differs from the unrestricted one by the inner product of **both** omitted gradient parts. If \(L\ge j+\min(x,y)K\), at least one omitted part vanishes by (H82.4), and that pair's contraction is exact. Since \(\max_{x+y=n}\min(x,y)=\lfloor n/2\rfloor\), every pair is exact under the single finite-order rule

\[
\boxed{L\ge L_n(K,j):=j+\lfloor n/2\rfloor K,
\qquad n\ge2,\quad K\ge j\ge1.}                        \tag{H82.5}
\]

Write \(\mathcal B_L^{(n)}\) for the order-\(\epsilon^n\) bracket coefficient computed in the \(\mathcal E_L\) canonical chart and *then* evaluated at the padded \(\mathcal E_K\) datum. Exact H59 closure and the pairwise support argument prove

\[
\boxed{\mathcal B_L^{(n)}(N,M)\big|_{\mathcal E_K\text{ base}}
 =[\epsilon^n]D[(NM'-MN')/A]\big|_{\mathcal E_K\text{ base}},
\quad L\ge L_n(K,j),\quad n\ge2.}                     \tag{H82.6}
\]

For \(n=1\), \(L\ge K\) already contains the base and the \(H_1\) gradient has support \(j\le K\). The \(n=2\) case gives \(L_2=K+j\), exactly H81.19; H81.20 proves that **this one order is sharp** among contiguous pads. The next examples are \(L_3=K+j\), \(L_4=2K+j\), \(L_5=2K+j\). These are **sufficient** finite-order bands; no universal minimality claim is made for \(n\ge3\). At each finite order the construction is algebraic on trigonometric polynomials and uses no primitive limit or clock.

## 3. H82-T2: the first quantum ordering boundary

Quantize the polynomial \(H_r[N]\) in a chosen finite \(\mathcal E_L\) Schrödinger chart by Weyl ordering, with the same \(\hbar_{\rm eff}\) and common Schwartz domain as H68. The finite-dimensional Moyal formula expresses each commutator divided by \(i\hbar_{\rm eff}\) as the Weyl operator of the Poisson bracket plus odd higher contractions, starting with a term containing three derivatives of **each** polynomial.

For \(n\le3\), every pair \(a+b=n+2\) has \(a\le2\) or \(b\le2\), so no third contraction exists. At \(n=4\), the only new candidate is \(H_3\) paired with \(H_3\). Every cubic monomial of \(H_3\) is either purely geometric with momentum degree zero and coordinate degree three, or kinetic with momentum degree two and coordinate degree one. For two geometric monomials there are no momentum derivatives; for a geometric/kinetic pair there are at most two; for two kinetic monomials there are only two coordinate factors in total. Each case lacks the three canonical momentum *and* three coordinate derivatives needed for the third Moyal contraction. Higher odd contractions also vanish by degree. Define the **formal tangent-action coefficient** (with H68's coefficient CCR)

\[
\mathfrak C_L^{(n)}(N,M):=\frac1{i\hbar_{\rm eff}}
 \sum_{a+b=n+2}[\widehat H_a[N],\widehat H_b[M]].
\]

The index shift by two comes from the physical symplectic form's \(\epsilon^2\) factor. This definition is a sum of coefficient-operator commutators at fixed selected \(\hbar_{\rm eff}\), **not** the literal \(\epsilon^n\) coefficient of a full fixed-action quantum commutator. Therefore on the finite common Schwartz core,

\[
\boxed{\mathfrak C_L^{(n)}(N,M)
=\operatorname{Op}_{\rm W}\left(
 \sum_{a+b=n+2}\{H_a[N],H_b[M]\}_{L}\right),
\qquad 1\le n\le4,}                                     \tag{H82.7}
\]

This coefficient identity is not a convergent full operator series. Combined with H82.6, its Weyl symbol evaluated at **padded base data** equals the classical ADM right-hand coefficient for \(n=2,3,4\) when the respective finite \(L_n\) is retained. As H71 and H81 emphasize, substituting zero high coordinates into an operator symbol is **not** an operator identity on the enlarged Hilbert space or a physical invariant subspace.

At \(n=5\), a cubic kinetic monomial \(q\,p^2\) and a quartic kinetic monomial \(q^2p^2\) have sufficient total coordinate and momentum degrees for a third Moyal contraction. The degree argument alone no longer eliminates it. This marks the first **unresolved candidate order**, not proof of a nonzero quantum anomaly: lapse antisymmetry and the complete terms might still cancel. Its actual finite-mode coefficient, a compatible operator domain and the full physical quotient require a separate calculation.

## 4. What the order rule says about recognition

The minimum channel set depends on which relation is requested. H80's moving observer changes a selected finite recognition floor. H81 shows the *next local* ADM coefficient needs exactly \(K+j\) canonical variation band at base \(\mathcal E_K\) and shows why a raw Gaussian quantum transfer fails. H82 supplies an ordered **finite-level construction**: specify a coefficient order \(n\), retain the sufficient band \(L_n\), compute all canonical variations, and only then specialize to the base record. Moving the base to the enlarged space changes the next obligation; no one finite band closes its own nonlinear products. The retained complementary paths must be carried into any native full-lambda coframe/action adapter rather than treated as a quotient that deletes them.

This is a proof about the selected Einstein ADM formal tangent family and a finite-order Weyl symbol. It does not prove a native source-derived action, an all-mode local operator algebra, a fixed-action quantum continuum, a Dirac physical Hilbert space, a universal minimum vacuum, or empirical quantum gravity. [Sources and review map](SOURCE_MAP.md).
