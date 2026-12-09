# QG-H188 — Equal vacuum clock spaces and an electric obstruction

10 December 2026. H185 selects a positive space of homogeneous
solutions by a square-root condition at one volume-clock time. H186
selects a sector by the sign of a conserved null momentum. In the
marked vacuum model the two choices identify exactly the same
Klein–Gordon Hilbert space. With nonzero electric flux an arbitrarily
small symmetry translation can carry a reference-graph solution
out of that graph. The negative-null-momentum sector retains the
symmetry.

## 1. Vacuum solution map and isometry

Use \(t=\alpha,\ y=\beta/2,\ u=t-y,\ v=t+y\). Diagonalize the marked
shape operator \(B_0=-(4/3)\Delta_{\mathbb H}\) by the spectral
theorem. Write \(\mu\ge1/3\) for its value, \(d\nu(\mu)\) for a
spectral measure, and \(\mathscr H_\mu\) for its multiplicity space.
All formulas act fiberwise, with the given shape inner product.
Use inverse Fourier kernels \(e^{i\ell y}/\sqrt{2\pi}\) and
\(e^{ikv}/\sqrt{2\pi}\). Set the reference slices \(t=0,u=0\).
The initial volume measure is \(d\beta=2dy\).

For positive volume frequency, write the vacuum solution on a dense
spectral packet space as
\[
 \widetilde\Psi(t,y,\mu)=\frac{1}{\sqrt{2\pi}}
       \int_{\mathbb R}a(\ell,\mu)e^{-i\omega t+i\ell y}d\ell,
 \qquad \omega=\sqrt{\ell^2+\mu}.
                                                               \tag{H188.1}
\]
One may first truncate both \(\ell\) and the shape spectrum to bounded
sets, so that the coordinate changes and weighted norms are ordinary
finite-band operations. In null coordinates the exponent is
\(i\eta u+ikv\), with
\[
 k=\frac{\ell-\omega}{2}<0,\qquad
 \eta=-\frac{\ell+\omega}{2}=\frac{\mu}{4k},\qquad
 \ell=k-\frac{\mu}{4k},\qquad
 \omega=-k-\frac{\mu}{4k}.
                                                               \tag{H188.2}
\]
For each \(\mu\), this is a bijection from \(\mathbb R_\ell\) onto
\((-\infty,0)_k\). Its positive Jacobian is
\[
 J=\frac{d\ell}{dk}=1+\frac{\mu}{4k^2}=\frac{\omega}{|k|}.
\]
The null-slice amplitude of the **same wave** is therefore
\[
 F(k,\mu)=J\,a(\ell(k,\mu),\mu),\qquad
 \phi(u,k,\mu)=e^{i\mu u/(4k)}F(k,\mu).
                                                               \tag{H188.3}
\]
This phase solves H186.4 at zero flux. The Jacobian multiplies the
amplitude itself because the inverse Fourier integral in (H188.1)
carries the measure \(d\ell\).

H185's positive volume graph has squared KG norm
\(4\int\omega\|a\|_{\mathscr H_\mu}^2\,d\ell\,d\nu\). H186.6 gives
the null flux norm \(4\int_{k<0}|k|\|F\|_{\mathscr H_\mu}^2\,dk\,d\nu\).
As \(|k|J=\omega\),
\[
 \boxed{\ 
 4\!\int_{k<0}|k|\|F\|^2\,dk\,d\nu
    =4\!\int_{\mathbb R}\omega\|a\|^2\,d\ell\,d\nu .
 }\                                                            \tag{H188.4}
\]
The inverse is \(a=F/J\) after the inverse variable change. Truncation
is dense on both sides, so (H188.3) extends to a surjective isometry
of the **KG completions**. On the dense packet domain it identifies
their spacetime waves by exact substitution. For the completion, the
inverse volume representation supplies a distributional solution;
the positive shape gap makes the initial position \(L^2(d\beta)\).
No pointwise restriction of an arbitrary distribution to a
characteristic slice is required. Changing the vacuum reference
times inserts only the corresponding unit-modulus phases.

## 2. Why the unweighted packet norm differs

H186 also constructs an evolution with squared packet norm
\(\int\|F\|^2 dk\,d\nu\), which becomes
\(\int J\|a\|^2 d\ell\,d\nu\). To compare completions, choose a
normalized square-integrable shape vector with spectral support
in a bounded interval \([m,M]\subset[1/3,\infty)\) of nonzero
spectral projection. Multiply it by a smooth scalar profile
supported in one momentum tail. Uniformly on that shape band,
\[
 J\sim4\ell^2/\mu\ \ (\ell\to+\infty),\qquad
 J\to1\ \ (\ell\to-\infty),\qquad \omega\sim|\ell|.
\]
For a positive tail \(a\propto\ell^{-5/4}\), the volume KG norm
converges while the unweighted null norm diverges. For a negative
tail \(a\propto|\ell|^{-3/4}\), the unweighted null norm converges
while the KG norm diverges. Thus at the level of same-wave amplitudes
the unweighted null Hilbert space and the KG completion contain
different data. H188.4 singles out the common conserved flux norm.

