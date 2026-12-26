# IF-6 · When the winding record generates a signed tidal path

[Guide](FEEDBACK.md) · [Interaction](INTERACTION.md) · [Winding decoder](WINDING.md) · [Positive chain](DEFLECTION.md) · [Exact replay](tides.py)

**Result.** Compare the parity line before and after a completed winding. With a fixed probe position during the comparison, require that splitting the change through an intermediate line has no effect, and that orthogonal changes of frame preserve the rule. The only symmetric linear increment is a scalar times the difference of the two parities. Its trace vanishes automatically. The alternating TVSP interaction gives an explicit sequence of such increments. At unit gain and spacing, a family of paths refocuses in one direction after the third winding.

Sections 1–4 have no spacetime input. Section 5 asks a separate question. Could a gravitational field have these paths? A vacuum plane wave in the thin-pulse limit can. Many vacuum wave histories fail the inverse test in §3. No claim that nature selects this continuation follows from compatibility.

## 1. A signed rule from consistency of successive comparisons

Use the real EMK plane with its positive comparison. Each nonzero marked record $a$ defines a reflection $L(a)=2aa^\top/\|a\|^2-I$ by [IF-1 §3](INTERACTION.md). A probe is a separate record $(z,p)$ in this plane and its identified dual. Assume a change of the marked line from $L$ to $M$ acts **at fixed $z$** by

$$
(z,p)\longmapsto (z,p+C(L,M)z).
$$

Preserving $z^\top q-p^\top y$ for any two inputs $(z,p),(y,q)$ is equivalent by expansion to symmetry of $C$. This is the reversible shear used in IF-4. It is an extra type of coupling. Require

$$
C(L,N)=C(L,M)+C(M,N),\qquad
C(QLQ^\top,QMQ^\top)=Q C(L,M)Q^\top,\quad Q\in O(2).
$$

The first equation applies when no drift or other operation intervenes. The second applies on the real completion and allows reflections of the observer frame.

**Theorem.** These conditions are equivalent, within the specified class, to

$$
\boxed{C(L,M)=\lambda(L-M)}
$$

for a single real constant $\lambda$. In particular $C$ is trace-free, including at a complete return of the line where $C=0$.

**Proof.** Splitting implies $C(L,L)=0$ and antisymmetry under exchange of $L,M$. An orthogonal map exchanges the two lines. For $M\ne-L$ use $L+M$ divided by its common singular value, since $(L+M)^2$ is a positive scalar matrix and $(L+M)L=M(L+M)$. For $M=-L$ use $R$. Covariance gives equal traces for the two orders, so both traces vanish. Conjugating any traceless symmetric plane matrix by $R$ negates it. Thus $C(-L,-M)=-C(L,M)$. Splitting this same change through $L,M$ gives

$$
2C(L,M)=C(L,-L)-C(M,-M).
$$

Now $C(L,-L)$ is fixed by conjugation with $L$. It is symmetric and trace-free, hence a multiple of $L$. All lines are conjugate, so the multiple is a common $2\lambda$. Substitution proves the theorem, and direct substitution proves the converse. No continuity or assumption of a vacuum trace was used.

**Limits of uniqueness.** The primitive eight frame moves alone allow $G(bK+dX)=bK+2dX$ and $C(L,M)=G(L)-G(M)$. They do not mix the two coefficients. Arbitrary orthogonal frames exclude this anisotropy. Dropping splitting permits $\mathrm{tr}((L-M)^2)(L-M)$. Zero, opposite signs and all magnitudes of $\lambda$ remain possible even with both hypotheses. A rotation law with a different type of probe need not be a shear.

## 2. How the shared role drives an independent probe

Prepare the source triple $x_0=((1,0),0,0)$ and use the IF-2 forward compass schedule, $x_j=F^j x_0$. Let $a_j$ be the first two-component record and $L_j=L(a_j)$. At a completed turn, apply the shear and then the free drift of IF-4. With unit spacing,

$$
H_j=\lambda(L_{j-1}-L_j),\qquad
p_j^+=p_j^-+H_jz_j,\qquad
z_{j+1}=z_j+p_j^+,\qquad p_{j+1}^-=p_j^+ .
$$

The source evolves independently of the probe. This is one-way feedback from a changing relation to a test path. The assembly order, which record is coupled, the probe's identification with the comparison plane and the unit drift are declared. There is no backreaction here. The source is never reset by the probe. A parity comparison can be evaluated on a retained record without physically measuring the intermediate angle.

