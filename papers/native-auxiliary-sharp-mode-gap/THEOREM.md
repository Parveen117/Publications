# QG-H172 — A sharp Hilbert-norm gap for two gluing modes

10 December 2026. In H160's zero-charge two-current Fock double,
every unit vector in the joint closed domains of the two chiral
gluing modes has total squared defect at least \(3/2\). A
normalizable vector attains the bound. The zero mode is unnecessary.
This excludes all normalized approximate solutions for these two
modes in this Hilbert representation, extending H164's result for
a single heat-damped path.

## 1. Statement and Virasoro ladders

Use the one-chirality Fock space \(\mathcal F=\bigoplus_{E\ge0}
\mathcal F_E\) of H139/H163. The energy levels \(E\) are integers,
each level is finite dimensional, and the central charge is two.
On the finite-energy core,
\[
 L_2^\dagger=L_{-2},\qquad [L_2,L_{-2}]=4L_0+I,\qquad
 [L_0,L_{-2}]=2L_{-2}.
\]
Write \(S_{\pm2}=L_{\pm2}\otimes I-I\otimes L_{\mp2}\) on
\(\mathcal F\otimes\mathcal F\), and take the closures of these
tensor-core differences as in H163. Then
\[
 \boxed{\|\overline S_2\psi\|^2+\|\overline S_{-2}\psi\|^2
       \ \geq\ \tfrac32\|\psi\|^2}
 \qquad
 \bigl(\psi\in\operatorname{Dom}\overline S_2
               \cap\operatorname{Dom}\overline S_{-2}\bigr).
                                                        \tag{H172.1}
\]
Both modes appear in this estimate. No condition on \(S_0\) is
imposed.

At each energy \(E\), choose an orthonormal basis of the primitive
space \(\ker(L_2|_{\mathcal F_E})\). The orthogonal complement of
this space in \(\mathcal F_E\) is \(L_{-2}\mathcal F_{E-2}\) by
finite-dimensional adjointness, with negative levels empty.
For each primitive \(v\), normalize the successive
\(L_{-2}^n v\) to unit vectors \(e_n\). The commutator gives
\[
 L_{-2}e_n=a_n(E)e_{n+1},\quad L_2e_{n+1}=a_n(E)e_n,\qquad
 a_n(E)^2=(n+1)(4E+4n+1).                         \tag{H172.2}
\]
Indeed the difference of consecutive squared weights is
\(4(E+2n)+1\), starting from \(a_{-1}=0\). The positive weights
keep every ladder infinite. Different ladders are orthogonal:
at equal total energy move the lowering operators to the other
side until the two primitives meet or one primitive pairs with
the range of \(L_{-2}\). Recursing in the finite-level splitting
shows that all ladders together are complete.

## 2. Reduction to a weighted difference inequality

Fix a pair of primitive ladders with levels \(E,F\) and fix the
integer difference of their ladder indices. Write the corresponding
coefficients of \(\psi\) as \(x_n\) at \((n+r,n+s)\), \(n\ge0\),
where \(r,s\ge0\), \(\min(r,s)=0\). Set
\[
 a=a_{n+r}(E),\qquad b=a_{n+s}(F),\qquad c_n=(n+1)(4n+1).
\]
The coefficients of the two output modes at \((n+r,n+s+1)\)
and \((n+r+1,n+s)\) are respectively
\(a x_{n+1}-b x_n\) and \(a x_n-b x_{n+1}\).
Their squared moduli sum to
\[
 2ab|x_{n+1}-x_n|^2
 +(a-b)^2(|x_n|^2+|x_{n+1}|^2)
 \ \geq\ 2c_n|x_{n+1}-x_n|^2.                 \tag{H172.3}
\]
This uses \(ab\ge c_n\) from H172.2. A shifted diagonal can also
give a one-sided output from its endpoint \(n=0\), adding a
nonnegative square. Each mode separately maps an input diagonal
to a single shifted diagonal within its own ladder pair. Distinct
input blocks have orthogonal outputs for that mode. These coefficient
identities apply to each separate closed-mode domain by testing a
graph-convergent core sequence against an output basis vector.
Each such coefficient uses at most two input entries. The argument
therefore applies to the intersection of the two domains without
assuming a simultaneous approximating sequence.

