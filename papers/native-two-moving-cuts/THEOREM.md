# QG-H246 — How two moving cuts change one another

12 December 2026

What determines the direction of the next change when both sources can move?
On a common R36 response block, the acceleration in the model below depends
on the signed curvature **and** the symmetric overlap of the same pair.
The first can be identical for two pairs with opposite accelerations.

We extend the fixed-reference action of CID-D2 to two moving cuts.
The extension counts the interaction once, gives each cut its AGD-1
inertia and assumes stationarity of the action. These are model choices.
[H247](../native-cut-potential-and-inertia/THEOREM.md) gives independent
tests of the potential and inertia. All quantities here are dimensionless.

## 1. Response and the moving reference

On one real two-role block of R36 take $Z=\sqrt2 A_x$, $X=\sqrt2 A_y$,
$Z^2=X^2=I$, $ZX=-XZ=J$, $J^2=-I$. Choose $Z=\operatorname{diag}(1,-1)$
and $X$ the exchange matrix. For a probe direction at angle $a$ set

$$
 A(a)=(Z\cos a+X\sin a)/\sqrt2,\qquad P_a=(I+\sqrt2 A(a))/2 .
$$

Use the same block for $b$. Write $\delta=b-a$, $c=\cos\delta$,
$w=\sin\delta$. The real eigenline of $P_a$ turns by half the probe angle.
R36 (36.5) and direct multiplication give

$$
\begin{aligned}
 2A(a)^\dagger A(b)&=cI+wJ, &
 \mathcal F(a,b)=[A(a),A(b)]&=wJ=2[P_a,P_b],\\
 c&=2\operatorname{Tr}(P_aP_b)-1, &
 \operatorname{Tr}[(\partial_aP_a)^2]&=1/2 .
\end{aligned}
$$

Here the trace is on one block. The symmetric reading comes from overlap.
Reversing the response order reverses $\mathcal F$.

**H246-T1.** Suppose holding the second source fixed reproduces the
CID-D2 fixed-axis force for every orientation of the first cut.
Among position-only potentials invariant under common rotations, this
selects $U(a,b)=6+4w^2$ up to an additive constant.

**Proof.** With the CID-D2 controls $(XZ,iX,-iZ)$, information weights
$(1,1,2)$, curvature weights $(1,2,2)$ in pair order $12,13,23$ and
$(\alpha,\beta)=(2,1)$, its equation (10) gives

$$
 \Phi_I=6-2z^2,\quad \Phi_C=4-2z^2,\quad z=\operatorname{Tr}(PZ).
$$

Holding the second cut along $Z$ sets $z=\cos(a-b)$ in that frame.
Rotation invariance and an integration of the held force give
$U(a,b)=U(a-b,0)=10-4\cos^2(a-b)+C$. Take $C=0$.
This rotates a scalar comparison. Both variables will be varied in
one fixed frame. The CID-D2 projected commutators and the ordered R36
commutator have distinct definitions.

With general $\alpha,\beta$ and the same control weights, the two costs
are $\alpha(3-c^2)$ and $\beta(4-2c^2)$. Only $\alpha+2\beta$ affects
the angular force. A trajectory in this symmetric model cannot determine
the two weights separately.

## 2. Reciprocal change of the generators

Let primes denote the operation parameter $s$. From the one-block trace
identity and the choice of separate inertias, the Lagrangian is

$$
 L=\tfrac14(a'^2+b'^2)-U(a,b).
$$

**H246-T2.** For endpoint-fixed variations,

$$
 \boxed{a''=16cw=8\sin(2\delta),\qquad b''=-a''.}
$$

