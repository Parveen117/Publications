# QG-H105 — An exact wave drives a balanced, nonzero frame response

8 December 2026. H104 sourced a moving projective frame from the positive longitudinal ADM metric on a selected joint circle regulator. The exact H93 Einstein–Maxwell wave is instead nonperiodic and has different momentum ends. Here the **same metric functional** is evaluated on a finite observation window inside H93's genuine positive short-time solution, without periodizing that solution. Its first time response has zero window integral and a nonzero end contrast determined by wave energy. An exact finite-time end formula and an exact window identity explain the balance. These are properties of a specified frame reading, not a new universal field equation or a cancellation of H97's quantum anomaly.

## 1. H105-T1: a projective reading on the actual nonperiodic metric

Use H93's smooth compact \(\alpha_0\), \(u_0=\alpha_0'\not\equiv0\), and choose a dimensionless x-chart whose fixed window \(J=[0,2\pi]\) contains the support of \(u_0\) strictly inside it. H93's lapse/longitudinal metric component is \(A(t,x)=E(t,x)>0\) for a uniform short slab. Define on this **interval**
\[
r_t(x)=\sqrt{E(t,x)},\quad
\bar r_t=\frac1{2\pi}\int_Jr_t(s)\,ds,\quad
X_t(x)=\frac1{\bar r_t}\int_0^x r_t(s)\,ds.          \tag{H105.1}
\]
It has \(X_t(0)=0\), \(X_t(2\pi)=2\pi\) and \(X_t'>0\).
The H103/H104 projective functional is well defined here:
\[
\boxed{\mathfrak S_t(x)
=\frac{E_{xx}}{2E}
-\frac{5E_x^2}{8E^2}
+\frac{E}{2\bar r_t^2}-\frac12.}                    \tag{H105.2}
\]
The added quadratic reference is a **declared observation convention** inherited from the circle \(m^3-m\) representation. On an interval its finite composition law applies to diffeomorphisms fixing both endpoints. This does not assert a Virasoro Fourier representation or periodic gravity for H93.

At \(t=0\), H93 gives \(E=1\) everywhere, so \(X_0=x\) and \(\mathfrak S_0=0\). Nevertheless the exact solution has a nonzero time response.

## 2. H105-T2: zero net first response, nonzero energy-linked end contrast

Write H93/H87's positive momentum profile and wave intensity as
\[
P(x)=P_- -\frac1{2e^2}\int_{-\infty}^x u_0(s)^2ds,
\quad
\mathcal I=\frac1{e^2}\int_{\mathbb R}u_0(s)^2ds>0,
\quad P_+-P_-=-\frac{\mathcal I}{2}.                \tag{H105.3}
\]
From H93.10 and \(P'=-u_0^2/(2e^2)\),
\[
\dot E(0,x)=\kappa_gP-\frac{u_0^2}{e^2P}
=\kappa_gP+2(\log P)',\quad
h(x):=\dot r_0(x)
=\frac{\kappa_gP}{2}+\frac{P'}P.                    \tag{H105.4}
\]
Let \(\bar h=(2\pi)^{-1}\int_J h\,dx\).
Differentiating the **exact** finite-time expression (H105.2) at the marked slice gives
\[
\boxed{\dot{\mathfrak S}_0=h''+h-\bar h.}            \tag{H105.5}
\]
Since the wave support stays away from the endpoints, \(P\) and \(h\) are constant on both exterior parts and \(h'(0)=h'(2\pi)=0\). Therefore
\[
\boxed{\int_J\dot{\mathfrak S}_0\,dx=0,\qquad
\dot{\mathfrak S}_0(2\pi)-\dot{\mathfrak S}_0(0)
=\frac{\kappa_g}{2}(P_+-P_-)
=-\frac{\kappa_g\mathcal I}{4}<0.}                  \tag{H105.6}
\]
The local first response is necessarily nonzero because its two end values differ, even though its **net** is exactly zero. This is one rigorous realization of a nonempty dynamic zero reading in this selected frame: cancellation of a specified integral, not absence of a gravitational or Maxwell field. It is not a diffeomorphism-invariant observable by itself.

**Proof.** At \(E_0=1\), derivatives of the \(E_x^2\) term vanish. Also \(\dot{\bar r}_0=\bar h\). Thus the derivative of \(E/(2\bar r^2)\) is \(\dot E/2-\bar h=h-\bar h\), while that of \(E_{xx}/(2E)\) is \(h''\). Integrate (H105.5) and use the exterior constancy. At the ends, \(h_\pm=\kappa_gP_\pm/2\), giving (H105.6). \(\square\)

## 3. H105-T3: finite-time tail contrast and exact balance identity

Choose a smaller time slab so that \(x\pm t\) at each end remain in its wave-free exterior. H93's exact formula \(Q(t,x)=1-\kappa_g\int_{x-t}^{x+t}P(s)ds\) gives in the two tails
\[
E_\pm(t)=(1-2\kappa_gP_\pm t)^{-1/2}.
\]
Since all spatial derivatives of \(E\) vanish in those tails, the **finite-time** observation contrast is
\[
\boxed{\mathfrak S_t(2\pi)-\mathfrak S_t(0)
=\frac{(1-2\kappa_gP_+t)^{-1/2}
      -(1-2\kappa_gP_-t)^{-1/2}}
       {2\bar r_t^2}.}                              \tag{H105.7}
\]
This exact expression uses the positive H93 slab and the measured window length \(\bar r_t\). Its first coefficient is (H105.6); there is no claim of constant contrast at later time.

For any smooth positive \(E\) on this window with \(E_x=0\) at its endpoints, integration by parts in (H105.2) gives the **exact** net relation
\[
\boxed{\int_J\mathfrak S_t\,dx
=\frac1{2\bar r_t^2}\int_J(r_t-\bar r_t)^2dx
-\frac18\int_J\left(\frac{E_x}{E}\right)^2dx.}     \tag{H105.8}
\]
The first term measures spread of local proper length; the second is a gradient cost. At the marked H93 slice both vanish; their first time coefficients vanish, recovering the zero net in (H105.6). At finite \(t\), they need not cancel: a zero net occurs **if and only if** their displayed values agree. Thus “balance” is an explicit condition, not a universal proclamation.

**Proof.** In the exterior \(P=P_\pm\), so H93's \(Q=1-2\kappa_gP_\pm t\) and the ratio \(P(x+t)/P(x-t)=1\); hence \(E=Q^{-1/2}\). In (H105.2), integrate \(E_{xx}/(2E)\) by parts. Its bulk gradient term combines with \(-5E_x^2/(8E^2)\) into \(-E_x^2/(8E^2)\), and the boundary term vanishes. Finally \(\int E-(2\pi)\bar r^2=\int(r-\bar r)^2\). \(\square\)

## 4. Verification and boundary

A smooth compact bump example (\(e^2=1\), \(\kappa_g=0.1\), \(P_-=2\)) gives \(\mathcal I\approx0.0409587061\). Direct quadrature of (H105.5) gives net \(-8.8\times10^{-17}\) at the sampling resolution and end contrast \(-0.00102396756\), versus \(-\kappa_g\mathcal I/4=-0.00102396765\). The derivations above, not these illustrative numerics, establish the identities.

The energy contrast is tied to the chosen normalized interval projective connection. H97's \(c=1\) matter return is a local operator result on a **periodic matter regulator**. H105 is a classical geometric reading of a **nonperiodic exact wave**; equality of visual \(m=2\) patterns or first responses would not prove a shared quantum regulator, an anomaly cancellation, or a physical Dirac state. That bridge requires a common action, boundary terms, operator ordering/domain, and the full local constraint algebra. [Sources and verification](SOURCE_MAP.md).
