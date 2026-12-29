# EFE-3 · What can a clock-free record recover?

The full first-order transport law on a smooth patch recovers covariant differentiation. A finite grid can hide curvature even when every recorded transport agrees. In one EMK sector we can say exactly how many levels suffice once the function class and winding data are specified.

## 1. The finite calculus and its gravitational realization

Use [Recognition-Seam Calculus §§2–7](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9e6d0796297130aa14a4ef7ee2debbdc51c35c8d/theorum/24_clock_free_recognition_seam_cut_calculus.md). On each arrow $\gamma:x\to y$ the event lift $Z$ intertwines transports $Z_y A_\gamma=U_\gamma Z_x$. Cut projectors satisfy $P+Q=I$, $PQ=0$. Two exact differences are

$$
\nabla_\gamma P=P_yU_\gamma-U_\gamma P_x,\qquad
\Delta_\gamma H=A_\gamma^\top H_y A_\gamma-H_x.
$$

Here the carriers are real. Neither expression needs a clock. With $R_\gamma=P_yU_\gamma P_x$, $J_\gamma=P_yU_\gamma Q_x$, $C_\gamma=Q_yU_\gamma P_x$, insertion of $P_y+Q_y$ gives
$R_{\delta\gamma}=R_\delta R_\gamma+J_\delta C_\gamma$.

**Declared realization.** Let the source be the tangent space. Take $Z=e$ an invertible coframe into a four-component real event space. Use Euclidean orthogonal projectors $P=\mathrm{diag}(0,1,1,1)$ and $Q=I-P$. The signed cut form of §6 gives

$$
g=e^\top(P-Q)e,\qquad
A_\gamma=e_y^{-1}U_\gamma e_x.
$$

This split supplies Lorentz signature by choice. It is a frame-dependent realization of the abstract cut, distinct from the spatial reflection defining the EMK seam. The full signed form is invariant under internal Lorentz transformations. The separate positive forms generally depend on the frame. For $U_\gamma^\top(P-Q)U_\gamma=P-Q$ one has $\Delta_\gamma g=0$. Conversely, zero metric difference for the induced invertible transports implies that same Lorentz condition. Torsion freedom requires a separate check.

For a boost with time-space block $\frac14\left(\begin{smallmatrix}5&3\\3&5\end{smallmatrix}\right)$ followed by its inverse, the spatial return on that axis is $25/16-9/16=1$. Dropping the intermediate complementary channel gives $25/16$. This is frame mixing within ordinary relativity. It supplies no additional physical stress.

## 2. Reversible differential and curvature on a smooth patch

Add commuting coordinate directions and a smooth family of first-order arrows linear in the signed displacement. Work in the real jet algebra $h^2=k^2=0$ with $hk$ retained. The letters are formal increments. Smooth first-order data at every point are extra information beyond a finite list of arrows.

Write $U_i(x,h)=I-hB_i(x)$ and $A_i(x,h)=I-h\Gamma_i(x)$. Pulling a section back from the next event gives the exact coefficient

$$
[h]\big(U_i^{-1}f(x+h e_i)-f(x)\big)=\partial_i f+B_i f,
$$

where $e_i$ here denotes a coordinate direction. Likewise $[h]\nabla_\gamma P=\partial_iP+[B_i,P]$ and $[h]\Delta_\gamma H=\partial_iH-\Gamma_i^\top H-H\Gamma_i$. The first-order intertwiner gives

$$
\Gamma_i=e^{-1}(\partial_i e+B_i e),\qquad
B_i=e\Gamma_i e^{-1}-(\partial_i e)e^{-1}.
$$

Thus in a fixed frame the first jets and connection determine each other. The coefficient $-[h]U_i$ recovers $B_i$. Reconstructing finite parallel transports further requires the parallel transport equation along the paths. The metric condition gives $\nabla g=0$ at first order. If $\partial_i e_j+B_i e_j=\partial_j e_i+B_j e_i$ for coframe columns $e_j$, then torsion vanishes and $\Gamma$ is Levi-Civita.

Let $U_{ij}$ mean first $i$ by $h$, then $j$ by $k$, and let $U_{ji}$ reverse that order. The second arrow evaluates at the displaced point. Multiplying gives

$$
U_{ji}^{-1} U_{ij}=I-hk F_{ij},\qquad
F_{ij}=\partial_i B_j-\partial_j B_i+[B_i,B_j].
$$

Indeed the two mixed coefficients are $B_jB_i-\partial_i B_j$ and $B_iB_j-\partial_j B_i$. Reversing the loop flips the sign. Conjugating by the coframe yields $R_{ij}=e^{-1}F_{ij}e$ on tangent vectors. This is the invertible case of [R10.2, connection descent](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/27bd4a3ea14b915f7ca283bdc90647232c9b226b/02-relational-response/NATIVE_CURVATURE_DESCENT_R10.md). Here $B_i$ is in the vector representation. Here $F$ denotes vector curvature, obtained by projecting the spin curvature of [EFE-1](TRANSLATION.md) with the trace of its commutator. In the Clifford representation the connection action on a vector is the commutator with the spin connection.

