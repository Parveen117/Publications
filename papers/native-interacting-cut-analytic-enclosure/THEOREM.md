# QG-H204 — A finite analytic enclosure for the conditional interacting cut patch

10 December 2026. H199 constructs a local analytic Einstein–Maxwell
development after importing its mixed characteristic law and Maxwell
calibration. This chapter gives explicit complex-domain constants for that
same characteristic system. A direct patch bound and a separate finite-depth
Picard tail both certify nonzero marked spin on a stated real rectangle.
The certificate
does not derive the interaction from R36, enlarge the physical domain to a
global solution, or quantize the field.

## 1. Declared complex chart and uniform rational bounds

Use H199.3, with \(Y=(C,\beta)\), \(P=Y_u=(C_u,f)\),
\(Q=Y_v=(C_v,k)\), and \(Y_{uv}=\Phi(Y,P,Q)\).
On complex matrices use the induced Euclidean operator norm
\(\|\cdot\|_2\); on complex two-vectors use Euclidean norm, and on
tuples use the maximum of their component norms. The transpose in
H199 is algebraic, not conjugate transpose; nevertheless
\(\|C^{\mathsf T}\|_2=\|C\|_2\). Put \(G=C^{\mathsf T}C\),
\(\rho=\det C\), \(U=G_u\), \(V=G_v\),
\(\ell_u=\operatorname{tr}(C^{-1}C_u)\),
\(\ell_v=\operatorname{tr}(C^{-1}C_v)\),
and \(S=\rho G^{-1}\), using rational holomorphic formulas wherever
\(C\) is invertible. Define the convex first-jet domain
\[
 \mathcal B=\{\|C-I\|_2\le1/8,\quad
 \|C_u\|_2,\|C_v\|_2,\|f\|_2,\|k\|_2\le1\}.
 \tag{H204.1}
\]
The value of \(\beta\) is unrestricted because \(\Phi\) does not use
it. On \(\mathcal B\), \(C\) is invertible and
\[
 \|C\|,\|C^{-1}\|,\|G\|,\|G^{-1}\|,
 |\rho|,\|S^{-1}\|<2.\tag{H204.2}
\]
Indeed \(\|C^{-1}\|\le8/7\),
\(\|G^{-1}\|\le(8/7)^2\),
\(|\rho|\le(9/8)^2\), and
\(\|S^{-1}\|\le(9/7)^2\). In particular no denominator
vanishes throughout this declared complex neighborhood.

**H204-T1 (explicit local bounds).** The H199 right-hand side obeys
\[
 \boxed{\quad\|\Phi\|\le100,\qquad
 \|D\Phi\|\le12000\quad\text{on }\mathcal B.\quad}
 \tag{H204.3}
\]
The derivative uses the maximum norm on perturbations of
\((C,\beta,C_u,f,C_v,k)\). Thus \(\Phi\) is 12000-Lipschitz
between points joined inside \(\mathcal B\). These are conservative
dimensionless bounds, not optimized physical constants.

**Proof.** Every bound follows from submultiplicativity,
\(|\operatorname{tr}A|\le2\|A\|_2\), and
\(D(C^{-1})[H]=-C^{-1}HC^{-1}\). For a perturbation of tuple norm
at most one, the following table gives upper bounds on the quantity
and its Fréchet derivative; the latter bounds are coefficients
multiplying the perturbation norm.

| Quantity | Norm | Derivative |
| --- | ---: | ---: |
| \(G,C^{-1},G^{-1},\rho,S^{-1}\) | 2 each | \(4,4,16,8,192\) respectively |
| \(U,V\) | 4 | 6 |
| \(\ell_u,\ell_v\) | 4 | 12 |
| \(\rho_u,\rho_v\) | 8 | 56 |
| \((G^{-1})_u,(G^{-1})_v\) | 16 | 280 |
| \(S_u,S_v\) | 48 | 928 |
| \(W\) from H199.3 | 54 | 476 |
| \(D=W-C_u^{\mathsf T}C_v-C_v^{\mathsf T}C_u\) | 56 | 480 |
| \(\Phi_C=\tfrac12C^{-\mathsf T}D\) | 56 | 592 |
| \(\Phi_\beta=-\tfrac12S^{-1}(S_u k+S_v f)\) | 96 | 11168 |

