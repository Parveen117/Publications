# QG-H185 — Finite-energy propagation and a conserved form for the electric volume clock

10 December 2026. H184's nonzero homogeneous Maxwell flux makes the
shape operator depend on the volume clock. The resulting second-order
equation has a globally defined Cauchy evolution in that clock. Its
energy grows at a controlled rate and its Klein–Gordon form is exactly
conserved. A positive Hilbert space of solutions follows after a choice
of reference data.

## 1. Common form domain and global Cauchy evolution

Fix H184's marked, homogeneous, nonzero flux sector and its ordering.
Write \(t=\alpha\), \(M=\mathbb R_\beta\times\mathbb H^2_S\) and
\(\mathcal K=L^2(M,d\beta\,d\mathrm{vol}_{\mathbb H})\).
The operator \(H_0=-4\partial_\beta^2-(4/3)\Delta_{\mathbb H}\)
has \(H_0\ge 1/3\). Let \(W=W_\pi\) be the positive smooth
multiplication function (H184.5). The form defining \(H(t)\) is
\[
 q_t[u]=\|H_0^{1/2}u\|^2+e^{2t/3}\|W^{1/2}u\|^2,\qquad
 V=D(H_0^{1/2})\cap D(W^{1/2})=D(H(t)^{1/2}).       \tag{H185.1}
\]
The form norms are equivalent on each compact time interval.
Compact smooth functions are dense in \(V\). Indeed the usual smooth
cutoffs on the complete product tend to one with bounded gradient
and vanishing gradient on each fixed compact set; the tails tend to
zero in both \(H^1\) and the weighted \(L^2\) norm. Smooth local
approximation then applies on the compact support since \(W\) is
locally bounded. No common domain for the operators \(H(t)\) is
needed.

