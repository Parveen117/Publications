# QG-H124 — The next null-wave time order defeats the five-channel reduced trial

8 December 2026. H123 restored the reduced mixed spatial-shift/Hamiltonian identity and canceled the first nonflat null-wave time curl. A stronger test now expands its **same** candidate one order further along H93's exact four-dimensional classical null wave. A smooth quadratic local wave intensity produces two independent gradient coefficients at order $a\eta t^2$. No held-fixed transverse coefficient $\lambda$ can cancel both. This is a constructive obstruction to H123's **specified reduced first-order correction**, and a precise target for the next response channel. It is not a no-go theorem for quantum gravity or an off-shell full four-dimensional corrected algebra.

## 1. H124-T1: exact classical input and selected formal directions

Use the positive H93 chart with $\kappa_g=e^2=P_0=1$. On a small interval $J$ around $x=0$, take wave intensity $\eta>0$ and
\[
v_z(x)=1+x+zx^2>0,\qquad
p_z(x)=-x-\frac{x^2}{2}-\frac{zx^3}{3},\qquad p_z'=-v_z.
                                                               \tag{H124.1}
\]
Here $z$ is an arbitrary fixed real shape parameter; $z=1$ is the decisive witness. As in H121, choose a smooth compact $u_0$ that satisfies $u_0^2=2\eta v_z$ locally, taper it and add a disjoint lobe of opposite integral, giving a compact $\alpha_0$. The globally positive initial momentum $\bar P(x)=1+\eta p_z(x)$ is meant locally with $\bar P(0)=1$; outside $J$ it is completed by H93's integral formula. Its left-end reading is $g=1+\eta d>0$, where the physical $d$ is determined by the upstream wave. The result below is independent of $d$.

Let $N,M\in C_c^\infty(J)$ with $N=1$ near $\operatorname{supp}M$. H93's exact metric and canonical momentum, with $F'(x)=\bar P(x)$, obey on the positive short-time slab
\[
\begin{split}
B(t,x)&=1-\int_{x-t}^{x+t}\bar P(s)\,ds,\\
A(t,x)&=\frac{\bar P(x+t)}{\bar P(x-t)}B(t,x)^{-1/2},\\
P_{\rm can}(t,x)&=\frac{\bar P(x-t)+\bar P(x+t)}{2A(t,x)},\\
R_{\rm can}(t,x)&=\frac{A P_{\rm can}}{2B}-\frac14\partial_t\log A,\\
Q_m(t,x)&=2\eta v_z(x-t).
\end{split}                                                   \tag{H124.2}
\]
These exact relations reproduce H93; in particular the balanced Maxwell wave remains nonzero and null. For the $t^2$ momentum coefficient, expand $A$ through $t^3$ and $B=1-2t\bar P-t^3\bar P''/3+O(t^5)$. Use $s$ as an independent formal normal-variation direction; the $(\eta,t,s)$ jet is truncated only after retaining $\eta^1t^2s^1$.

## 2. H124-T2: analytic second-time H–H coefficient

Insert (H124.2) into H119.8's **full reduced canonical normal flow**, and use H87.7's Maxwell flow to vary $q=Q_m/A$. On the preserved null branch, $j=q$ and their normal variations agree. Use exactly H123.10's correction: H117's four-term density, $+\mathfrak S[C_{\rm ref}]/\sqrt A$, $+c_E^{\rm cov}K_E+c_JK_J+\lambda K_\perp$, where
\[
c_E^{\rm cov}=-\frac{4g+33}{24},\qquad c_J=-\frac1{6g},
\quad \lambda\text{ is a held-fixed finite branch scalar}.       \tag{H124.3}
\]
Write $\mathcal F_t(N,M)=\int(N\delta_MK-M\delta_NK)\,dx$ as in H121. H123 proves its $\eta t$ coefficient is zero. The next mixed coefficient is
\[
\boxed{[\eta t^2]\,\mathcal F_t(N,M)
=-\frac23\int M(x)\left[(6\lambda+55)v_z'(x)
                    +(6\lambda+9)v_z''(x)\right]dx.}             \tag{H124.4}
\]
This holds for every real $z$ for which the selected local wave is positive, and is independent of the first-order left-end shift $d$. It is the coefficient of $a\eta t^2$ in the first-order H–H correction; it says nothing about the independent $O(a^2)$ terms.