The mixed coefficient uses area. See [MR-07, including the scaling correction](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9e6d0796297130aa14a4ef7ee2debbdc51c35c8d/theorum/morphic_recognition/07_holonomy_area_scaling.md) and [Yang on classical holonomy](https://math.nyu.edu/~yangd/papers/holonomy.pdf). No repeated-loop continuum limit follows from a single finite matrix. A zero metric difference can coexist with nonzero curvature.

## 3. A sharp finite recovery threshold at the seam

Use the [EMK-G1 reflection metric](https://github.com/Parveen117/Publications/blob/decba766cc50be5dad6ca5bc790c6ae215611dc9/papers/emk-recognition-geometry/README.md) in the declared product

$$
ds^2=-dt^2+dz^2+A(v)^2du^2+dv^2,\quad A(0)=1,\quad A>0,\quad A(-v)=A(v).
$$

The torsion-free connection in the oriented pair $(A\,du,dv)$ has $\omega^u{}_v=A'(v)\,du$. The curvature is $K=-A''/A$. The product Ricci tensor vanishes in the flat pair and equals $K$ times the metric in the seam pair. Hence $G_{\mu\nu}=\mathrm{diag}(K,-K,0,0)$ in the stated order.

For an edge of known coordinate length $L>0$ along $u$, the oriented vector transport angle is $L A'(v)$ modulo $2\pi$ in this frame. Assume a lifted angle is available through a retained winding number or a justified branch bound. Then calibrated lengths and angles give $A(v_j)$ and $A'(v_j)$ at distinct positive levels $v_1,\ldots,v_n$. Vertical transports in this frame are identity.

**Theorem.** Choose $p=1$ for the warp or $p=2$ for the EMK squared warp. Write $A(v)^p=B(v^2)$ for a real polynomial $B$ of degree at most $d$. Under these measurement assumptions $K(0)$ is determined for every admitted warp if and only if $d\le 2n$. This also decides the entire Einstein tensor at the seam for this product geometry.

**Forward and reverse maps.** Let $x_j=v_j^2$, $b_j=A(v_j)^p$, $m_j=p A(v_j)^{p-1}A'(v_j)$. Then $B(x_j)=b_j$ and $B'(x_j)=m_j/(2v_j)$. Define

$$
\ell_j(x)=\prod_{i\ne j}\frac{x-x_i}{x_j-x_i},\qquad
a_j=-4\ell_j(0)^2\frac{1+x_j\ell'_j(x_j)}{x_j},\qquad
c_j=\ell_j(0)^2/v_j .
$$

The exact inverse for the desired quantity is

$$
\boxed{K(0)=\frac1p\sum_j \left[a_j(b_j-1)+c_j m_j\right].}
$$

To prove it, apply Hermite interpolation to $D=(B-1)/x$, of degree at most $2n-1$. Its interpolant is

$$
D(x)=\sum_j \ell_j(x)^2
\left[(1-2(x-x_j)\ell_j'(x_j))D(x_j)+(x-x_j)D'(x_j)\right].
$$

The right side matches the value and derivative at every node, so the difference has $2n$ zeros with multiplicity and vanishes. Evaluate at zero, using $D(x_j)=(b_j-1)/x_j$ and $x_jD'(x_j)=m_j/(2v_j)-D(x_j)$. Since $K(0)=-2D(0)/p$, this yields the displayed weights. The whole warp follows by $A(v)=(1+v^2 D(v^2))^{1/p}$ on the positive branch.

**Converse.** At degree $2n+1$, take

$$
B_c(x)=1+c\,x\prod_j(1-x/x_j)^2 .
$$

All sampled values equal one and all sampled slopes vanish, including the seam slope. Every recorded edge transport on the corresponding rectangular grid agrees with the flat case. Yet $K(0)=-2c/p$. Both signs are possible for sufficiently small $|c|$ on a compact observation interval. These are different metric records between levels. Imposing an independently fixed stress tensor can further restrict the family.

**Why winding matters.** Even at $n=1,d=2,p=1$, take $v_1=1$ and $L=2\pi$. The flat warp and $A(v)=1+v^2(v^2-1)/2$ have identical sampled lengths at zero and one. Their vector rotations at one differ by a full turn, giving identical rotation matrices. Their seam curvatures are zero and one. The lifted angle separates them.

**Finite errors.** With fixed levels, a fixed branch and errors bounded by $\epsilon_j,\eta_j$ on the transformed $(b_j,m_j)$, the absolute error is bounded by $\sum_j(|a_j|\epsilon_j+|c_j|\eta_j)/p$. This is the exact operator bound for an unrestricted box of transformed input errors by simultaneous sign choice. A positivity restriction or correlations can tighten it. A branch slip invalidates the quoted local angle bound.

[Exact replay](calculus.py) exercises the signed return, transition rule, mixed jets, both polynomial representations, nonidentifiability, box extrema and winding example. The threshold concerns this specified measurement class. It makes no claim that finite EMK records alone select four-dimensional dynamics.
