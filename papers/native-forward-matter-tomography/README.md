# H252. Forward measurement of the travelling state

For a common known radial envelope, at most two phase changes and
one terminal polarization measurement per run suffice for tomography
of the unknown principal-frame polarization matrix. At occupation two
the entire schedule fits between clock offsets zero and five steps.

For an unknown state in a specified finite radial packet space, a
second protocol adds one coherent memory qubit. Both protocols use
repeated preparations, known dynamics and increasingly ordered
clocks. Neither requires reading a checkpoint log.

[Schedules, proof and resolution limits](THEOREM.md) ·
[Sources and checks](SOURCE_MAP.md) ·
[What one detector generates](../native-helicity-observable-algebra/THEOREM.md)

## Generate the settings

Run the following command from the repository root.

~~~sh
python3.12 papers/native-forward-matter-tomography/schedule.py --occupation 2
~~~

The [schedule generator](schedule.py) prints JSON with 43 settings
and the exact weights for seven signals in this example. The central
signal is real. Two more give the first row and four give commutator
data. Each setting needs an estimate of its yes probability. The
number of settings is an upper bound, independent of how many times
each is repeated. The generator omits the identically zero Fourier
terms at the middle clock. For occupation $n$ this leaves
$1+3n+6n(n+1)$ settings.

The output specifies the experiment. It supplies neither simulated
probabilities nor an inverse for an uncalibrated Hamiltonian.