Here \(DG[H]\) has norm at most 4, hence
\(DG^{-1}[H]\) at most 16. The identity
\(\rho_u=\rho\ell_u\) gives its derivative bound
\(8\cdot4+2\cdot12=56\). Also
\((G^{-1})_u=-G^{-1}UG^{-1}\) has derivative bound
\(16\cdot4\cdot2+2\cdot6\cdot2+2\cdot4\cdot16=280\).
Also \(\|DS\|\le8\cdot2+2\cdot16=48\), giving the
displayed \(\|DS^{-1}\|\le2\cdot48\cdot2=192\).
Therefore \(S_u=\rho_uG^{-1}+\rho(G^{-1})_u\) has
norm at most \(8\cdot2+2\cdot16=48\), and derivative at most
\(56\cdot2+8\cdot16+8\cdot16+2\cdot280=928\).
For \(W\), its Maxwell, logarithmic and quadratic-Gram terms have
norms at most 6,16,32 and derivatives at most 52,72,352.
The Maxwell derivative uses
\(|D(f^{\mathsf T}G^{-1}k)|\le20\); the Gram term uses
\(6\cdot2\cdot4+4\cdot16\cdot4+4\cdot2\cdot6=352\).
Adding the two cut cross-products contributes norm 2 and derivative
4, so \(D\) has the table's bounds. Finally
\(\|D\Phi_C\|\le(4\cdot56+2\cdot480)/2=592\),
and \(\|D\Phi_\beta\|\le(192\cdot96+2\cdot1952)/2=11168\).
The claimed round bounds 100 and 12000 follow. \(\square\)

## 2. A closed Picard ball and finite tails

Fix \(|a|,|b|\le1/4\), \(|p|,|q|\le1\), with real parameters,
and take the H199 entire incoming sine traces and integrated Maxwell
axis data. On the closed complex bidisk
\(\mathbb D_d^2=\{|u|,|v|\le d\}\), let
\[
 d=1/100000,\quad \delta=1/100,
 \quad X_0=(A(u)+B(v)-A(0),A'(u),B'(v)),
 \tag{H204.4}
\]
where \(A(u)=Y(u,0)\), \(B(v)=Y(0,v)\), and the component
\(\beta(0,0)=0\). On the bidisk, the Taylor bounds
\(|\sin z|\le2d\), \(|\cos z|\le2\),
\(|\cos z-1|\le d^2\) show
\(\|C_0-I\|<5d/4\) and every seed first jet has norm
less than \(3/4\). Thus the closed sup-norm ball of radius
\(\delta\) about \(X_0\) stays strictly inside \(\mathcal B\).

