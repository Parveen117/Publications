# QG-H164 — Heat damping does not approximate the gluing constraints in norm

10 December 2026. H160 cancels H139's mixed central term with a
reverse-oriented independent auxiliary current Fock copy. H163 then
proves its formal diagonal gluing expression is not a normalizable
strong state. A natural question is whether damping each energy
level by \(q^E\) and normalizing yields approximate constraints.
Here the exact finite-level trace recurrence gives the opposite
answer: each nonzero Fourier-mode defect has a squared Hilbert norm
that diverges as \(q\uparrow1\). Fixed finite-energy matrix entries
still tend to zero. These two limits use different topologies; no
claim is made about every possible regularization or a physical
rigging map.

## 1. One-chirality regularized diagonal

Use H160/H163's zero-charge two-current Fock space \(\mathcal F\)
in each of two independent factors. Its positive-energy grading,
level dimensions, and \(c=2\) modes are

\[
 \mathcal F=\bigoplus_{E\ge0}\mathcal F_E,\quad
 d_E=\dim\mathcal F_E,\quad
 [L_m,L_n]=(m-n)L_{m+n}+K_m\delta_{m+n,0}I,\quad
 K_m=\frac{m^3-m}{6}.                         \tag{H164.1}
\]

For a real normalized occupation basis \(e_{E,j}\) and \(0<q<1\),
put

\[
 |I_q\rangle=\sum_{E\ge0}\sum_{j=1}^{d_E}
 q^E e_{E,j}^{(M)}\otimes e_{E,j}^{(Q)},\quad
 Z(q):=\|I_q\|^2=\sum_Ed_Eq^{2E}
 =\prod_{r\ge1}(1-q^{2r})^{-2}<\infty.    \tag{H164.2}
\]

\(I_q\) lies in the domain of each fixed
\(S_n=L_n\otimes I-I\otimes L_{-n}\); the finite value of its
defect norm is proved below. Normalize
\(\widehat I_q=I_q/\sqrt{Z(q)}\). Write
\(\langle L_0\rangle_q=Z(q)^{-1}\sum_E E d_Eq^{2E}\).

## 2. H164-T1: exact norm defect from finite-energy traces

For every positive integer \(m\),

\[
 \boxed{\|S_m\widehat I_q\|^2
 =\|S_{-m}\widehat I_q\|^2
 =\frac{1-q^m}{1+q^m}
   \left(2m\langle L_0\rangle_q+K_m\right).}  \tag{H164.3}
\]

**Proof.** Define a nonnegative *finite-level* trace
\(s_{m,E}:=\operatorname{tr}_{\mathcal F_E}(L_{-m}L_m)\),
with \(s_{m,E}=0\) when \(E<m\). Cyclicity between the two
finite-dimensional levels \(\mathcal F_E,\mathcal F_{E+m}\) and
the Virasoro commutator give the exact recurrence

\[
 \begin{split}
 s_{m,E+m}-s_{m,E}
 &=\operatorname{tr}_{\mathcal F_E}
    (L_mL_{-m}-L_{-m}L_m)\\
 &=d_E(2mE+K_m).\end{split}                    \tag{H164.4}
\]

This identity does not assume a finite Fourier *cutoff* satisfies
the Virasoro algebra; it takes finite-energy matrix traces in the
full H139 representation. Multiply by \(r^E\), sum \(E\ge0\),
and set \(r=q^2\). Exponential damping makes each sum finite and
gives

\[
 A_m(q):=\sum_{E\ge0}q^{2E}s_{m,E+m}
 =\frac{Z(q)(2m\langle L_0\rangle_q+K_m)}
        {1-q^{2m}}.                            \tag{H164.5}
\]

For rigor, iterate the nonnegative recurrence at finite levels and
sum its positive terms before taking the infinite limit; this
justifies the rearrangement without a formal subtraction of
divergent traces. The two individual legs
\((L_m\otimes I)I_q\) and \((I\otimes L_{-m})I_q\)
have squared norms \(q^{2m}A_m(q)\) and \(A_m(q)\),
respectively; for \(-m\) the factors are interchanged. Both are
finite. Energy-level truncations of \(I_q\) therefore converge
in both leg graph norms and hence in the graph norm of the
**closure of the tensor-core operator** \(S_{\pm m}\).

