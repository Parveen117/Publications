# QG-H106 — A spatially invariant two-frame wave reading

8 December 2026. H104/H105 attached a projective response to a single longitudinal metric frame. That response transforms with an inhomogeneous term and is not itself a spatial scalar. A relation between **two** frames can remove that term exactly. In the selected x-dependent Einstein–Maxwell polarization, the positive ADM length density and a second length density made from the Maxwell field strength give two projective connections. Their difference is a quadratic differential; dividing by the metric produces a scalar under the admitted x-reparametrizations. On H93's flat marked slice it distinguishes a nonzero balanced Maxwell wave from the empty-wave datum, despite \(A=1\) for both. This is a precisely scoped **spatial** relational observable family, not an invariant under time refoliations or a solution of the quantum constraint algebra.

## 1. H106-T1: two positive frames and an exact scalar relation

On a finite interval \(J=[0,2\pi]\) within H86's positive diagonal ADM chart, let \(A=q_{xx}>0\) and \(F_{xy}=\partial_x\alpha\) for the y-polarized Maxwell field. Let \(\beta>0\) have the units needed for \(C_\beta\) to be a metric component; it is a **chosen probe parameter**, not a derived coupling. Define
\[
C_\beta(x)=A(x)+\frac{\beta}{e^2}F_{xy}(x)^2>0,\qquad
\bar r_C=\frac1{2\pi}\int_J\sqrt{C_\beta}\,dx,\qquad
X_C(x)=\frac1{\bar r_C}\int_0^x\sqrt{C_\beta(s)}\,ds. \tag{H106.1}
\]
For \(A\) use H104/H105's analogous \(\bar r_A,X_A\) and projective response
\[
\mathfrak S[M]=\frac{M''}{2M}-\frac{5(M')^2}{8M^2}
+\frac{M}{2\bar r_M^2}-\frac12,\qquad M=A,C_\beta. \tag{H106.2}
\]
The **relational reading** and a positive integrated witness are
\[
\boxed{\mathcal J_\beta(x)
=\frac{\mathfrak S[C_\beta](x)-\mathfrak S[A](x)}{A(x)},\qquad
\mathscr V_\beta=\int_J\sqrt A\,\mathcal J_\beta^2\,dx.} \tag{H106.3}
\]
These expressions use only the two specified field relations and the normalized observation window; no independently moving scalar is inserted.

Under a smooth orientation-preserving x-diffeomorphism \(\varphi:J\to J\) that fixes both endpoints, \(A^\varphi=(\varphi')^2 A\circ\varphi\). The field-strength component transforms as \(F_{xy}^\varphi=\varphi'F_{xy}\circ\varphi\), so \(C_\beta^\varphi=(\varphi')^2C_\beta\circ\varphi\). H104's finite composition law applies **to each metric-like density**:
\[
\mathfrak S[M^\varphi]
=(\varphi')^2\mathfrak S[M]\circ\varphi+\mathfrak S[\varphi].
\]
The same inhomogeneous term cancels on subtraction. Consequently
\[
\boxed{\mathcal J_\beta^\varphi=\mathcal J_\beta\circ\varphi,
\qquad \mathscr V_\beta^\varphi=\mathscr V_\beta\ge0.} \tag{H106.4}
\]
Because \(F_{xy}\) is a field strength, these readings are also invariant under the Maxwell \(U(1)\) gauge transformation in this selected polarization. They remain dependent on the selected y-direction, slice, interval endpoints, \(\beta\), and the x-dependent reduction. In particular (H106.4) is **not** full four-dimensional diffeomorphism invariance.

**Proof.** The tensor rules for \(q_{xx}\) and \(F_{xy}\) give the common weight-two transformation. Each normalized length is invariant under the endpoint-fixing change of variables. Subtract the two exact H104.6 laws and divide by \(A^\varphi\). Finally \(\sqrt{A^\varphi}=\varphi'\sqrt A\circ\varphi\), so change variables in the integral. Maxwell gauge invariance follows from \(F=d\mathcal A\). \(\square\)

## 2. H106-T2: an exact nonzero witness on H93's balanced zero slice

Choose H105's interval with H93's smooth compact nonzero wave \(u_0=\alpha_0'\) supported strictly inside. At the marked slice \(A=1\) and \(F_{xy}=u_0\); set \(w=u_0^2/e^2\ge0\), \(w\not\equiv0\). Then \(C_\beta=1+\beta w\), while \(\mathfrak S[A]=0\). Since \(C_\beta=1\) in both exterior neighborhoods but
\[
\bar r_C=\frac1{2\pi}\int_J\sqrt{1+\beta w}\,dx>1,
\]
the exact exterior reading is
\[
\boxed{\mathcal J_\beta\big|_{\rm exterior}
=\frac1{2\bar r_C^2}-\frac12<0,\qquad
\mathscr V_\beta>0.}                                \tag{H106.5}
\]
If the wave is absent, \(F_{xy}=0\), \(C_\beta=A\), and \(\mathcal J_\beta=\mathscr V_\beta=0\) for **any** positive \(A\). Thus (H106.5) separates these two cases even though their marked spatial metric can both be flat. Its nonlocal normalized-length term is part of the declared measurement relation; it is not an independent local curvature source.

For a weak chosen probe parameter, the exact expressions have the finite-order coefficient identities
\[
\boxed{\mathcal J_\beta
=\frac{\beta}{2}(w''+w-\bar w)+O(\beta^2),\qquad
\mathscr V_\beta
=\frac{\beta^2}{4}\int_J(w''+w-\bar w)^2dx+O(\beta^3),}
                                                        \tag{H106.6}
\]
where \(\bar w=(2\pi)^{-1}\int_Jw\,dx>0\). The squared leading coefficient is strictly positive: at either exterior end it equals \(\bar w^2\). Also \(\int_J(w''+w-\bar w)dx=0\) because the compact wave has \(w'=0\) at the ends. Thus the first local wave response can have zero integral while its **invariant squared relational witness** is positive. The finite-\(\beta\) positivity in (H106.5), not the expansion, is the exact statement.

**Proof.** In exterior regions \(w=w'=w''=0\), while \(\bar r_C>1\); insert into (H106.2) and (H106.3). For (H106.6), \(\bar r_C=1+\beta\bar w/2+O(\beta^2)\) and \(C_\beta'= \beta w'\). Expand the closed expression. Squaring and integrating gives the stated leading coefficient. \(\square\)

## 3. Gate toward a physical quantum-gravity observable

This two-frame construction gives a concrete **spatial diffeomorphism and Maxwell-gauge invariant** shape reading within the selected reduction. It remains an equal-time classical functional: the ADM Hamiltonian constraint generates refoliations under which its value at a fixed coordinate slice need not be preserved. The observation interval and probe scale must ultimately be selected relationally, a common quantum operator/domain must exist, and the \(H\)-\(H\), \(D\)-\(H\), \(D\)-\(D\), and Gauss constraints must close. The result neither cancels H97's Virasoro central term nor quantizes H93's metric. Its benefit is a sharper target: preserve the **difference of two sourced frame responses** when constructing the joint dynamics, rather than treating one inhomogeneous connection as a physical scalar. [Sources and verification](SOURCE_MAP.md).
