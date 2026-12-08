# NS-10 — Concentration defeats an energy-only viscous pointwise budget

9 December 2026. NS-9 showed that the positive stretching source
cannot have a time-integrated bound based only on the initial L2
energy. It did not rule out the pointwise estimate
`stretching <= nu*enstrophy-dissipation + C(energy,nu)`.
Here a smooth compactly supported concentration family rules out
that **stronger energy-only pointwise strategy**. The construction
does not imply finite-time blowup.

## 1. NS10-L1 — a compactly supported positive-source seed

Let `v_0` be the smooth mean-zero, divergence-free unit-torus
datum of NS-9 (1), taken from the rank-three NS-4 witness. It has

\[
 \mathcal M(v_0):=\int_{\mathbb T^3}
  (\nabla\times v_0)^{\mathsf T}S(v_0)
  (\nabla\times v_0)\,dx=32\pi^3>0.           \tag{1}
\]

As `v_0` has no zero Fourier mode, it has a smooth bounded
periodic vector potential `A_0` with `curl A_0=v_0`.
For example, at each nonzero integer wavevector one may take
`A_0hat(k)=i*(k cross v_0hat(k))/(2*pi*|k|²)`.

Extend `v_0,A_0` periodically to `R³`. For a large positive
integer `R`, choose a smooth cutoff `chi_R` equal to one on an
integer-side cube of side `R`, zero outside a surrounding cube
whose boundary strips have width bounded independently of `R`,
and with its first two derivatives bounded independently of `R`.
Put

\[
 U_R=\nabla\times(\chi_R A_0)
     =\chi_R v_0+(\nabla\chi_R)\times A_0.     \tag{2}
\]

This field is smooth, compactly supported and divergence free.
In the interior cube, its source density is the periodic density
of (1), so its integral is exactly `32*pi³*R³`. The boundary
strips have volume `O(R²)` and all derivatives appearing in
`omega^T S omega` there are uniformly bounded. Therefore

\[
 \mathcal M(U_R)=32\pi^3R^3+O(R^2)>0
 \quad\hbox{for sufficiently large }R.              \tag{3}
\]

Fix one such `R` and call its field `U`. The vector-potential
cutoff is essential: multiplying `v_0` directly by `chi_R`
would generally break incompressibility.

## 2. NS10-T1 — stretching outruns viscosity at fixed energy

Translate `U` to the center of a unit-torus cell and, for
sufficiently large integers `ell`, define a smooth periodic
field supported strictly inside that cell by

\[
 u_0^{(\ell)}(x)=\ell^{3/2}U(\ell(x-x_*)),
 \qquad x_*=(1/2,1/2,1/2).                       \tag{4}
\]

The compact support fits inside the cell for large `ell`; the
field and all derivatives vanish near its periodic boundaries.
Changing variables gives the **fixed** initial energy

\[
 \|u_0^{(\ell)}\|_2^2=\|U\|_{L^2(\mathbb R^3)}^2=:E_U>0.
                                                        \tag{5}
\]

Let `omega_ell=curl u_0^(ell)` and
`V_ell=||grad omega_ell||_2²`. Every spatial derivative in
the source adds one factor of `ell`, and the support volume
contributes `ell^-3`. Thus

\[
 \boxed{\mathcal M(u_0^{(\ell)})
       =\ell^{9/2}\mathcal M(U),
 \quad V_\ell=\ell^4\|\nabla(\nabla\times U)\|_2^2.} \tag{6}
\]

For any fixed viscosity `nu>0` and any fixed finite multiplier
`c>=0` of the enstrophy-dissipation term,

\[
 \boxed{\mathcal M(u_0^{(\ell)})-c\nu V_\ell
       \longrightarrow+\infty\quad(\ell\to\infty).} \tag{7}
\]

Consequently, no finite function of only `nu` and the fixed
initial L2 energy can bound the **pointwise** excess
`M(u_0)-c*nu*||grad omega_0||²` for every smooth unforced
periodic datum. Multiplying `U` by a fixed positive scalar
sets (5) to any prescribed positive energy; (7) persists.
At time zero the enstrophy derivative is
`W'(0)=M(u_0)-nu*V_ell`, which can therefore be arbitrarily
large at fixed energy. The initial enstrophy itself also grows
as `ell²`; these data have no uniform H1 bound, and each has
only its own guaranteed smooth local interval.

## 3. Two scaling regimes and the actual gate

| Fixed L2 energy family | Stretching source | Enstrophy viscous term |
| --- | ---: | ---: |
| NS-9 full-torus frequency covering | `ell³` | `ell⁴` |
| NS-10 shrinking spatial support | `ell^(9/2)` | `ell⁴` |

These are exact *initial-data* scaling orders, not statements
about long-time trajectories. They explain why an energy-only
viscous domination argument based on the first family would
miss concentration. They do not refute a scale-sensitive
continuation estimate, a dynamically compensated time budget,
or the NS-1 gate with a constant depending on the complete
initial datum. A proof of global regularity would need an
estimate that survives **both** regimes; a blowup construction
would need much more than a positive initial enstrophy slope.

| Claim | Status |
| --- | --- |
| Compact positive-source field (2)–(3) | Written cutoff and boundary-volume argument |
| Fixed-energy concentration and scaling (4)–(7) | Exact change of variables |
| All-scale dynamic continuation or singularity | Open |
