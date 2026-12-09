# QG-H159 — typed sources, audit, and claim ledger

## Programme inputs

- [H155](../H155/THEOREM.md) supplies the real-analytic
  Einstein–Maxwell Goursat development with fixed incoming
  gravitational data and null energy profiles; the
  polarization-rate parameter \(\lambda\); the mixed shape
  jets H155.6; the signed curvature/loop H155.1–2; and the
  nonzero Maxwell-defined endpoint vectors.
- [H151](../H151/THEOREM.md) supplies the public N01/N06
  real-matrix carrier \(R,K,RK\), Spin(2) half-angle action,
  even/odd trace readings, pair-phase identity H151.8,
  single-compression defect H151.9, and flat inverse-frame
  caution. H159 declares that same carrier for the **sourced**
  H155 connection; it does not derive the carrier from the
  Einstein–Maxwell equations.
- [H147](../../H147_THEOREM.md) supplies the typed pair/cycle
  cancellation and parallel-vector transport sign.
  [H148](../H148/THEOREM.md) supplies the actual mixed
  Levi-Civita curvature and positive block-frame formula.

These are programme-specific adapters to established
Einstein–Maxwell and Spin(2)/Clifford mathematics. The
Einstein–Maxwell prior work and H155's full-field audit are
mapped in [H155's source map](../H155/SOURCE_MAP.md);
H159 does not introduce another classical solution.

## Reproduction and sign audit

1. Set \(c=pr\), \(G^{\rm tf}_{uv}=-2cK_d\) and
   \(G^{\rm tf}_{uuv}=-2c\lambda L_d\), where
   \(K_d=\operatorname{diag}(1,-1)\),
   \(L_d=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\).
   Do not confuse the shape \(K_d\) with H151's cut
   involution \(K=L_d\), though they are concrete matrices
   in a common marked coordinate chart. Taylor's theorem
   gives \(G_{xy}=-c\lambda u^2v+O(d^4)\).
2. Insert this in H148/H149's Gram–Schmidt formula to get
   \(\omega=-(c\lambda/2)d(u^2v)+O(d^3)\). The first and
   second half-loop arc integrals in H159.8 are \(-7c\lambda
   s^3/2+O(s^4)\) and \(+7c\lambda s^3/2+O(s^4)\).
   This leading one-form is exact and has zero loop flux;
   H155's separately proved \(s^5\) flux supplies the
   residual geometry.
3. Use H151.3 and H155.2 for
   \(\operatorname{Ad}_{e^{\theta R/2}}K
    =\cos\theta K+\sin\theta RK\).
   Expand the trace readings to the orders in H159.5–6,
   retaining the \(O(s^6)\) remainder before squaring.
4. The path \(A\) precedes \(B\), so the uncut spin
   composition is \(U_BU_A\); one \(P\)-compression loses
   \(PU_BQU_AP=-\sin\beta_B\sin\beta_A P\).
   It is positive to leading order because the two arc
   angles have opposite signs. Check the exact \(\lambda=0\)
   aligned solution and the distinct pure-gauge flat
   inverse-rotation control.

Run `python3.12 verify_exact.py` in this directory. Its
polynomial jet check extracts the leading shape/connection
curvature, performs both path integrals, and checks the trace
and compression matrix signs. The H155 field equations and
analytic remainder/constraint propagation are established
upstream in H155, rather than repeated by this short check.

## Claim ledger

**Closed:** a typed sourced H147/H151 cut reading of H155's
local analytic Einstein–Maxwell phase; exact spin half-angle
and trace identities; odd sign response at order \(s^5\),
even response at order \(s^{10}\); a single-compression
half-loop return at order \(s^6\); exact aligned and flat
negative controls. The Maxwell-derived endpoint vectors are
those of H155 and cancel from the closed cycle.

**Open:** operational simultaneous access to the complementary
coordinates, observer/cut selection, native cut-carrier
selection of an Einstein–Maxwell metric, a relation to H145's
prepared source packets, generic refoliation, and H139/H140's
joint quantum constraints and physical states. The cut return
alone is sign blind and can arise on a flat connection;
adjoint readings cannot determine the central spin lift or
unwrapped winding.
