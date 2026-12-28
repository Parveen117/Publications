# Which full turn makes a unitary path shortest?

A phase can turn forward by 144° or backward by 216° and reach the
same point. Add a second phase turning forward by 90°. The signed totals
are now 234° and −126°. If the cost penalizes the square of that total,
the longer turn of the first phase can make the **whole path shorter**.

[Gabriel Larotonda](https://arxiv.org/abs/2610.31535v1) asked when the
principal logarithm gives the distance in $U(n)$.
[The Omega Institute](https://www.trureturing.org/research/larotonda-principal-log-distance/)
refuted the universal extension after Proposition 4.3. The example above
is their two-dimensional witness. Their [Lean proof](https://github.com/the-omega-institute/trureturing/pull/27300)
needs one improvement. Here we ask which lift wins against **every**
piecewise smooth unitary curve.

[Read the paper](THEOREM.md) · [Sources and credit](THEOREM.md#references) · [Python verifier](verify_winding.py) · [Exact certificate](certificate.json) · [Regression tests](test_winding.py)

## Two calculations

The cost for these examples is
$F_4(iH)^2=\mathrm{tr}(H^2)+4(\mathrm{tr}H)^2$ for Hermitian $H$.
All costs below are **squared lengths divided by** $\pi^2$. Inputs and
the first-coordinate shifts come from [Omega's experiment](https://github.com/the-omega-institute/trureturing-experiments/blob/3ff99ec15aa771875714ccb1a3a59ca8f0c482e1/docs/reports/larotonda-2026-ad-invariant-principal-log-distance/check.py).

| Input angles in degrees | Principal | Omega competitor | Global minimum | A minimizing lift |
|---|---:|---:|---:|---|
| (144, 90) | 153/20 | 73/20 | **73/20** | (−216, 90) |
| (72, 81, 63) | 1249/200 | 1089/200 | **1049/200** | (72, −279, 63) |

In the second row, subtracting a turn from 72° or 81° produces the
same signed total. Subtracting it from 81° costs less in the individual
squares. The proof explains why no changing eigenbasis, repeated
eigenvalue or different total winding can improve the answer.

## Four results and their evidence

| Result | Mathematical statement | What the Python record checks |
|---|---|---|
| [A · Distance](THEOREM.md#a-distance) | A lift formula for forward distance and one sorted candidate per prescribed determinant winding. | A repeated-eigenspace block average and 3,610 comparisons for two directed costs. |
| [B · Exact minima](THEOREM.md#b-two-exact-distances) | The two examples above, with distances $\pi\sqrt{73/20}$ and $\pi\sqrt{1049/200}$. | Independently bounded searches over 9 and 27 lifts. Outside either box the squared cost in the table's units is at least 9. |
| [C · Sharp radius](THEOREM.md#c-sharp-radius) | A variational formula for a fixed gauge. For the trace family the fraction of $\pi$ is $(1+c)/(1+c+(n-1)\lvert c\rvert)$ for $c>-1/n$. | 875 quadratic and subset cases, 756 safe vertices, 63 boundary ties and 48 strict improvements. |
| [D · Classification](THEOREM.md#d-classification) | All supplied principal lifts minimize exactly when $f(1,u)=f(-1,u)$ throughout the opposite faces. | A directed cost passing the test, 7,225 lift comparisons, quadratic face gaps and a scalar failure strictly inside the cube. |

For $c=4$, the safe bounds for two and three angles are $100^\circ$
and $900/13$ degrees. These radii guarantee minimality for every input
in the corresponding cube. Outside it, use the subset test for that input.

[RT-03](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9fc2c2e1dd3600f430682b1e7c5db00dec936ecc/theorum/recognition_topology/03_principal_holonomy_blindness_and_lifted_memory.md)
identifies which turn information disappears at a scalar endpoint. The
matrix result uses the spectrum, the specified cost and a determinant
lift to find a sector minimum. Recovering the actual path would require
more information.

## Reproduce the evidence

From the repository root with Python 3.12 and its standard library, run

```sh
cd papers/unitary-winding
python3.12 -IB verify_winding.py
python3.12 -IB test_winding.py -v
```

The default command recomputes all four sections and compares canonical
JSON bytes to the committed record. A mismatch exits nonzero. To inspect
fresh JSON without changing the record use `python3.12 -IB verify_winding.py --emit`.
The tests include deliberately altered certificates, input permutations,
negative winding, cut signs and invalid or nearly degenerate parameters.

For another exact input, from the same directory run

```python
from verify_winding import minimum, radius

value, turns, lift = minimum(["2/5", "9/20", "7/20"], 4)
print(value, turns, tuple(map(str, lift)))  # 1049/200 (0, 1, 0) ('2/5', '-31/20', '7/20')
print(radius(3, 4))                        # 5/13
```

Supply angles divided by $\pi$ as integers, rational strings or
`Fraction` values. `minimum` returns the squared length divided by $\pi^2$
for the unscaled trace family, integer turns **subtracted** in input order,
and the resulting lift. `radius` returns the fraction of $\pi$.

The grid uses all multisets on the half-$\pi$ grid in the principal cube
for dimensions 1–4 and integer shifts from −2 to 2 per coordinate.
The 48,525 lift evaluations are reused across costs. The independent
exclusion outside the two smaller boxes applies specifically to B.
The radius checks sample dimensions 1–9. All checks use integers and
rational arithmetic. These finite checks support the examples and algebra.
The general path and classification arguments are in the paper and await
independent review. The Lean refutation cited above covers Omega's result only.