As in H163, identify the tensor vector with its Hilbert–Schmidt
coefficient matrix \(q^{L_0}\). Since
\(L_{-m}^{\mathsf T}=L_m\), the defect \(S_m I_q\)
corresponds to \([L_m,q^{L_0}]\). Its entry between energies
\(E+m\) and \(E\) is
\((q^{E+m}-q^E)(L_m)_{E,E+m}\). Hence

\[
 \|S_m I_q\|^2=(1-q^m)^2A_m(q).         \tag{H164.6}
\]

The \(-m\) defect has the same squared norm by transposing the
corresponding level pairs. Divide by \(Z(q)\), then use
\((1-q^m)^2/(1-q^{2m})=(1-q^m)/(1+q^m)\).
This proves (H164.3) and confirms the graph-domain assertion for
each fixed \(m\). \(S_0I_q=0\) exactly. \(\square\)

The vacuum checks are exact:
\(\lim_{q\downarrow0}\|S_2\widehat I_q\|^2=K_2=1\) and
\(\lim_{q\downarrow0}\|S_3\widehat I_q\|^2=K_3=4\).
An independent two-current occupation-state replay of H164.4
for \(m=2,3\) is supplied with this draft.

## 3. H164-T2: divergence of the normalized constraint residual

Write \(q=e^{-t}\), \(t\downarrow0\). The two-current partition
product gives

\[
 \langle L_0\rangle_q
 =2\sum_{r\ge1}\frac{r}{e^{2tr}-1},
 \qquad
 t^2\langle L_0\rangle_q\longrightarrow
 2\int_0^\infty\frac{x\,dx}{e^{2x}-1}
 =\frac{\pi^2}{12}.                            \tag{H164.7}
\]

The Riemann-sum limit follows from positivity and exponential
decay of the integrand; the integral is the standard
\(\sum_{r\ge1}r^{-2}\) geometric-series integral. Since
\((1-e^{-mt})/(1+e^{-mt})\sim mt/2\), equation (H164.3)
yields

\[
 \boxed{t\|S_{\pm m}\widehat I_{e^{-t}}\|^2
 \longrightarrow\frac{m^2\pi^2}{12}>0,
 \qquad
 \|S_{\pm m}\widehat I_q\|\longrightarrow\infty.}
                                                   \tag{H164.8}
\]

In particular the squared mode-2 coefficient is asymptotic to
\(\pi^2/(3t)\), and the mode-3 coefficient to
\(3\pi^2/(4t)\).

For H160's **full two-chirality** normalized product
\(\widehat\Psi_q=\widehat I_q^+\otimes\widehat I_q^-\), the
plus and minus mode defects are orthogonal: each nonzero mode
changes the corresponding matter-minus-auxiliary energy
difference, while \(\widehat I_q^\pm\) has difference zero.
With H160.4's \(\mathbb H_m=T_m^++T_{-m}^-\) and
\(\mathbb D_m=T_m^+-T_{-m}^-\), both full mode defects obey

\[
 \boxed{\|\mathbb H_{\pm m}\widehat\Psi_q\|^2
 =\|\mathbb D_{\pm m}\widehat\Psi_q\|^2
 =2\frac{1-q^m}{1+q^m}
       (2m\langle L_0\rangle_q+K_m).}        \tag{H164.9}
\]

Their squared norms thus grow like \(m^2\pi^2/(6t)\).

## 4. The two limits and the claim boundary

For any **fixed** finite-energy matrix indices, the coefficient
\((q^{E+m}-q^E)(L_m)_{E,E+m}\) tends to zero as \(q\uparrow1\).
The unnormalized \(I_q\) converges coefficientwise to H163's
formal diagonal distribution, while \(\|I_q\|\to\infty\).
The normalized \(\widehat I_q\) has every fixed coefficient
tending to zero and converges **weakly to zero** in Hilbert space.
Equation (H164.8) rules out graph-norm or norm-small-constraint
convergence for this particular heat-damped path. It does not rule
out different approximate sequences, a selected weak rigging
form, or BRST cohomology. There is no native gravity operator,
joint H113/H139 regulator, or coupled physical state in this
calculation. [Sources and checks](SOURCE_MAP.md).
