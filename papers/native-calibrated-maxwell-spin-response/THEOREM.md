# QG-H161 — A calibrated Maxwell pseudoscalar and loop-curvature jet

10 December 2026. H155 gives an analytic Einstein–Maxwell
characteristic family in which an incident electromagnetic
polarization rotates while both incoming metrics and null energy
profiles stay fixed. In that **specified incident field and
orientation calibration**, its Maxwell pseudoscalar and selected
transverse Weyl/spin curvature obey a simple leading corner-jet
identity. An optical-phase form makes the relation independent of
reciprocal affine rescaling of the marked null directions. An
exact electromagnetic duality control shows why this is a
family-specific sourced response, not a universal field equation.

## 1. Calibrated source and curvature data

Use H155's signature \((-+++)\), metric
\(g=-2e^{-M}du\,dv+G_{ab}dX^a dX^b\),
\(X=(x,y)\), \(\rho=\sqrt{\det G}>0\), and source-free
\(\mathcal F=d(\alpha_a dX^a)\). Let
\(f=\alpha_u\), \(h=\alpha_v\). Keep the incident data

\[
 \begin{array}{ll}
 v=0:&G=\cos^2(pu)I_2,\quad
 f=p\cos(pu)(\cos\lambda u,\sin\lambda u)^{\mathsf T},\\
 u=0:&G=\cos^2(rv)I_2,\quad
 h=r\cos(rv)(1,0)^{\mathsf T},
 \end{array}\qquad p,r>0,                          \tag{H161.1}
\]

with H155's affine normalization \(M=0\) on both axes.
The oriented volume is
\(\mathrm{vol}_g=e^{-M}\rho\,du\wedge dv\wedge dx\wedge dy\),
and \(\omega\) is H148's transverse \((x,y)\)-oriented
Levi-Civita Gram–Schmidt connection. Set

\[
 \mathcal I:=\frac{\mathcal F\wedge\mathcal F}
                       {\mathrm{vol}_g}
 =\frac{2(f_yh_x-f_xh_y)}{e^{-M}\rho},
 \qquad \mathcal K:=(d\omega)_{uv}.              \tag{H161.2}
\]

The exterior-product sign follows from
\((du\wedge dy)\wedge(dv\wedge dx)
=+du\wedge dv\wedge dx\wedge dy\).
H155's corner Maxwell and metric jets give

\[
 f_y=p\lambda u+O(d^2),\quad h_x=r+O(d),
 \quad h_y=O(d^2),\quad e^{-M}\rho=1+O(d^2),
 \quad d=|u|+|v|,
 \qquad \boxed{\mathcal I=2pr\lambda u+O(d^2).}
                                                        \tag{H161.3}
\]

For the curvature, H155.6 has trace-free shape jets
\(X=(G_{uv})^{\rm tf}=-2prK_d\) and
\(Z=(G_{uuv})^{\rm tf}=-2pr\lambda L_d\), where
\([K_d,L_d]=-2J\). Thus H148's actual mixed
Levi-Civita curvature yields

\[
 \boxed{\mathcal K=\tfrac18[X,Z]_J u^2v+O(d^4)
       =-p^2r^2\lambda u^2v+O(d^4).}       \tag{H161.4}
\]

Here \([X,Z]_J\) denotes the coefficient of \(J\), not a
new scalar field equation. The equality is H155's verified
on-shell jet, now compared with the independent Maxwell
pseudoscalar jet.

## 2. H161-T1: local source-response identity

Multiplying H161.3 by \(uv\) raises its remainder to
\(O(d^4)\). The two independently computed jets therefore
give, **only within family H161.1**,

\[
 \boxed{\mathcal K
   =-\frac{pr}{2}\,uv\,\mathcal I+O(d^4).}
                                                        \tag{H161.5}
\]

This is an equality through total degree three at the
interaction corner. In particular the exact Taylor coefficient
identity is

\[
 \boxed{\left.\partial_u^2\partial_v\mathcal K\right|_0
   =-pr\left.\partial_u\mathcal I\right|_0
   =-2p^2r^2\lambda.}                         \tag{H161.6}
\]

The factor \(uv\) records this characteristic family's
two-direction response delay. On the interaction side of the corner,
both electromagnetic waves contribute to the \(u\)-derivative of
\(\mathcal I\). Each isolated incoming null wave has
\(\mathcal F\wedge\mathcal F=0\). The selected mixed curvature
starts at \(u^2v\) in the interaction solution. Equation (H161.5) is not a pointwise
constitutive rule for general Einstein–Maxwell fields.

## 3. H161-T2: relational optical-phase form and finite loop

Define the scalar incident phases \(U=pu\), \(V=rv\) and
the positive corner energy normalization

