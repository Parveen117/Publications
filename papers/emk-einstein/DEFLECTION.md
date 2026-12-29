# IF-4 · Can a mismatch steer the next comparison like a tidal field?

[Interaction studies](FEEDBACK.md) · [RC-3 network response](NETWORK.md) · [Exact checks](deflection.py)

**Result.** A chain of balanced comparisons gives a reversible law for the next increment. With passive loops alone, separations that have started growing cannot refocus. For the primitive EMK words we characterize exactly which two-mode response matrices are possible. Comparing a transfer with an independently reversible reference then admits a signed response, including both focusing and stretching. The two protocols have different physical requirements.

## 1. A boundary problem that gives a transfer law

Mark a chain of sites $0,\ldots,n$. Each link transports by an isometry $T_j$ from $j$ to $j+1$ with weight $w_j>0$. A finite network of the type in RC-3 can be attached to each interior site, meeting the chain only at that site. Distinct attachments share no other sites. The vector $x_j$ is the record at site $j$. No clock or external coordinates have been supplied.

Require balance under the positive quadratic comparison of RC-3. At fixed $x_j$, eliminating the internal records of the attachment leaves a mismatch $x_j^\top S_jx_j$, where $S_j$ is symmetric positive semidefinite. It sums squared first-return defects with positive weights. The empty attachment gives zero. The remaining mismatch is

$$
\mathcal E=\sum_{j=0}^{n-1} w_j\|x_{j+1}-T_jx_j\|^2+
\sum_{j=1}^{n-1}x_j^\top S_j x_j .
$$

There is a unique minimizer with both ends fixed. A difference with zero ends and zero quadratic cost must transport zero throughout. At an interior site put both signed increments in its own frame,

$$
p_j^-=w_{j-1}(x_j-T_{j-1}x_{j-1}),\qquad
p_j^+=w_j(T_j^\top x_{j+1}-x_j).
$$

Half the derivative of $\mathcal E$ there is $p_j^- -p_j^+ + S_jx_j$. Thus

$$
\boxed{p_j^+=p_j^-+S_jx_j,\qquad
x_{j+1}=T_j(x_j+p_j^+/w_j),\qquad p_{j+1}^-=T_jp_j^+.}
$$

