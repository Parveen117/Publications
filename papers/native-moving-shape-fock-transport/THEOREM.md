# H230. Time evolution transports the Maxwell vacuum between prescribed homogeneous shapes

Take H226's positive Maxwell oscillators along an arbitrary spatially homogeneous shape history on the marked circle. H224 shows that changing a constant shape while identifying the *same field coordinates* gives inequivalent static vacua in a fixed Fock representation. Evolving the field between the two events defines a different map. For a twice continuously differentiable shape history, that map has a unitary implementation between the instantaneous endpoint representations. The high-frequency bound also gives the finite-time error in H226's doublet spin transport and resolves a separate energy requirement for a vacuum subjected to the drive.

## 1. The driven field and its endpoint identification

Prescribe an SPD two-by-two matrix \(S(\tau)\) with determinant one, \(0\le\tau\le1\). Use the \(C^2\) Cholesky frame \(E\) with positive diagonal and \(EE^{\mathsf T}=S\). The time parameter of the Hamiltonian is \(t_{\rm phys}=T\tau\), \(T>0\), in H222's unit densitized lapse, with fixed Maxwell coupling \(e>0\). At each endpoint use H226's instantaneous vacuum for each positive real sine and cosine harmonic of the marked \(2\pi\)-circle. Every such harmonic at frequency \(n\ge1\) has two polarization coordinates. The finite-dimensional zero mode is excluded from oscillator and particle counts; its free-particle evolution can be treated separately.

