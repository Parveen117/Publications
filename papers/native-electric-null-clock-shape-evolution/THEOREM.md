# QG-H186 — A null translation gives unitary shape evolution at fixed electric flux

10 December 2026. In H184's marked, homogeneous, nonzero-electric-flux
constraint the potential depends on a single null combination of
volume and longitudinal anisotropy. The other null coordinate is
cyclic. Its conserved momentum is nonzero on the classical constraint
surface, and its nonzero quantum Fourier modes propagate unitarily
in the first null coordinate with a time-dependent shape Hamiltonian.

## 1. Canonical null coordinates and a classical clock

Keep H184's normalization and write
\[
 y=\beta/2,\qquad u=\alpha-y=\tfrac32\log\rho,\qquad
 v=\alpha+y,\qquad
 p_u=p_\alpha/2-p_\beta,\quad p_v=p_\alpha/2+p_\beta .
                                                               \tag{H186.1}
\]
Then \(p_\alpha d\alpha+p_\beta d\beta=p_u du+p_v dv\),
\(p_\alpha=p_u+p_v,\ p_\beta=(p_v-p_u)/2\).
In particular \(\partial_\alpha+2\partial_\beta=2\partial_v\).
H184.3 becomes
\[
 C_\pi=-4p_up_v+B_{\rm cl}(u),\quad
 B_{\rm cl}=\frac43|p_S|^2+
    \frac{2e^2}{3\kappa}e^{2u/3}\pi^{\mathsf T}S\pi.          \tag{H186.2}
\]
For nonzero flux the second term is strictly positive at every
finite \(S>0,u\). Hence \(p_v\) is conserved and nonzero on the
constraint surface, and under positive lapse
\(N\) multiplying \(C_\pi\), \(\dot u=-4Np_v\) has fixed
nonzero sign. This gives a monotonic
clock on every such classical trajectory within its interval of
existence. It does not require the trajectory to attain all real
clock values.

More precisely, \(\{p_v,C_\pi\}=0\) on the whole reduced chart.
H184's original density is \(h=(3\kappa/4)e^{-\alpha}C_\pi\);
since \(\alpha=(u+v)/2\), it obeys \(\{p_v,h\}=h/2\).
Conservation with the original constraint is therefore weak.
For a positive original homogeneous lapse \(N_{\rm orig}\),
\(\dot u=-4N_{\rm orig}(3\kappa/4)e^{-\alpha}p_v\) has the
same monotonicity on the constraint surface.
In the alternate scaling \(r=2u=3\log\rho,\ z=2v\), the canonical
momenta are \(p_r=p_u/2,\ p_z=p_v/2\), the kinetic term is
\(-16p_rp_z\), and the electric factor becomes \(e^{r/3}\).

## 2. A first-order shape equation at every nonzero null momentum

With H184's ordering and its division by \(\hbar^2\), the constraint is
\[
 (4\partial_u\partial_v+B(u))\Psi=0,\qquad
 B(u)=-\tfrac43\Delta_{\mathbb H}+e^{2u/3}V_\pi(S),\qquad
 V_\pi(S)=\frac{2e^2}{3\kappa\hbar^2}\pi^{\mathsf T}S\pi.
                                                               \tag{H186.3}
\]
Consequently \(-i\partial_v\) commutes with this differential
constraint on compact smooth functions. Use the unitary Fourier
convention with inverse kernel \(e^{ikv}/\sqrt{2\pi}\), so the
physical canonical momentum is \(p_v=\hbar k\). For \(k\ne0\),
\[
 \boxed{\ i\partial_u\phi_k=\lambda_k B(u)\phi_k,\qquad
                       \lambda_k=-\frac{1}{4k}.\ }             \tag{H186.4}
\]
The generator is positive for \(k<0\). The minus sign also follows
classically by solving \(p_u=B_{\rm cl}/(4p_v)\); the reduced
Hamiltonian for \(u\) as evolution parameter is \(-p_u\).

Write \(\mathscr H=L^2(\mathbb H^2,d\mathrm{vol}_{\mathbb H})\).
The closed positive forms
\[
 b_u[g]=\tfrac43\|\nabla g\|^2+e^{2u/3}\|V_\pi^{1/2}g\|^2,
 \qquad \mathscr V=H^1(\mathbb H^2)\cap D(V_\pi^{1/2})          \tag{H186.5}
\]
have common dense domain. Their operators satisfy \(B(u)\ge 1/3\)
by the marked hyperbolic spectral bound. The smooth locally bounded
potential allows compact smooth approximation by cutoff and local
smoothing in the form norm. On each compact clock interval the norms
\(b_u^{1/2}\) are uniformly equivalent and
\(u\mapsto b_u\) is smooth as a bounded sesquilinear form on
\(\mathscr V\): each derivative of the potential factor is a constant
multiple of that factor. These are the common positive-form hypotheses
of Kisyński's time-dependent Schrödinger theorem. Apply it to
\(|\lambda_k|b_u\). For \(\lambda_k<0\), reversing the clock
parameter gives the negative-sign evolution. Thus for either sign
there is a unique strongly continuous two-parameter unitary
\(U_k(u,s)\) on \(\mathscr H\). It preserves \(\mathscr V\), giving
the weak equation in \(\mathscr V^*\) for form data. The higher
form regularity gives \(U_k(u,s)D(B(s))=D(B(u))\) and strong
solutions for operator-domain data. Uniqueness patches finite clock
intervals over \(\mathbb R\). This proof requires no assumption that
the instantaneous operator domains coincide.

