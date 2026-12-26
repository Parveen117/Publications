# OCT fresh exact Python certificates

**Execution:** Python 3.12.16, standard library only, 26 December 2026.
Fresh calculations, integers/bitsets and exact rational fractions,
no floating-point threshold, external data, archived certificate replay,
CI dispatch or physical experiment. Both commands completed with exit 0.

From this directory:

```bash
python3.12 -B certificate.py
python3.12 -B verify_cone.py
```

Compare stdout to [results.json](results.json) and
[cone_results.json](cone_results.json). The files are deterministic.
The written proofs, not the finite enumeration, establish the
general statements on their declared domains.

| Check family | Coverage |
|---|---:|
| Main exact assertion conditions (overlapping) | 12,997,685 |
| Cone exact assertion conditions (overlapping) | 23,236 |
| Combined assertion conditions | 13,020,921 |
| Main finite relation/origin case instances | 2,486 |
| Cases with exhaustive reachable-prefix DP (up to five roles) | 2,484 |
| Main tested relation instances across enumerated families | 1,190, plus two eight-cycle origin cases |
| Cone admitted relation/marked-set cases | 3,199 |
| Reachable prefixes across main exhaustive cases | 202,488 |
| Complete atomic proof orders, exact aggregate DP count | 63,946,358 |

Counts deliberately include repeated/overlapping checks across cases;
these are not independent experiments, independent theorem proofs,
or unique physical systems. Relation families overlap. The atomic
proof-order figure is an exact combinatorial count by subset DP,
not 63 million separately executed schedules.

## Census

* All loopless simple undirected graphs on 1–4 roles, all initial
  cuts; all symmetric {-1,0,1}-weighted loopless graphs on 3 roles,
  all cuts; all loopless directed binary graphs on 3 roles, all cuts.
* All 1,024 simple undirected five-role graphs, the canonical
  one-cell origin. For each main small case compute all partitions,
  exact rational residual profiles on the admissible cut interval,
  minimal supports, least closure, blocked closures, all reachable
  prefix sets and counts of strict atomic proof schedules.
* All role permutations of all 64 simple four-role graphs and
  all 15 initial cuts: 23,040 covariance checks of the SRC map.
* Main orientation-lift eight-cycle (anchor and no anchor) uses
  all partitions to build supports, exact blocked closures and
  parallel depths; **no exhaustive eight-role atomic proof-order DP**.
* Cone census: all simple undirected graphs up to four roles (from
  two) and all signed loopless directed graphs up to three roles
  (from two), all nonempty proper marked sets; retain only the
  equal-unmarked-row-sum cases, plus the explicit signed cancellation
  witness. Shortest distances are computed independently of cut
  refinement. The nonnegative sharp part is tested only when
  the nonnegative premise holds.

Main certificate independently checks rational residual equality
against integer row profiles, cut/logic correspondence, mandatory
precedence against all reachable prefixes, the sharp latest
position, attainable integer intervals, confluence, path
diamonds, reachable unions, count additivity (all prefix pairs
up to four roles; blocked/empty/full anchors on five roles).
The five-role witness's 38,304 order count is checked again by
enumerating permutations of its seven roots and inserting the two
remaining assertions after the first full support. Neither the
independent combinatorial count nor the graph rules assume an
event clock. The eight-cycle witness verifies 18 pair assertions,
depth counts 10/6/2 and 92 compulsory ordered pairs. The unmarked
eight-cycle produces none.

Unequal rational anchored durations with the same causal comparisons
are negative controls. The signed cone witness has an available
nonzero path yet no observable residue at its initial cut. The
physical realization/clock calibration problem is deliberately
not part of the pass conditions.

## SHA-256

```text
c06954cb7d03c400f026b0c2279e7b1ce70df66e5e20047d52f600147c478c94  certificate.py
e6781dbe2ed671b2e35b43f73749be6fb28865bf7712327179c30e107eaf283d  results.json
aa6b949079b5a88866724e6df92e81009e750a6259ddddf58c9086478988cd13  verify_cone.py
730dc763af10e962dd2ada839b756d507c850090f90292dd5ace6eada5478514  cone_results.json
```