For this input the first coordinate of $a_j$ is $(1+2c_j)/3$ by IF-2. The skew part of $F^j$ vanishes in that diagonal entry. Since the reduced denominator of $c_j$ precludes $-1/2$, the line exists on every integer step. Directly,

$$
L_0=K,\quad L_1=X,\quad L_2=(12K+5X)/13,\quad
L_3=(572K-555X)/797 .
$$

Reversing the first winding from the initial state gives $L_1=-X$. The compass endpoint alone cannot predict the first shear.

**Independent implementation.** For $\lambda=1$, take an attachment with loop product $L$ and total reciprocal weight $2$. Its response is $S(L)=I-L$ by IF-4. With $A_h$ the transfer there,

$$
A_h(0)\,A_h(S(L_{j-1}))^{-1}\,A_h(S(L_j))
=A_h(H_j).
$$

Here the reference is the previous line. This operation requires the inverse of its transfer. A sequence of entirely passive attachments on the original balanced chain cannot provide this signed step. The later lines use transported reflections outside the fixed eight words. The same formula works for positive gain by scaling both attachment responses. The covariance theorem does not require this particular implementation.

## 3. Inverse test for signed tidal data

Represent a trace-free symmetric measured matrix $H_j=b_jK+d_jX$ by $h_j=(b_j,d_j)$. Use a common transported frame. Write $t_0=0$ and $t_j=\sum_{i=1}^j h_i$. For arbitrary successive lines with a single nonzero gain, the exact test is

$$
\boxed{\exists\,c\ne0:\quad 2c\cdot t_j=\|t_j\|^2\quad\text{for every }j.}
$$

Indeed any line corresponds to a unit vector $\ell$ in these coefficient coordinates. Then $t_j=\lambda(\ell_0-\ell_j)$, so all partial sums lie on the circle centered at $c=\lambda\ell_0$ that passes through zero. Conversely define $\lambda=\|c\|$ and $\ell_j=(c-t_j)/\lambda$. Each gives a genuine reflection and the requested successive changes. The sign of the gain can be reversed by reversing all coefficient vectors. If all $t_j=0$ choose any nonzero center. Otherwise a solution cannot be zero. A prescribed gain adds the norm constraint. A prescribed compass orbit must also match the reconstructed lines.

Rank two of the linear equations fixes the center and absolute gain. For the example the first two increments already recover $c=(1,0)$. Two consecutive identical nonzero kicks fail for **every** fixed gain since $t_1=h,t_2=2h$ require incompatible inner products. Such a trace-free vacuum profile is allowed by §5. This gives a falsifiable restriction stricter than pointwise zero trace.

For cumulative errors $\|\widehat t_j-t_j\|\le\delta_j$, any proposed center must satisfy $|\|\widehat t_j-c\|-\|c\||\le\delta_j$. This is an exact test for independent cumulative balls and a necessary test when increments share errors. Use sums of the individual bounds for a conservative cumulative radius. The test assumes known impulse spacing and calibrated data.

## 4. Refocusing with no fitted angles

Take $\lambda=1$. Let $Z_j$ map initial transverse velocity to separation from a common origin. Put $Z_0=0$, $Z_1=I$. The kick and drift give

$$
Z_{j+1}=(2I+H_j)Z_j-Z_{j-1},\qquad
Z_2=\begin{pmatrix}3&-1\\-1&1\end{pmatrix},\quad
Z_3=\frac1{13}\begin{pmatrix}21&-6\\-14&17\end{pmatrix}.
$$

At fraction $t\in[0,1]$ of the free drift after kick $j$, the map is $Z_j+t(Z_{j+1}-Z_j)$. Its determinants for $j=1,2,3$ in order are

$$
1+2t-t^2,\qquad 2-\frac5{13}t^2,\qquad
\frac{217581-103610t-335613t^2}{134693}.
$$

The first two are positive. The third is strictly decreasing, positive at $1/2$ and negative at $3/4$. It has exactly one simple zero there. Hence a nonzero direction of initial velocity refocuses in the third drift. The kernel has dimension one since a zero matrix would give a multiple determinant root. The full position and momentum transfer is invertible throughout. This is a caustic of the position projection. The same source used directly as positive $S(L_j)$ cannot produce it by IF-4. The zero-gain control gives $Z_j=jI$.