## 3. Superpositions, the zero mode, and the sign of the null flux

The fiber propagators are strongly continuous in \(k\ne0\).
To see this, first take \(g\in D(B(s))\), fix \(k_0\ne0\), and put
\(\phi_0(r)=U_{k_0}(r,s)g\). The strong equation gives
\(B(r)\phi_0(r)\) continuous in \(\mathscr H\). Variation of constants
or differentiation of \(U_k(u,r)\phi_0(r)\) gives
\[
 \|U_k(u,s)g-U_{k_0}(u,s)g\|
 \le|\lambda_k-\lambda_{k_0}|
    \int_{\min(s,u)}^{\max(s,u)}\|B(r)\phi_0(r)\|\,dr .
\]
Density and unitarity give strong continuity for all \(g\).
It follows that the direct integral of these propagators defines
a strongly continuous unitary Cauchy evolution in \(u\) on
\(L^2(\mathbb R_k,dk;\mathscr H)\). Its norm is the ordinary
\(L^2(dv)\) norm by Parseval. It preserves the sectors \(k<0\)
and \(k>0\) separately. Strong clock continuity follows from
dominated convergence. For data supported away from zero, first
take simple packets with fixed initial shape vectors in \(D(B(s))\).
The fiber equations imply (H186.3) distributionally by Fourier
transformation and testing; one can move \(B(u)\) to smooth compact
shape tests. Truncating and taking the \(L^2\) limit extends this
distributional assertion to arbitrary \(L^2\) packets by unitarity.
Generic packets need not be strongly differentiable in \(u\) since
\(\lambda_k\) is singular at zero.

At exactly \(k=0\) the original equation is \(B(u)\phi_0=0\).
The gap excludes nonzero operator-domain zero modes and, by testing
the form equation with \(\phi_0\), all nonzero form-domain zero
modes. A single \(k\) has zero measure in the packet Hilbert space.
No claim is made about unrestricted distributions supported at
\(k=0\) or boundary conditions at infinity outside this construction.

For smooth packets with sufficient decay, H185's conserved-current
normalization determines the oriented null flux on \(u=\mathrm{const}\).
With inner product conjugate-linear in its first entry and using
\(d\beta=2dy\), this flux is
\[
 Q_{\rm null}(\Psi,\Phi)
 =2i\int_{\mathbb R}dv\,
   \big(\langle\Psi,\partial_v\Phi\rangle_{\mathscr H}
       -\langle\partial_v\Psi,\Phi\rangle_{\mathscr H}\big)
 =-4\int_{\mathbb R} k\,\langle\phi_k,\chi_k\rangle_{\mathscr H}\,dk .
                                                               \tag{H186.6}
\]
Indeed the reduced current one-form in \((\alpha,y)\) is
\(2(j_\alpha\,dy+j_y\,d\alpha)\), where
\(j_i=i(\langle\Psi,\partial_i\Phi\rangle-
\langle\partial_i\Psi,\Phi\rangle)\) after the shape integration.
Along the null line \(dy=d\alpha=dv/2\) and
\(\partial_\alpha+\partial_y=2\partial_v\), giving (H186.6).
The Fourier expression extends to \(L^2\) packets with finite
\(\int |k|\|\phi_k\|^2 dk\); its conservation follows from fiber
unitarity. It is positive definite on nonzero \(k<0\) packets and
negative on \(k>0\). It is distinct from the unweighted packet norm.
The individual plane-wave factors describe generalized momenta.

As a sign check, a vacuum mode
\(e^{-i\omega\alpha+i\ell y}\) with
\(\omega^2=\ell^2+\mu,\ \mu\ge1/3,\ \omega>0\)
has \(k=(\ell-\omega)/2<0\). At fixed nonzero electric flux the
volume equation is nonstationary. The sign of the conserved null
momentum remains meaningful without extending this vacuum volume
frequency formula. Characteristic null slices are not Cauchy
surfaces for arbitrary spacetime data. Equivalence of this packet
space to H185's reference-slice graph, boundary flux at null infinity,
and a preferred physical vacuum are not established.

[Sources and verification](SOURCE_MAP.md)
