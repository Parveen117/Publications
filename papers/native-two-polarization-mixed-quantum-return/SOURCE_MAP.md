# Source and review map — QG-H139

| Source | Imported input | Boundary |
| --- | --- | --- |
| [H137 two-polarization exact wave](../native-two-polarization-active-zero/THEOREM.md) | Classical two-component active-null source and shared metric | Its noncompact exact geometry is not the periodic quantum regulator |
| [H87 Maxwell–ADM balance](../native-maxwell-thermo-balance/THEOREM.md) | Canonical single-polarization matter Hamiltonian and momentum density | Second independent polarization is added in the flat slice |
| [H89 chiral mode quantum gate](../native-chiral-balance-quantum-gate/THEOREM.md) | One-mode second-class bracket, bare positive cost and its exact representation limit | Floors add only for the chosen independent unreduced oscillators |
| [H97 silent current local return](../native-silent-current-local-return/THEOREM.md) | Full current Fock Virasoro \(c=1\), two-creation norm \(1/2\) | Sharp one-mode vacuum witness is not full-mode Virasoro closure |
| [H108 two-chirality mixed return](../native-two-chirality-mixed-return/THEOREM.md) | Common orientation and H/D mode normalization, mixed \((m^3-m)/6\) for one flavor | H139 adds a genuinely independent polarization copy, not a gravitational counterterm |
| [H70 geometric Fourier return](../native-next-order-fourier-quantum-bracket/THEOREM.md), [H84 order-five covariance](../native-formal-weyl-contact-cancellation/THEOREM.md) | Independent gravitational operator gates | Matter central charge alone cannot decide coupled quantum gravity |
| [H138 paired-event operator record](../native-paired-event-polarization-record/THEOREM.md) | Source orientation survives an intensity cut | Its finite event rotation is not this Fock quantization |

**Focused derivation.** Add the two independent H89/H97 current
algebras at the same coupling and x-period. Each chirality has two
copies of the \(c=1\) normal-ordered stress algebra, hence central
coefficient \((m^3-m)/6\). Reversing the minus Fourier orientation
and expanding H108's H/D sum and difference gives zero c-number
in H–H and D–D but \((m^3-m)/3\) in D–H. On the vacuum,
the two orthogonal first-mode pair states each have norm squared
\(1/2\); both chiralities account for the mixed \(m=2\) coefficient
two. The two unreduced positive mode costs each have H89's bare
\(\hbar_*k\) floor. These are exact algebraic deductions under the
chosen regulator and domain, not numerical tests or a new general
claim about central charges.

An independent focused Python 3.12.16 SymPy matrix check used the
first-mode occupation basis 0,1,2 for each of the two silent
flavors. It constructed \(L_{-2}^+|0\rangle\) and confirmed its
exact norm squared is 1, with orthogonal flavor pair states. This
finite check corroborates H139.7 only; it does not certify the
full-mode Virasoro identities.

**Open gate.** Specify a joint gravity–matter operator ordering and
common invariant/physical domain, including all local constraint
smearings, Gauss conditions and a boundary regulator. Test whether
the full mixed and normal algebra closes with the actual metric
structure functions; keep H70's omitted-mode return and H84's
order-five contact distinct. No physical Planck scale, universal
vacuum energy, empirical quantum metric or full quantum-gravity
result is derived by adding matter species.
