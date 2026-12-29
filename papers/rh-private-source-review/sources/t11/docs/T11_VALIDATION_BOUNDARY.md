# T11 Validation Boundary

A passing theorem test means:

```text
scaled Gram residual inequality is correct;
adaptive relative-residual schedule is correct;
finite matrix calibration obeys the bound;
missing native constants fail closed.
```

It does not mean:

```text
exact A3 lower bound has been numerically pinned;
actual boundary/C3 norm bounds have been exported;
current Euclidean CG residuals are native M^-1 residual certificates;
E5 or T03 is fully closed;
K0 >= 0 or RH is proved.
```