**Proof.** In [second_time_check.py](second_time_check.py), represent wave intensity to degree one, time to degree two and normal variation to degree one as a twelve-slot truncated algebra. Derive $A,B,P_{\rm can},R_{\rm can},Q_m$ from the *exact* H93 relations (H124.2); retain the third time jet of $A$ before differentiating it for $R_{\rm can}$. Insert H119.8's metric and momentum normal flow and the null Maxwell variation of $Q_m$. Form the full H123 correction, differentiate with respect to the normal direction, extract $\eta t^2s$, integrate by parts all derivatives of a generic compact lapse $M$, and subtract the $N=1$ response. The exact SymPy identity is
\[
-\frac23\left[
   6\lambda+55+z\{(12\lambda+110)x+12\lambda+18\}
 \right],
                                                               \tag{H124.5}
\]
which equals (H124.4) after $v_z'=1+2zx$ and $v_z''=2z$. The script asserts this identity and independence of $d$ with exact rational algebra. No finite differences or fitted coefficients enter the proof. $\square$

## 3. H124-T3: a smooth physical-wave obstruction for every fixed lambda

Take $z=1$. The integrand in (H124.5) is affine in $x$. To make it zero for **every** compact $M$ in $J$, its $x$ coefficient would require $\lambda=-55/6$, while its constant coefficient would require $\lambda=-73/18$; these are incompatible. Equivalently, for $\lambda=-55/6$ the surviving density is $184/3$ throughout $J$. For any other $\lambda$, the affine density is nonzero on some open subset and a nonnegative compact $M$ supported there witnesses a nonzero bracket. Thus **no single held-fixed $\lambda$ makes H123's proposed reduced H–H correction vanish at order $a\eta t^2$ on this one smooth null-wave family**.

H93's uncorrected full Einstein–Maxwell constraints vanish at every event. As in H121.7, for each sufficiently small $t$ the local first-order changes $P_{\rm can}\mapsto P_{\rm can}+a\,\delta P$ and $R_{\rm can}\mapsto R_{\rm can}+a\,\delta R$ solve the *reduced trial* $H_a=D_0=0$ through $O(a)$ by a smooth linear first-order ODE, with null Maxwell data held fixed. The $O(a)$ datum adjustment changes (H124.4) only at $O(a^2)$. Hence the defect persists on nearby local corrected constraint data; no exact corrected four-dimensional evolution is claimed.

H123.9's branch rule also has a finite continuous value at the null end $r_0=p_0/4$, namely $\lambda_{\rm cov}=-5/4$ in these selected units. It leaves, already for $z=0$, the explicit coefficient $-95\int M/3$ in (H124.4). The more general $z=1$ result establishes failure independent of how a **constant** $\lambda$ is chosen on the null branch.

## 4. Next gate

The mixed $D$–$H$ compensation and two lower H–H gates remain exact within their scopes; H124 identifies a higher-order obstruction of the specified response. A new term must supply independently adjustable $v'$ and $v''$ time-response channels while staying a spatial density, preserving $B=1$ and the H120 first transverse all-smear gate. Allowing $\lambda$ to depend on local fields would add its own canonical normal variation and needs a fresh joint calculation; choosing a spatially varying value by fitting (H124.4) is not a validated repair. The full four-dimensional action, off-shell ADM algebra, higher orders, boundary charges, ordered positive-domain operators and a nonzero physical state remain open. [Source and verification map](SOURCE_MAP.md).
