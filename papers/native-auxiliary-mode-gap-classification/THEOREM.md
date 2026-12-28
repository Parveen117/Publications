# QG-H175 — Sharp gluing-mode gaps and their attainment

10 December 2026. For H160's zero-charge two-current Fock double, the
sharp lower bound on the combined squared defects of modes \(+m,-m\)
changes character between \(m=3\) and \(m=4\). The lowest positive
value is attained for \(m=2,3\). For every \(m\ge4\), finite-energy
states approach the corresponding bound and no unit vector attains it.

## 1. One-chirality classification

Let \(\mathcal F\) be H139's one-chirality current Fock space at central
charge \(c=2\). On \(\mathcal F\otimes\mathcal F\), let
\(S_n=L_n\otimes I-I\otimes L_{-n}\). Use the closure of each
tensor-core difference as in H163. For \(m\ge1\) define
\[
 \lambda_m=\inf_{\|\psi\|=1}
   \left(\|\overline S_m\psi\|^2+
         \|\overline S_{-m}\psi\|^2\right),\qquad
 \psi\in\operatorname{Dom}\overline S_m\cap
        \operatorname{Dom}\overline S_{-m}.
\]
The infimum is unchanged on the algebraic finite-energy core.
No zero-mode condition is required.

| Mode pair | Sharp squared-defect sum \(\lambda_m\) | Attainment on the joint closed domain |
| --- | ---: | --- |
| \(m=1\) | \(0\) | The vacuum tensor vacuum is annihilated. |
| \(m=2\) | \(3/2\) | A normalizable state attains the infimum. |
| \(m=3\) | \(40/9\) | A normalizable state attains the infimum. |
| \(m\ge4\) | \(m^2/2\) | A sequence approaches the infimum. Every unit vector has strictly larger defect. |

The single zero mode is diagonal in energy differences and has
a zero eigenvalue on all pairs of equal-energy basis vectors.

## 2. Universal lower bound from the vacuum ladder

Put \(K_m=(m^3-m)/6\) and \(\alpha=K_m/m^2=(m^2-1)/(6m)\).
For \(m\ge2\), the commutators
\([L_m,L_{-m}]=2mL_0+K_m I\) and
\([L_0,L_{-m}]=mL_{-m}\) give the orthogonal ladder decomposition
used in H172. Specifically, at each energy \(E\ge0\), split
\(\mathcal F_E=\ker(L_m|_{\mathcal F_E})\oplus L_{-m}\mathcal F_{E-m}\)
by finite-level adjointness. Each unit primitive vector generates
a normalized ladder \(e_j\) with raising weights
\[
 a_j(E)^2=(j+1)(2mE+m^2j+K_m),\qquad
 L_{-m}e_j=a_j(E)e_{j+1}.                         \tag{H175.1}
\]
Consecutive squared weights differ by \(2m(E+jm)+K_m\), with
\(a_{-1}=0\). All weights are positive. Lowering back to primitives
proves orthogonality, and the level splitting proves completeness.

On a pair of ladders fix the index difference and denote by \(x_n\)
the coefficients at indices \((n+r,n+s)\), with
\(r,s\ge0,\ \min(r,s)=0\). For
\(a=a_{n+r}(E)\), \(b=a_{n+s}(F)\), the two squared mode defects
contain the two adjacent contributions
\[
 |a x_{n+1}-b x_n|^2+|a x_n-b x_{n+1}|^2
 =2ab|\Delta x_n|^2+(a-b)^2(|x_n|^2+|x_{n+1}|^2),
 \quad \Delta x_n=x_{n+1}-x_n.                     \tag{H175.2}
\]
Distinct input diagonals and ladder pairs have orthogonal outputs
for each mode. Any unpaired endpoint contributes a nonnegative square.
For \(w_\beta(n)=(n+1)(n+\beta)\), each block therefore has combined
squared defect at least
\(2m^2\sum_{n\ge0}w_\alpha(n)|\Delta x_n|^2\).
Equality in this reduction holds on the two vacuum ladders with
\(r=s=0\). The coefficients in H175.2 use just two entries each, so
they pass to the separate graph closures by testing against each
output basis vector, as in H172. The lower bound holds on the whole
intersection of domains.