Changing an attached comparison while holding the incident pair fixed changes the outgoing increment by $(S_j'-S_j)x_j$. An attachment with a new loop of product $W$ and edge weights $a_e$, disjoint except for its root, adds exactly $(I-W)^\top(I-W)/\sum_e a_e^{-1}$ to $S_j$ by RC-3. A completed turn with $W=I$ adds zero in this readout, irrespective of lifted memory.

With $x_0,x_1$ given, the same equations propagate forward. This is an initial-value use of a balance condition. The primitives alone supply neither this condition nor a rule selecting the chain. The **plus sign** is required by the positive cost of the attachment. The negative sign of [RC-1](RESTORATION.md) describes repeated application of a fixed isometry, a different operation.

Transport all records back along the chain so the links are identity and the $S_j$ are conjugated accordingly. For $h=1/w_j$ the step on $(x_j,p_j^-)$ becomes

$$
A_h(S)=
\begin{pmatrix}I&hI\\0&I\end{pmatrix}
\begin{pmatrix}I&0\\S&I\end{pmatrix}.
$$

Both factors preserve the alternating form $x^\top q-p^\top y$ on pairs $(x,p),(y,q)$ because $S$ is symmetric. To invert, undo the drift first and then subtract $Sx$. Reversing the original chain exchanges $p_j^-$ with $-p_j^+$ and preserves balance. The transfer retains the incoming information in the pair.

## 2. Which paths are excluded?

Take two solutions on the same chain in transported frames, with difference $z_j$ and size $r_j=\|z_j\|$. When $r_j>0$, project the difference equation on $z_j/r_j$. Cauchy–Schwarz at the neighboring records gives

$$
\boxed{ w_j(r_{j+1}-r_j)\ \ge\
 w_{j-1}(r_j-r_{j-1})+\frac{z_j^\top S_j z_j}{r_j}. }
$$

At $r_j=0$ the inequality without the last term is automatic. Once the separation is positive and nondecreasing it cannot shrink later. Initially converging paths are allowed. In particular, for paths issuing from one record with $z_0=0$ and outgoing difference $p=w_0z_1$,

$$
r_n\ge \|p\|\sum_{j=0}^{n-1} w_j^{-1}.
$$

This is sharp. For $p\ne0$, equality requires every $S_jp=0$ in the common frame. Indeed every intermediate slope must remain equal, so the positive terms vanish. Starting from $z_1=p/w_0$, positive semidefiniteness and the recurrence give the claim by induction. Conversely those kernel conditions give the free solution. Changing the loop axes at every step does not evade the bound.

**A probe test.** Constrain the records to one transported unit direction $v$ and vary only $x_j=q_jv$. The scalar feedback coefficient is $v^\top S_j v$. It is the same for every direction precisely when $S_j=s_j I$ by polarization. Without the constraint an initially collinear input can also acquire a transverse component. The test varies an internal direction. It is a conditional test of universality if that direction labels probe preparation. It is a directional response measurement if it labels separation. These interpretations must be distinguished.

## 3. Exact reachability in a primitive frame

Take the two-role real representation $K=\mathrm{diag}(1,-1)$, exchange $X$ and $R=XK$. Allow arbitrary positive weights and only products of these primitive moves on all links, in a common marked convention. Then the set of attainable local responses, including zero, is exactly

$$
\boxed{ S=sI+bK+dX,\qquad s\ge |b|+|d|. }
$$

The eight words give the squared defects $0,4I,2I,2(I\pm K),2(I\pm X)$. The cone is closed under sums, nonnegative scaling and limits. Necessity follows from the first-return formula in RC-3. For sufficiency, use three possible contributions

$$
|b|(I+\mathrm{sign}(b)K),\quad |d|(I+\mathrm{sign}(d)X),\quad (s-|b|-|d|)I .
$$

Omit zero terms. A triangle with product $-\mathrm{sign}(b)K$, $-\mathrm{sign}(d)X$ or $R$ and every edge weight $3c/2$ realizes its corresponding term with coefficient $c$. Use separate triangles at the same root. Continuous rotations of the primitive axes relative to each other would enlarge this set. For example $I+(3K+4X)/5$ is positive semidefinite yet unattainable in the specified primitive frame.

**Noise test.** If $s,b,d$ each have absolute report error at most $\epsilon$, compatibility with this cone is equivalent to

$$
\widehat s+\epsilon\ \ge\
(|\widehat b|-\epsilon)_+ + (|\widehat d|-\epsilon)_+ .
$$

Choose the largest allowed $s$ and the allowed $b,d$ closest to zero. This is an exact box test for these three coefficients, with $u_+=\max(u,0)$.

## 4. A signed comparison and a sharp reference budget

For unit weights the raw law gives $x_{j+1}-2x_j+x_{j-1}=S_jx_j$. A nonzero symmetric trace-free response on the two modes has eigenvalues of opposite sign. No passive attachment can realize it directly, even if arbitrary isometries are allowed.

Now assume access to an **inverse reference transfer** and a free drift. Compare the active chain with a reference of the same step size and response $sI$. The ordered operation is

$$
A_h(0)\,A_h(sI)^{-1}A_h(S)=A_h(S-sI).
$$

This physical prescription, if available, cancels the common drift before restoring one free drift. Merely subtracting two final readings does not implement this continuation. A scalar reference is the only symmetric matrix preserving all primitive relabelings, since it must commute with both $K$ and $X$. To generate any prescribed trace-free symmetric $H=bK+dX$, the active response must be $S=sI+H$. The **minimum feasible reference** is therefore $s=|b|+|d|$ within this protocol. No passive insertion into the original chain provides the inverse step automatically.

**Example.** Choose $H=(3K+4X)/5$. The primitive budget is $7/5$. Two active triangles with products $-K,-X$ have respective edge weights $9/10,6/5$. A reference triangle with product $R$ has edge weight $21/10$. The calibrated signed step has $H^2=I$. For $z_0=0,z_1=v$ and two unit steps,

| Initial direction $v$ | $Hv$ | $z_2$ | $z_3$ |
|---|---:|---:|---:|
| $(1,-2)^\top$ | $-v$ | $v$ | $0$ |
| $(2,1)^\top$ | $v$ | $3v$ | $8v$ |

Thus two records reunite in one direction and spread in the other. At reunion the increments still distinguish the two records. There is no loss of reversibility of the pair.

## 5. What this says about gravity

In a separate spacetime model, the [Jacobi equation](https://arxiv.org/pdf/gr-qc/9712019) compares neighboring freely falling probes. In a parallel orthonormal frame the trace of the full timelike tidal acceleration map is $-\mathrm{Ric}(U,U)$, by contraction of the curvature tensor. It vanishes in a Ricci-flat vacuum. One possible two-mode test is a pair with opposite eigenvalues and a third, decoupled zero direction. A general two-dimensional restriction of a three-dimensional trace-free map need not itself have zero trace.

The positive chain fails this particular nonzero signed test under direct identification of its second difference with the tidal map. The reference protocol passes the algebraic test, with its direction and scale supplied. Neither constructs a spacetime metric, a clock calibration, a gravitational source law or an observed trajectory. A field varying with the probe, a different history-dependent rule or a different relation between finite steps and acceleration lies outside the obstruction. [The seam and clock tests](PATHS.md) address free fall after a metric is given.

