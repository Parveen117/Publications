# IF-12 · From the actual mutual kick to a measurable link

[Guide](COLLECTIVE.md) · [IF-10 source law](RECIPROCAL.md) · [Exact projection](contacts.py)

Fix two terminal records and the sign conventions. Compare two preparations of the same IF-10 contact, one with a transverse marker and one without it. Which part of the measured change survives subtracting the second preparation? Can the same operation supply a source whose value is independent of the terminal separation?

## 1. What the autonomous rule alone does

Use $q=(a,b,c)$, $u=a-b$, $v=c-b$, $D=\det[u,v]$, $\phi=D^2/2$, $G=\nabla\phi$. For the four-visit block $F$, [IF-10](RECIPROCAL.md) gives
$q^*=Fq$ and $p^*=Fp+G(Fq)-FG(q)$, followed by $q'=q^*+h p^*$. This calculation uses only internal coordinates. The sign of a change in the spread of the three records is a first necessary check before interpreting anything as attraction.

With $p=0$ the sum of the three records is unchanged through drift. Thus the change in squared norm is also the change of squared size about their common mean. With $k=G(Fq)-FG(q)$,

$$
\|q'\|^2-\|q\|^2=2h(Fq)^\top k+h^2\|k\|^2 .
$$

For the same $F_+$, $h=1/2$ and zero initial momentum, the triples $((1,1),0,(1,0))$ and $((1,0),0,0)$ give $-3/8$ and $45/512$ respectively. Both admit an AB start by the IF-7 score. Thus the native rule admits contraction and expansion. The internal spread is neither a distance between macroscopic bodies nor proof of an attractive field.

## 2. Exact two-terminal response

Use $R$ for the marked quarter turn. Write $\sigma=+1$ for the AB start and $-1$ for BC. Write $\eta=+1$ for the original quarter turn and $-1$ for its inverse on each visit, keeping the visit order fixed. The latter block is obtained by conjugating all three planes with $K$. Each of these four contact types is calibrated and held fixed across its controls. This experiment does not let IF-11 change the schedule between the controls.

Choose an internal orthonormal pair $e_1,e_2=Re_1$. At the terminals set

$$
a=t e_1+y_i e_2,\quad b=y_i e_2,\quad c=y_j e_2,\qquad z=y_j-y_i.
$$

The scalar $z$ is a **signal difference**, not the separation to be predicted. Pull the outgoing impulse back to the original common frame and measure its component at $j$,

$$
P(t,z)= e_2^\top (F^\top p^*-p)_c
=\partial_z\left[\frac{D(Fq)^2-t^2z^2}{2}\right].
$$

The last equality follows by the chain rule. The two slots at $i$ together receive $-P$, by common-translation invariance. This is a matched-frame reading. Physically running the exact inverse contact would erase the impulse.

From the two IF-1 pair gates, multiplication gives

$$
16D(Fq)=\begin{cases}
-\eta(3t^2+2\eta tz+6z^2)&\sigma=+1,\\
\eta(6t^2-2\eta tz+3z^2)&\sigma=-1.
\end{cases}
$$

In particular the odd part under $z\mapsto-z$ is

$$
O(t,z)=\tfrac12(P(t,z)-P(t,-z))
=-\kappa t^2z+b_\sigma z^3,\qquad
\boxed{\kappa=27/32,\quad b_+=9/32,\quad b_-=9/128.}
$$

The cubic part is independent of the marker. Subtracting the zero-marker control gives exactly

$$
\boxed{O(t,z)-O(0,z)=-\kappa t^2 z.}
$$

This calculation fixes the response coefficient in the IF-10 normalization. No spatial power or graph has entered. The four signed readings, or an implementation of the same arithmetic, matter. Even the odd response with $t=1$ alone retains a cubic correction. [IF-16](FRONT.md) calculates the error made by ignoring it.

## 3. Isolating the source

At fixed $z$ take $H(d)=P(d,z)-P(-d,z)$. The cubic coefficient of $P$ in $t$ gives a second exact reading,

$$
\boxed{\frac{H(2d)-2H(d)}{12}
=\eta\,s_\sigma Q_0d^3,\qquad
Q_0=3/128,\quad s_+=1,\quad s_-=-2.}
$$

Indeed $H$ contains only linear and cubic terms in $d$, and the linear one cancels. This provides a constant signed impulse at $j$ with opposite impulse at a reference terminal. Changing the mark can reverse the sign. Four identical unit emitters give four times the source, while doubling the marker amplitude gives eight times the source.

## 4. What is added to close a collective model?

Use many calibrated copies with scalar terminals shared at vertices. Sum terminal impulses with positive weights. Feed the resulting momentum into one common drift per marked step. Use the matched difference of §2 for the link law and inject the independent signed output of §3 against a held reference for the source. The latter has zero derivative in $z$, so it creates no additional signal link. For a link weight $w_{ij}$ and $t=1$ this yields the opposing increments $\kappa w_{ij}(y_j-y_i)$ at $i$ and $\kappa w_{ij}(y_i-y_j)$ at $j$. Equivalently its native scalar cost is $\kappa w_{ij}(y_j-y_i)^2/2$.

This is a proposed continuation using parallel comparisons, signed reduction, common terminal identification and repeated driving. Those are design inputs. In particular these are not unobserved trajectories of a population of free IF-11 triples. The source and link coefficients are consequences of the existing impulse under these preparations. [U36–38](../uncut-cut-measurement/SOURCE_RESPONSE_AND_GRAVITY_TESTS.md) supplied a quadratic source cost and showed how its field depends on capacity. Here the terminal experiment constructs one such cost and gives an explicit competing nonlinear measurement from the very same block.