For any \(\beta>0\), set \(h_n^{(\beta)}=(\beta)_n/n!\), with \(h_0=1\).
The ratio \(h_{n+1}/h_n=(n+\beta)/(n+1)\) gives
\[
 w_\beta(n)(h_n-h_{n+1})+
 w_\beta(n-1)(h_n-h_{n-1})=\beta(1-\beta)h_n,       \tag{H175.3}
\]
where the backward term is omitted at \(n=0\). Expanding squares
for finitely supported complex \(x\) gives the exact identity
\[
 \sum w_\beta(n)|\Delta x_n|^2-\beta(1-\beta)\sum|x_n|^2
 =\sum w_\beta(n)h_nh_{n+1}
       \big|\Delta(x_n/h_n)\big|^2.                 \tag{H175.4}
\]
All sums start at zero. The lower bound extends to any square-summable
\(x\) with finite difference energy. Use the cutoff \(\chi_R=1\) on
\(n\le R\), linear to zero on \(R<n<2R\), and zero for \(n\ge2R\).
The \(\ell^2\) and weighted-difference errors tend to zero because
\(w_\beta(n)|\Delta\chi_R(n)|^2\) stays bounded and both tails vanish.

## 3. Attainment for \(m=2,3\)

Here \(0<\alpha<1/2\). Taking \(\beta=\alpha\) in H175.4 bounds
the combined squared defect below by \(2m^2\alpha(1-\alpha)\)
times the squared Hilbert norm. This bound is attained on the two
vacuum ladders by the normalized vector with diagonal coefficients
\(h_n^{(\alpha)}\):
\[
 h_n^{(\alpha)}\sim\frac{n^{\alpha-1}}{\Gamma(\alpha)},\qquad
 \Delta h_n^{(\alpha)}
  =-\frac{1-\alpha}{n+1}h_n^{(\alpha)} .          \tag{H175.5}
\]
These estimates give both square summability and finite weighted
difference energy. The cutoff vectors \(\chi_R h\) converge in the
two difference-operator graph norms because H175.2 is an exact
difference norm on this diagonal. For them the right side of H175.4
is bounded by a constant times \(\sum_{n\ge R}h_n^2\), which tends to
zero. The limit therefore attains the bound. Substituting
\(\alpha=1/4,4/9\) gives \(3/2,40/9\), respectively.

For \(m=1\), \(K_1=0\) and \(L_{1}\Omega=0\) on the vacuum.
Also \(\|L_{-1}\Omega\|^2=\langle\Omega,[L_1,L_{-1}]\Omega\rangle=0\).
Thus \(\Omega\otimes\Omega\) has zero combined defect.

## 4. The unattained threshold for \(m\ge4\)

Here \(\alpha>1/2\). On any ladder diagonal use
\[
 w_\alpha(n)=w_{1/2}(n)+(\alpha-1/2)(n+1).
\]
H175.4 with \(\beta=1/2\) gives a total squared-defect lower bound
of \(m^2/2\) times the squared norm. The excess on each block is
at least
\[
 2m^2(\alpha-1/2)\sum_{n\ge0}(n+1)|\Delta x_n|^2 .
                                                        \tag{H175.6}
\]
It is strictly positive for a nonzero square-summable sequence,
since a square-summable constant sequence vanishes. At least one
block of any unit vector is nonzero. Thus no unit vector attains
the bound.

To prove sharpness, take \(x^{(R)}_n=\chi_R(n)h_n^{(1/2)}\) on
the two vacuum ladders. The estimate
\(h_n^{(1/2)}\sim 1/\sqrt{\pi n}\) gives
\(\|x^{(R)}\|^2\sim(\log R)/\pi\). In H175.4 at \(\beta=1/2\)
the right side is
\(\sum w_{1/2}(n)h_nh_{n+1}|\Delta\chi_R(n)|^2=O(1)\),
since the sum is supported on \(R\le n<2R\), the coefficient
is \(O(n)\), and the cutoff slope is \(1/R\). The sum
\(\sum(n+1)|\Delta(\chi_R h)_n|^2\) also stays bounded:
\(\Delta h_n=-h_n/[2(n+1)]\) makes the uncut contribution
summable, and the cutoff contribution is
\(O(R^{-2}\sum_{n=R}^{2R}(n+1)h_n^2)=O(1/R)\).
Consequently the exact Rayleigh quotient obeys
\[
 \frac{\|S_m x^{(R)}\|^2+\|S_{-m}x^{(R)}\|^2}
      {\|x^{(R)}\|^2}
 =\frac{m^2}{2}+O_m\big((\log R)^{-1}\big).      \tag{H175.7}
\]
Each cutoff gives a finite-energy vector. All vacuum-diagonal
minimizers and approximating vectors used above satisfy \(S_0=0\).
The same infima therefore hold when this condition is imposed.

This classification is specific to the fixed auxiliary \(c=2\)
representation and the summed Hilbert defects of one mode pair at
a time. It does not diagonalize the full constraint family or select
a physical inner product. The threshold has established
\(\mathfrak{su}(1,1)\) tensor-product prior art.
[Sources and exact finite controls](SOURCE_MAP.md).
