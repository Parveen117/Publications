# H258 · What survives a complete turn?

[Four-page derivation](return.pdf) · [LaTeX](return.tex) · [Source comparison](SOURCE_MAP.md) · [Start with the relation](../../QUANTUM_GRAVITY_DIRECTION.md)

A channel can make a full turn or stay at the same angle. Its endpoint
reads $+1$ in both cases. Can the next operation tell the difference?

**Yes, in this H254 family.** Prepare the same initial transverse geometry,
its first two area derivatives and the same two strengths. Allow the field
phase to wind along a marked circle. At area $r=4$ apply the same
[H255 difference probe](../native-transported-relation-spin/THEOREM.md)
in both preparations. Start it at $(1,0)$ and take one forward step
of $1/64$ in the fixed $u$ label. Read the magnitude of its second component.

| Prepared winding | Scalar return | Finite response |
| --- | --- | --- |
| Zero | $+1$ | Below $1/320$ |
| One turn, either direction | $+1$ | Above $1/320$ |

This is an analytic bound on a dimensionless classical model with exact
preparation. The phase profile differs at the start. The two evolved
geometries need not agree. The threshold depends on the stated step,
area and receiver. It is not an experimental sensitivity estimate.

## How the earlier identity enters

For the integer seam convention the generalized Euler product is

$$
\mathcal E_N=\exp\left(i\sum_{j=1}^N
(\phi_j+\pi\kappa_j/2)\right).
$$

Its sign is fixed by the total angle modulo $2\pi$ when that angle
is a multiple of $\pi$. The one-mode, zero-seam half-turn is ordinary
Euler closure. A separate winding record keeps the full turns that
this scalar discards. The first page treats infinite subdivision,
integer charges and a finite cost schedule.

The [H257 inverse](../native-euler-cut-inverse/THEOREM.md) is local.
Here its reconstructed phase must survive a trip around a cylinder.
The product $E=xy$ and normalized ratio $Q=tx/(sy)$ can each return
while the individual fields both change sign. The sum of their two
winding numbers must be even for ordinary single-valued fields.
The proof checks the potential and calibration periods separately.

## A changing contribution can enter an exact invariant

Write $A=|f|^2$ for the area-normalized strength and $B=|p|^2$
for the squared rescaled shear in the paper's family. Their coupled
evolution gives

$$
A(r)+\frac{B(r)}r+\int_1^r\frac{B(s)}{s^2}\,ds=1 .
$$

Zero winding gives $A\to0$. With a nonzero integer winding $\nu$,
the limiting $A$ is at least $4\nu^2/(1+4\nu^2)$.
The unscaled response tends to zero in **both** cases.
The conserved combination follows by differentiation. Assigning
rest mass to a channel, selecting the winding from earlier native cuts
and deriving the physical interaction remain open. The model does not
identify $e$ as a conserved information quantity or $\pi$ as metric curvature.