## 3. A symmetry separates the two electric solution subspaces

Restore a fixed nonzero flux. On a finite reference slice \(t=s\)
write
\[
 H_s=-\partial_y^2+B_0+W_s,\qquad
 W_s(y,S)=e^{(2/3)(s-y)}V_\pi(S)>0,\qquad
 K_s=H_s^{1/2}.
\]
H185's finite-energy positive graph has \(q=g,\ p=-iK_sg\) at \(s\).
On spacetime define the null translations
\(\mathcal T_h\Psi(t,y)=\Psi(t+h,y+h)\). They preserve the full
equation because \(t-y\) is fixed, and they multiply H186's data by
\(e^{2ikh}\) at fixed \(u\). Consequently the entire negative
\(k\) sector is invariant under every \(\mathcal T_h\).

In contrast, take any nonzero \(g\in C_c^\infty(\mathbb R_y\times
\mathbb H^2)\) and its H185 solution. For compact smooth \(z\) set
\[
 D_z(h)=\langle z,(\mathcal T_h\Psi)_t(s)\rangle
              +i\langle K_s z,(\mathcal T_h\Psi)(s)\rangle .
\]
The inner product is conjugate-linear in the first argument.
\(D_z(0)=0\). The H185 weak Cauchy equation gives
\[
 D_z'(0)=i\big(\langle\partial_y z,K_sg\rangle+
                         \langle K_s z,\partial_y g\rangle\big)
         =i\langle z,[K_s,\partial_y]g\rangle .              \tag{H188.5}
\]
Indeed in the first pairing differentiate the spatial translate of
the compact test function and use \(\Psi_{tt}(s)=-H_s g\) in the
form dual. In the second pair differentiate the spatial translate
of \(K_s z\) in \(L^2\) and use \(\Psi_t(s)=-iK_sg\).
Here \(z,g\in D(H_s)\), so \(K_s z,K_sg\in D(K_s)\subset H^1_y\).
Integration by parts in \(y\) is justified. The two terms containing
\(H_s\) cancel. Equation (H188.5) requires no common operator domain
as the clock varies.

The expectation of this commutator is strictly positive. To see this
let \(S_h g(y)=g(y+h)\), write \(H_{\rm free}=-\partial_y^2+B_0\)
and \(\gamma=2/3\). As form sums,
\(S_{-h}H_s S_h=H_{\rm free}+e^{\gamma h}W_s\).
The resolvent formula for the square root gives
\[
 \boxed{\ 
 \langle g,[K_s,\partial_y]g\rangle
 =\frac{\gamma}{\pi}\int_0^\infty r^{1/2}
       \big\| W_s^{1/2}(H_s+r)^{-1}g\big\|^2 dr>0 .
 }\                                                            \tag{H188.6}
\]
For details put \(H_h=S_{-h}H_s S_h,\ R_h=(H_h+r)^{-1}\). Differentiate
\(\langle S_h g,K_s S_hg\rangle\) at \(h=0\); the compact translates
are differentiable in the form norm. For positive \(H_h\),
\(H_h^{1/2}=\pi^{-1}\int_0^\infty r^{-1/2}H_h(H_h+r)^{-1}dr\)
as quadratic forms. The form resolvent identity in the difference
of these integrals gives
\[
 \langle g,(R_0-R_h)g\rangle
  =(e^{\gamma h}-1)
    \langle W_s^{1/2}R_0g,W_s^{1/2}R_hg\rangle .
\]
For each fixed \(r\), \(R_hg\to R_0g\) in the common form norm,
by the resolvent identity and uniform form equivalence. Uniformly
for small \(h\), \(\|W_s^{1/2}R_hg\|\) is bounded near \(r=0\) by
the common gap and is \(O(r^{-1})\) at infinity by
\(\|H_h^{1/2}R_hg\|\le r^{-1}\|H_h^{1/2}g\|\).
These estimates justify differentiation under the integral. Its
integrand is positive for \(r>0\) since both the resolvent and
multiplication by \(W_s^{1/2}\) are injective.

Taking \(z=g\) gives \(D_g'(0)\ne0\). Every such nonzero initial
position thus yields a translated solution outside the reference
graph for all sufficiently small nonzero \(h\). The translated data
have finite energy: at any finite time H185 puts them in its energy
space and a finite \(y\)-translation preserves the common weighted
form domain. A finite-energy point of the completed reference graph
still has \(p=-iK_s q\), so passing to its KG completion cannot remove
this obstruction.

It follows that at fixed nonzero flux the instantaneous volume graph
and any negative-null-momentum solution space carrying these
translations cannot be the **same subspace of spacetime solutions**.
This argument concerns that specific graph and the identity of
solutions. It leaves open other positive choices, abstract Hilbert
space isomorphisms, and a scattering or characteristic trace map
on appropriate domains. All statements assume the marked homogeneous
reduction with the specified ordering.

[Sources and verification](SOURCE_MAP.md)
