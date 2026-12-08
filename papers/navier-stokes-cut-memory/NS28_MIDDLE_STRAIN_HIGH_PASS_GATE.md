# NS-28 — Positive middle strain as a high-pass balance carrier

9 December 2026. NS-26's net source is the high-pass
strain determinant minus viscous enstrophy loss. Its
sign-sensitive geometry can be stated through the
*middle eigenvalue* of the high-pass strain tensor.
This is a direct periodic application of known strain
criteria, especially Miller's determinant/eigenvalue
analysis; it is a sufficient structured continuation
gate, not a new all-data Navier–Stokes theorem.

## 1. NS28-L1 — the signed determinant inequality

For one smooth divergence-free mean-zero field w on the
unit torus, let S=(grad w+grad w^T)/2. At each point
write its ordered real eigenvalues as
lambda_1>=lambda_2>=lambda_3, with
lambda_1+lambda_2+lambda_3=0. Then lambda_1>=0,
lambda_3<=0, and the periodic strain identity gives

\[
 \mathcal M(w)=-4\int\det S\,dx
 =4\int\lambda_1\lambda_2|\lambda_3|\,dx.
                                                        \tag{1}
\]

Only lambda_2>0 contributes to a positive integrand.
Pointwise lambda_1*|lambda_3|<=C|S|², so Hölder
and mean-zero Sobolev for S yield

\[
 \begin{split}
 \mathcal M(w)
 &\le C\int\lambda_2^+|S|^2dx\\
 &\le C\|\lambda_2^+(S)\|_{L^{3/2}}
               \|S\|_{L^6}^2\\
 &\le C\|\lambda_2^+(S)\|_{L^{3/2}}
               \|\nabla S\|_2^2\\
 &\le C\|\lambda_2^+(S)\|_{L^{3/2}}
               \|\Delta w\|_2^2.
 \end{split}                                           \tag{2}
\]

All constants are fixed torus Sobolev constants; the
complete determinant source is used. No pointwise
positivity of M itself is assumed. In NS-26 notation,
for w=Q_Nu this gives the signed net inequality

\[
 \boxed{\Gamma_N(t)
 \le\left(C\|\lambda_2^+(S(Q_Nu(t)))\|_{3/2}
             -\nu\right)V_w(t).}             \tag{3}
\]

## 2. NS28-T1 — a geometric fixed-cut continuation dock

If one fixed finite N has, throughout a smooth interval
up to a finite proposed endpoint,

\[
 \boxed{\sup_{t<T_*}
 \|\lambda_2^+(S(Q_Nu(t)))\|_{3/2}
       \le\nu/(2C),}                           \tag{4}
\]

then Gamma_N<=-nu*V_w/2. NS-26 (3) and the
energy-paid low return plus finite mixed growth keep
the full W bounded. The solution continues past T_*.

This is a *sufficient* signed geometry condition.
The full high-pass critical norm may be large while
lambda_2^+ is small; conversely, source cancellations
can make Gamma_N<=0 without (4). Neither a large
Beltrami field nor a planar globally smooth field
needs to satisfy this particular estimate to be
regular. The positive-middle-eigenvalue viewpoint
is prior theory; its insertion into the explicit
high-pass ledger is the scoped use here.

## 3. Fixed-energy concentration is outside the dock

For NS-10's compact smooth U with M(U)>0, the
positive middle eigenvalue of S(U) is nonzero on a
set of positive measure by (1). The concentrated
initial data f_ell=ell^(3/2)U(ell(x-x_*)) have

\[
 \|\lambda_2^+(S(f_\ell))\|_{L^{3/2}(\mathbb T^3)}
 =\ell^{1/2}
   \|\lambda_2^+(S(U))\|_{L^{3/2}(\mathbb R^3)}
 \longrightarrow\infty,                      \tag{5}
\]

while ||f_ell||_2²=E_U stays fixed. This is an exact
change of variables: S scales as ell^(5/2) and
the support volume as ell^(-3), so its L^(3/2)
norm scales as ell^(5/2-2)=ell^(1/2).

Thus initial kinetic energy cannot certify the
geometric smallness condition even at time zero
for the complete concentrated field. Equation (5)
does not prove that the high-pass condition (4)
fails at every moving cut or that any member blows
up. A new dynamic control of the signed, high-pass
middle-strain history would still be required.

For prior strain-eigenvalue context, see
[E. Miller, *A regularity criterion for the Navier–Stokes
equation involving only the middle eigenvalue of the
strain tensor*](https://arxiv.org/abs/1710.05569).
The periodic inequality above follows from the
displayed determinant identity and Sobolev estimate.

| Claim | Status |
| --- | --- |
| Complete middle-strain bound (1)–(3) | Periodic determinant identity and standard Sobolev proof |
| Conditional geometric continuation (4) | NS-26 low/mixed ledger and Gronwall |
| Concentration scaling (5) | Exact NS-10 change of variables |
| Uniform geometric condition for all data | Open |
