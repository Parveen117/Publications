# QG-H226 — The first Maxwell oscillator doublet carries the transverse half-area holonomy

For one positive real Fourier harmonic of the densitized Maxwell Hamiltonian, let an externally specified, spatially homogeneous transverse shape vary in the determinant-one positive cone. Comparing wavefunctions in fixed marked potential coordinates, the geometric connection of its first-excited polarization doublet agrees with the transverse Levi-Civita connection of H148/H187. Its parallel-transport angle is minus half the signed hyperbolic shape area. The Gaussian vacuum has zero Berry curvature on the same shape family. These statements concern the projected quantum connection for a prescribed shape path.

## 1. Fixed Hilbert realization and isolated eigenspace

Use H222's determinant-one shape \(S=G/\sqrt{\det G}\), constant densitized lapse one, and one marked real sine *or* cosine harmonic of wave number \(n\ge1\) on its circle. Keep \(e,\hbar>0\) fixed. At every shape the oscillator uses the same Hilbert space \(L^2(\mathbb R^2,d^2a)\) of the two marked potential components \(a\), with momentum \(\pi=-i\hbar\partial_a\). Its positive Hamiltonian is the standard harmonic-oscillator realization of
\[
 H_n(S)=\tfrac12[e^2\pi^{\mathsf T}S\pi+n^2e^{-2}a^{\mathsf T}S^{-1}a].
 \tag{H226.1}
\]
The fixed-coordinate identification across shapes is part of the setup. The shape-adapted substitution \(a=e S^{1/2}b\) exhibits unitary equivalence to the isotropic oscillator at each fixed \(S\). It is shape dependent and must be differentiated if used to compare states at different shapes.

Put \(c=n/(\hbar e^2)\). The normalized ground state and the linear functions giving its first excited level are
\[
 \Omega_S(a)=(c/\pi)^{1/2}\exp[-c\,a^{\mathsf T}S^{-1}a/2],\qquad
 \Psi_S(v)(a)=\sqrt{2c}\,(v^{\mathsf T}a)\Omega_S(a),
 \quad v\in\mathbb C^2.                                      \tag{H226.2}
\]
Here the \(\pi\) in the scalar normalization is the circle constant. The covariance under \(|\Omega_S|^2\) is \(S/(2c)\); hence \(\langle\Psi_S(v),\Psi_S(w)\rangle=v^\dagger S w\). The spectrum is \(\hbar n(k+1)\) for integer \(k\ge0\), of multiplicity \(k+1\). In particular \(v\mapsto\Psi_S(v)\) maps the marked polarizations onto the whole isolated first-excited doublet at energy \(2\hbar n\), separated by \(\hbar n\) on either side. These facts follow by the fixed-shape change of variables above, or by applying (H226.1) directly to (H226.2).

## 2. Exact quantum geometric connection

Let \(P_S\) be the doublet's orthogonal spectral projector, and use \(P_S d\) for the Wilczek–Zee projected connection. In the real orthonormal frame convention its matrix is skew and parallel coefficients solve \(dz=-\mathcal A z\). The following equality is an identity of connections for the fixed-coordinate embedding, valid for any differentiable parameterized shape:
\[
 \boxed{\quad P_S d\Psi_S(w)=
       \Psi_S\!\left(dw+\tfrac12 S^{-1}dS\,w\right).\quad}
 \tag{H226.3}
\]

**Proof.** For constant real \(v,w\), only the real Gaussian changes on differentiating \(\Psi_S(w)\). Thus \(\langle\Psi_S(v),d\Psi_S(w)\rangle\) is symmetric in \(v,w\), since its integrand is proportional to \((v^{\mathsf T}a)(w^{\mathsf T}a)\Omega_S d\Omega_S\). Differentiating \(v^{\mathsf T}S w\) shows this pairing is \(v^{\mathsf T}(dS)w/2\). Gaussian differentiation is locally dominated by a polynomial times a decaying Gaussian on every compact shape set. Sesquilinear extension, the isometry in (H226.2), and the product rule for moving \(w\) give (H226.3). On the vacuum line normalization and reality instead give \(\langle\Omega_S,d\Omega_S\rangle=0\) globally. ∎

In coordinates on the polarization plane the curvature evaluated on two parameter directions \(X,Y\) is therefore
\[
 F(X,Y)=-\tfrac14[S^{-1}(\partial_X S), S^{-1}(\partial_Y S)] .
 \tag{H226.4}
\]
Indeed \(S^{-1}dS\) obeys the Maurer–Cartan identity. This equals H148's marked connection curvature, and (H226.3) fixes its transport convention as well. H187 allows an additional scalar transverse area in \(G\); its contribution vanishes in the oriented orthonormal spin connection.