Equivalently, with $V_a=[P_a',P_a]$ and $V_b$ defined in the same way,

$$
 \boxed{V_a'=-8c\,\mathcal F(a,b),\qquad V_b'=+8c\,\mathcal F(a,b).}
$$

**Proof.** The momenta are $a'/2,b'/2$. Their derivatives are
$-\partial_a U=8cw$ and $-\partial_b U=-8cw$. Multiplication gives
$V_a=-a'J/2$ and $P_a'=[V_a,P_a]$. The sum momentum $(a'+b')/2$ and
energy $(a'^2+b'^2)/4+U$ are constant by substitution.
An initial pair of velocities is still required to predict positions.

| Probe separation | $w$ | $a''$ |
| --- | --- | --- |
| $30^\circ$ | $1/2$ | $4\sqrt3$ |
| $45^\circ$ | $1/\sqrt2$ | $8$ |
| $60^\circ$ | $\sqrt3/2$ | $4\sqrt3$ |
| $90^\circ$ | $1$ | $0$ |
| $150^\circ$ | $1/2$ | $-4\sqrt3$ |

The first and last rows have the same signed curvature $J/2$.
At perpendicularity $\delta''=-16\sin(2\delta)$ gives
$\epsilon''=32\epsilon+O(\epsilon^3)$ for $\epsilon=\delta-\pi/2$.
The rest equilibrium there is unstable.

For release from rest with $0<\delta_0<\pi/2$, conservation gives

$$
 a'^2=b'^2=8(\sin^2\delta_0-\sin^2\delta),\qquad
 \delta'=-\sqrt{32(\sin^2\delta_0-\sin^2\delta)}
$$

until first alignment. The initial square-root singularity of the
travel integral is integrable. For $\delta_0=\pi/4$, each cut moves
$\pi/8$ to the original midpoint, arriving at speeds of magnitude 2.
Since $\delta-\pi/4=O(s^2)$, the initial acceleration is
$8+O(s^4)$, so $a(s)-a(0)=4s^2+O(s^6)$ and the other change is opposite.

## 3. What these preparations can distinguish

For any $U=f(w^2)$ with the same inertia the first acceleration is
$4cw f'(w^2)$. The symmetric alternative $U=6+4w^4$ peaks at $60^\circ$
on the acute interval, since its acceleration is $32w^3 c$.
Its $60^\circ$ to $30^\circ$ acceleration ratio is 3, compared with 1
for T2. At rest the ratios survive a common smooth reparameterization
with nonzero initial rate. No universal observer angle follows.

Alternatively keep T1 and add $\lambda a'b'/2$ to the kinetic term for
constant $|\lambda|<1$. This positive kinetic form agrees with both
held-source tests. When both move,

$$
 a''+\lambda b''=16cw,\qquad b''+\lambda a''=-16cw.
$$

Thus $a''_{\rm free}/a''_{\rm held}=1/(1-\lambda)$ at the same rest
setting with $cw\ne0$. This constant cross term cancels from the earlier
angular ratio. The two comparisons probe different choices.

## 4. A phase-sensitive quantum transfer

**H246-T3.** Adopt the AGD-1 periodic quantization separately on the two
angles, with uniform probability measure, $\eta>0$, $p_a=-i\eta\partial_a$
and $p_b=-i\eta\partial_b$. Take $i\eta\partial_s\psi=H\psi$ with

$$
 H=p_a^2+p_b^2+8-2\cos2\delta.
$$

The potential is bounded and real, so the periodic free domain gives a
self-adjoint Hamiltonian. In modes $|n,m\rangle=e^{i(na+mb)}$, the two
off-diagonal shifts are $(n,m)\mapsto(n\mp2,m\pm2)$ with amplitude $-1$.
Total momentum is conserved. Set

$$
 \psi_\sigma=(|1,-1\rangle-i\sigma|-1,1\rangle)/\sqrt2,\qquad \sigma=\pm1.
$$

Both reduced states are the equal mixture of $|1\rangle,|-1\rangle$.
Swapping the factors interchanges the preparations up to phase and
commutes with $H$, hence their entire energy distributions agree.
Their relative angle densities are $1+\sigma\sin2\delta$. Therefore

$$
 \langle c\rangle=\langle w\rangle=0,\quad
 \langle c^2\rangle=\langle w^2\rangle=1/2,\quad
 \langle cw\rangle=\sigma/4.
$$

The momentum equation gives
$\partial_s\langle p_a\rangle|_0=8\langle cw\rangle=2\sigma$
and the opposite slope for $p_b$.

**Finite interval.** Applying the two shifts to the input pair gives
four distinct output modes. The mean energy is $\mu=2\eta^2+8$ and
$\|(H-\mu)\psi_\sigma\|^2=2$. Removing the mean phase, the spectral
theorem bounds the norm change by $\sqrt2 s/\eta$ for $s\ge0$.
The expectation of $\sin2\delta$ changes by at most twice that bound.
Integrating the force $4\sin2\delta$ from zero initial mean momentum gives

$$
 |\langle p_a(s)\rangle-2\sigma s|\le4\sqrt2\,s^2/\eta,\qquad
 \sigma\langle p_a(\eta/8)\rangle\ge\eta(4-\sqrt2)/16>0.
$$

The estimate uses no mode cutoff. The phase reference and coherent
preparations are inputs. T3 alone does not identify a unique potential.

## 5. Conditional comparison with H205

Use H205's nonzero incoming velocities $r_*,s_*$ and put
$N=\|r_*\|\|s_*\|$. If the probe directions match their oriented,
normalized recentered tangents, then $c=2\varsigma/N$ from the marked
spin. Imposing H205's extra electrovac area condition gives
$w=-K_t/(2N)$ from the old current divergence. Thus at that corner

$$
 a''=-16\varsigma K_t/N^2 .
$$

The prime belongs to the cut model and $t$ to H205's marked chart.
The identity compares coefficients. No physical time conversion,
area equation, universal coupling, matter sector or local quantum
gravitational constraint is derived. R36 curvature enters the dynamics
directly, without a Riemann curvature tensor.

[Sources and verification](SOURCE_MAP.md)
