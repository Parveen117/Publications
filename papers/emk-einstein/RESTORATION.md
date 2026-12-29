# RC-1 · Curvature and the restoring sign from two primitive relations

[Guide](ORIGIN.md) · [Retained memory](MEMORY.md) · [Networks](NETWORK.md) · [Inversion](INVERSION.md) · [Exact replay](restoration.py)

**Question.** Can there be a nonzero response before anyone selects a measured component? Yes, as an invariant of two available comparison routes. Does this imply that their mismatch will die away? No. The answer depends on what the next comparison retains. We separate these claims without using coordinates of spacetime, a physical clock, an action, a force or a gravitational field equation.

## 1. Start with the roles

On the two-role signed ledger of the [constructive EMK foundation, C4–C8](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/emk-topology-foundation/README.md) write $K$ for parity and $X$ for exchange. These are respectively $H,K$ in that source. Set $R=XK$. Then in the [EMK-1 convention](../emk-ugd-algebra/README.md),

$$
K=\mathrm{diag}(1,-1),\quad R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\quad X=RK,\quad K^2=I,\quad R^2=-I,\quad RK=-KR .
$$

We use the real linear completion of these records. There is already a distinction between roles. We have not chosen an observed component, event space, probability distribution or physical orientation.

**Why a positive size is available.** Ask for a symmetric bilinear comparison that treats both primitive moves as changes of labels, with positive size for a single role. Invariance under $K$ removes the off-diagonal entry. Invariance under $R$ equates the diagonal entries. Hence the pairing is $cI$ with $c>0$. Only its unit is free. Alternatively the eight signed words form a finite group, so averaging any positive pairing over them produces this pairing up to scale. On the algebra of records, independent left and right invariance similarly fixes $\langle A,B\rangle=\mathrm{tr}(A^\dagger B)/2$ up to scale. Conjugations by $K,R$ distinguish the four basis words $I,K,R,X$ by their two sign characters, so all cross terms vanish. Left multiplication equates their lengths.

This derives uniqueness under a comparison requirement. The existence of two roles, signed composition and use of a positive size are premises. The pairing is internal. The unrestricted algebra also contains stretches, projections and shears.

## 2. A difference before selecting a detector

Take two admitted isometric isomorphisms $U,V$ from the same source to the same target, each a composition of comparisons. Set

$$
\Omega=U-V,\qquad W=V^\dagger U,\qquad
\boxed{D=\Omega^\dagger\Omega=(I-W)^\dagger(I-W)=2I-W-W^{-1}.} \tag{1}
$$

Here $W$ compares the two routes by closing one with the reverse of the other. $\Omega$ is their signed defect. The native curvature being tested is failure of order or route independence. For $U=AB,V=BA$ it is precisely the commutator. No derivative, physical area or spacetime tensor enters. A loop round a hole could also detect global holonomy. Distinguishing local curvature from topology would require more data.

For independent orthogonal changes $U\mapsto G^\dagger U F$, $V\mapsto G^\dagger V F$, both $W,D$ conjugate by $F$. Thus the spectrum, normalized trace and nullity of $D$ are available without choosing an axis. Swapping routes inverts $W$ and leaves $D$ unchanged. For every input $v$,

$$
0\le v^\dagger Dv=\|Uv-Vv\|^2\le4\|v\|^2,\qquad
\ker D=\{v:Uv=Vv\}.
$$

These are finite identities. For the actual primitive pair $U=XK=R$, $V=KX=-R$, one gets $W=-I$, $\Omega=2R$, $D=4I$. The even observation $\Phi_K(A)=(A+KAK)/2$ gives $\Phi_K(\Omega)=0$, while $\Phi_K(D)=4I$. This is the [R28.1](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_CUT_CURVATURE_PROPAGATION_R28.md) phenomenon in this convention. A detector acting only by conjugation of a density matrix also misses the central sign $-I$. Which operation is retained matters.

**What the even response forgets.** Put $A=(W-W^\dagger)/2$. Then $W=I-D/2+A$, $A^\dagger=-A$, $AD=DA$ and $A^\dagger A=D(I-D/4)$. Conversely these identities with $0\le D\le4I$ give an orthogonal $W$ by multiplication. On an eigenspace with $0<d<4$, the remaining choice is an orthogonal square root of $-I$ times $\sqrt{d(1-d/4)}$. Such a real eigenspace must be even dimensional. At $d=0,4$ there is no skew freedom. Thus even a complete $D$ need not recover order. [RC-4](INVERSION.md) resolves orientation by composing words.

## 3. What is forced by repetition?

Use the same closed comparison repeatedly, $v_j=W^j v$. The integer $j$ counts repetitions. The source fixes both initial entries. Then

$$
\boxed{v_{j+1}-2v_j+v_{j-1}=-D v_j,\quad
\langle v_j,v_{j+1}-2v_j+v_{j-1}\rangle=-\|\Omega v_j\|^2.} \tag{2}
$$

The proof is multiplication of (1) by $v_j$. The same nonnegative operator measures order failure and the component opposing the present displacement in the centered return. This is the precise **restoring sign** in this note. The recurrence is the [R35 identity](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md) and [RTR-1 §2](../native-translation-rest-separation/REST_TURN.md) applied to a matched closed comparison. [R30.2](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_DIRECTIONAL_LOOP_INTERACTION_R30.md) already connects directional order and a quadratic loop defect.

**Crucial distinction.** $W^\dagger D W=D$. Consequently $\|\Omega v_j\|$ is constant, even when (2) is strictly negative in projection. Two repeats of $-I$ return exactly to identity. Arbitrary initial pairs in the second-order recurrence can add spurious solutions, including linear drift on $D=0$. Changing the return from one word to the next also breaks (2). A single signed bend does not establish dissipation, attraction between the two sources, or a time arrow.

