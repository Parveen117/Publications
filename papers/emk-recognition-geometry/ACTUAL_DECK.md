# EMK-G3 · Exact correction for the T1 deck

One positive deck step changes the old compensated support by **−4/5**.
The corrected support and sheet coordinates have zero defect. The phase
class alone cannot detect the original sign error at this pin.

[PR #401](https://github.com/Monty-Dabas/Publications/pull/401) supplied the
[written audit](https://github.com/Monty-Dabas/Publications/blob/e7503f3961f03779ffcd047c97291c6663b2fd9a/papers/emk-recognition-geometry/DECK_CONVENTION_AUDIT.md).
This companion calls the [pinned T1 implementation](https://github.com/Monty-Dabas/Publications/blob/7761e93a2a2ba2e588d2a4438a1de3b2963ee294/papers/emk-recognition-geometry/certificates/emkg3_helical_sheet_memory.py#L158-L167)
and preserves the [original T2 calculation](https://github.com/Monty-Dabas/Publications/blob/7761e93a2a2ba2e588d2a4438a1de3b2963ee294/papers/emk-recognition-geometry/certificates/emkg3_helical_sheet_memory.py#L236-L251).
The historical PASS applies to its simultaneous positive shift. Use the
companion for the claim about T1.

## Deck invariance for every integer winding

Write $x=(u,v,([φ]_6,σ,k))$, with $k$ an integer. The pinned period is
$L=5$ and the fibre advance is $a=(3,2/5,2)$. The actual deck is

$$
D_n x=(u+5n,v,([φ-3n]_6,σ-2n/5,k-2n)).
$$

For an affine compensation $C_p=f+pu$ the defect is $n(5p-a)$ with
only the first entry read modulo 6. This follows by expanding
$f-na+p(u+5n)-(f+pu)$. It holds for negative and zero powers as well.
Taking $p=a/5$ therefore gives

$$
C_+(x)=([φ+3u/5]_6, σ+2u/25, k+2u/5).
$$

The frozen minus formula cancels $f\mapsto f+na$ with $u\mapsto u+5n$.
On $D_n$ its first two defects on the unwrapped lift are $-6n$ and
$-4n/5$. A minus extension to the sheet would have defect $-4n$.
The old code compensates only phase and support. For example, starting
at $φ=5$ gives $φ'=2$ at $n=1$, so no phase wrap occurs before subtraction.
The raw phase defect is then −6, which disappears modulo 6.
For other representatives the raw difference may differ by multiples of 6.

**Which sign is determined?** Exact support and sheet invariance force
their stated slopes. A phase class only forces $5p_φ-3$ to lie in
$6ℤ$. Both $3/5$ and $-3/5$ satisfy that condition. The T3 signed period
$5p_φ=+3$ selects the stated lift. The tests also use a separate
$α=2$ control with the source's parameterized transition. Its minus
phase defect is $-4\equiv 2\pmod 6$. A shift of the phase slope by
$6/5$ preserves deck invariance even on that control, but fails
reconstruction in the pinned coordinates off the seam.

## Sheet memory and complete orbit coordinates

Put $m=\lfloor u/5\rfloor$ and $r=u-5m$. Applying $D_{-m}$ gives
the unique representative with $0\le r<5$. Uniqueness follows because
two such base coordinates cannot differ by a nonzero multiple of 5.
Under $D_n$, the floor increases by $n$, so reduction cancels the change.
Writing $C_+=(A,B,S)$, the representative's fibre is

$$
([A-3r/5]_6, B-2r/25, S-2r/5).
$$

Thus $(r,v,C_+)$ separates deck orbits. The last recovered entry equals
$k+2m$ and is integral. The invariant $S$ itself may be fractional.
At $u=1/3,k=-3$ it is $-43/15$. Rounding would lose information.
The three compensated entries alone omit the base coordinates.

## Signed return and holonomy

Follow a base path from $u$ to $u+5n$ with the covering fibre held
fixed. Identify the endpoint over the original $u$ by applying $D_{-n}$.
The resulting fibre is $ρ^n f$, so the observed phase and full return sets
are respectively $2ℤ$ and $\{0\}$. Indeed $6$ divides $3n$ precisely for
even $n$, whereas $2n=0$ already forces $n=0$.

| Winding | Signed phase integral | Phase mod 6 | Support change | Sheet change |
|---:|---:|---:|---:|---:|
| −2 | −6 | 0 | −4/5 | −4 |
| −1 | −3 | 3 | −2/5 | −2 |
| 0 | 0 | 0 | 0 | 0 |
| 1 | 3 | 3 | 2/5 | 2 |
| 2 | 6 | 0 | 4/5 | 4 |

The table gives **circuit** increments. The raw deck uses the opposite
fibre translation. A reversed circuit cancels a forward circuit. Two
forward circuits close phase while retaining support and sheet memory.
Even setting support drift to zero in a separate control leaves the
sheet obstruction. A matched ledger with sheet admitted gives G3's
memory-bearing classification for nonzero winding. Omitting the sheet
entry leaves an open obstruction.

In the constant-pitch description, the phase form $(3/5)\,du$ and its
support analogue $(2/25)\,du$ have zero exterior derivative. Opposite
rectangle edges cancel. Integrating over a signed length $5n$ gives
$(3n,2n/5)$, agreeing with the transition after phase reduction. Count
this advance once. Adding the period again to the reduced endpoint
would double it. The integer sheet uses the discrete transition.
For the curved control $A=(3/5+v)\,du$, the oriented rectangle integral
is minus the signed area. The separate G2 metric connection has
$A'(0)=0$ for its chosen warp, hence zero seam integral even when
the lifted return is open.

## Reproduction and scope

Use the patch from the repository root at the pinned revision or the
audited PR head. After applying it, run these commands with normal
Python 3.12 and the standard library.

```sh
cd papers/emk-recognition-geometry
python3 -IB certificates/emkg3_actual_deck.py
python3 -IB tests/test_emkg3_actual_deck.py -v
```

The first command prints deterministic JSON. The second compares the replay
to the new result and SHA-256 pin and runs the adversarial checks. With
pytest installed, both the historical and companion suites are also
collectable together using
`python3 -m pytest tests/test_emkg3.py tests/test_emkg3_actual_deck.py`.

| Local check | Result |
|---|---|
| Historical G3 | 27 test functions passed. Regenerated JSON matched byte for byte. |
| Companion | 7 positive tests and 12 mutation tests passed. |
| Exact sample | 392 points × 15 windings = 5,880 pairs, including ±1,000,000,000,001. |
| Preserved inputs | G2 and G3 source, G3 result, digest file and original test file pinned by SHA-256. |

Mutation tests exercise the positive-fibre substitution, wrong scale and
phase signs, extra phase period, missing sheet pitch, negative-strip
truncation, unsigned winding, reversed periods, wrapped sheets, visible
return treated as full, missing ledger accepted, and altered frozen bytes.
Each must fail its designated check. File tampering is simulated in a
temporary copy. All other mutations are scoped to memory.

The algebra proves the identities for arbitrary integer windings in the
declared abelian model. The finite replay checks the implementation and
specific mutations. It supplies no physical identification of the
transport parameters or claim about general non-abelian lifts.
