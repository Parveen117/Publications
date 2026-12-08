# QG-H107 — A simple projective shift fails a chiral toy bracket

8 December 2026. H103/H104 found the exact projective response of a moving ADM metric frame; H106 used a difference of two responses to make a spatial scalar. It is tempting to insert one connection into a single-chirality generator and claim that H97's \(c=1\) central return has disappeared. This packet tests that step in a specified **toy factorized algebra**. A multiplicative projective shift can tune away the c-number cocycle **or** preserve the coefficient of the shifted generator, but cannot do both for all frames. The actual ADM spatial generator includes **both** Maxwell chiralities and gravitational terms; this calculation does not establish an anomaly in its \(D\)-\(D\) bracket.

## 1. H107-T1: exact smeared bracket under declared assumptions

Work on H104's joint circle kinematic proposal, extending H97's periodic matter regulator, and use its positive metric coordinate \(X=X_A\). Let \(D_X[f]\) be an anomaly-free canonical representation of the H104 spatial metric generator, acting on the projective connection \(\mathfrak S[X]\) by
\[
\delta_f\mathfrak S
=f\mathfrak S'+2f'\mathfrak S+K(f),\qquad
K(f)=f'''+f'.                                      \tag{H107.1}
\]
This **anomaly-free** gravitational representation is an assumption for the test, not something proved for full ADM gravity. Let H97's chiral matter stress modes \(T[f]=\int_0^{2\pi}fT_m\,dx\) act on a commuting matter factor. Fix the convention
\[
\frac{[T[g],T[f]]}{i\hbar_*}
=T[h]+a\,C(g,f),\qquad
\frac{[D_X[g],D_X[f]]}{i\hbar_*}=D_X[h],
\]
\[
h=gf'-fg',\qquad C(g,f)=\int_0^{2\pi}g(f'''+f')dx,
\qquad a\ne0.                                      \tag{H107.2}
\]
The nonzero \(a\) is H97's selected \(c=1\) return expressed in the chosen smearing/normalization convention. Let \(\mathfrak S[f]=\int f\mathfrak S[X]dx\) act by multiplication. It commutes with \(T\) and with itself. Test the **most direct** one-parameter projective improvement
\[
G_b[f]=D_X[f]+T[f]+b\,\mathfrak S[f].                \tag{H107.3}
\]
\(T\) is only the **silent chiral** stress, not the complete Maxwell spatial-diffeomorphism generator. Thus \(G_b\) is a formal chiral toy generator, not H86/H87's sourced total ADM \(D\) or a derived null constraint. No field-dependent \(p_X\) coupling, opposite chirality, changed matter representation, or further gravitational anomaly is admitted in this test.

The exact bracket is
\[
\boxed{\frac{[G_b[g],G_b[f]]}{i\hbar_*}
=G_b[h]+b\,\mathfrak S[h]+(a+2b)\,C(g,f).}          \tag{H107.4}
\]
Since \(\mathfrak S[h]\) depends on the metric and \(C(g,f)\) is a c-number, no constant \(b\) closes **this toy bracket** as \(G_b[h]\) for all positive metric frames and all smears when \(a\ne0\). In particular \(b=-a/2\) removes the displayed central term but leaves \(-a\mathfrak S[h]/2\).

**Proof.** The two cross brackets between \(D_X\) and \(b\mathfrak S\) give
\[
\frac{[\mathfrak S[g],D_X[f]]
      +[D_X[g],\mathfrak S[f]]}{i\hbar_*}
=\int(g\,\delta_f\mathfrak S-f\,\delta_g\mathfrak S)dx
=2\mathfrak S[h]+2C(g,f).                            \tag{H107.5}
\]
For the homogeneous part, integration by parts yields
\(\int g(f\mathfrak S'+2f'\mathfrak S)=\mathfrak S[h]\);
the reversed term gives \(-\mathfrak S[h]\). The two inhomogeneous terms give \(2C\) since \(K\) is antisymmetric under periodic integration. Add the independent matter and metric brackets and subtract \(G_b[h]\). \(\square\)

## 2. H107-T2: independent witnesses for the two defects

At the flat frame \(X=x\), \(\mathfrak S=0\). With \(f=e^{2ix}\), \(g=e^{-2ix}\),
\[
C(g,f)=\int_0^{2\pi}e^{-2ix}(-6i)e^{2ix}dx
=-12\pi i\ne0.                                     \tag{H107.6}
\]
Thus closure at this frame requires \(a+2b=0\). Now choose a nearby positive metric frame sourced as in H104:
\[
X=x+\frac{\epsilon}{2}\sin2x,\qquad
A=(1+\epsilon\cos2x)^2,\qquad |\epsilon|<1.
\]
H104 gives \(\mathfrak S=-3\epsilon\cos2x+O(\epsilon^2)\). For \(f=1\), \(g=\sin2x\), one has \(C(g,f)=0\), \(h=-2\cos2x\), and
\[
\mathfrak S[h]=6\pi\epsilon+O(\epsilon^2)\ne0
\quad\text{for sufficiently small nonzero }\epsilon. \tag{H107.7}
\]
At \(b=-a/2\), the remaining defect is
\(-3\pi a\epsilon+O(\epsilon^2)\ne0\). The two witnesses demand incompatible \(b\)'s. Their independence makes the claim a bracket calculation, not an interpretation of zero-point energy.

## 3. Scope and constructive gate

This obstruction does **not** contradict H103's spatial covariance identity: a transformed stress tensor need not be a first-class constraint generator. H106's spatial scalar also does not close a chiral toy bracket. The result assumes a single matter chirality, factorization, commuting \(X_A\) and matter at equal time, an anomaly-free metric \(D_X\), and a *multiplicative* projective improvement. The actual Maxwell spatial generator contains the opposite chirality; its central contributions must be checked together before making any claim about coupled \(D\)-\(D\). A joint representation can also use a source-derived \(p_X\)-dependent anomaly potential, mixed matter–metric ordering, gravitational quantum terms, a different regulator, or a different physical state construction. Each proposal must check \(D\)-\(D\), \(D\)-\(H\), \(H\)-\(H\), and Gauss on one common domain and match H93's nonperiodic geometry. The Kuchař–Torre parametrized-field precedent uses a genuine embedding-dependent construction; its anomaly potential is not automatically the simple shift (H107.3). [Sources and verification](SOURCE_MAP.md).
