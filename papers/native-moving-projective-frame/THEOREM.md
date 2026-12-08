# QG-H103 — A moving projective frame for the local current return

8 December 2026. H97 found the standard \(c=1\)
Virasoro return in a chosen chiral Maxwell
regulator. H98–H102 solved and explored
selected **integrated** balances but did
not remove that local term. H86 has a
state-map frame fixed at \(Q=x\), with a
compensator for ordinary tensor
transformations. This packet asks a more
specific question: if a longitudinal
state-map coordinate is promoted to a
moving scalar \(X\), is there an exact
geometric response with the
\(m^3-m\) transformation needed by
the matter current? The circle
Schwarzian supplies such a
*kinematic projective connection*.
Its transformation is checked for
all smooth reparametrizations; it
does not by itself solve the
Hamiltonian constraint or derive
a new gravitational action.

## 1. H103-T1: an exact finite composition law

Work on H97's **periodic matter
regulator** with dimensionless circle
coordinate \(x\) of period \(2\pi\).
Introduce a **candidate** smooth,
orientation-preserving longitudinal
state map \(X\), with
\(X(x+2\pi)=X(x)+2\pi\) and \(X'>0\).
It is an extra dynamical proposal,
not already a canonical field in H86.
Define its projective response
\[
\boxed{
\mathfrak S[X](x)
=\frac{X'''}{X'}
-\frac32\left(\frac{X''}{X'}\right)^2
+\frac12\bigl((X')^2-1\bigr).}                      \tag{H103.1}
\]
For any such circle diffeomorphism
\(\varphi\), the *exact* composition
law is
\[
\boxed{
\mathfrak S[X\circ\varphi]
=(\varphi')^2
\mathfrak S[X]\circ\varphi
+\mathfrak S[\varphi].}                             \tag{H103.2}
\]
At the marked frame \(X(x)=x\),
\(\mathfrak S[X]=0\). Thus the
response is zero as a *value*
there, while its response to a
moving observation frame is
generally nonzero.

**Proof.** The Schwarzian
\(\{X,x\}=X'''/X'
-3(X''/X')^2/2\) obeys the
standard chain rule
\(\{X\circ\varphi,x\}
=(\varphi')^2\{X,\varphi\}
+\{\varphi,x\}\).
Separately,
\(\frac12[(X\circ\varphi)'^2-1]
=(\varphi')^2
\frac12[(X')^2-1]\circ\varphi
+\frac12[(\varphi')^2-1]\).
Add the two identities. \(\square\)

## 2. H103-T2: the precise spatial covariance repair

Under a small spatial reparametrization
\(\varphi(x)=x+\epsilon f(x)\) with
\(\delta_fX=fX'\), (H103.2) gives
\[
\boxed{
\delta_f\mathfrak S[X]
=f\mathfrak S'[X]+2f'\mathfrak S[X]
+f'''+f'.}                                         \tag{H103.3}
\]
The \(f'''\) term is the local
projective response; the \(f'\)
term supplies the circle/cylinder
reference which has Fourier
factor \(m^3-m\). Indeed for
\(f_m=e^{imx}\),
\((f_m'''+f_m')
=-i(m^3-m)f_m\), and
the \(m=0,\pm1\) global modes
have no inhomogeneous term.

Write the normal-ordered H97
chiral matter stress transformation
in a convention where its
nonzero anomaly coefficient
\(a_{\rm mat}\) is defined by
\[
\delta_f T_m
=fT_m'+2f'T_m
+a_{\rm mat}(f'''+f').                              \tag{H103.4}
\]
The chosen current normalization
and normal-ordering reference
fix \(a_{\rm mat}\); its nonzero
\(c=1\) content is witnessed
directly by H97's \(m=2\)
vacuum commutator. Declare
\[
\boxed{
\mathcal T_{\rm cov}
=T_m-a_{\rm mat}\mathfrak S[X].
}                                                   \tag{H103.5}
\]
Then **if \(X\) is transformed
as the proposed scalar in the
same generator action**,
\[
\boxed{\delta_f\mathcal T_{\rm cov}
=f\mathcal T_{\rm cov}'
+2f'\mathcal T_{\rm cov}.}                           \tag{H103.6}
\]
This is an exact cancellation of
the *spatial transformation
inhomogeneity* in the selected
chiral representation. A
fixed \(X=x\) substituted **before**
varying would set both the
connection and its variation
to zero, losing the required
\(f'''+f'\) compensator.

**Proof.** Differentiate
(H103.2) at the identity for
(H103.3), then subtract
\(a_{\rm mat}\) times (H103.3)
from (H103.4). A separate
symbolic derivative check
of (H103.1) for arbitrary
smooth \(X,f\) gives zero
residual in (H103.3).
\(\square\)

## 3. What this does and does not cancel

The projective connection is
standard geometry and the
\(c=1\) current algebra is
standard chiral quantum field
theory. The new **typed test**
for this research chain is the
explicit location of the missing
moving-frame degree and its
all-reparametrization
covariance requirement.

H86's \(Q_{a\mu}=x^\mu\) is a
selected *gauge-fixed state map*,
not an independently admitted
physical embedding field with
canonical momentum. To realize
(H103.6) in coupled quantum
gravity one must supply:

1. a source-derived action and
   conjugate for \(X\), with the
   correct frame transformation;
2. a joint domain and ordering
   for the metric, \(X\), Maxwell
   current and local constraints;
3. the cross commutators that
   turn a spatially covariant
   \(\mathcal T_{\rm cov}\) into
   actual \(H\)-\(H\), \(D\)-\(H\),
   \(D\)-\(D\) and Gauss closure;
4. a fixed-\(\hbar_{\rm phys}\)
   and continuum/boundary test.

Subtracting a function of \(X\)
from a matter stress **without**
giving \(X\) a generator action
would leave the matter
commutator unchanged. Thus
(H103.6) is not a claim that
H97's local constraint algebra
has already become anomaly-free.
H84's separate order-five
finite-Weyl gravitational contact
is also not identified with
this \(c=1\) circle current term.

The relevant precedent is the
embedding-dependent anomaly
potential in exactly soluble
\(1+1\) parametrized free-field
theory. Its consistency does not
automatically transfer to
H93's curved four-dimensional
Einstein–Maxwell family.
[Sources and verification](SOURCE_MAP.md).
