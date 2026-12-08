# QG-H92 — The flat balanced seed must move, with an end-to-end response ledger

8 December 2026. H87-T4 produced smooth noncompact
Einstein–Maxwell initial data with a flat spatial thermo
coframe, nonzero null wave and nonzero gravitational
momenta. H88 evolved a *different* Rosen family. This
packet returns to H87's actual seed and computes its
first canonical time jet directly from H86's admitted
Einstein–Maxwell Hamiltonian. The flat transverse
coframe cannot stay at its initial value for a positive
lapse within this datum. With a specified common
clock the difference of thermo-response rates at
the two x-ends is fixed by the wave's integrated
null intensity. It is a gauge-fixed coordinate
response relation, not a measured memory effect
or a solution for the seed at all later times.

## 1. H92-T1: exact first motion of the original H87 seed

Retain H86's \(\Lambda_{\rm cosmo}=0\) diagonal
ADM variables and H87-T4's initial data on
\(\mathbb R\times T^2\):
\[
A=B=1,\quad
\Pi=P(x)>0,\quad
\mathcal R=\frac{P}{4}
 +\frac{u(x)^2}{4\kappa_g e^2P},\quad
\pi=\frac{\sigma u}{e^2},\quad u=\alpha',\quad
P'=\frac{\sigma u^2}{2e^2}.
                                                            \tag{H92.1}
\]
The Maxwell field is independent of the gravitational
canonical pair. For a smooth positive lapse \(N(x)>0\)
and arbitrary smooth x-shift \(\xi(x)\), the metric
Hamilton equations evaluated **at this datum** give
\[
\boxed{\dot A
=N\left(\kappa_g P-\frac{u^2}{e^2P}\right)
 +2\xi',\qquad
\dot B=-2\kappa_g N P.}                                \tag{H92.2}
\]
The \(\xi B'\) term vanishes because \(B=1\) across
the initial slice. Since \(P,N>0\), \(\dot B<0\)
everywhere. An x-shift cannot keep this particular
flat transverse metric static at first order.
This is a gauge-fixed statement within the selected
ADM slicing, not a coordinate-independent ban
on choosing another foliation.

H86's regular thermo coordinate has
\(B=a(v_\perp)\), \(a_v(0)=5/54\) and
\(\mathcal P_\perp=1-5v_\perp\). It follows
without a series approximation that
\[
\boxed{\dot v_\perp\big|_{t=0}
=-\frac{108}{5}\kappa_g NP,\qquad
\dot{\mathcal P}_\perp\big|_{t=0}
=108\kappa_g NP.}                                    \tag{H92.3}
\]
The value \(\mathcal P_\perp=1\) is shared across
the initial slice, but its first rate varies with
the gravitational momentum. The response is a
selected coframe coordinate; no perfect-fluid
pressure has been derived.

**Proof.** H86's kinetic density in ADM variables is
\(\kappa_g[A^{3/2}\Pi^2/B-4\sqrt A\,\Pi\mathcal R]\).
Thus
\(\dot A=N\kappa_g(2A^{3/2}\Pi/B
-4\sqrt A\,\mathcal R)+\xi A'+2A\xi'\),
and \(\dot B=-2N\kappa_g\sqrt A\,\Pi+\xi B'\).
Insert (H92.1) to get (H92.2). Maxwell's
Hamiltonian has no gravitational momentum
derivative, so it does not add a direct term to
these two coordinate velocities. Apply the
chain rule to \(B=a(v_\perp)\) at \(v_\perp=0\)
and differentiate \(1-5v_\perp\) to obtain
(H92.3). \(\square\)

## 2. H92-T2: wave intensity fixes a relative rate across the two ends

Take H87's explicit profile
\(\alpha\in C_c^\infty(\mathbb R)\),
\(u=\alpha'\not\equiv0\) and
\[
P(x)=P_0+\frac{\sigma}{2e^2}
        \int_{-\infty}^{x}u(s)^2\,ds,
\quad
P_0>\frac{1}{2e^2}\int_{\mathbb R}u^2\,dx.
                                                            \tag{H92.4}
\]
The momentum constraint gives the exact end record
\[
\boxed{P_+-P_-=
\frac{\sigma}{2e^2}\int_{\mathbb R}u^2\,dx,}
                                                            \tag{H92.5}
\]
where \(P_\pm=\lim_{x\to\pm\infty}P(x)\).
With the **specified equal initial clock**
\(N=1\) and any x-shift, (H92.3) consequently gives
\[
\boxed{
\dot{\mathcal P}_{\perp,+}(0)
-\dot{\mathcal P}_{\perp,-}(0)
=\frac{54\sigma\kappa_g}{e^2}
  \int_{\mathbb R}u(x)^2\,dx.}                         \tag{H92.6}
\]
This signed relative response rate is nonzero for a
nontrivial wave. The shared baseline
\(108\kappa_gP_0\) cancels in the end difference.
For general lapse, only the weighted end expression
\(108\kappa_g(N_+P_+-N_-P_-)\) follows;
the unweighted intensity formula depends on
the common clock choice. The result compares
two ends of **one** initial-data family; it
is not a prediction of a laboratory pressure
difference, physical gravitational memory or
a universal minimum energy.

The relation structurally resembles Extra Ideas
R29.7's conserved boundary residue between
distinct zero-field backgrounds. Their
quantities and source theories remain distinct:
R29's native field difference is not the
Maxwell \(u\), and H92.6 is a first ADM
coordinate-response rate, not R29's native
conserved charge.

**Proof.** Integrate the x-momentum relation
in (H92.1) to obtain (H92.5). Evaluate the
exact first rate (H92.3) on the two constant
tails. Their difference gives (H92.6);
at \(t=0\), \(v_\perp'=0\), so the x-shift
does not contribute to this rate. \(\square\)

## 3. H92-T3: local balance persists through the first time jet

H87's source-free Maxwell relation on the same
initial datum is \(s_\sigma=e^2\pi-\sigma u=0\).
For the actual metric rates in T1 and any smooth
lapse/shift,
\[
\dot s_\sigma
=\big[(\xi-\sigma N/\sqrt A)s_\sigma\big]'
=0\quad\text{at }t=0.                              \tag{H92.7}
\]
The null balance therefore does not force the
thermo coframe to be stationary. H90's
co-moving observation law remains compatible
with the first motion because \(s_\sigma\)
is a transported density. If a smooth Cauchy
development with the selected boundary contract
is constructed, its full Einstein–Maxwell
equations must propagate the constraints;
this packet has **not** constructed that
particular evolution or its global boundary
prescription.

**Proof.** Substitute the initial null relation
into H87.8. Equation (H92.2) is independent
of the vanishing of \(s_\sigma\), and its
nonzero transverse rate is compatible with
(H92.7). \(\square\)

## 4. Status and next gate

H92 strengthens H87's exact constraint seed by
deriving its unavoidable first transverse
motion and an energy-controlled *relative*
thermo-coordinate rate. It shows one precise
sense in which a balance representation can
move while its relational null condition
stays zero. It neither evolves the seed to
finite time nor establishes a physical
thermodynamic equation of state.

The next concrete classical task is a controlled
local Cauchy development for H87-T4's
specified nondecaying gravitational momentum
tails, with a chosen lapse/shift and boundary
contract. The next quantum task is still
H89/H91's Gauss-compatible chiral reduction
and a common-domain ADM bracket, including
H84's covariance obstruction.
[Sources and checks](SOURCE_MAP.md).
