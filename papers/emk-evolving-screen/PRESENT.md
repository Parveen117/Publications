# ES-8–10 · Which past distinctions must survive?

**24 December 2026.** The [earlier screen law](CURVATURE.md) chose to keep a measured vector in a second aperture. Here we remove that requirement. We first ask what the EMK operations can make relevant again. We then ask a receiver with **no stored past samples** to read that quantity. [ES-11–12](WINDING.md) examine the resulting curvature.

## ES-8 · A delay appears when a component is eliminated

Keep the upstream cut $C=[I_3\ \ 0]$ of [ES-1](THEOREM.md). Its delivered vector is $w=(x,y,z)$. The first display is $(x,y)$. We use EMK on the ordered pair $(x,z)$, with $y$ a spectator. As in [CF-1–2](../coherence-first-thermodynamics/THEOREM.md), take

$$
K^2=I,\quad R^2=-I,\quad KR=-RK,\quad P=(I+K)/2,\quad N=I-P.
$$

Use the real representation $K=\operatorname{diag}(1,-1)$ and $R(x,z)=(-z,x)$. A permitted relation is $U=cI+sR$, $c^2+s^2=1$. Repeating the same relation is an explicit choice. The algebra also permits the identity. The index counts compositions, with no physical clock postulated.

**Closure test.** For any next arrow $A$, prediction of $PAw$ from $Pw$ for all inputs in this two-channel block is possible exactly when $PAN=0$. Indeed $PA=PAP+PAN$, and two inputs differing only in the second branch have the same first record. For $U$, $PUN=sPRN$ and

$$
\boxed{PU^2P-(PUP)^2=PUNUP=-s^2P=-P[P,U]^2P.}
$$

This follows by inserting $P+N$ and using $PR=RN$. It measures the return discarded by resetting the other branch after one operation. It is a finite order comparison. It does not assign a Gaussian curvature to a single step.

**Derive the observable recurrence.** Start with only the current two-component evolution. Its primitive polynomial is $U^2-2cU+I=0$. Apply the first row after $n-1$ steps to get

$$
x_{n+1}=2c x_n-x_{n-1}.
$$

The recurrence is the scalar case of [SE44, equation 44.18](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9e6d0796297130aa14a4ef7ee2debbdc51c35c8d/research/lambda_counting/SE44_TVSP_LINES_ANGLE_AND_NATIVE_JYA.md). Its role here is to count what a reduced receiver must know. If $s\ne0$, the rows $(1,0)$ and $(c,-s)$ have rank two. The same current $x$ with different $z$ produces different next $x$. A predictor with only the latest visible value fails even if nonlinear. The preceding $x$ suffices, since $x_{n-1}=c x_n+s z_n$. One extra scalar is minimal among linear records. If $s=0$, $x_{n+1}=c x_n$ and no delay is required.

**The quarter-turn test.** For $c=0,s=1$, the current third coordinate obeys $z_n=x_{n-1}=-x_{n+1}$. Starting from $(1,4,-2)$ and $(-1,4,-2)$ gives the same visible pair $(2,4)$ and opposite next values $-1,+1$. Reading the present third coordinate suffices to tell them apart. No register of old $x$ values was installed. The complementary coordinate of the evolving signal carries the distinction.

**Two limits.** First, if $C$ itself discarded $z$, no downstream screen could recover it from the present signal alone. Second, even full current access cannot recover arbitrary pasts. With $L=RK$, the two words $KK$ and $LL$ have the same endpoint on $e_1$ and different first intermediates. To answer which intermediate was visited after the endpoint, some distinction must persist elsewhere. One bit suffices for this pair. Neither invertible evolution with a known word nor the existence of a delay proves irreversibility.

## ES-9 · A single simultaneous receiver

Now use the three delivered components, with $p=(x,y)$ and scalar target $z$. In the quarter-turn experiment this target is the previous first coordinate. Allow arbitrary independent $p,z$ at a given step, as the quarter-turn is invertible. Fix the gain $0<b<1$ and set $a=\sqrt{1-b^2}$. The receiver can respond **instantaneously** to the current $p$, through a unit planar partner $g(p)$ independent of $z$. Write $h=-Rg$ with the planar quarter-turn acting on $(x,y)$ here. The two output rows are $h$ and $q=a g+b e_3$ with planar vectors embedded at zero height. Hence

$$
Q=hh^\top+qq^\top,\qquad u=h^\top p,\qquad f=a g^\top p,
\qquad Y=(u,f+bz)+\epsilon,\quad\|\epsilon\|_2\le\delta .
$$

