# Can a collective of EMK contacts produce an inverse-square response?

**IF-12 through IF-16 · 23 December 2026**  
[Previous mutual feedback](MUTUAL.md) · [Exact checks](collective.json) · [Offline replay](verify_collective.py)

Two preparations retain the same number of records and give exactly the same total impulse budget across every successive cut. A pulse sent from the first record reaches the same cells in the same number of rounds. Can a later comparison tell the preparations apart?

**Yes.** At depth two each cell receives $1/9$ of the first-arrival total in one preparation. In the other, a corner receives $9/100$ and the central cell $16/100$. They differ only in how much initial weight each of two records carries. The same change breaks the pointwise inverse-square response of a stationary source. Counting paths or measuring a layer total would miss the difference.

## What follows from the contacts?

| Stage | Calculation | What has to be supplied |
|---|---|---|
| [IF-12 · Contact](CONTACTS.md) | The IF-10 impulse gives matched stiffness $\kappa=27/32$ and a signed unit preparation $Q_0=3/128$. The unmodified triple can shrink or expand. | A terminal projection, unit marker, fixed contact type across comparisons, signed subtraction and repeated driving |
| [IF-13 · Distance](HISTORY_GRAPH.md) | The shortest path between two count records has a closed formula. Distance $n$ from the initial record contains $(n+1)^2$ cells. | Record the starting pair and orientation independently, count their signs, keep one initial entry per sign and one outgoing budget per resolved cell |
| [IF-14 · Inertia](INERTIA.md) | First-arrival distance agrees with shortest path. Hidden terminals contribute $H^\top M_IH$ to the observed inertia. In common motion all inverse drifts add. | Positive individual drifts, retained momentum, synchronous local updates and a prepared acceleration trial |
| [IF-15 · Attraction](ATTRACTION.md) | The decrease of mixed cost per outward hop is $-qQ/(\kappa n^2)$. Like signs prefer inward steps under the IF-11 comparison. The reverse move can give a tie on every link. | Fixed outer layer, stationary trials, subtraction of both self costs and an explicit mapping of agreement to a chosen position |
| [IF-16 · Propagation](FRONT.md) | A uniform first arrival at every depth is equivalent to a layer-constant stationary field. Even with cubic corrections a two-sided inverse-square bound survives on the front. | Uniform inverse drift for the equivalence. The nonlinear bound also needs an odd comparison, the largest all-depth stable linear drift and a bounded input |

## How the power is selected

No gravitational law, spacetime dimension, physical clock, inverse-square fit or Einstein equation enters these calculations. The graph is made of possible histories of preparations. It is **one additional model for combining contacts**. The IF-11 orbit alone has no instruction to populate all those histories or pool them this way.

One independent binary count gives $n$ possible parent records across cut $n$, two give $n^2$, three give $n^3$. Equal shares for entries in the seeded registers make the inward weight the same at every child. A constant source then has to divide across that weight. This explains both the power and the specific condition that fails when the seed changes. The step from two marks to two independently retained counts is a testable modeling choice. The earlier [capacity test](../uncut-cut-measurement/SHELL_CAPACITY_SELECTION.md) remains in force.

For one positive unit emitter at each end, at a depth large enough to keep both positions free, the exact predictions are as follows. Position $n$ means a distance measured in rounds from the root. The stationary response compares it with $n-1$. The pulse column measures the cell at $n$ itself, using $m=\kappa$ and a unit pulse.

| $n$ | Stationary signed response | First pulse per cell |
|---:|---:|---:|
| 1 | $-1/1536$ | $1/4$ |
| 2 | $-1/6144$ | $1/9$ |
| 3 | $-1/13824$ | $1/16$ |
| 4 | $-1/24576$ | $1/25$ |

## A decisive next test for moving sources

Hold a probe at the central record $(2,1,1)$ with the first record at the root. All four first moves of the root shorten graph distance to the probe. Every one leaves the mixed cost unchanged, although moving the probe one step toward the root lowers that cost for like signs. Moving the probe instead to $(2,0,0)$ at the same original distance breaks the tie. [The exact calculation and all-depth proof](ATTRACTION.md) distinguish reciprocal transmission from two moving bodies.

A proposed autonomous extension should specify, **before observing the field**, which histories persist, what operation moves an emitter, how it treats these ties, and whether adding unmarked inertia changes the emitted strength. Then test the same rule with a displaced source and reversed orientation. The present results give a conditional interaction on a rooted network. They leave homogeneous space, universal attraction, equality of gravitational and inertial mass, a physical value of $G$ and an Einstein limit unresolved.

## Reproduction

Run from the repository root with Python 3.12 and SymPy 1.14.0. No data downloads are needed.

```bash
python3.12 -IB papers/emk-einstein/verify_collective.py
```

The [manifest](collective.json) records 827 grouped checks across [contact projection](contacts.py), [count histories](history_graph.py), [inertia](inertia.py), [mixed work and two directions](attraction.py) and [propagation](front.py). The verifier recomputes the exact rational or symbolic results and compares all recorded values and file digests. It uses the original [schedule](schedule.py), [receiver](gain.py), [reciprocal update](reciprocal.py) and [signed comparison](routing.py). The finite examples check the derivations and counterexamples. The arguments for arbitrary depth are in the linked proofs. No physical measurements are included.