For the sharp one-dimensional estimate let
\[
 h_0=1,\qquad
 h_{n+1}=\frac{n+1/4}{n+1}h_n,\qquad c_{-1}=0 .
\]
For \(n\ge0\), omitting the backward term at zero,
\[
 c_n(h_n-h_{n+1})+c_{n-1}(h_n-h_{n-1})=\tfrac34h_n.
                                                        \tag{H172.4}
\]
The two terms after division by \(h_n\) are \(3n+3/4\) and
\(-3n\). For finitely supported complex \(x\), expand squares
and use H172.4 to obtain the exact identity
\[
 \sum_{n\ge0}c_n|x_{n+1}-x_n|^2-\tfrac34\sum_{n\ge0}|x_n|^2
 =\sum_{n\ge0}c_n h_n h_{n+1}
       \left|\frac{x_{n+1}}{h_{n+1}}-\frac{x_n}{h_n}\right|^2.
                                                        \tag{H172.5}
\]
In particular the left side is nonnegative. The inequality extends
to every square-summable sequence with finite weighted difference
sum. Multiply by a cutoff \(\chi_R\) equal to one for
\(n\le R\), zero for \(n\ge2R\), and linear between. The difference
of \(\chi_R x-x\) is bounded in the weighted square norm by the
tails of \(\sqrt{c_n}(x_{n+1}-x_n)\) and a constant times the
\(\ell^2\) tail of \(x\), since \(c_n|\chi_R(n+1)-\chi_R(n)|^2\)
is uniformly bounded. Both tails tend to zero. H172.3 ensures finite
weighted difference energy in every block on the joint mode domain.
Apply H172.5's inequality and sum the orthogonal blocks to obtain H172.1.

## 3. Sharpness and the four doubled constraints

Take the two vacuum primitive ladders and \(r=s=0\). Here \(a=b\),
there is no endpoint output, and the total squared defect is exactly
\(2\sum c_n|x_{n+1}-x_n|^2\). Choose \(x_n=h_n\). The sequence is
square summable, since
\(h_n=\Gamma(n+1/4)/[\Gamma(1/4)\Gamma(n+1)]\sim
n^{-3/4}/\Gamma(1/4)\).
Its difference energy is finite since
\(h_{n+1}-h_n=-3h_n/[4(n+1)]\). The finite tensor vectors with
coefficients \(\chi_Rh\) converge in norm and in both closed-mode
graphs by the same cutoff estimate. To evaluate their energies,
the right side of H172.5 becomes
\(\sum c_nh_nh_{n+1}|\chi_R(n+1)-\chi_R(n)|^2\), bounded by
a constant times \(\sum_{n\ge R}h_n^2\). It tends to zero.
Therefore
\[
 \psi_*=
 \frac{\sum_{n\ge0}h_n e_n^{(M)}\otimes e_n^{(Q)}}
      {(\sum_{n\ge0}h_n^2)^{1/2}},\qquad
 \|\overline S_2\psi_*\|^2
 =\|\overline S_{-2}\psi_*\|^2=\tfrac34.          \tag{H172.6}
\]
This vector also satisfies \(\overline S_0\psi_*=0\).
Its domain here is the closure of each difference of tensor-leg
operators. The individual unbounded tensor legs need not act on
the limiting vector. The infimum on the finite-energy core is the
same by the displayed approximants.

For the two-chirality H160 double, use H163's declared common graph
domain of its constituent chiral modes. H160.4 gives
\(\mathbb H_m=T_m^++T_{-m}^-\) and
\(\mathbb D_m=T_m^+-T_{-m}^-\).
H172.1 holds also with arbitrary Hilbert spectator multiplicity,
by expanding in an orthonormal spectator basis. The parallelogram
identity yields the sharp bound
\[
 \boxed{\sum_{m\in\{2,-2\}}
  \bigl(\|\mathbb H_m\Psi\|^2+\|\mathbb D_m\Psi\|^2\bigr)
    \ \geq\ 6\|\Psi\|^2.}                          \tag{H172.7}
\]
The product of the two chiral minimizers attains equality. These
four Hilbert defects cannot all tend to zero along any normalized
sequence on this domain. H169's distributional constraints use
a different test-space topology. The bound concerns H160's fixed
auxiliary representation and leaves the coupled Einstein–Maxwell
constraint operators and physical inner product open.

[Prior representation theory and exact finite controls](SOURCE_MAP.md).
