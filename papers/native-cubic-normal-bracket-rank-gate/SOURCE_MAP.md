# QG-H158 — Sources and verification

H112 gives the transverse metric's normal rate and spatial weights.
H154 gives the reduced canonical bracket and electric correction.
H156 introduces the local derivative Hamiltonian. H157 determines
the spatially nonlocal second-order correction, fixes the adjusted
electric datum and gives one exactly evaluated cubic witness.
H158 computes the general cubic coefficient for that fixed H157 trial.
[H86](../native-thermo-adm-cotangent-bridge/THEOREM.md) ·
[H87](../native-maxwell-thermo-balance/THEOREM.md) ·
[H112](../native-normal-response-frame/THEOREM.md) ·
[H154](../native-second-order-normal-bracket-gate/THEOREM.md)

Run [verify_exact.py](verify_exact.py) with Python and SymPy. It
treats all spatial derivatives of the smooth profile as independent,
calculates the formal adjoint, and checks the highest differential
coefficient and constant-profile control. Exact finite Fourier tests
compare the full canonical expression with its differential-plus-mean
decomposition. They include a pair for which the mean-dependent
Hamiltonian contributes to the cubic bracket. The nonconstant-profile
infinite-rank conclusion follows from the supported-lapse proof,
which applies to all smooth periodic inputs in the stated family.

The final branch-extension lemma follows directly from the bare
normal variation of \(B\). Its function is to exhibit the
underdetermination of such restricted bracket tests. The local
differential and global kernels in that lemma are chosen to match
the calculated residual. A separate exact control compares bare ADM–Maxwell
with a deformation having vanishing first variation on the original family.
On neighboring constant-transverse-metric data both constraints vanish
pointwise, while the normal brackets differ by (H158.5). Independent action selection, off-family
closure and quantum representation require additional evidence.
