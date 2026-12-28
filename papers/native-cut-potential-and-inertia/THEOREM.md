# QG-H247 — Which readings fix the potential and inertia of two cuts?

12 December 2026

[H246](../native-two-moving-cuts/THEOREM.md) chose a reciprocal pair
action. We ask what could select it. A closed-path condition constrains
work, a comparison of the two orders supplies an interaction discrepancy,
and a finite phase test probes the kinetic term. Each step requires a
stated identification. Two quantum energy tests can check the final
choices independently within one operator class.

## 1. A closed work form leaves the response shape free

Information Invariance v5 imposes $\oint_\gamma\omega=0$ for every
admitted closed path in its response chart. Assume the angular work
form is an admitted pullback in common units and that the full periods
of the angle torus are included. Common rotation symmetry makes it

$$
 \omega=f(\delta)\,da+g(\delta)\,db,\qquad \delta=b-a .
$$

Then $d\omega=-(f'+g')\,da\wedge db=0$, with primes here denoting
derivatives in $\delta$. Thus $f+g$ is constant. The period of a joint
turn forces this constant to vanish. The individual periods force
$f$ to have mean zero. Hence $\omega=-dU$ for a periodic $U(\delta)$
with $U_\delta=f$. This yields opposite generalized forces. Every such
potential passes, and the condition contains no inertia coefficient.

## 2. A sufficient rule for the potential

Set $c=\cos\delta$, $w=\sin\delta$ and $H_a=2P_a-I=\sqrt2 A(a)$
as in H246. On a common R36 response block $H_aH_b=cI+wJ$,
$J^\dagger=-J$ and $J^2=-I$. The signed curvature is
$\mathcal F=[H_a,H_b]/2=wJ$. Thus for every nonzero preparation $v$,

$$
 \boxed{D=\frac{\|(H_aH_b-H_bH_a)v\|^2}{\|v\|^2}
       =\frac{\|((H_aH_b)^2-I)v\|^2}{\|v\|^2}=4w^2.}
$$

Indeed the order difference is $2wJ$ and right multiplication by
$H_aH_b$ gives the loop difference. This uses signed reflections on
one carrier. Separate tensor factors would commute. Exactness of the
work form is compatible with a nontrivial operator loop.

In the two-role CC2 comparison prepare $P_b$ and compare it with its
pinching by $P_a$, testing both with $P_{a+\pi/2}$. In the $a$ frame the
erased off-diagonal entry is $w/2$. The signed probability contrast is
$\Delta=w/2$, so $D=16\Delta^2$ and $c=2\operatorname{Tr}(P_aP_b)-1$.
This requires matched intact and pinched preparations.

**H247-T1.** Assume the intensive energy reads only $D$, using the
same function $F$ on direct sums. Assume unresolved noninteracting
blocks contribute their squared-norm weighted average energy. Pool
the $0$ and $\pi/2$ settings with weights $1-p,p$. Squared norms add
over orthogonal blocks, so

$$
 D_{\rm pool}=4p,\qquad F(4p)=(1-p)F(0)+pF(4).
$$

As $p$ spans the unit interval, this fixes
$U=U_0+\kappa D$ with $\kappa=(F(4)-F(0))/4$. Assigning lower energy
to commuting cuts gives $\kappa>0$. H246 has $U_0=6,\kappa=1$ in its
operation units. This calibration is additional input.

**Control.** The law $F(D)=D^2/4$ takes value 1 for a single
$45^\circ$ setting. Equal endpoint blocks give average energy 2
at the same discrepancy. The pooling rule distinguishes them.
The circulation test in section 1 allows both laws.

## 3. Two finite pulse sizes and the inertia

The single-cut CT-2 compression for an angle change $h$ is
$x(h)=\sin^2(h/2)$. Equivalently $(P_{a+h}-P_a)^2=x(h)I$.
With the axial cost in those units, R36 (36.2) gives

$$
 B(q)=\tfrac12\mathcal I_{\rm R36}(q)=r+t-rt/2,\qquad
 r=x(q_1),\quad t=x(q_2).
$$

The small-phase expansion is $B(q)=\|q\|^2/4+O(\|q\|^4)$.

**H247-T2.** At a tested setting assume a real full-rank matrix $M$
sends increments $(h,k)$ to the two phases. Assume doubling the pulse
doubles the unwrapped phase. Use the response per squared operation
step to define the kinetic term, writing $\dot q_*=(a',b')^{\mathsf T}$
for the cut velocities in H246's parameter $s$,

$$
 T=\lim_{\epsilon\to0}\frac{B(\epsilon M\dot q_*)}{\epsilon^2}
  =\tfrac14\dot q_*^{\mathsf T}M^{\mathsf T}M\dot q_* .
$$

For each column $m_i$ impose $B(hm_i)=x(h)$ and $B(2hm_i)=x(2h)$
at a fixed $0<h<\pi$ on separate preparations. Require
$|hM_{ji}|<\pi$ on the first pulse to exclude phase aliases. Then
$M$ is a signed permutation and $T=(a'^2+b'^2)/4$ at that setting.