For a triple \(X=(Y,P,Q)\), define \(T(X)\) by integrating
\(\Phi(X)\) over the rectangle, once along \(v\) for \(P\), once
along \(u\) for \(Q\), and twice for \(Y\), with the incoming
traces held fixed as in H199. Since \(d\le1\), (H204.3) gives
\[
 \|T(X_0)-X_0\|\le100d=1/1000,
 \quad \|T(X)-T(X')\|\le\eta\|X-X'\|,
 \quad \eta=12000d=3/25.
 \tag{H204.5}
\]
The ball maps into itself because \(1/1000+(3/25)(1/100)<1/100\).
In the Banach space of continuous-on-the-closed-bidisk, holomorphic-
inside triples, Picard iteration \(X_n=T^nX_0\) converges to the
unique analytic germ \(X\) in this ball, and
\[
 \boxed{\quad\|X-X_n\|\le E_n:=
 \frac1{880}\eta^n.\quad}
 \tag{H204.6}
\]
The Maxwell axis primitives are entire functions of their respective
coordinates. H199's base conformal axis logarithms use the branch near
\(\cos0=1\) and \(1+\sigma(0)=1+\tau(0)=1\); the mixed base equation
has an analytic rational right-hand side on this ball. Thus its
double integral gives analytic \(M\) on the same sufficiently small
patch. If \(a=0\) or \(b=0\), the expression
\(s'/s'(0)\) in H199.4 is read by its removable value \(\cos u\)
or \(\cos v\). The corresponding incoming cut and Maxwell derivative
vanish, so that axis's null constraint is identically satisfied;
the selected conformal value is an analytic coordinate convention.
H199's separate null-constraint propagation then establishes
the full local Einstein–Maxwell solution; the Picard estimate alone
does not prove those physical equations.
For every iterate, \(P_n=\partial_uY_n\) and
\(Q_n=\partial_vY_n\). Hence (H204.6) bounds the cut matrix,
both its first derivatives and both Maxwell derivatives directly.
The mixed equations give the finite-jet enclosures
\[
 \|C_{uv}-\Phi_C(X_n)\|\le592E_n,
 \qquad \|\beta_{uv}-\Phi_\beta(X_n)\|\le11168E_n.
 \tag{H204.7}
\]
On the smaller bidisk \(|u|,|v|\le d/2\), Cauchy's estimate also
gives \(\|C_{uuv}-\partial_u\Phi_C(X_n)\|
\le(1184/d)E_n\). This two-variable derivative step extends
the one-parameter Banach-holomorphic tail method of RCP-T1; it does
not transfer RCP's unrelated clock-scan model to physical null
coordinates. An outward arithmetic radius, if a future implementation
approximates these Picard values, must be added separately as in RKF T45.

## 3. Four-step nonzero-spin witness on an explicit real patch

Choose \(a=b=1/4\), \(p=1,q=-1/2\). The corner spin matrix in
H199.6 has \(\|\mathcal R(0,0)\|_2=|ab|/2=1/32\), where
\[
 \mathcal R=-\tfrac14[G^{-1}G_u,G^{-1}G_v].
 \tag{H204.8}
\]
On the real positive-Gram patch this commutator lies in the
one-dimensional oriented skew line \(\mathbb R J_G\), so a nonzero
matrix norm means a nonzero selected spin coefficient.
Define \(\mathcal R_n\) from the finite \(C_n\) and its first jets.
On the whole complex bidisk, \(\|G^{-1}G_i\|\le8\).
The table's bounds give \(\|G^{-1}G_i-(G_n^{-1}G_{n,i})\|
\le76E_n\), and therefore
\[
 \|\mathcal R-\mathcal R_n\|_2\le608E_n.
 \tag{H204.9}
\]
Independently, the integrated cut evolution has
\(\|C-I\|\le2d\),
\(\|C_u-C_u(0,0)\|,\|C_v-C_v(0,0)\|<57d\):
the cosine change on an incoming axis costs less than \(d^2\),
and the opposite-axis integral costs at most \(56d\).
Using \(\|G^{-1}-I\|\le10d\), one obtains
\(\|G^{-1}G_u-G_u(0,0)\|\le463d\) and
\(\|G^{-1}G_v-G_v(0,0)\|\le470d\).
Since \(\|G_v(0,0)\|<1\), the commutator estimate gives
\(\|\mathcal R_n(u,v)-\mathcal R_n(0,0)\|<581d\)
for every Picard iterate \(n\ge1\), with the same argument for
the exact limit. Each iterate has the exact prescribed first corner
jets, so \(\mathcal R_n(0,0)=\mathcal R(0,0)\).
The direct variation bound already gives
\(\|\mathcal R(u,v)\|_2>1/32-581d=159/6250>1/40\).
The \(n=4\) Picard-tail ledger independently preserves that same
strict threshold using only the finite iterate's exact corner jets,
its uniform variation bound and a proved analytic remainder:
\[
 \boxed{\quad \|\mathcal R(u,v)\|_2\ge
 \frac1{32}-\frac{581}{100000}
 -\frac{608}{880}\left(\frac3{25}\right)^4
 =\frac{1086969}{42968750}>\frac1{40}\quad}
 \tag{H204.10}
\]
for all real \(|u|,|v|\le d\). This is a certified local
nonzero-spin patch under the imported H199 Einstein–Maxwell dynamics.
The exact verifier audits constants and inequalities; it does not
numerically evaluate the four-step Picard field. The finite-depth
ledger is an optional enclosure beyond the already sufficient direct
patch estimate; it does not claim a
laboratory spin measurement or a preferred observer calibration.

The exact corner tests in H199 and H201 remain useful controls.
H204 adds a uniform small-patch radius and finite-depth analytic
tail, not a new bulk field equation, global continuation, native
source law or physical-state quantum constraint.

[Sources and exact verification](SOURCE_MAP.md).
