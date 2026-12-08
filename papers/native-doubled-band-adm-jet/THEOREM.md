# QG-H71 — Minimal doubled-band completion of one local ADM bracket jet

8 December 2026. H70's exact next-coefficient projector formula makes a constructive question precise: how many canonical directions suffice to repair **all** base data in a declared Fourier band at that order? The answer is twice the base frequency, sharply among contiguous bands. This does not close the finite theory at arbitrary high-mode data.

## 1. H71-T1: all-pair next-coefficient repair at padded base data

Use H68/H70's x-dependent diagonal 3+1 ADM chart, \(\Lambda=0\), \(\kappa_g>0\), and the real Fourier spaces \(\mathcal E_J\). Choose any real base datum and lapses

\[
u,t,P,R,N,M\in\mathcal E_J,\qquad J\ge2,\qquad V=NM'-MN'.
                                                               \tag{H71.1}
\]

Embed the base datum by padding its high coefficients with zeros in an **enlarged canonical chart** \(\mathcal E_K\), \(K\ge J\). Bracket the full \(H_1,H_2,H_3\) coefficient functionals using all \(\mathcal E_K\) canonical directions *before* evaluating them at that padded datum. Let \(\mathcal B_K^{(2)}\) denote the physical \(\epsilon^2\) normal–normal bracket coefficient, after H70's common \(\epsilon^{-2}\) symplectic factor.

H70's four \(H_2\) gradient factors are

\[
A_N=N't',\quad B_N=N(2P-4R),\quad
C_N=(Nt')'-(N'u)',\quad D_N=NP.
                                                               \tag{H71.2}
\]

Every factor in (H71.2), and its \(M\) counterpart, has Fourier support at most \(2J\). Differentiation changes coefficients but not frequencies. Consequently for \(K\ge2J\), \(Q_K=I-\Pi_K\) kills **each** factor in H70.7. The \(H_1\)-\(H_3\) contractions already have no defect for \(K\ge J\), because \(N'',M''\in\mathcal E_J\), regardless of higher harmonics in the cubic functional. H70's exact ADM comparison therefore proves

\[
\boxed{\mathcal B_K^{(2)}(N,M)\big|_{\mathcal E_J\text{ base}}
 =\left\langle V(-P u'+2R t')\right\rangle
 =[\epsilon^2]D[q^{xx}V],\qquad K\ge2J.}
                                                               \tag{H71.3}
\]

Together with H68's first coefficient, (H71.3) checks both leading and next normal–normal bracket coefficients for **all** base fields and lapses in \(\mathcal E_J\), at this padded classical datum. It is not an exact finite-\(\epsilon\) bracket identity.

## 2. H71-T2: \(2J\) is sharp for a contiguous canonical band

For any \(J\ge1\), put \(\ell=2\pi J\) and choose

\[
N=u=\cos(\ell x),\qquad M=P=\sin(\ell x),\qquad t=R=0.
                                                               \tag{H71.4}
\]

Then \(V=\ell\) is constant. The full coefficient in (H71.3) is \(\ell^2/2\) and \(H_1\)-\(H_3\) contributes zero. In H70.4, \(A_N=A_M=0\), while \(C_N=\ell^2\cos(2\ell x)\) and \(C_M=\ell^2\sin(2\ell x)\). For **every** \(J\le K<2J\), both are projected out and

\[
\mathcal B_K^{(2)}=0,\qquad
\mathcal B_K^{(2)}-[\epsilon^2]D[q^{xx}V]=-\ell^2/2.
                                                               \tag{H71.5}
\]

At \(K=2J\) the missing directions enter and the equality returns. Thus \(2J\) is the smallest *contiguous Fourier cutoff* guaranteeing (H71.3) uniformly over the base band. This does not rule out a tailored noncontiguous carrier for a smaller class of data.

## 3. The precise quantum boundary

Weyl quantization of H70's polynomial coefficients on the enlarged \(\mathcal E_K\) Schwartz domain has the exact Poisson-to-commutator property at this field order. Its **operator defect symbol** vanishes upon substitution of padded \(\mathcal E_J\) coordinates for \(K\ge2J\). But that symbol is generally nonzero at other points of the enlarged phase space: the \(\mathcal E_{2J}\) chart itself is not product closed. Imposing sharp zero high-mode coordinates is not a normalizable invariant physical Hilbert subspace, so (H71.3) is **not** an all-pair operator identity or an anomaly-free quantum solution. An order-by-order regulator family, common quantum domain, high-mode control, physical quotient and continuum still need construction. Likewise the native EMK clock/action and measurement maps of H69 remain conditional. [Sources and scope](SOURCE_MAP.md).