**Proof.** The single-axis doubling rule is $x(2h)=4x(h)(1-x(h))$.
Substitute $4r(1-r)$ and $4t(1-t)$ into $B$ to obtain

$$
 \boxed{L(q)=B(2q)-4B(q)(1-B(q))=rt[2+4(r+t)-7rt].}
$$

The bracket is $2+rt+4r(1-t)+4t(1-r)\ge2$. Each tested ray has
$L(hm_i)=0$. One phase component must vanish in the admitted interval
and the other has magnitude $h$ by strict increase of $x$ on $[0,\pi]$.
Rank forces distinct axes. Hence $M^{\mathsf T}M=I$ and

$$
 B(M(h,k)^{\mathsf T})=x(h)+x(k)-x(h)x(k)/2 .
$$

The finite mixed term starts at fourth order and contributes no
quadratic cross term. To conclude this for a varying map one must
meet the hypotheses at every setting in the region of use.

With T1, T2 and stationarity of $\int(T-U)\,ds$, H246 now gives

$$
 a''=-b''=16\kappa cw=32\kappa c\Delta,\qquad
 V_a'=-8\kappa c\mathcal F=-V_b'.
$$

**Failure without phase additivity.** Set
$F_1(z)=2\arcsin(\sqrt3\sin(z/2)/2)$ and
$F_2(z)=2\arcsin(\sin(z/2)/(2\sqrt{1-3x(z)/8}))$.
The smooth local map

$$
 (h,k)\longmapsto(F_1(h)+F_1(k), F_2(h)-F_2(k))
$$

matches both held costs for every small pulse. On either axis the
two sine squares are $3x/4$ and $(x/4)/(1-3x/8)$, giving $B=x$.
Yet the derivative columns $(\sqrt3/2,\pm1/2)$ have dot product $1/2$.
Single-cut costs without the phase law leave a mixed inertia possible.

## 4. Can the same directions label the field and its increments?

**H247-T3.** Additionally identify the two columns of $M$ with the
unit directions of the reflections. Let their angles relative to the
fixed phase axes be $\theta,\theta+\delta$. Then

$$
 \boxed{L(hm_1)+L(hm_2)\ge x(h)^2\min\{c^2,w^2\}.}
$$

Indeed, concavity of sine on $[0,\pi/2]$ implies
$x(hy)\ge y^2 x(h)$ for $|y|\le1$. Thus
$L(hm_1)\ge2rt\ge x(h)^2\sin^2(2\theta)/2$. Sum the two bounds and use

$$
 \sin^2(2\theta)+\sin^2(2\theta+2\delta)
 =1-\cos(2\delta)\cos(4\theta+2\delta)
 \ge 1-|\cos(2\delta)|.
$$

The bound survives a common change of orientation even though the
finite phase response itself need not be rotation invariant.

For H205's normalized recentered tangents use H246 section 5. The
marked spin and the extra electrovac area condition then yield

$$
 D=K_t^2/N^2,\qquad
 L(hm_1)+L(hm_2)\ge \frac{x(h)^2}{N^2}
       \min\{4\varsigma^2,K_t^2/4\}.
$$

In H199, $r_*=(A,0)$ and $s_*=(B,B)$ with $AB\ne0$, hence
$c^2=w^2=1/2$ directly from the traces. For $h=\pi/2$ the sum is
**at least 1/8**. The held-source calibration in T2 requires zero.

H199 and H205 supply no such finite pulse map. The contradiction is
between reusing the normalized tangent directions as linear phase
increments and requiring both single-cut matches. Taking $M=I$ for
the independent controls while letting the reflection axes have
separation $\pi/4$ passes all four held readings and gives $D=2$.
The H199 classical solution is unchanged.

## 5. Independent energy tests without a trajectory fit

Allow a smooth mixed coefficient $\lambda(a,b)$, $|\lambda|\le1-\epsilon$
for fixed $\epsilon>0$, and retain the two single-cut inertias. Write

$$
 G=\begin{pmatrix}1&\lambda\\\lambda&1\end{pmatrix},\quad
 T=\dot q_*^{\mathsf T}G\dot q_*/4,\quad
 H=\sum_{i,j}p_i(G^{-1})_{ij}p_j+U,\qquad
 p_i=-i\eta\partial_{q_i},\quad (q_1,q_2)=(a,b).
$$

Here $G$ is an inertia matrix. Use the uniform probability measure on
the angular torus, $\eta>0$ and a smooth real $U$. Bars denote uniform
averages. The symmetric divergence ordering is a choice. The uniformly
elliptic kinetic form on periodic $H^1$ plus bounded $U$ is closed and
bounded below. Use its self-adjoint operator acting as above on smooth
functions. Write $E_\psi$ for a mean energy and $E_{n,m}$ for the mean
in the Fourier mode $|n,m\rangle=e^{i(na+mb)}$.

**H247-T4. Potential.** Prepare $z=|0,0\rangle$, $y=|2,-2\rangle$
and $\xi=(z+y)/\sqrt2$. Let $v_z$ be the variance of energy in $z$.
With the phase reference fixed in advance set