The word “after” here refers to the ordering of the kicks and the declared linear interpolation between them. There is no predicted duration in seconds.

## 5. Independent gravitational comparison

Only now introduce a smooth plane-wave metric in Brinkmann coordinates,

$$
ds^2=-2\,du\,dv+dz^\top dz+z^\top H(u)z\,du^2,
\qquad z\in\mathbb R^2,\qquad H(u)=H(u)^\top .
$$

The inverse of the $u,v$ block has rows $(0,-1)$ and $(-1,-z^\top H z)$. Direct differentiation gives $\Gamma^z_{uu}=-Hz$, $\Gamma^v_{uu}=-z^\top H'z/2$ and $\Gamma^v_{ui}=-(Hz)_i$ with the symmetric partners. The sole possible Ricci component is $\mathrm{Ric}_{uu}=-\mathrm{tr}(H)$. For geodesics with nonzero $du$ choose $u$ as affine parameter. Then $z''=H(u)z$ and $v'=(\|z'\|^2+z^\top H z-\kappa)/2$ fixes a constant squared tangent norm $\kappa$. The [program](tides.py) obtains all connection entries and Ricci components directly from the metric before specializing the profile.

**Smooth vacuum approximation.** Replace each ideal kick at $j$ by $H_j f_\epsilon(u-j)$ where $f_\epsilon$ is smooth, nonnegative, supported in $(0,\epsilon)$ with integral one. Take $0<\epsilon<1$ and sum over a finite run. Every such metric is Ricci-flat because each $H_j$ has zero trace. For one pulse let $M=\|H_j\|$, $a=z(j)$, $b=z'(j)$ and $D=\sup\|z(u)-a\|$ during the pulse. Integrating once and twice gives

$$
D\le\epsilon(\|b\|+M\|a\|+MD),\qquad
\|z'(j+\epsilon)-b-H_ja\|\le MD.
$$

For $\epsilon M<1$ this bounds $D$ by $\epsilon(\|b\|+M\|a\|)/(1-\epsilon M)$. The free drift has length $1-\epsilon$. Therefore each one-step transfer converges in operator norm to $A_1(H_j)$ and so does every fixed finite product to the corresponding product. The strict opposite determinant signs at $3+1/2$ and $3+3/4$ persist for sufficiently narrow pulses. A caustic in that interval survives for smooth vacuum waves. No product of singular distributions is required.

**An explicit sufficient width.** Normalize by the unit step. Use $\max(\|z\|,\|p\|)$ on pairs. Here $\|H_j\|\le2$. For unit input the exact kick followed by drift $t\in[\epsilon,1]$ has norm at most four. The error in its smooth counterpart is bounded by
$B=9\epsilon/(1-2\epsilon)+3\epsilon$ for $0<\epsilon<1/2$. Indeed the momentum error is at most $2D$ and the position error at most $D+2(t-\epsilon)D+3\epsilon$. Before the first pulse both position and momentum equal the initial velocity. Telescoping three step maps, the separation matrix error is at most $\delta=(4+B)^3-4^3$. The ideal matrix norm is at most $64$. Expanding the determinant in its two columns bounds the error by $(128+\delta)\delta$. At $\epsilon=1/10^6$ the last bound is below $3/40$, while the two absolute endpoint determinants in §4 exceed $1/3$. Thus every pulse family with these support and sign requirements and width at most this fraction of a step retains a crossing in that interval. This is a conservative sufficient width and has no physical time units.

The construction distinguishes **generating a specific transverse path law** from deriving the physical spacetime in which it might occur. It supplies an embedding after choosing dimension, signature, propagation coordinate, metric form and calibration. It does not select those data, identify an EMK seam with every free-fall trajectory, or derive a field equation for arbitrary sources. Conversely the plane-wave check alone has little power to identify this mechanism since arbitrary symmetric trace-free profiles are available. The circle and orbit tests in §3 provide the additional predictions.

For classical comparisons see [Harte and Drivas on caustics](https://arxiv.org/abs/1202.0540) and [Kunzinger and Steinbauer on impulsive waves](https://arxiv.org/abs/gr-qc/9809054). The transfer here is derived from the marked EMK source before making that comparison. No physical observation or claim of priority is attached.
