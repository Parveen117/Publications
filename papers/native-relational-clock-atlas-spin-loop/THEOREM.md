# QG-H183 — A circle-valued relational clock across the turns

10 December 2026. H179 uses the transverse orbit area \(T=\rho\) and
Maxwell scalar \(S=F_{\mu\nu}F^{\mu\nu}\) to select a local event and
spin loop on H170's exactly constrained Einstein–Maxwell data. That
clock Jacobian vanishes at four turning points of the initial circle.
Here two further **field-derived scalars**, already present in H179's
intrinsic branch filter, form a finite overlapping atlas across all
four turns. One chart gives a nonzero signed loop coefficient at
\(x=0,\pi\); at \(x=\pi/2,3\pi/2\), where the spin itself vanishes,
a relational derivative and a one-sided field-selected loop retain
the two opposite spin orientations. This is a classical local
solution-germ construction in the marked, oriented H170 sector, not
a global clock or a quantum observable.

## 1. Intrinsic labels on the constrained pair

Keep H179's marked transverse translation generators and positive
unit cell, base and transverse orientations, time orientation, and
nonzero electric field. On the open region where \(\nabla T\) is
future timelike, write

\[
 u=\frac{\nabla T}{\sqrt{-h(\nabla T,\nabla T)}},\qquad
 v=\text{the positively oriented unit spacelike complement of }u,
 \qquad e=\frac{G^{-1}F(u,\cdot)}{\|G^{-1}F(u,\cdot)\|_G}.
                                                               \tag{H183.1}
\]

Here \(h\) is the Lorentzian base metric. Let \(J_G\) be the
positive transverse quarter-turn. H179's sign-filter scalar and
one further directional derivative are

\[
 \boxed{b=\langle J_Ge,(G^{-1}v(G))e\rangle_G,
 \qquad c=v(b).}                                      \tag{H183.2}
\]

They are scalar functions on the base under orientation- and
time-orientation-preserving base diffeomorphisms transporting the
marked transverse generators. They are Maxwell-gauge and transverse
orthonormal-frame invariant. Since \(b\) is quadratic in \(e\),
reversing the electric vector also leaves \(b,c\) unchanged.
The definition of \(c\) contains a second base derivative of
the metric/source fields; it is not a new independent field.

