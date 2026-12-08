# QG-H69 — A typed two-slice EMK/coframe normal-momentum adapter

8 December 2026. U20 already supplies a conditional post-cut coframe-to-metric bridge. R7 already supplies typed transported increments, but explicitly does not turn them into rates without an admitted clock. H60/H63 show why a single spatial metric cannot determine the signed normal momentum needed by the Einstein constraints. This packet joins those existing pieces into an exact two-slice identity and a conditional ADM momentum map, with a nonzero bracket witness and an independent native-return guard. It does not claim that native EMK selects Einstein dynamics.

## 1. H69-T1: exact finite transported metric change

Admit U20's invertible coframe \(e:TM\to V\) and an internal nondegenerate symmetric form \(H\) in a smooth post-cut representation. Choose a spacelike spatial subbundle and **matched spatial directions** \(i,j\) on two slices at labels \(\tau,\tau+\delta\). Let

\[
 U:V_\tau\to V_{\tau+\delta},\qquad
 H_+(Uv,Uw)=H_-(v,w)
                                                               \tag{H69.1}
\]

be a typed metric-compatible time arrow. Write \(e_i^-=e_i(\tau)\), \(e_i^+=e_i(\tau+\delta)\) and \(q^\pm_{ij}=H_\pm(e_i^\pm,e_j^\pm)\), with the spatial matrices \(q^\pm\) positive definite. In R7's **backward** comparison convention with a ledger \(L_i\) fixed before observing the residual,

\[
 \delta_e e_i=Ue_i^- -e_i^+-L_i,\qquad
 E_i=e_i^+-Ue_i^-=-\delta_e e_i-L_i.
                                                               \tag{H69.2}
\]

Expanding \(e_i^+=Ue_i^-+E_i\) gives the exact finite identity

\[
 \boxed{q^+_{ij}-q^-_{ij}
 =H_+(Ue_i^-,E_j)+H_+(E_i,Ue_j^-)+H_+(E_i,E_j).}
                                                               \tag{H69.3}
\]

The quadratic term is required at finite increment; discarding it is only a controlled first-order limit. Under independent frame changes \(G_-,G_+\), take \(e^\pm\mapsto G_\pm e^\pm\), \(U\mapsto G_+UG_-^{-1}\), \(H_\pm\mapsto G_\pm^{-T}H_\pm G_\pm^{-1}\), \(L,E\mapsto G_+(L,E)\). Every term in (H69.3) is invariant. This is a typed map between **two coframe states**, not a claim that an even metric captures the whole native return register.

## 2. H69-T2: conditional smooth normal momentum

Add a calibrated \(\delta>0\), a smooth temporal transport with \(U_{\delta}=I+O(\delta)\) in a chosen trivialization, and a predeclared ledger such that \(E_i=\delta v_i+o(\delta)\). Then (H69.3) has the limit

\[
 \dot q_{ij}=H(e_i,v_j)+H(v_i,e_j).
                                                               \tag{H69.4}
\]

The dot differentiates the **matched spatial metric**. A chosen lapse \(N>0\), shift \(\beta\) and foliation determine its normal part; *if additionally MG's conditional torsion-free Einstein action is admitted*, H59's ADM relation gives

\[
 K_{ij}=\frac{\dot q_{ij}-\mathcal L_\beta q_{ij}}{2N},
 \qquad
 \boxed{\pi^{ij}=\frac{\sqrt q}{2\kappa_g}
             (K^{ij}-q^{ij}K)}.
                                                               \tag{H69.5}
\]

Thus the **supplied** dynamics converts a typed finite EMK/coframe comparison into normal momentum. U20 and R7 alone give neither the lapse, physical clock, Einstein coupling nor a quantum constraint representation. A zero clock increment cannot be divided by. If only the ledger-subtracted native increment \(\delta_e e_i\) is retained, an undetermined \(L_i\) makes reconstruction of \(E_i\) and its rate nonunique; when both coframes and \(U\) are supplied, \(E_i=e_i^+-Ue_i^-\) is fixed directly. Matching a single metric slice also leaves \(\dot q\) free. H24's rods provide a kinematic spatial chart only for unit-volume metrics; arbitrary volume-changing two-slice histories require an extended rod/volume contract.