\[
 \mathcal N=\sqrt{R_{uu}(0)R_{vv}(0)}=2pr,
 \quad R_{uu}(0)=2p^2,\quad R_{vv}(0)=2r^2.
                                                        \tag{H161.7}
\]

Regard \(dU,dV\) as the coframe supplied by these marked
optical phases. The ratio
\(\mathscr K:=d\omega/(dU\wedge dV)\) is a scalar relative to
that coframe. With \(\hat d=|U|+|V|\), H161.5 becomes

\[
 \boxed{d\omega
 =-\frac{UV}{\mathcal N}\,\mathcal I\,
       dU\wedge dV
   +O(\hat d^4)\,dU\wedge dV,}
 \quad
 \boxed{\left.\partial_U^2\partial_V\mathscr K\right|_0
 =-\frac{2}{\mathcal N}
      \left.\partial_U\mathcal I\right|_0.}
                                                        \tag{H161.8}
\]

This is coordinate independent **relative to the fixed scalar
phase labels and their ordered orientation**. Under reciprocal
affine changes \(u'=cu\), \(v'=c^{-1}v\), \(c>0\), the
incident rates become \(p'=p/c\), \(r'=cr\), and
\(\lambda'=\lambda/c\). Hence \(U,V,\mathcal N\) and
the displayed two-form identity are unchanged. An arbitrary
new choice of phase origins, incident polarizations or duality
frame is outside this claim.

For the positively oriented **optical-phase square**
\(D_\varepsilon=\{\varepsilon\le U,V\le2\varepsilon\}\),
parallel-vector transport has angle
\(\Theta_\lambda=-\int_{D_\varepsilon}d\omega\). Integrating
H161.8 gives the weighted source relation

\[
 \boxed{\Theta_\lambda(\varepsilon)
  =\frac1{\mathcal N}\int_{D_\varepsilon}
                  UV\,\mathcal I\,dU\,dV
       +O(\varepsilon^6)
  =\frac72\frac\lambda p\,\varepsilon^5
       +O(\varepsilon^6).}                     \tag{H161.9}
\]

H147's loop phase is \(e^{i\Theta_\lambda}\). The weight
\(UV\) and the fixed phase coframe are part of this result;
the unweighted integral of \(\mathcal I\) is not the selected
spin flux.

## 4. Aligned, reflected, and duality controls

For \(\lambda=0\), H155's unique aligned development has
diagonal \(G\), hence \(d\omega=0\) exactly, and its Maxwell
two-form has only one transverse polarization, hence
\(\mathcal I=0\) exactly. Both sides of H161.5–9 vanish,
while \(R_{uu}(0)=2p^2\), \(R_{vv}(0)=2r^2\) remain nonzero.
Reflecting the marked \(y\) axis exchanges \(\lambda\)
and \(-\lambda\); with the same declared orientation,
\(\mathcal I\), \(d\omega\), and the signed loop angle are
odd, while the incoming metric and null energies are fixed.

**Exact duality negative control.** In the aligned solution,
put \(W=pu+rv\). One representative is

\[
 \mathcal F_0=\cos W\,(p\,du+r\,dv)\wedge dx,
 \quad \mathcal F_0\wedge\mathcal F_0=0,
 \quad \mathcal F_{0\,\mu\nu}\mathcal F_0^{\mu\nu}=-4pr.
                                                        \tag{H161.10}
\]

For a constant electromagnetic duality angle \(\alpha\),
\(\mathcal F_\alpha=\cos\alpha\,\mathcal F_0
+\sin\alpha\,*\mathcal F_0\) is source-free Maxwell and
has the **same Einstein–Maxwell stress and metric**. With the
Hodge star of the stated signature and orientation,
\(*^2=-1\) on two-forms and

\[
 \mathcal I_\alpha
 =\cos(2\alpha)\mathcal I_0
  +\sin(2\alpha)
       \frac{\mathcal F_0\wedge *\mathcal F_0}
            {\mathrm{vol}_g}.
 \quad \alpha=\pi/4:\qquad
 \boxed{\mathcal I_{\pi/4}=-2pr,\qquad d\omega=0.}
                                                        \tag{H161.11}
\]

The right side proposed by H161.5 would then be
\(+p^2r^2uv\), nonzero at degree two, while its left side
remains zero. The duality-rotated field no longer obeys the
fixed incident polarization representative H161.1. This is
an explicit obstruction to promoting H161.5 or H161.8 to
a duality-invariant or universal source-to-Weyl equation.

H161 inherits H155's local analytic Einstein–Maxwell solution
and its fixed-data comparison. It does not establish a
detector, a native cut-to-metric law, global propagation,
arbitrary refoliation, or a joint quantum constraint and
physical-state construction. [Sources and audit](SOURCE_MAP.md).
