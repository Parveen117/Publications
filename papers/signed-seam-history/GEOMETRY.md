# SH-G — Negative-square transport and conditional geometric curvature

This public extract develops the distinction in the 25 December 2026
orientation audit. It is not presented as another independent discovery of
R32.1–3 or as a new physical curvature law. The main added multi-loop
history theorem is [SH-1](THEOREM.md).

## From the mixed cut to finite curvature

Order the four vertices A,B,C,D. Use the mixed effects of the binary cut in
SH-1 as horizontal and vertical reciprocal arrows:

    X = [[0,1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,-1,0]]
    Y = [[0,0,-1,0],[0,0,0,-1],[-1,0,0,0],[0,-1,0,0]].

They obey X^2=Y^2=I, XY=-YX, XYXY=-I, (X+Y)^2=2I.
The signs and oriented route mismatch are independent of endpoint frame
changes. The mismatch has magnitude 2 for a unit transported orientation.
This recovers the [R32 retained-link algebra](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd31/02-relational-response/NATIVE_RETAINED_LOOP_GAP_R32.md)
on this cut witness, not its entire propagation model.

## SH-G1: edge-only local curvature obstruction

Suppose the square's four edges are weighted by smooth real strengths.
The symmetric zero-diagonal response L, grouping the vertices by the
two diagonals, is [[0,B],[B^T,0]] with B an invertible 2x2 real block.
The positive spectral projector is

    P = (I + sign L)/2,
    sign L = [[0,Q],[Q^T,0]], Q=B(B^T B)^(-1/2).

Since Q is orthogonal, every smooth local variation in the fixed component
of O(2) is through one real angle. Thus any two derivatives of P are
proportional at each point, and the projected connection has curvature
P[d_u P,d_v P]P=0. Here the connection is defined as P d on the positive
plane, not a prior metric of spacetime. In particular a negative unit loop
is compatible with zero local curvature on an edge-only response space.

The normalized circle H(theta)=cos(theta)X+sin(theta)Y has positive planes
transported by exp(theta YX/2): conjugation rotates X into H(theta), and YX
maps the positive plane into its negative complement at each parameter.
At theta=2*pi this transport is -I. Thus local flatness and global nontrivial
holonomy coexist. The circle is a distinct parameter loop, not literally
the discrete four-edge loop. Signed coefficients (including zero values)
are allowed on this circle; H remains gapped. This distinction is standard
in connection geometry and must not be confused with metric curvature.

## SH-G2: the unique maximal balanced symmetric family

Require that a real linear space of symmetric 4x4 responses containing X,Y
satisfies D^2=scalar*I for every D in it. The pairing is tr(DE)/4. By
polarization, DE+ED=2(tr(DE)/4)I. Subtract the X,Y components from any
new response T. It must then anticommute with both. In the paired
orthonormal eigenbasis of X, X=diag(I2,-I2) and Y=[[0,I2],[I2,0]] since
Y exchanges the two X eigenspaces. Symmetry and anticommutation force
T=[[0,B],[B^T,0]] and B^T=-B; this is a one-dimensional real freedom.
In the original basis Z=diag(1,-1,-1,1) supplies a nonzero such response.
Hence span(X,Y,Z) is the unique maximal family; a unit third channel
orthogonal to X,Y is +/-Z, and conversely all three pairwise anticommute.

This closure is conditional on balanced response, dimension four and the
declared pairing. The original cut need not activate Z. The third response
does not introduce a physical spatial dimension.

## SH-G3: a nonflat response-plane connection

Define H(n)=n1 X+n2 Y+n3 Z, n·n=1, P(n)=(I+H(n))/2 and J=XYZ.
J commutes with the three generators, J^T=-J, J^2=-I; each P is a real
rank-two projector. For tangent parameters u,v define the response metric
g=tr(d_u P d_v P), and use the projected connection nabla s=P ds.
Then

    g(u,v)=u·v,
    F(u,v)=(n·(u cross v))/2 J P,
    F^T F=(g(u,u)g(v,v)-g(u,v)^2)/4 P.

Proof: d_u P=H(u)/2, with the three generators orthonormal for tr(DE)/4.
Differentiating P^2=P gives P(dP)P=0; expanding the projected covariant
commutator minus the derivative along the bracket gives P[d_u P,d_v P]P.
Anticommutation yields H(u)H(v)=(u·v)I+JH(u cross v). For tangent u,v,
u cross v is a multiple of n, and H(n)P=P. This proves F and its squared
norm. The metric on the response sphere is the unit-sphere metric,
distinct from the connection's half-area rotation. Neither is a physical
spacetime metric. In P s=s, dP fixes the normal part of ds, so P ds=0 is
the least-norm infinitesimal transport in the declared pairing.

For nonantipodal unit n,m the shorter great-circle transport is the
restriction of

    W_m<-n=(I+H(m)H(n))/sqrt(2(1+m·n)).

The numerator times its transpose is 2(1+m·n)I. Along the arc from n
toward unit tangent u, this is cos(theta/2)I+sin(theta/2)H(u)H(n).
The generator exchanges positive and negative planes, so the derivative
has no tangential part. This proves the claimed transport. The antipodal
case requires a route. For the unit octant z->x->y->z, rightmost operation
first, exact multiplication gives

    (I+ZY)(I+YX)(I+XZ) P_z = 2(I-J) P_z.

Dividing by sqrt(8) yields (I-J)P_z/sqrt(2), the quarter-of-pi rotation;
the reversed route is its inverse (I+J)P_z/sqrt(2). This is an instance
of familiar half-solid-angle geometry (compare M. V. Berry, *Quantal
phase factors accompanying adiabatic changes*, Proc. R. Soc. A 392
(1984), 45–57); no adiabatic physical time evolution is assumed here.

At z prepare e_A. Since J e_A=e_D, the two output states are
(e_A-e_D)/sqrt(2) and (e_A+e_D)/sqrt(2). Separate A,D intensities
are both 1/2; one balanced diagonal intensity is respectively 0 or 1.
With normalized absolute error bound e the latter readings are robustly
separated exactly for e<1/2. These are prospective controls, not measured
laboratory data. The raw unnormalized projection rule is different:
P(n)P(m)P(n)=(1+n·m)P(n)/2. Each right-angle projection loses a factor
1/2 in squared norm, so three such projections give 1/8. Each has a
left inverse on its specified input plane; normalized transport has
unit norm. Without specifying the readout and retained channels, an
apparent loss does not imply a physical arrow.

## Gate record

- Finite negative holonomy: exact on the declared cut.
- Edge-only smooth local curvature: zero under the stated projector model.
- Balanced completion and conditional nonflat curvature: exact.
- Reversal of transport: exact; the two octant routes are inverses.
- Physical third-channel activation, calibration, metric descent,
  irreversibility and field validation: open.

The companion verifier supplies fresh exact matrix checks for representative
parameters and the complete octant witness (not a rerun of the internal
Note 15 archive and not an additional independent proof). The signed
reduced-history theorem separately quantifies the information absent from
the transport observer even after inverse cancellation.