For the sign and a finite loop, use H187's upper-half-plane shape
\[
 S= LL^{\mathsf T},\qquad
 L=\begin{pmatrix}v_0^{-1/2}&0\\ \chi v_0^{-1/2}&v_0^{1/2}\end{pmatrix},
 \quad v_0>0,\quad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
The oriented orthonormal polarization frame is formed by the columns of \(E=L^{-\mathsf T}\). Its doublet connection is
\[
 \mathcal A=E^{-1}(d+\tfrac12S^{-1}dS)E
 =\tfrac12[L^{-1}dL-(L^{-1}dL)^{\mathsf T}]
 =\frac{d\chi}{2v_0}J,\qquad
 \mathcal F=\frac{d\chi\wedge dv_0}{2v_0^2}J .
 \tag{H226.5}
\]
Consequently the geometric doublet rotation around an oriented loop bounding a smooth disk in the marked chart is
\[
 \boxed{\quad U_{\rm geom}
    =\exp\!\left[-\frac J2\int_D S^*\Omega_{\mathbb H}\right],
 \qquad \Omega_{\mathbb H}=d\chi\wedge dv_0/v_0^2.\quad}
 \tag{H226.6}
\]
For a counterclockwise rectangle with \(\chi\) from 0 to 1 and \(v_0\) from 1 to 2 the angle is \(-1/4\) radians. This is geometric transport after the common dynamical phase is removed in an adiabatic interpretation. Its holonomy group here lies in \(SO(2)\), even though a general doublet can have a \(U(2)\) connection. The circular combinations have opposite phases; the real vacuum returns with trivial geometric phase.

## 3. Spectators, degeneracy and the infinite-mode boundary

A full nonzero Fourier shell of a **real** Maxwell field contains two independent real harmonics, sine and cosine. Its complete first-excited eigenspace consequently has rank four. It splits into two copies of (H226.3), distinguished by which harmonic is excited. Differentiating a product with the other harmonic in its real vacuum adds its zero line connection. There is no cross term: in an inner product connecting the two summands, differentiating either factor leaves an undifferentiated overlap between even vacuum and odd first excitation in the other. A change of spatial marking can mix the two harmonic labels. A marked rank-two summand is identified by its harmonic occupation; the isolated energy eigenspace of this full shell is rank four.

For any finite collection of positive modes the same tensor-product argument gives (H226.6) on the marked doublet with all remaining harmonics in their Gaussian vacua. At general wave numbers the total energy can have additional resonances. In a product eigenbasis, a derivative differentiates one harmonic at a time. A matrix element between different per-harmonic total excitation numbers in the same total-energy eigenspace therefore vanishes: if all other factors match, changing the number in the differentiated harmonic changes the total energy. Thus the displayed summand is preserved by the full projected connection in this additive homogeneous model, even when a single spectral projection does not select that summand. A massless zero-mode Schrödinger factor has continuous spectrum and no normalized oscillator vacuum; the spectral-gap statement above is for the stated positive oscillator sector.

To test extension to a reference-vacuum Hilbert space, keep the marked physical coordinates. For one real harmonic of any positive wave number, the normalized overlap at shapes \(S,T\) is
\[
 d(S,T)=\frac{2}{\sqrt{\det(S^{-1}+T^{-1})}}
       =\frac{2}{\sqrt{2+\operatorname{tr}(S T^{-1})}} .
 \tag{H226.7}
\]
A direct Gaussian integral gives the first expression. The relative shape has positive reciprocal eigenvalues, so \(0<d(S,T)\le1\) with equality precisely for \(S=T\). The overlap is independent of wave number and of \(e,\hbar\).

In the incomplete infinite tensor product built with every positive harmonic in its shape-\(T\) vacuum, let the first \(L\) full positive shells be in their shape-\(S\) vacuum. For \(L'>L\) the overlap of these two normalized cutoff vectors is \(d(S,T)^{2(L'-L)}\). For \(S\ne T\) this sequence is not Cauchy. Moreover any putative vector satisfying every individual shape-\(S\) vacuum condition would lie in the range of the projection onto those first \(L\) vacuum factors for every \(L\). These projections tend strongly to zero in the reference sector: on each cylinder vector the remaining vacuum overlaps decay geometrically, and the cylinder vectors are dense. Hence the uniformly changed shape has no vector vacuum in that reference sector. Exciting one marked mode leaves the same spectator obstruction. If only finitely many harmonics are changed, fixed spectators add zero connection and the finite result embeds there. A connection on a family of different infinite-mode representations would require a specified identification and a separate proof.

This calculation embeds the classical marked spin connection in an actual gapped quantum polarization subspace. The homogeneous shape and its path, densitized lapse and marked canonical coordinates are prescribed. Quantizing the geometry, selecting a matter state from native data and measuring a physical loop remain separate questions.

[Sources and exact checks](SOURCE_MAP.md)
