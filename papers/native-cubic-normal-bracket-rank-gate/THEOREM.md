# QG-H158 — The cubic normal bracket has an infinite-rank local part

## Statement

On H157's electric-adjusted flat family, the coefficient of \(a^3\)
in the ordered normal bracket is an explicit skew differential
operator plus finitely many products of spatial averages. Its leading
differential coefficient is
\[
 \boxed{D_3(x)=\frac{\kappa^2}{9g^2}
       \left(1-\frac{2(\gamma(x)-g)}{3g}\right)\gamma'(x).}  \tag{H158.1}
\]
Every nonconstant \(\gamma\) gives a residual of infinite rank on
the smooth lapse space. This excludes repairs whose entire cubic
normal response has finite rank. A correction using derivatives of
the transverse scale can absorb the computed operator on the selected
family. This exposes the inability of that family alone to select a
physical Hamiltonian.

## 1. The complete cubic coefficient

Use precisely H157's canonical data, including (H157.2)'s
electric adjustment \(-aC_0-a^2G_0\) and (H157.6)'s mean-dependent
second-order functional \(J\). Write
\(\partial=\partial_x,\ d=\gamma-g,\ m=-b/2,\
j=1/2+b(\gamma+3g)/4\); all adjoints below are on the periodic
circle in \(dx\). Use the same functions \(F,h=F',V,C_0,G_0,t\)
and constants \(b,c,\kappa\) as H157. Its local operators are
\[
\begin{split}
P={}&-\tfrac12(1+b\gamma)\partial^2+
   \tfrac14 b\gamma'\partial
 -\tfrac12-\tfrac14 b(\gamma+g)+F(\gamma)/2-\gamma h(\gamma),\\
Q={}&(b/2)\partial^2+b/2+h(\gamma).
\end{split}
\]
The full first-order gradients are
\(\widehat P_N=PN+j\langle N\rangle+m\langle\gamma N\rangle\),
\(\widehat Q_N=QN+m\langle N\rangle\).
The local gradients \(pN=G_A[N]\), \(vN=G_\Gamma[N]\) of H156's
second-order derivative correction are
\[
 v=2cd\partial^2+2c\gamma'\partial+V'(\gamma)+2c\gamma'',\qquad
 p=-\gamma v+cd\gamma'\partial+V(\gamma)/2+c(\gamma')^2/2 .
\]
For weights \(f_1,f_2\), set
\[
 K(f_1,f_2)M=f_1\langle f_2M\rangle-f_2\langle f_1M\rangle,\qquad
 \langle f\rangle=(2\pi)^{-1}\int f\,dx .
\]
Multiplication by a coefficient in an operator expression acts
before the operators to its left. Define
\[
\begin{split}
{\cal D}={}&2\kappa(P^\dagger v-v^\dagger P+
                           p^\dagger Q-Q^\dagger p)\\
 &+\kappa(G_0Q-Q^\dagger G_0+C_0v-v^\dagger C_0),\\
 l_1={}&2\kappa(v^\dagger j-mp^\dagger1)-\kappa m G_0,\qquad
 l_2=2\kappa m\,v^\dagger1,\\
 {\cal R}={}&{\cal D}+K(1,l_1)+K(\gamma,l_2)
                                  -P_*^{-1}K(h,t).             \tag{H158.2}
\end{split}
\]
Then for arbitrary smooth periodic \(N,M\), the cubic coefficient
of H157's bracket on (H157.2) is \(\int N{\cal R}M\,dx\).

**Proof.** Expanding the canonical bracket at order three starts
with \(\{C[N],G[M]+J[M]\}+\{G[N]+J[N],C[M]\}\).
The \(C,G\) part uses H154's \(\{A,\Gamma\}=2\kappa\delta\) at
the flat datum. The electric shift in the bare normal flow changes
\(\delta_N\Gamma\) by \(-\kappa N(aC_0+a^2G_0)\).
Together these terms give
\[
\begin{split}
\int\!\big[&
2\kappa(\widehat P_N vM-\widehat Q_N pM+pN\widehat Q_M-vN\widehat P_M)\\
 &+\kappa G_0(N\widehat Q_M-M\widehat Q_N)
       +\kappa C_0(NvM-MvN)\big]dx .
\end{split}
\]
Integration by parts gives the differential operator and the first
two mean kernels in (H158.2). For the \(J\) cross term use
\(\langle\widehat Q_N\rangle=\langle hN\rangle\) and
\(\{\Gamma,B\}=2\kappa\delta\) at \(A=B=1\). H157's scalar
multipliers satisfy
\(\{C[N],X\}=-\langle hN\rangle/P_*\) and
\(\{C[N],Y\}=-2\kappa\langle hN\rangle\).
The \(Y\) term cancels under antisymmetrization, leaving
\(-P_*^{-1}K(h,t)\). The adjusted electric energy does not change
the bare normal flows of \(A,B\), so it adds no \(J\) cross term.
This proves (H158.2). \(\square\)

## 2. Infinite rank for every nonconstant profile

For second-order scalar operators
\(U=u_2\partial^2+u_1\partial+u_0\) and
\(V_1=v_2\partial^2+v_1\partial+v_0\),
\(U^\dagger V_1-V_1^\dagger U\) has no fourth-order term.
The third-order coefficient is \(2(u_2v_1-v_2u_1)\).
Inserting \(P,Q,p,v\) above gives \(-4\kappa c(1+bd)\gamma'\),
which equals (H158.1). The two electric corrections have order at
most one after antisymmetrization. The additional three mean kernels
have finite rank.

If \(D_3\) vanished identically, the function \(d+bd^2/2\) would
be constant. On the connected circle a continuous \(d\) taking
values in the finite level set of that quadratic must be constant.
For nonconstant data there is therefore an open interval where
\(D_3\ne0\). Choose infinitely many disjoint smaller intervals.
In each take a smooth supported test lapse whose derivatives
of orders \(0,1,2\) vanish at an interior point and whose third
derivative there is nonzero. The images under \({\cal D}\) are
nonzero and have disjoint supports. This proves infinite rank;
adding a finite-rank operator cannot change that conclusion.
At the constant profile \(\gamma=g\) both (H158.2)'s local and
mean terms vanish.

As a direct check on what kind of variation can affect (H158.1),
an order-\(a^3\) density \(N\sqrt A\,k(q)(D_s q)^2\), with
\(k(q)=\kappa c[1+b(q-g)]/2\), contributes
\(8k(\gamma)\gamma'\) to the third-order coefficient of the
ordered cross bracket. This follows from
\(\delta_N(D_s q)=2N'''+\) terms of order at most one in \(N\).
Its contribution cancels (H158.1). A principal coefficient alone
does not specify the lower derivatives or the spatial averages.

## 3. Formal branch-extension lemma and underdetermination

The following deliberately constructed extension cancels (H158.2) on
the flat electric family when derivatives of \(B\) and spatial averages
are admitted. Use \(ds=\sqrt A\,dx\) and H157's proper average,
\(D_s=A^{-1/2}\partial_x,\ q=\Gamma/A,\
\overline P=\overline{\sqrt A\Pi}_s>0\).
Define \({\cal R}_s\) on scalars by the same formulas as (H158.2),
replacing \(\gamma,\partial,\langle\,\cdot\,\rangle,P_*\)
by \(q,D_s,\overline{(\cdot)}_s,\overline P\) throughout. In
particular, with \(z=q-g\), the coefficient extensions are
\[
 C_{0,s}=\tfrac b2(D_s^2q+z)+F(q),\quad
 G_{0,s}=V(q)+c\{2zD_s^2q+(D_sq)^2\},\quad
 t_s=\kappa\left[\frac{z^3}{72g^2}+\frac{z^2}{24g}
                         +\frac{z-D_s^2q}{9g^2}\right].
\]
Take all adjoints in \(ds\).
This specifies a spatially covariant skew operator and recovers
\({\cal R}\) exactly on (H157.2). Set
\[
 Z=\frac{1-B}{2\kappa\overline P},\qquad
 W_3[N]=-\tfrac12\int N\,({\cal R}_s Z)\,ds,\qquad
 H_{\rm ext}[N]=H_{\rm rep}[N]+a^3 W_3[N].                \tag{H158.3}
\]
On (H157.2), \(B=1\) at every point. Thus \(Z\) and its spatial
derivatives vanish, so the new Hamiltonian density vanishes there.
H112's bare normal flow gives
\(\delta_N Z=N\) because \(\delta_NB=-2\kappa P_*N\).
In varying (H158.3), every term from the measure or the operator
coefficients acts on the identically zero section. Only
\(\delta_N Z\) survives. The ordered cross bracket is precisely
\[
 -\delta_NW_3[M]+\delta_MW_3[N]
 =\tfrac12\int(M{\cal R}N-N{\cal R}M)\,dx
 =-\int N{\cal R}M\,dx .
\]
The cubic coefficient cancels for every smooth lapse pair. The
same datum still solves the pointwise constraints; for fixed data
and lapses
\[
 \boxed{\{H_{\rm ext}[N],H_{\rm ext}[M]\}
               -D_0[(NM'-MN')/A]=O(a^4).}               \tag{H158.4}
\]

**An ambiguity on nearby constrained data.** Consider the spatially
invariant addition
\[
 U[N]=\int N(B-1)(D_sB)(D_sq)\,ds .
\]
It and its full first variation vanish throughout the flat \(B=1\)
family. To isolate its effect, compare the bare ADM–Maxwell
Hamiltonian \(H_0^{(2)}\) with \(H_0^{(2)}+\lambda U\); this is
a separate control for the inference from restricted data.
Set \(A=1,\ B=B_c=1+\eta>0,\ \Pi=P_*,\ \Gamma=\gamma(x)\),
\(\mathcal R=(2P_*/B_c-\gamma/\kappa)/4\), zero magnetic gradient,
and \(E=P_*(\kappa P_*/B_c-\gamma)>0\). For any fixed admissible
nonconstant profile this inequality holds for sufficiently small
\(|\eta|\), within H86's positive chart. Inserting H86.3 into H86.5
gives the kinetic density \(\kappa(A^{3/2}\Pi^2/B-4\sqrt A\Pi\mathcal R)\).
The spatial curvature term vanishes here, and the kinetic density
becomes \(P_*(\gamma-\kappa P_*/B_c)\). H87.3 gives the electric
density \(E/\sqrt A\). These cancel pointwise. The shift density is
\(\Pi A'+2\mathcal R B'-(2A\Pi)'+\pi^y u=0\). Both Hamiltonian
constraints, the spatial constraint and the reduced Maxwell Gauss
constraint therefore vanish on these same data.

Since \(D_sB=0\) there, only the variation of \(B'\) contributes
to the gradient of \(U\), giving \(\{U[N],U[M]\}=0\).
The half-normalized pair \(\{B,\mathcal R\}=\delta/2\) gives
\(\delta_NB=-2\kappa\sqrt A\,\Pi N=-2\kappa P_*N\) even at \(B=B_c\), hence
\(\delta_N U[M]=-2\kappa P_*\eta\int M\gamma' N'\,dx\).
Choose \(N=1\), and as the other independent lapse choose the fixed
smooth function \(M(x)=\gamma(x)\). The bare bracket is zero, while
the deformed bracket on precisely the same constrained datum is
\[
 \boxed{\{(H_0^{(2)}+\lambda U)[1],
             (H_0^{(2)}+\lambda U)[M]\}
        =-2\lambda\kappa P_*\eta\int(\gamma')^2\,dx .}     \tag{H158.5}
\]
This is nonzero for \(\lambda\eta\ne0\) and nonconstant \(\gamma\).
Thus even identical Hamiltonian values and first variations on the
original test family leave physically consequential off-family
freedom. The engineered extension (H158.3) illustrates that freedom.
Independent selection of the generators, off-family constraint closure
and well-defined quantum operators and states remain open.
[Sources and checks](SOURCE_MAP.md)
