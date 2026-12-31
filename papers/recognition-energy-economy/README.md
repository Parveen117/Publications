# Recognition Energy Economy (REE)

**Global energy application — recognize only the distinctions that the service actually requires, while preserving trust and necessary memory.**

The programme links adaptive recognition, complementary memory, EMK, C-IEL, Recognition AI, Equilibria and Relational Internet. It proves finite service-equivalence and work/energy accounting conditions, including a strict net-saving gate, shared-event de-duplication and deployment/rebound bounds. It does not equate information with joules or establish measured global energy reduction.

- [REE-1–7 theorem and proofs](THEOREM.md)
- [Immutable upstream sources and evidence ledger](SOURCES.md)
- [Hardware benchmark protocol](HARDWARE.md)
- [Exact Python replay](certificate.py) and [frozen output](CERTIFICATE.json)

From the repository root, substitute this directory for PATH:
```sh
python -B -m unittest discover -s PATH -p certificate.py
python -OB -m unittest discover -s PATH -p certificate.py
python -B PATH/certificate.py
```

Exact synthetic replay: 8,192 fixed and 8,192 adaptive oracle comparisons (4,432 infeasible each); 256 box profiles with all 16 cost corners; 896 rank profiles; three multiplexer profiles with matched decision-tree optima. Negative controls include missing evidence, receipt blindness, restricted catalogue, hidden delayed memory, overlapping costs, overhead reversals and rebound. The small two-probe sweep has no strict adaptive advantage; the explicit three-probe multiplexer does versus fixed, ties matched adaptive, and reverses with enough setup overhead. No actual physical energy trials are included.


**[31 December — Circular recognition checkpoint pilot](crd_checkpoint/README.md).** Exact relative additive checkpoints of declared categories, matched conventional omit-last comparison, negative controls and certificate. Apply existing REE event-set interval algebra to eight omitted uint64 payload bytes and encode/decode overhead. Matched conventional omission has the same byte cost; overhead may outweigh avoided raw payload cost. No physical energy saving claimed.
