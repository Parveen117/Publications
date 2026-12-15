# H248 sources and controls

Local sources were checked against [Publications at ed1022d](https://github.com/Parveen117/Publications/tree/ed1022de9bd18f75689264ddaf8f3f266da24fc8).

- [H127, sections 1–4](../native-clockfree-balance-transport/THEOREM.md) gives moving balance and the criterion for equivalent routes. [CLD-1, section 2](../native-cut-local-dynamics/THEOREM.md) fixes the forward connection sign. [CID-D2, section 6](../native-cut-transport-feedback/THEOREM.md) separates a returning cut and generator from a returning transport.
- [CHD-1](../native-cut-generated-history/THEOREM.md) retains a larger coherent record. [CRC-1, sections 1, 5 and 6](../native-cut-record-completeness/THEOREM.md) gives the target criterion, reflection products and endpoint collisions. H248 implements signed responses by closed moving projectors and asks only for a specified order bit.
- [R36 (36.5)](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md), [H246](../native-two-moving-cuts/THEOREM.md) and [H247](../native-cut-potential-and-inertia/THEOREM.md) fix the products, potential and proposed acceleration. [H205](../native-complementary-cut-spin-current-area/THEOREM.md) is used only for the conditional marked comparison.
- B. Simon, [Twelve Tales in Mathematical Physics](https://arxiv.org/pdf/2011.12335#page=130), equations (10.7)–(10.9), discusses Kato projection transport. M. Boyle, R. Owen and H. P. Pfeiffer, [A geometric approach to the precession of compact binaries](https://arxiv.org/pdf/1110.2965#page=13), reviews the unit quaternion double cover and rotation half angle. These are background for the smooth connection and real dimension argument.

Run `python3.12 papers/native-moving-zero-passenger/verify_exact.py`
with SymPy. The [checker](verify_exact.py) derives the polar links from
projectors alone on the displayed steps. It checks the six-step order
pair, every prefix balance, the carried receiver, projection losses,
two distinct words with identical maps, arbitrary-angle readout algebra
and the sign of the lift at each end. The general dimension obstruction
and perturbation estimate use the written proofs.