For H170's two exactly constrained initial data put
\(\sigma=\tfrac14\sin x\), \(\beta=\tfrac14\),
\(G=e^{\sigma L_d}\), and shear-momentum sign
\(\lambda=\pm1\). H179 gives \(T=1\), \(nT=-6\),
\(v=s=\partial_x\), and in the symmetric-root transverse frame
\(e=(1,0)^T\), \(G^{-1}v(G)=\sigma' L_d\). Hence **for both signs**

\[
 \boxed{b(x)=\frac{\cos x}{4},\qquad
 c(x)=-\frac{\sin x}{4},\qquad
 \widehat f_\lambda(x)=\lambda\frac{\cos x}{8}
                         =\frac\lambda2 b(x).}       \tag{H183.3}
\]

The old Maxwell label is \(S=-11+\cos^2x/16\), so
\(\Delta_S=(dT\wedge dS)(n,v)=3\sin2x/8\) and vanishes
at every \(x=k\pi/2\).

## 2. H183-T1: an overlapping local atlas

For the scalar pairs \((T,b)\) and \((T,c)\), define their oriented
clock Jacobians by \(\Delta_b=(dT\wedge db)(u,v)\) and
\(\Delta_c=(dT\wedge dc)(u,v)\). On the seed circle,

\[
 \boxed{\Delta_b=\frac32\sin x,\qquad
 \Delta_c=\frac32\cos x,\qquad
 \Delta_b^2+\Delta_c^2=\frac94>0.}               \tag{H183.4}
\]

Thus at least one label pair is invertible at **every** point,
including all four turns of \((T,S)\). The inverse function
theorem supplies local branches in any smooth development.
There is also a stronger circle-valued label. Wherever
\(r=\sqrt{b^2+c^2}>0\), set

\[
 \boxed{W=\frac{b-i c}{r}\in S^1,\qquad
 r\big|_{\rm seed}=\tfrac14,\quad
 W\big|_{\rm seed}=e^{ix},\quad
 v(\arg W)\big|_{\rm seed}=1.}                  \tag{H183.4a}
\]

No single real angle is chosen globally. Compactness keeps \(r>0\)
and the angular derivative positive on a sufficiently short
collar. Since \(nT=-6\) uniformly on the seed, nearby levels of
\(T\) are circles parametrized by normal flow. On each level,
\(W:S^1\to S^1\) is a local orientation-preserving diffeomorphism
with degree one, inherited by homotopy from \(e^{ix}\). A degree-one
circle covering is a diffeomorphism. Thus, after shortening the
collar if necessary, \((T,W)\) is a diffeomorphism onto a small
\(T\)-interval times \(S^1\). This is a global **coordinate of
that local solution collar**, not a global spacetime clock.
In any local angular coordinate \(\chi=\arg W\), its seed
Jacobian and signed spin pullback take the smooth form

\[
 \boxed{\Delta_\chi=(dT\wedge d\chi)(u,v)=-6,
 \qquad \widehat f_\lambda=\frac\lambda8\cos\chi,
 \qquad \left.\frac{\widehat f_\lambda}{\Delta_\chi}
                 \right|_{T=1}=-\frac\lambda{48}\cos\chi.}
                                                        \tag{H183.4b}
\]

These coefficient identities hold **on the seed level**; their
extensions into the collar are smooth but need not keep the same
trigonometric form. No global real-valued \(\chi\) is asserted.

The following real charts are its convenient local descriptions.
The two \((T,b)\) branches with the same labels are selected by
\(c<0\) (\(\sin x>0\)) or \(c>0\) (\(\sin x<0\)); the two
\((T,c)\) branches are selected by \(b>0\) (\(\cos x>0\)) or
\(b<0\) (\(\cos x<0\)). These four intrinsic sign-filtered
charts cover the entire compact seed circle. On overlaps their
transition maps are ordinary local changes of scalar labels;
at the seed, where both Jacobians are nonzero, the Jacobian
ratio is \(\Delta_c/\Delta_b=\cot x\).

The same compactness and strict-sign argument as H179 allows
sufficiently short solution germs around the seed circle:
\(T=1\) occurs only on that circle nearby because \(nT=-6\)
uniformly, and the signs and nonzero Jacobians persist on the
chosen chart neighborhoods. This is a local atlas for a marked
solution germ. It does not assert that remote repetitions of the
same labels are absent in a longer spacetime.

## 3. H183-T2: signed spin and finite loops through the turns

Let \(\mathscr F=d\omega=\widehat f\,\mathrm{vol}_h\) be H174's
oriented transverse spin curvature. On a branch where \((T,c)\)
is invertible, its pullback coefficient on the seed is

\[
 \boxed{\frac{\widehat f_\lambda}{\Delta_c}
       =\frac{\lambda}{12}\quad(\cos x\ne0).}      \tag{H183.5}
\]

In particular the turning points \(x=0,\pi\) of the old
Maxwell clock admit a field-selected label rectangle \(Q\)
near \((T,c)=(1,0)\), with its branch fixed by \(b>0\) or
\(b<0\), and H147 angle

\[
 \boxed{\Theta_\lambda(Q)
   =-\frac\lambda{12}|Q|
       +O(|Q|\operatorname{diam}Q).}                 \tag{H183.6}
\]

At \(x=\pi/2,3\pi/2\), the selected curvature itself is zero;
no nonzero first-area coefficient can exist there. The \((T,b)\)
chart is regular and carries the signed **relational slope**

\[
 \boxed{\left.\partial_b
  [\widehat f_\lambda\circ p_{T,b}]
           \right|_{T=1,b=0}=\frac\lambda2.}       \tag{H183.7}
\]

There is also a finite one-sided control at \(x=\pi/2\), selected
by \(c<0\). Let
\(Q_\epsilon=[1-\epsilon^2,1+\epsilon^2]_T
              \times[0,\epsilon]_b\), \(\epsilon>0\) small, with
positive \(dT\wedge db\) orientation. On the seed branch,
\(\sin x=\sqrt{1-16b^2}\) and

\[
 \left.\frac{\widehat f_\lambda}{\Delta_b}\right|_{T=1}
  =\frac{\lambda b}{3\sqrt{1-16b^2}}
  =\frac\lambda3 b+O(b^3).
\]

Smoothness across \(T=1\) contributes \(O(\epsilon^2)\)
uniformly on \(Q_\epsilon\); its integral is
\(O(\epsilon^5)\). Consequently

\[
 \boxed{\Theta_\lambda(Q_\epsilon)
       =-\frac\lambda3\epsilon^4+O(\epsilon^5).}   \tag{H183.8}
\]

Thus the two signs give different nonunit phases for sufficiently
small \(\epsilon\), even though the point curvature at the
central event vanishes. At \(x=3\pi/2\), use the \(c>0\) branch;
the same construction changes the displayed leading sign because
\(\Delta_b<0\). The signed-slope statement H183.7 holds at both.

On overlaps the pulled-back two-forms agree by change of variables.
For a finite base diffeomorphism preserving the marked symmetry
and orientations, \(T,b,c,\widehat f\) pull back as scalars,
the inverse branches transport with the fields, and the
field-selected disk and its spin integral are unchanged.
This is a local gauge-covariant solution observable. Full
four-dimensional diffeomorphisms that change the marked symmetry,
a global clock atlas, arbitrary remote branches, operational
electric-axis selection, and the quantum Dirac/state construction
remain open. [Sources and exact checks](SOURCE_MAP.md).
