# QG-H73 — A mixed low/high CCR term at an ADM quadratic coefficient

8 December 2026. H72 reconstructs H70's omitted next coefficient as a high-mode commutator for each **frozen classical** low datum. This packet tests the next step: make the low Fourier coefficients operators too. A specific \(H_2\) subexpression acquires a nonzero mixed commutator that the frozen-base calculation cannot see. It is a domain and ordering gate, not an anomaly verdict for full quantum gravity.

## 1. H73-T1: a source-normalized high-linear subexpression

Keep H68's x-dependent polarized diagonal 3+1 chart with \(\kappa_g>0\) and \(k=2\pi n\ne0\). Take \(\mathcal E_1\) low lapse data \(N=c=\cos(kx)\), \(M=s=\sin(kx)\) and classical base \(u=a c\), \(P=b c\), \(t=R=0\). The zero and \(2k\) modes lie in an enlarged tangent chart; write its unnormalized high cosine/sine coordinates as \(u_c,u_s,t_c,t_s,p_c,p_s,r_c,r_s\). H70's quadratic constraint coefficient is

\[
H_2[N]=\kappa_g\langle N(P^2-4PR)\rangle
 +\frac1{2\kappa_g}\langle N' u t'\rangle
 -\frac1{4\kappa_g}\langle N(t')^2\rangle .
                                                               \tag{H73.1}
\]

Differentiate (H73.1) at the selected **classical** base, then retain only terms linear in the \(2k\) high canonical variables. The high \(u\)-gradient vanishes there. The \(t\)-gradient is \(-(N'u)'/(2\kappa_g)\); the \(P,R\)-gradients are \(2\kappa_gNP,-4\kappa_gNP\). Fourier orthogonality gives

\[
\begin{split}
L_N&=\alpha a\,t_c+b X_c,\qquad
L_M=\alpha a\,t_s+b X_s,\\
\alpha&=\frac{k^2}{4\kappa_g},\qquad
X_c=\kappa_g(p_c/2-r_c),\quad X_s=\kappa_g(p_s/2-r_s).
\end{split}                                                     \tag{H73.2}
\]

For example \(-(c'u)'=ak^2\cos(2kx)\), whose pairing with \(\cos(2kx)\) gives the factor \(1/2\) in \(\alpha\). Other low or zero-mode pieces of the full \(H_2\) are **not** included in \(L_N,L_M\).

## 2. H73-T2: frozen versus promoted low coefficients

The pulled-back symplectic one-form, after its \(\epsilon^2\) factor is divided out, contains

\[
\tfrac12(b\,\delta a+p_c\,\delta u_c+p_s\,\delta u_s)
   +r_c\,\delta t_c+r_s\,\delta t_s.
                                                               \tag{H73.3}
\]

On the common finite-mode Schwartz representation, the corresponding CCR are

\[
[a,b]=[u_c,p_c]=[u_s,p_s]=2i\hbar_{\rm eff},\qquad
[t_c,r_c]=[t_s,r_s]=i\hbar_{\rm eff},
                                                               \tag{H73.4}
\]

and cross-mode commutators vanish. If \(a,b\) are **numbers**, the cosine and sine high blocks commute, hence \([L_N,L_M]=0\), consistent with H72's fibrewise result. Indeed \(V=cs'-sc'=k\) is constant and H70's full next coefficient \(-\langle V P u'\rangle=0\) at this datum.

If instead \(a,b\) are the low canonical operators in (H73.4), they commute with the high sector but not with one another. Direct ordered multiplication gives the exact identity

\[
\boxed{[L_N,L_M]
 =2i\hbar_{\rm eff}\alpha(t_cX_s-X_ct_s)
 =\frac{i\hbar_{\rm eff}k^2}{2}
       \big[t_c(p_s/2-r_s)-(p_c/2-r_c)t_s\big]\ne0.}
                                                               \tag{H73.5}
\]

No high-mode CCR term appears in this fixture because the c/s high blocks differ; the entire result comes from \([a,b]\). It follows from the general ordered rule \([AY,BZ]=[A,B]YZ+BA[Y,Z]\) when low \(A,B\) commute with high \(Y,Z\). The pinned RKF Pāṇinian compiler checks a ten-token presentation of (H73.4), joins all 120 critical pairs, verifies dagger descent and replays (H73.5). With frozen \(a=b=1\), it separately reduces the high commutator to zero. The exact executable coefficients set \(\hbar_{\rm eff}=\kappa_g=k^2=1\); no assertion that physical \(k^2\) equals one is made.

## 3. H73-T3: nonzero on the selected domain, with an honest boundary

To see that the right side is not merely an unreduced formal word, represent \(p_c,p_s=-2i\hbar_{\rm eff}\partial_{u_c,u_s}\), \(r_c,r_s=-i\hbar_{\rm eff}\partial_{t_c,t_s}\) on high-mode Schwartz functions. On the centered factorized Gaussian \(\phi_0\propto\exp[-(u_c^2+u_s^2+t_c^2+t_s^2)/2]\), the bracket in (H73.5) has a nonzero factor proportional to \((t_cu_s-u_ct_s)\phi_0\). Its Gaussian expectation is nevertheless zero. Thus the operator is nonzero on a dense common domain, while a selected scalar readout can miss it.

The restriction \(t=R=0\) was used **only** to extract the high-linear classical coefficient before promoting \(a,b\). It is not an algebra homomorphism that deletes the low \(t,R\) CCR; H72-T2 forbids such deletion. Nor is (H73.5) the complete commutator \([\widehat H_2[N],\widehat H_2[M]]\): low-only, high-quadratic and other cross terms, \(H_1\)-\(H_3\), Weyl ordering, the field-dependent diffeomorphism generator and all-mode domain must be included before assessing closure. A nonzero mixed subexpression can combine with other terms in the legitimate full constraint bracket.

The new obligation is precise: a future all-mode operator map must retain the high return **and** these low/high coefficient commutators on one invariant domain, then compare the entire ordered expression with the ADM structure function or a separately derived native replacement. Pāṇinian confluence verifies a supplied algebra; it does not select the Einstein action, physical clock, state quotient or experimental readout. [Sources and limits](SOURCE_MAP.md).