For each \(s\in\mathbb R\) and \((u_s,v_s)\in V\oplus\mathcal K\)
there is a unique global energy solution of
\[
 u''+H(t)u=0,\qquad
 u\in C(\mathbb R,V)\cap C^1(\mathbb R,\mathcal K),\qquad
 u''=-H(t)u\in C(\mathbb R,V^*).                     \tag{H185.2}
\]
Here \(H(t):V\to V^*\) denotes the bounded form map, and \(V^*\) is
the pivot-space dual. The initial data are achieved at \(t=s\).
Writing \(U(t,s)(u_s,v_s)=(u(t),u'(t))\) defines bounded invertible
propagation, with \(U(t,r)U(r,s)=U(t,s)\).

**Construction.** Set the spatial Riemannian metric
\(m=\tfrac14d\beta^2+\tfrac34g_{\mathbb H}\), so
\(-\Delta_m=H_0\) and \(d\mathrm{vol}_m\) is a constant multiple
of the given measure. The auxiliary product \(-dt^2+m\) is globally
hyperbolic. Completeness gives a Cauchy slice at every \(t\)
because causal curves have spatial speed at most one. The scalar
wave equation on this product has smooth zeroth-order potential
\(e^{2t/3}W\). The standard normally hyperbolic Cauchy theorem gives
global smooth solutions for smooth compactly supported data. On
each finite slab finite propagation confines their support to a
compact spatial neighborhood. This permits integration by parts
even though \(W\) grows at spatial infinity.

With \(E(t)=\tfrac12(\|u'(t)\|^2+q_t[u(t)])\), smooth compact
solutions satisfy
\[
 \boxed{\ E'(t)=\tfrac13e^{2t/3}\|W^{1/2}u(t)\|^2,\qquad
 E(s)\le E(t)\le e^{2(t-s)/3}E(s)\quad(s\le t).\ }     \tag{H185.3}
\]
The terms involving \(u'\) cancel by the wave equation and the
reality of the spatial form. The displayed bound applies to
differences of solutions as well. Forward it bounds energy growth;
backward it bounds the earlier energy by the later energy. Approximate
Cauchy data in \(V\oplus\mathcal K\) by compact smooth pairs; the
bounds and norm equivalence give uniform convergence in the energy
space on every compact time interval. The variational equation
passes to this limit in \(V^*\). In the integrated energy identity
the potential norm converges uniformly on each compact time interval.
Therefore (H185.3), including the ordinary derivative, holds for
every energy solution. \(E'\) can be zero on a slice where \(u=0\)
and \(u'\ne0\).

For uniqueness in the stated class, pair any zero-data weak solution
with a smooth homogeneous solution whose Cauchy data on an arbitrary
terminal slice are compact smooth. The derivative of their Wronskian
is zero by (H185.2) and spatial integration by parts; this pairing
can also be justified by a compact time cutoff in the weak equation.
Its vanishing for all terminal test data implies both components
on that slice vanish. This proves uniqueness beyond the approximating
sequence and gives the two-parameter composition law.

## 2. An exactly conserved indefinite form

Use an inner product conjugate-linear in its first argument. For any
two complex energy solutions define
\[
 \boxed{\ Q(u,z)=i\big(\langle u,z'\rangle-\langle u',z\rangle\big).\ } 
                                                               \tag{H185.4}
\]
The expression has zero derivative on smooth compact solutions by
self-adjointness of the instantaneous form, and is constant on
energy solutions by approximation. It is Hermitian, indefinite and
nondegenerate on the energy data. In particular the time-dependent
energy and conserved \(Q\) have different roles.

## 3. Reference-slice positive solutions and their completion

Choose a finite reference time \(s\), put \(K=H(s)^{1/2}\) and take
data \((g,-iKg)\) with \(g\in D(K)=V\). The opposite sign gives
negative \(Q\) and is \(Q\)-orthogonal to this graph. The positive
graph has
\[
 \boxed{\ Q(u_g,u_h)=2\langle K^{1/2}g,K^{1/2}h\rangle. \ } \tag{H185.5}
\]
After transport by \(U(t,s)\) the same formula holds for every
evaluation time. Its Hilbert completion is represented by
\(g\in D(K^{1/2})=D(H(s)^{1/4})\) with the norm
\(\sqrt2\|K^{1/2}g\|\). The spectral gap of \(H(s)\) at zero makes
this a complete norm. The map \(g\mapsto\sqrt2 K^{1/2}g\) identifies
it isometrically with \(\mathcal K\). The completed data can have
infinite energy.

For a precise solution interpretation of this completion, let
\(\mathcal K_r=D(K^r)\) with norm \(\|K^r\cdot\|\) for \(r\ge0\),
and let \(\mathcal K_{-r}\) be the completion of \(\mathcal K\) in
\(\|K^{-r}\cdot\|\), equivalently the pivot dual of \(\mathcal K_r\).
The energy space in this fixed scale is
\(E_+=\mathcal K_1\oplus\mathcal K_0\).
The pairing (H185.4) identifies its dual with
\(E_-=\mathcal K_0\oplus\mathcal K_{-1}\). For example on its dense
energy subspace
\[
 \|z\|_{E_-}=\sup_{\|y\|_{E_+}=1}|Q(y,z)|.
\]
Conservation of \(Q\) and the energy bound for \(U(s,t)\) give
\(\|U(t,s)z\|_{E_-}\le\|U(s,t)\|_{E_+}\|z\|_{E_-}\).
Thus the Cauchy evolution extends by density to \(E_-\).
Hilbert-scale interpolation at exponent \(1/2\) gives bounded
invertible evolution on
\[
 E_{\rm mid}=\mathcal K_{1/2}\oplus\mathcal K_{-1/2}.    \tag{H185.6}
\]
These interpolation identities follow directly from the spectral
representation of the fixed positive \(K\), where the scales are
weighted \(L^2\) spaces. The local uniform bounds and dense energy
solutions give strongly continuous paths in \(E_{\rm mid}\).
Compact smooth spacetime tests pass the equation to the limit by
distributional duality: in the spatial term \(H(t)\) acts on the
compact smooth test function. The stronger \(V^*\) assertion in
(H185.2) concerns energy data. The two initial components and the conserved
form also pass to the limit, using the \(\mathcal K_{1/2}\),
\(\mathcal K_{-1/2}\) duality. Hence a completed positive datum
\((g,-iKg)\) represents a distributional solution with
\(Kg\in\mathcal K_{-1/2}\), including when \(Kg\notin\mathcal K\).

The choice of the square-root graph is extra input. Even on the same
slice every graph \((g,-icKg)\) with constant \(c>0\) gives a
positive transported solution space, and different \(c\) give
different nonzero initial data subspaces. The theorem supplies no
selection rule between them or between choices of reference slice.
It propagates the chosen graph by the second-order equation. H184
shows why exponentiating the frozen square root fails. No preferred
vacuum, inhomogeneous constraint algebra or detector interpretation
follows from this construction.

[Sources and exact verification](SOURCE_MAP.md)
