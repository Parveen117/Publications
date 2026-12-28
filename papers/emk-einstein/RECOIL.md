# IF-9 · What must the first source receive in return?

[Guide](MUTUAL.md) · [Calibration](GAIN.md) · [Exchange-symmetric sources](RECIPROCAL.md) · [Python](recoil.py)

In [IF-6](TIDES.md), one orbit changes another record without a return signal. Now prepare the same orbit with two different inputs on the second record. We keep the IF-6 kick on the second record **exactly**. We ask what the first must receive if the joint update preserves the alternating pairing of IF-4.

## 1. A completion theorem

Write $q=(x,z)$ with $x=(a,b,c)$ the three IF-2 records and $z$ a separate two-component input. Each now has a momentum, denoted collectively by $p=(\pi,k)$. These are extra records, with pairing
$\omega((q,p),(u,v))=q^\top v-p^\top u$.
Use a fixed orthogonal update $F$ of $x$ and put $T=\mathrm{diag}(F,I)$. Write $a'$ for the first component of $Fx$. Work where $a,a'$ are nonzero. The base operation at a contact is $q'=Tq$. Specify

$$
k'=k+\lambda\big(L(a)-L(a')\big)z,
\qquad L(a)=2aa^\top/(a^\top a)-I .
$$

Require a differentiable pairing-preserving transformation on the full records, with $\pi'=F\pi$ at $z=0$ for every $x,\pi,k$. For a nonlinear map, pairing preservation always refers to its differential.

**Theorem.** There is exactly one such transformation. Define

$$
\Phi(x,z)=\lambda\left(\|z\|^2-\frac{(a^\top z)^2}{a^\top a}\right),\qquad G=\nabla\Phi .
$$

Then

$$
\boxed{q'=Tq,\qquad p'=Tp+G(Tq)-TG(q).} \tag{1}
$$

At the IF-8 receiver gain $\lambda=1/2$, $\Phi$ is half the squared received component. Put $\alpha=a^\top z/\|a\|^2$ and $r=z-\alpha a$. Explicitly

$$
G=2\lambda(-\alpha r,0,0,r).
$$

In particular the first source feels both the old and new mismatch. Its impulse is quadratic in the second input, while the latter's impulse is linear in that input.

**Proof.** With the base fixed, preservation of the alternating form on one vertical and one horizontal variation gives $T^\top\partial p'/\partial p=I$, whence $p'=Tp+f(q)$. The remaining condition is symmetry of the derivative of $T^\top f$. For (1) this vector is the gradient of $\Phi(Tq)-\Phi(q)$. Its $z$ components give exactly the specified kick. Any other solution differs by a vector with zero $z$ components in this pulled-back frame. Symmetry of the mixed derivative blocks makes its $x$ components independent of $z$. The zero-input control sets them to zero. No global integration assumption on the punctured line domain is needed. ∎

This uses the standard symplectic facts about [cotangent lifts and translations](https://www.math.toronto.edu/mein/teaching/LectureNotes/symplectic.pdf). The determination of the missing response uses the prescribed IF-6 kick and the zero-input condition. Removing pairing preservation admits the old one-way map. Removing the zero-input condition permits an additional source-only gradient. No physical conservation postulate is implied by the bare EMK algebra.

## 2. Reversal, splitting and exchange

If $K_G$ adds $G$ to momentum and $\widetilde T$ applies $T$ to both records, then (1) is $K_G\widetilde T K_{-G}$. Consecutive contacts without drift telescope. Replacing $T$ by $T^\top$ inverts a contact. Intermediate marked lines must exist if the operation is actually split.

Let $\mathcal J$ act by $R$ on each plane. For IF-2 quarter-turn gates, $T$ commutes with $\mathcal J$. A simultaneous rotation leaves $\Phi$ fixed, so $G(q)^\top\mathcal J q=0$. It follows that

$$
p'^\top\mathcal J q'=p^\top\mathcal J q .
$$

The two source contributions can each change. Their changes must be opposite. This scalar is angular momentum of the internal records in the specified pairing. There is no calibrated space or time in the proof.

For backreaction to affect a **later line**, allow a drift
$q_{\rm next}=q'+\mathrm{diag}(\mu I_6,hI_2)p'$ with the new momentum retained. It preserves the pairing by symmetry of the drift matrix, and preserves the same scalar angular momentum. Subtract this drift before inverting (1). The mobilities $\mu,h$ are inputs. Setting $\mu=0$ gives the unchanged IF-6 orbit on $x$. The response in $\pi$ is then stored but cannot move the next source line.

## 3. A crossed observation with no free sign fit

Use the alternating $F_+$, $x=((1,0),0,0)$, zero momenta, $\lambda=1/2$ and unit mobilities. Both trials give the same immediate line change $K\to X$. Vary only the second input.

| Second input | Impulse on first slot of $x$ | Impulse on $z$ | First slot after drift | Its next $L_{11}$ |
|---|---|---|---|---:|
| $(1,0)$ | $(-1,1)$ | $(1,-1)/2$ | $(-3,5)/4$ | $-8/17$ |
| $(0,1)$ | $(1,-1)$ | $(-1,-1)/2$ | $(5,-3)/4$ | $8/17$ |

The first row transfers $+1/2$ and $-1/2$ of the angular record to the two sources. Suppressing the recoil gives $L_{11}=0$ in both trials. The two reciprocal predictions remain distinguishable for independent absolute error strictly below $8/17$ on this scalar. This tests a return effect with the initial first source and schedule fixed.

A sign ambiguity still exists. Replacing $(z,k)$ by $(Rz,Rk)$ and $\lambda$ by $-\lambda$ rotates the second trajectory while leaving the first exactly unchanged. Indeed $\Phi_{-\lambda}(x,Rz)=\Phi_\lambda(x,z)-\lambda\|z\|^2$, and the last term cancels in the contact difference. An unmarked second preparation cannot identify the sign even through recoil. [IF-8](GAIN.md) gives a marked test.

## 4. Boundary of this model

The contact preserves the pairing and angular record. It need not preserve a sum of squared momenta. Both lines must stay resolved for another use. The two sources have different types here because we kept the old linear readout. [IF-10](RECIPROCAL.md) asks whether the very same readout can be required in both directions, and derives a different, regular symmetric law. Compare [H249](../native-cut-passenger-backreaction/THEOREM.md), which studies a quantum interrogation of two cuts, and [CID-D2](../native-cut-transport-feedback/THEOREM.md), which supplies a continuous action for a moving cut and its transporter.