For one real harmonic write the Heisenberg equations, equivalently the classical Hamilton equations, for
\[
 H_n(t_{\rm phys})=\tfrac12(e^2\pi^{\mathsf T}S\pi+n^2e^{-2}a^{\mathsf T}S^{-1}a).
\]
In the instantaneous variables \(a=eEb,\ \pi=e^{-1}E^{-\mathsf T}p\), put \(\Gamma=E^{-1}E'\), \(A=\operatorname{skew}\Gamma\), \(B=\operatorname{sym}\Gamma\). Primes are derivatives in \(\tau\). Direct differentiation and \(S=EE^{\mathsf T}\) give
\[
 b'=T p-\Gamma b,\qquad p'=-T n^2 b+\Gamma^{\mathsf T}p.
\]
For the column \(z=(\sqrt n b+i p/\sqrt n)/\sqrt{2\hbar}\), with componentwise adjoint denoted by \(\bar z\), these become
\[
 z'=-i nT z-Az-B\bar z .                                             \tag{1}
\]
The shape input supplies both the skew rotation and the symmetric creation term. Redefining the instantaneous coordinates without the derivative of their frame would remove the latter from the equations incorrectly.

Let \(O'=-AO,\ O(0)=I\); it is real orthogonal. Set \(K=O^{\mathsf T}BO\), and write \(O_{ts}=O(t)O(s)^{\mathsf T}\) for the real transport between any two **normalized** times \(0\le s\le t\le1\). In H189's upper-half-plane coordinates the chosen frame has \(A=J\chi'/(2v)\). Hence \(O_{ts}\) is exactly the connection transport of H226 in the corresponding instantaneous orthonormal polarization frames. For a closed marked shape loop it gives the negative half-area rotation. A different smooth oriented frame conjugates this open-path map by the endpoint rotations.

## 2. Uniform Bogoliubov bounds and implementation

In (1) remove the free phase and rotation, writing \(z(\tau)=e^{-i nT(\tau-s)}O(\tau)w(\tau)\). If \(w(\tau)=U_n(\tau,s)w(s)+V_n(\tau,s)\bar w(s)\), then, for \(\omega=nT\),
\[
 U_n'=-e^{2i\omega(\tau-s)}K\overline{V_n},\quad
 V_n'=-e^{2i\omega(\tau-s)}K\overline{U_n},\qquad
 U_n(s,s)=I,\quad V_n(s,s)=0 .                                      \tag{2}
\]
The physical endpoint coefficient matrices in the instantaneous coordinates are
\[
 \alpha_n=e^{-i\omega(t-s)}O(t)U_n(t,s)O(s)^{\mathsf T},\qquad
 \beta_n=e^{-i\omega(t-s)}O(t)V_n(t,s)O(s)^{\mathsf T}.
\]
This is the classical evolution of the field followed by the change to final instantaneous coordinates. The endpoint vacua are the references used to quantize this dynamical map.

Use the induced Euclidean matrix norm, and define on the whole supplied shape path
\[
 a_* =\int_0^1\|K\|,\qquad
 D={e^{a_*}\over2}\left[2\sup\|K\|+
          \int_0^1(\|K'\|+\|K\|^2)\right].
\]
Then for every pair of endpoints and every positive frequency,
\[
 \boxed{\quad \|\beta_n\|\le {D\over nT},\qquad
 \|\alpha_n-e^{-inT(t-s)}O_{ts}\|\le {a_*D\over nT}.\quad}          \tag{3}
\]
The doubled coefficient matrix in (2) has generator norm at most \(\|K\|\), giving \(\|U_n\|,\|V_n\|\le e^{a_*}\) by integration. Integrate the second equation in (2) by parts against the exponential. Its endpoints cost \(2e^{a_*}\sup\|K\|/(2\omega)\). Differentiating \(K\overline U_n\) costs at most \(e^{a_*}(\|K'\|+\|K\|^2)\). This proves the first estimate, including for intermediate times. Integration of \(U_n'\) using that estimate gives the second.

The total mean number of excitation quanta produced from the initial vacuum, measured in the final instantaneous oscillators, satisfies
\[
 {\cal N}_{\rm vac}
   =2\sum_{n\ge1}\operatorname{tr}(\beta_n^\dagger\beta_n)
   \le {4D^2\over T^2}\sum_{n\ge1}{1\over n^2}
   ={2\pi^2D^2\over3T^2}.                                            \tag{4}
\]
The leading two is for the two real spatial harmonics. The second factor of two in the bound is their polarization dimension. These estimates use the one-dimensional circle's mode count.

For clarity one can construct the implementer directly. For each finite-real-harmonic Bogoliubov block, normalize its unitary by a positive vacuum matrix element. The vacuum overlap amplitude of that block is \(\det(I+\beta\beta^\dagger)^{-1/4}\). This follows by diagonalizing the complex symmetric squeezed-vacuum pair matrix with a unitary congruence; the two scalar Gaussian normalization factors multiply, and \(\alpha\alpha^\dagger-\beta\beta^\dagger=I\). Thus the product overlap \(d\) over both real harmonics and all positive frequencies satisfies
\[
 0<d\le1,\qquad 1-d\le-\log d\le {\cal N}_{\rm vac}/4.              \tag{5}
\]
Between cutoffs \(M<L\) the same estimate bounds the tail by the tail of (4). Tensor products of the finite unitaries form a strongly Cauchy sequence on vectors excited only in finitely many harmonics, since the new factors there act only on the vacuum. The same argument holds for the inverses (their creation blocks have the same Hilbert–Schmidt norms). Unitarity and density give a unitary limit. The uniform tail in (3) and continuity for finitely many oscillators give strong continuity in the endpoints after this phase choice. This is an explicit Hilbert–Schmidt implementation of the adapted endpoint evolution.

Two implementers of the same canonical evolution can differ by a phase. The positive-overlap convention fixes a phase for each comparison; products of these choices need agree only projectively. Along a single prescribed interval, choosing continuous unitaries \(W(t,0)\) and then \(W(t,0)W(s,0)^\dagger\) enforces exact composition and may change the comparison phase. This method supplies no absolute infinite vacuum energy or dynamical vacuum phase. In particular (4) concerns transported states, while H224's static identity comparison still has vacuum overlap tending to zero for distinct constant endpoint shapes.

## 3. The finite-time part of the spin readout

Mark one real harmonic of frequency \(n\); at each endpoint select its first polarization doublet with all other positive harmonics in their respective vacua. Denote the corresponding projections by \(P_{1,s},P_{1,t}\). Use the positive vacuum amplitude phase in (5). In the endpoint polarization bases the complete compressed evolution is
\[
 P_{1,t} W(t,s) P_{1,s}=d(\alpha_n^\dagger)^{-1}.                   \tag{6}
\]
To prove the finite-cutoff identity, distinguish input and output Fock operators via \(W^\dagger a_{\rm out} W=\alpha a_{\rm in}+\beta a_{\rm in}^\dagger\) in column notation, with \(a_{\rm in}^\dagger\) denoting the column of individual creation operators. Put \(X_{ij}=\langle0_{\rm out}|W a_{{\rm in},i}^\dagger a_{{\rm in},j}^\dagger|0_{\rm in}\rangle/d\) in the marked harmonic. Taking the matrix element of \(a_{\rm out}^\dagger W\) gives \(\bar\alpha X+\bar\beta=0\). Taking the matrix element of \(a_{\rm out} W\) then gives \(d(\alpha-\beta\bar\alpha^{-1}\bar\beta)=d(\alpha^\dagger)^{-1}\). The last equality uses the canonical inverse of the doubled Bogoliubov matrix. Independent spectator overlaps are included in \(d\). The cutoff formula passes to the limit by (4)–(5).

Since \(\|(\alpha_n^\dagger)^{-1}\|\le1\), (3) and (5) give
\[
 \left\|e^{inT(t-s)}P_{1,t}W(t,s)P_{1,s}-O_{ts}\right\|
 \le {a_*D\over nT}+{\cal N}_{\rm vac}/4.                            \tag{7}
\]
For a unit input in this marked doublet, each spectator's excitation parity stays even and the marked harmonic's stays odd. An output outside the final doublet must have at least three total excitations. The expected output number is bounded by \(1+{\cal N}_{\rm vac}+2\|\beta_n\|^2\): insert the Bogoliubov map in the number operator and use \(\alpha^\dagger\alpha-\beta^{\mathsf T}\bar\beta=I\); the terms containing two creation or two annihilation operators vanish in the input expectation. Thus
\[
 \Pr(\hbox{outside the marked endpoint doublet})
 \le {\cal N}_{\rm vac}/2 + {D^2\over n^2T^2}.                        \tag{8}
\]
The adiabatic limit of the compressed transport is consequently the geometric connection in H226, after removal of the common phase and the incident harmonic's free phase. This is a uniform bound for a smooth external history; it also includes creation in all the other positive harmonics. For a loop the geometric rotation is \(\exp[-J\oint d\chi/(2v)]\). H227 gives a separate exact finite-rate formula for a particular rotating drive.

## 4. Finite particle number and the endpoint energy requirement

At the endpoint the vacuum-subtracted oscillator energy weights the particle number of shell \(n\) by \(\hbar n\). Estimate (4) alone does not show that it is finite. For an exact test take constant diagonal strain rate
\[
 S(\tau)=\operatorname{diag}(e^{2g\tau},e^{-2g\tau}),\quad
 T=\pi/2,\quad 0<|g|<T,\quad(s,t)=(0,1).
\]
Here \(A=0\), \(B=g\operatorname{diag}(1,-1)\) and the constant doubled generator squares to \((g^2-\omega^2)I\). With \(\lambda_n=\sqrt{(nT)^2-g^2}\), the creation block is
\[
 \beta_n=-g\operatorname{diag}(1,-1)\sin(\lambda_n)/\lambda_n .
\]
For odd \(n\), \(\lambda_n=n\pi/2+O(n^{-1})\) and \(|\sin\lambda_n|\to1\). Thus (4) holds while the final normal-ordered vacuum energy diverges like a harmonic sum over the odd frequencies. The endpoints of this traversal have nonzero strain rate. This is an energy expectation in the prescribed final oscillator Hamiltonian, not an Einstein backreaction computation.

There is a sufficient endpoint preparation with finite energy. Suppose the path is \(C^3\) and the endpoint strain rates obey \(K(s)=K(t)=0\), equivalently \(S'(s)=S'(t)=0\). Put
\[
 D_2={e^{a_*}\over4}\left[2\sup\|K'\|+
        \int_0^1(\|K''\|+\|K'\|\|K\|)\right]
       + {D\over2}\int_0^1\|K\|^2 .
\]
After the first integration by parts in (2) the boundary term vanishes. The remaining terms are \((2i\omega)^{-1}\int e^{2i\omega(\tau-s)}K'\bar U_n\) and \(-(2i\omega)^{-1}\int K^2 V_n\). Integrate the first once more and use \(\|\bar U_n'\|\le e^{a_*}\|K\|\); use (3) on the second. The result is
\[
 \|\beta_n(t,s)\|\le {D_2\over(nT)^2},\qquad
 {\cal E}_{\rm vac}\le {4\hbar D_2^2\over T^4}
        \sum_{n\ge1} n^{-3}.                                         \tag{9}
\]
The estimate is for endpoints satisfying the stated strain condition, without a claim of necessity. The path, switching prescription, Hamiltonian and Fock fibers are all specified inputs. A coupled evolution determining the shape from the Maxwell and gravitational quantum constraints and the backreaction of the transported state remain open.

[Sources and exact verification](SOURCE_MAP.md)