## 3. H69-T3: a signed H63 bracket witness from a coframe history

Take \(H=\operatorname{diag}(-1,1,1,1)\), a local spacetime coframe with \(e_\tau=N_0E_0\) for a constant \(N_0>0\), \(e_x=E_1\), and for small \(\epsilon\tau T\)

\[
 e_y(\tau,x)=\sqrt{1+\epsilon\tau T\cos(kx)}\,E_2,\qquad
 e_z(\tau,x)=\sqrt{1+\epsilon\tau T\cos(kx)}\,E_3,
 \quad k=2\pi n\ne0.
                                                               \tag{H69.6}
\]

Choose a compatible smooth torsion-free U20 connection, temporal comparison gauge \(U=I\) along the fixed spatial coordinates, \(L=0\) and zero shift. The spacetime metric has \(g_{\tau\tau}=-N_0^2\), so its ADM lapse is precisely \(N_0\). The spatial metric is

\[
 q(\tau)=\operatorname{diag}
       (1,1+\epsilon\tau T\cos(kx),1+\epsilon\tau T\cos(kx)),
 \qquad\int_{T^3}\sqrt q\,d^3x=1.
                                                               \tag{H69.7}
\]

This special history stays in H24's unit-volume spatial class for sufficiently small \(\tau\); the connection and temporal gauge are admitted representation choices. At \(\tau=0\), \(q=I\) and \(\dot q_{yy}=\dot q_{zz}=\epsilon T\cos(kx)\). Equation (H69.5) gives

\[
 \pi^{xx}=-\frac{\epsilon T}{2\kappa_gN_0}\cos(kx),
 \quad p=-\frac{T}{2\kappa_gN_0},
 \quad\boxed{D_1[c']= -k^2p
                 =\frac{k^2T}{2\kappa_gN_0}},
                                                               \tag{H69.8}
\]

exactly H63's leading normal–normal bracket coefficient. The two histories \(T\) and \(-T\) have the **same initial spatial metric** and opposite normal momentum/bracket sign. An actual second slice with calibrated \(\delta\) distinguishes them: \(E_y=[\sqrt{1+\epsilon\delta T c}-1]E_2\), and (H69.3)'s linear plus quadratic terms give \(q^+_{yy}-q^-_{yy}=\epsilon\delta T c\) exactly. This is a conditional classical readout of the signed rate, not an EMK-derived detector or physical dynamics prediction.

## 4. H69-T4: native return data are a separate guard

R7's two-mode KIR carrier has \(R^2=-I\), \(K^2=I\), \(KR=-RK\). Compare **two paths with the same endpoints**, with transports \(U_1=KR\) and \(U_2=RK=-U_1\). Their relative return is \(U_1^{-1}U_2=-I\). Any even-rank tensor lift, including a metric response, sees the same return, while an odd vector endpoint changes sign. A frame change at the common endpoint conjugates their **relative** return; it cannot remove central \(-I\) by re-framing one open arrow alone. A declared sheet register may distinguish further returns.

This finite native parity control does **not** assert different ADM momentum for histories with the same \(q,\dot q\). Its point is that the coframe/normal-momentum adapter should keep the typed odd/return ledger alongside metric data rather than erase it in an even invariant such as the selected response \(\chi\). A 2D KIR return is not automatically a physical 4D Lorentz holonomy; a compatible spacelike embedding and its orientation/time policy would be additional representation data.

## 5. What remains open

H69 supplies an exact typed finite metric-change law and a **conditional** route to the signed ADM momentum that H63/H68 need. It does not derive a spacetime coframe, clock, lapse, shift, action, universal coupling, quantum state space, common-domain local operators, nonlinear structure-function algebra or calibrated experiment from the native cut/return algebra. H68's bandlimited leading quantum bracket and H67's first mode-product repair remain tests that any full adapter must meet on its own declared carrier. [Source map](SOURCE_MAP.md).