On $(g,e_3)$ the row $q$ is the [ES-3 aperture](THEOREM.md). These are the canonical ordered ports of any rank-two plane at this interior gain, up to a declared sign convention. A state-dependent recoding of their outputs could transmit additional information and is excluded. The decoder knows the policy and gain. It receives only $Y$, with no earlier $p$, orientation label, simultaneous copy of $p$, previous screen state or baseline. Current analog steering is supplied as a constitutive capability and taken as exact. The noise acts on the final pair. This is a different noise budget from the two-exposure ES-4 experiment.

**Exact ambiguity formula.** Let $E$ be the infimum, over all scalar decoders, of worst-case absolute error on $z$. For each pair of visible inputs take differences $\Delta u,\Delta f$. Then

$$
\boxed{
E=\frac1{2b}\sup_{|\Delta u|\le2\delta}
\left(|\Delta f|+\sqrt{4\delta^2-(\Delta u)^2}\right).
}
$$

Two noise disks intersect exactly when $(\Delta u)^2+(\Delta f+b\Delta z)^2\le4\delta^2$. Maximizing $|\Delta z|$ at the fixed pair gives the displayed expression before halving. Any common reading costs at least half its possible target diameter. Conversely the midpoint of the supremum and infimum of compatible scalar targets on each nonempty fibre attains that radius when finite. This argument also covers unbounded ambiguity. At zero noise, recovery requires exactly that $f$ be constant on each fibre of $u$.

## ES-10 · What optimal noise rejection forces

**Theorem.** Suppose $\delta>0$, $g$ is continuous on the punctured plane and any fixed fallback is used at the origin. For the above receiver the best possible error is $\delta/b$. A policy attains it exactly when $Q(p)p=p$ for every $p$. Thus the ES-5 retention rule follows here from the target and error criterion. No prior vector was provided to the decoder.

**Proof.** The same $p$ on both sides of ES-9 gives the lower bound $\delta/b$. Equality requires, whenever $|\Delta u|\le2\delta$,

$$
|\Delta f|\le 2\delta-\sqrt{4\delta^2-(\Delta u)^2}
=\frac{(\Delta u)^2}{2\delta+\sqrt{4\delta^2-(\Delta u)^2}}.
$$

In particular $f$ factors through $u$. The attainable values of $u$ form an interval containing zero because $|u|\le\|p\|$ ensures continuity at zero. Divide the interval between any two attained values into $m$ equal pieces of length at most $2\delta$. Summing the bound gives total difference at most $|\Delta u|^2/(2\delta m)$ for the endpoints. Taking arbitrarily large integers $m$ gives equality of all offsets. At the origin $f=0$, hence $g^\top p=0$ throughout. With normal $n=a e_3-b g$ one has $\|(I-Q)p\|=b|g^\top p|$. This proves necessity. Conversely, when the offset vanishes, $Y_2/b$ attains the bound.

For $p\ne0$ the only partners are $g=\pm Rp/\|p\|$. Continuity fixes one sign on the punctured plane. Either gives $u=\pm\|p\|$. For example $(3,4,2)$ and $(-4,3,2)$ have identical scalar outputs for the positive choice. The plane preserves the **current incident vector geometrically**, while the external record loses its azimuth. The receiver has no history register.

### Adversarial controls

- **Noiseless counterexample.** For $e=p/\|p\|$ take $g=(3e+4Re)/5$ and $(a,b)=(4/5,3/5)$. Then $u=4\|p\|/5$ and $f=12\|p\|/25$. The decoder $5Y_2/3-Y_1$ is exact at zero noise although $Qp\ne p$. Its sharp error at $\delta=1/100$ is $\sqrt{34}/300$, above the optimum $1/60$. The verifier constructs a touching pair attaining the larger bound.
- **Remove current steering.** For fixed $g$, the displacement $-b g+a e_3$ is invisible and changes the target. Scaling it gives unbounded error. If a separate baseline $p$ is supplied, $(Y_2-a g^\top p)/b$ repairs the loss. That extra channel breaks the necessity argument.
- **Direct read or missing read.** At $b=1$ the target is already an output and preservation is unnecessary. At $b=0$ the target is invisible. The theorem requires a mixed port.
- **What remains open.** Exact access to the current direction inside a receiver is an extra assumption. A finite steering response, a noisy internal direction estimate or a changing source can change the minimax result. The sharp statement applies to an unrestricted source with bounded terminal errors.
