# H248. A moving zero with one arrival measurement

Can a passenger answer a question about a trip without a log at every
step? Two closed excursions of a rank-two cut use the same six directed
steps in either order. At a 45° separation their passengers end up
orthogonal. A fixed binary receiver can tell which excursion happened
first. The moving balance defect vanishes throughout.

The last cut alone forgets the answer. Even the full transporter forgets
some longer histories. This distinction matters when deciding what the
final record can certify.

[Construction and proof](THEOREM.md) · [Sources and checks](SOURCE_MAP.md) ·
[H249 quantum readout and disturbance](../native-cut-passenger-backreaction/THEOREM.md)

## Try the receiver

From this directory with Python 3.12 and SymPy installed, feed the
[example](passenger.py) two different travel orders.

~~~sh
printf 'AB' | python3.12 -B passenger.py
printf 'BA' | python3.12 -B passenger.py
~~~

The exact yes probabilities are 1 and 0 at the default separation of
45°. Try AABB and ABBA. Both give 1/2. Pass `--degrees 30` for an
intermediate contrast. The controller generates each cut in turn,
the passenger retains a plane and vector, and the final receiver only
gets the vector. The output is an ideal probability, not a sample.