**Obstruction even with adaptive word choice.** Keep the original test $U=XK,V=KX$ fixed. Allow any primitive word $g_j$ to be selected using the entire past and set $v_{j+1}=g_jv_j$. Each word preserves the pairing and $D=4I$. Hence $\|\Omega v_{j+1}\|^2=4\|v_j\|^2=\|\Omega v_j\|^2$ at every use. This proof does not need reversibility of the selection policy. More generally, on a finite set of complete records a bijective update permutes the set. Any real cost nonincreasing under this update is constant on each cycle. A strictly improving step in such a model calls for an additional resource or a different choice of records.

## 4. A finite test of the premise

Take an invertible proposed return $W$ of dimension $n$ in the fixed positive pairing. Write $L=2I-W-W^{-1}$ and $D_\pm=(I-W^{\pm1})^\dagger(I-W^{\pm1})$. Now allow general invertible returns. Test the aggregate

$$
g=\mathrm{tr}(D_++D_--L-L^\dagger)
=\|W-(W^{-1})^\dagger\|_F^2
=\sum_{i=1}^n(\sigma_i-\sigma_i^{-1})^2 .
$$

In an orthonormal frame expand the first trace. The linear terms cancel, leaving $\|W\|_F^2+\|W^{-1}\|_F^2-2n$. Singular value decomposition proves the rest. Thus $g=0$ is **necessary and sufficient** for isometry of this return. This test uses an orthonormal census of forward and reverse squared differences and centered responses. It can detect failure without supplying the entries of $W$. The componentwise gap can be negative, for example on the first axis for the involution with off-diagonal entries $2,1/2$. A one-sided equality alone also fails, as $W=(I+R)/2$ shows.

If $g\le\epsilon$, the polar orthogonal factor $O$ satisfies $\|W-O\|_F\le\sqrt\epsilon$ since $|\sigma-1|\le|\sigma-\sigma^{-1}|$. With scalar error $\eta$ on each of the three per-axis readings $v^\dagger D_+v,v^\dagger D_-v,v^\dagger Lv$, use $g\le\widehat g+4n\eta$. An upper bound below zero indicates inconsistent inputs. The test certifies a return, not each leg. To use the route equality in (1), the target pairing must also be matched by $V$.

**Determinant-channel formula.** In EMK-1 let $W=aI+bK+cR+dX$, $Q=a^2+c^2$, $P=b^2+d^2$, $\Delta=Q-P\ne0$. The Frobenius norms give

$$
g=2[(Q+P)(1+\Delta^{-2})-2]
=2\left[\frac{(|\Delta|-1)^2}{|\Delta|}+2\min(P,Q)(1+\Delta^{-2})\right].
$$

In particular at $\Delta=1$ the gap is $8P$, and at $\Delta=-1$ it is $8Q$. Determinant one alone allows the opposite sign. Let $B=\mathrm{diag}(2,1/2)$. The loop $BXB^{-1}X=B^2$ has $L=-9I/4$. Even zero centered response at every repetition can hide growth. Take $N=(R+K)/2$, $N^2=0$, $W=I+N$. Then $W^j=I+jN$ and $W^j+W^{-j}=2I$. Both controls use the same underlying real algebra.

## 5. What extra choice produces actual restoration?

Suppose a continuation stores **one** pooled vector from two equally treated proposals $p,q$. Require invariance under swapping them and covariance under common changes $x\mapsto b-x$. With $b=p+q$ the change exchanges the two inputs. Thus the unique pooled vector is $(p+q)/2$. This is an affine comparison convention, stronger than linear frame covariance. For instance the symmetric rule $(p+q)(1+\|p-q\|^2)/2$ respects orthogonal frames and unanimity but violates that convention.

Take $p=Uv$, $q=Vv$, re-express the output at the source via $V^\dagger$ and feed only this vector into the next comparison. Then

$$
M=(I+W)/2,\quad M^\dagger M=I-D/4,\quad
\boxed{\|\Omega Mv\|^2=\|\Omega v\|^2-\tfrac14\|Dv\|^2.} \tag{3}
$$

The proof uses commutation with $D$. On an eigenvalue $d$ of $D$ the squared size contracts by $1-d/4$. The component in $\ker D$ is fixed. For finite dimension, iteration converges to the orthogonal projection onto $\ker D$. With the other return convention $M^\dagger$ gives the same contraction. Repeating the pool is an explicit loss of access to the complementary record. This statement acts on the probe record, **not** on the maps $U,V$ themselves. In particular complete suppression of a probe does not heal noncommuting maps.

For a tunable example choose $A=cK+sX$, $c^2+s^2=1$, $U=AK$, $V=KA$. This linear combination is additional to the eight primitive words. Then $\Omega=2sR$, $W=(c^2-s^2)I+2csR$ and $D=4s^2 I$, the [H247](../native-cut-potential-and-inertia/THEOREM.md) discrepancy. At $(c,s)=(3/5,4/5)$ the even signed reading vanishes, $D=64I/25$ and $M^\dagger M=9I/25$. Full coherent repetition preserves the discrepancy. Pooling after each use retains $9/25$ of the preceding squared size. The arithmetic mean of the two raw proposals is $cv$, generally nonzero. The zero concerns $\Phi_K(\Omega)$.

[RC-2](MEMORY.md) tests whether a physically reversible record can imitate that suppression. [RC-3](NETWORK.md) addresses genuine agreement of several local records at a fixed nonzero boundary. Neither mechanism is selected by role parity and exchange alone.
