# QG-H154 — source map, finite replay and claim boundary

## Public source dependencies

- [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md),
  especially H86.3 and H86.7: declared canonical brackets
  and the unmodified classical ADM normal bracket.
- [H87](../native-maxwell-thermo-balance/THEOREM.md), H87.3:
  reduced Maxwell density
  \(h_m=(e^2\pi^2+e^{-2}u^2)/(2\sqrt A)\);
  its absence of \(B\) determines the exact adjustment in
  H154.10.
- [H104](../native-metric-sourced-projective-frame/THEOREM.md),
  H104.3: normalized-length projective \(\mathfrak S[A]\),
  including its global circle mean.
- [H112](../native-normal-response-frame/THEOREM.md),
  H112.1, H112.5–6 and H112.9: normal metric rate,
  first response \(W_1\), and explicit second variation.
- [H113](../native-cubic-normal-rate-curl/THEOREM.md),
  H113.1–8: the exact first-order branch identity, fixed
  \(\gamma_0\), cubic \(T_3\), and electric adjustment.
- [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md),
  [H140](../native-two-flavor-projective-cross-gate/THEOREM.md),
  and [H150](../native-holonomy-quantum-constraint-gate/THEOREM.md):
  separate two-flavor quantum Fock central term, conditional
  doubled coefficient, and scalar/unitary no-go. None of
  these identifies the classical H154 electric chart with a
  common quantum operator domain.

H86–H113/H139/H140 were read from the public Publications
snapshot at
Parveen117/Publications@78baeb84e579b3d2faa831c370df2b148d31c97f.
H150 is the companion development in PR #308, not a source
present at that earlier snapshot.

## Independent exact review

The file verify_exact.py uses Python 3.12 and SymPy to encode
periodic trigonometric modes as Laurent polynomials in
\(z=e^{ix}\). Spatial differentiation is \(iz\partial_z\),
the circle mean is the \(z^0\) coefficient, and integration is
\(2\pi\) times that coefficient. It recomputes the H112.9
second-variation adjoint, both self-brackets, the electric
cross adjustment and exact rational witnesses. No floating
Fourier quadrature or truncation is used.

The key manual cross checks are:

1. From H86.3/H112.1,
   \(\{A,\Gamma\}=2\kappa_g A^{3/2}/B\), while
   \(\{\Gamma,\Gamma\}=0\) for this local rate.
2. H113.8 shifts \(E=e^2(\pi^y)^2/2\) by \(-aC_0\);
   H87.3 shifts \(\delta_N\Pi\) by \(-aNC_0/2\), hence
   \(\delta_N\Gamma\) by \(-\kappa_g aNC_0\).
3. The **canonical order matters**:
   \(\delta_NF=\{F,H_0[N]\}\), so
   \(\{H_0[N],C[M]\}+\{C[N],H_0[M]\}\)
   is the negative of
   \(\int M\delta_NC-\int N\delta_MC\).
   Dropping the negative sign gives a false second-order
   coefficient.
4. Positivity and all pointwise constraints hold on H154.15
   before interpreting the nonzero normal bracket.
5. The H154.19 no-go assumes a *single fixed \(C^2\)*
   undifferentiated function of \(\Gamma/A\), no \(\epsilon\)
   or lapse dependence. It leaves derivative and mixed
   responses untested.

## Claim ledger

Closed: a strictly nonzero exact second-order classical
\(H\)-\(H\) bracket **on H113's adjusted constrained family**,
two independent mode witnesses, and a leading-order
incompatibility for one fixed local rate-only fourth term.
Open: another source-selected classical completion; all
off-family, Gauss and higher/mixed operator brackets; common
coupled quantum domain; physical states, generic detector or
native full-carrier metric. No novelty is claimed for the
canonical algebra or standard Fourier coefficient method.