$$
 C_2=E_\xi-(E_{0,0}+E_{2,-2})/2,\qquad
 \boxed{R_U=v_z-2C_2^2=\overline{(U-\overline U-2C_2\cos2\delta)^2}.}
$$

The kinetic operator kills $z$. Thus $Hz=U$, $E_{0,0}=\overline U$,
$v_z=\|U-\overline U\|^2$. The coherent superposition isolates
$C_2=\overline{U\cos2\delta}$. Orthogonality and
$\overline{\cos^2(2\delta)}=1/2$ give the identity. Therefore
$R_U=0$ and $C_2<0$ select exactly $U=U_0+\kappa D$ with
$\kappa=-C_2>0$ and $U_0=E_{0,0}-2\kappa$, even for varying inertia.

**H247-T5. Inertia.** For a separately held cut take
$H_{\rm held}=p_a^2+U(a,b_0)$ with the same $\eta$ and common energy
units. Its modes $1,e^{ia}$ have mean energy difference $g_h=\eta^2$.
Let $g_\pm=E_{1,\pm1}-E_{0,0}$. The three two-cut modes have uniform
density, so the potential cancels. Their momentum directions diagonalize
$G$ pointwise. Evaluating the quadratic form gives

$$
 g_\pm=2\eta^2\overline{(1\pm\lambda)^{-1}},\qquad
 \boxed{R_T=\frac{g_++g_-}{4g_h}-1
       =\overline{\frac{\lambda^2}{1-\lambda^2}}\ge\overline{\lambda^2}.}
$$

Hence $R_T=0$ precisely when $\lambda=0$ everywhere by continuity.
Opposite signs cannot cancel. These are differences between expectation
values. The prepared modes need not be eigenstates of $H$.

Together $R_U=R_T=0$ and $C_2<0$ identify the pair law in this operator
class. Neither test requires the other's outcome. For finite precision,
$\sqrt{R_U}$ gives the root mean square potential residual and
$\sqrt{R_T}$ bounds the root mean square cross coefficient. A small
potential error need not imply a small force error. Adding
$N^{-1}\cos(2N\delta)$ for integer $N\ge2$ to the selected potential gives
$R_U=1/(2N^2)$ but changes the force by an oscillation of amplitude 2.

## 6. Controls that separate the models

Take $\kappa=1$ and zero offset. Both candidate potentials have the
same second harmonic,

$$
 U_1=D=2-2\cos2\delta,\qquad
 U_2=D^2/4=3/2-2\cos2\delta+\tfrac12\cos4\delta .
$$

With constant kinetic coefficients and H246's evolution convention
prepare $\psi_{n,\sigma}=(|n,-n\rangle-i\sigma|-n,n\rangle)/\sqrt2$,
$n=1,2$, $\sigma=\pm1$. The relative density is
$1+\sigma\sin(2n\delta)$. For a potential of $\delta$ only, the
kinetic term commutes with $p_a$ and integration by parts gives

$$
 S_n=\left.\frac{d\langle p_a\rangle}{ds}\right|_0
 =\overline{(1+\sigma\sin(2n\delta))U_\delta}
 =-2n\sigma\overline{U\cos(2n\delta)} .
$$

| Reading with separate inertias | $U_1$ | $U_2$ |
| --- | --- | --- |
| $C_2$ | $-1$ | $-1$ |
| Initial slope $S_1$ | $2\sigma$ | $2\sigma$ |
| Initial slope $S_2$ | $0$ | $-\sigma$ |
| Uniform-mode variance $v_z$ | $2$ | $17/8$ |
| Residual $R_U$ | $0$ | $1/8$ |
| Peak acceleration on $[0,\pi/2]$ | $45^\circ$ | $60^\circ$ |

The first phase test misses this alternative. The second separates
the pair. The variance identity covers arbitrary extra components of
the potential within the stated operator class.

Finally freeze the normalized incoming directions at the H199 corner
as constant columns for the entire increment model. Then $\lambda=c$.
For a constant cross coefficient with $|\lambda|<1$, H246 gives

$$
 \frac{g_-}{g_+}=\frac{1+\lambda}{1-\lambda},\qquad
 \frac{a''_{\rm free}}{a''_{\rm held}}
   =\frac1{1-\lambda}=\tfrac12(1+g_-/g_+)
$$

at matched rest preparations with $U_\delta\ne0$. At $c=+1/\sqrt2$
the frozen choice predicts $g_-/g_+=3+2\sqrt2$ and $R_T=1$.
The independent calibrated steps instead give 1 and 0. Reversing the
sign of $c$ inverts the frozen ratio. The frozen model obeys
$D(1+R_T)=4$ at the calibration angle and, with the H205 area condition
and $K_t\ne0$, $R_T=16\varsigma^2/K_t^2$. Tracking $\lambda=\cos\delta$
globally would make the inertia singular at alignment and violate T5.

The actual source law, energy calibration, detector, spacetime dynamics
and quantum gravitational constraints remain open. These are
dimensionless predictions for specified preparations.

[Sources and verification](SOURCE_MAP.md) · [Offline comparison](cut_explorer.html)
