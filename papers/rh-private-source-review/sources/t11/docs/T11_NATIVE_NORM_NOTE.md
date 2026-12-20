# Native Residual Norm

The source equation is solved in dual coordinates.  Therefore the residual
belongs to the metric dual and must be measured by

\[
\|r\|_{M^{-1}}^2=\langle r,M^{-1}r\rangle.
\]

The source column belongs to the primal metric space and is measured by

\[
\|v\|_M^2=\langle v,Mv\rangle.
\]

T11 uses the dimensionless ratio

\[
\rho_j=\|r_j\|_{M^{-1}}/\|v_j\|_M.
\]

A Euclidean residual ratio is not substituted for this quantity without a
separate norm-equivalence enclosure.
