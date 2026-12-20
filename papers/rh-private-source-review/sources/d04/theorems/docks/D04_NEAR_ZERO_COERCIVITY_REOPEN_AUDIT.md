# D04 near-zero coercivity reopen audit

**Classification:** INDEPENDENT_AUDIT_CANDIDATE  
**Decision:** `REOPEN_ROUTE_D_PENDING_SOURCE_BINDINGS`

This audit descends from the hosted-CI-certified D03 beta `1/5` branch. It does
not import Fable/Claude code and it does not promote D04, `K0 >= 0`, or RH.

## Subject

Fable CAL-1 correctly fixed the first semantic error in the square-root transfer
route: the `c` appearing in MP `07l2` is the local quadratic coercivity in

```text
S_{0,-} = M_s,
s(xi) >= c xi^2,
```

not `(inf |q|)^2`.

The deeper source reread exposes a second bridge obligation: `07l2` does **not**
in the pinned section identify its local spectral-fibre multiplier `s(xi)` with
the raw two-sheet lower branch `omega_0(xi)-|q(xi)|`. CAL-1 makes that
identification before importing the `07k3` derivative constants. That
coordinate/normalization bridge must itself be proved or source-bound.

CAL-1 then uses the pinned active-band minimum derivative gap

```text
0.00874079683626209
```

as though it supplied a constant positive lower bound for the derivative of the
`07l2` local multiplier through the threshold and sets `c(delta)=g/delta`. It
uses this calibration together with JET-1 candidate slots and a provisional
`slot_far=1` to exclude route (d) at candidate level.

## Source pins

- MP commit `b8dff4583952723a84b639fd91758d9e41c4f628`
- active-band executable blob `624c2589590e3ae15fb72a4835dbc8889db3607a`
- unshifted user-run blob `8227d82eda38148e48c1985a5a98a141230091da`
- single-sector source blob `602e47cf7b276be410948a2bf56de5854fa9bcef`
- square-root transfer blob `bb5a3d90121f5dbe1da2a31d6dbb9b94bf5e53a8`
- endpoint blob `3fcef867cfeb0ee4d063da04470b6a19a3d24163`
- Fable CAL-1 commit `d4e4d5ccb0f45cccc3e5abaed8f0ec95a2479459`

## Finding 1 — the local `07l2` object is not yet the raw `07k3` branch

`07l2` assumes a local spectral representation `S_{0,-}=M_s` and a quadratic
bound on its multiplier. `07k3` and the Arb executable work with the raw
two-sheet source symbol and its lower branch. The pinned text does not by itself
supply the map

```text
07l2 local multiplier s
       =
07k3 raw lower branch omega_0-|q|.
```

Therefore no `07k3` derivative number can yet be promoted to the `07l2` `c`
slot without an explicit same-carrier bridge.

## Finding 2 — even under CAL-1's own identification, the near-zero law is not the active-band minimum

The pinned unshifted run records two distinct quantities:

```text
minimum_covariant_derivative_gap_lower = 0.00874079683626209
near_zero_covariant_slope_gap_lower    = 28.969227449370624
```

The active-band executable treats the first grid interval separately. It
factors the linear-in-`xi` behavior of both the Gamma derivative and the radial
prime term before forming the near-zero gap. Thus the `28.969...` quantity is a
coefficient-shaped near-zero object; it is not the same quantity as the global
minimum `0.008740...`.

Moreover, if CAL-1's raw-branch identification is granted, that raw branch is
even. For an even differentiable threshold function the derivative at the
origin is zero. A constant positive derivative floor cannot therefore be its
law through `xi=0`.

A lawful **conditional** theorem would instead be:

> If the `07l2` local multiplier is rigorously identified with a coordinate
> satisfying `s(0)=0`, and the pinned near-zero ledger is bound on that same
> coordinate as `s'(xi)/xi >= kappa` for `0 < xi <= delta_0`, then
>
> `s(xi) >= (kappa/2) xi^2` on that interval.

With `kappa = 28.969227449370624`, the conditional coefficient would be

```text
c = kappa/2 = 14.484613724685312.
```

This number is **not promoted here**. The local-fibre/raw-symbol identification,
the threshold identity, and the Arb-to-local-multiplier binding remain open.

## Finding 3 — CAL-1's far slot prevents an exclusion theorem

CAL-1's candidate envelope hard-codes `slot_far=1`. At the smallest ladder node
`eta=1e-4`, that provisional term alone is `1e-4`, whereas its inherited G5
finite-shadow demand upper is about `1.53e-7`. The unit far term therefore
exceeds the shadow demand by more than 600x before the jet and remainder terms
are considered.

But `07l2` contains the actual operator term

```text
eta / s_far * H_eta,
```

not a theorem that `||H_eta||/s_far = 1`. Until that ratio is bounded outward,
CAL-1 cannot establish that route (d) is intrinsically incapable of closing.

## Decision

Route (d) is **REOPENED**, not proved. The next load-bearing obligations are:

1. identify the `07l2` local multiplier with any raw-symbol coordinate before
   importing `07k3` constants;
2. pin the threshold identity `s(0)=0` on that same local fibre;
3. bind `near_zero_covariant_slope_gap_lower` to `s'(xi)/xi` on that same
   carrier and certified window;
4. bind the pipeline Gamma packet to the full five-label `J_Sigma` row and its
   norm;
5. replace `slot_far=1` by an outward bound for `||H_eta||/s_far`;
6. rerun route (d) with these bindings;
7. develop route (e), the rank-one seam-jet Schur certificate, in parallel.

## Claim boundary

- beta `1/5` predecessor: unchanged
- D03: no status change in this audit
- D04: OPEN
- `K0 >= 0`: NOT_PROVED
- RH: OPEN
