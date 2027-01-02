# SETU v2 · Curvature-Safe Cryptography

**SETU Mobile v2 public source preview · 14 December 2026.** Suppose the sender submits message 7 and the relay returns the same encrypted bytes marked as message 8. The ratchet can still authenticate the encrypted bytes because this outer counter is separate from its chain position. SETU reconstructs the expected path, finds the mismatch and withholds the text. A retry with the original counter can still open with the same unused message key.

## What each recipient checks

A path is an ordered set of five commitments to protocol data. The sender places them inside the encrypted message. The recipient uses local pairing state, the authenticated message and the delivery fields to reconstruct all five independently. The path describes what the protocol processed. Physical network routing, authorship and a document's editing history are outside its scope.

| Stage | Text conversation | Mobile document proof |
| --- | --- | --- |
| 1 | Verified offer digest and signed answer transcript, bound to the suite | Document scheme including EMK-1 |
| 2 | Ordered sender and recipient fingerprints under this pairing | Document signing public key |
| 3 | Ratchet public key and previous chain length | Signed filename and byte count |
| 4 | Ratchet message index and sender submission counter | Claimed signer name and timestamp |
| 5 | Exact text, including whitespace and Unicode | SHA-512 digest of the selected file |

The [path builder](lib/setu-pq/src/message-path.ts) uses SHA-256 over UTF-8 JSON arrays containing the profile, a stage label and the ordered values. The path commitment hashes the five digests in order with a separate label. The complete certificate contains the profile, five digests and commitment. Arithmetic scores never enter the keys, signatures or wire format.

For text, XSalsa20-Poly1305 protects the body including the path. The relay verifies an ML-DSA-65 submission signature and stores the envelope without that signature. A receiver checks the ratchet authentication and the path. The relay receives no plaintext digest or RNKE receipt. Sender and recipient still have to compare the safety number on an independent channel.

For [document proofs](lib/setu-pq/src/proofs.ts), ML-DSA-65 signs both the fields and the ordered path. Verification checks the actual file digest and byte count, reconstructs the path and verifies the signature. A valid signature alone cannot make an inconsistent path pass. Compare the signing key fingerprint separately. The filename, signer name and time are signed claims. Anyone given the proof can read the metadata and the digest.

## Why SETU compares paths

The [original EMK equations](https://github.com/Parveen117/Cryptography-Recognition-Ledger-Systems/blob/2b06c29673917dea06896951f21dd31a160ac905/crypto_native_ledger_pro/curvature_safe.py) map digest values to phases, signs and a packet with parallel and perpendicular determinant components. The [reference demo](https://github.com/Parveen117/Cryptography-Recognition-Ledger-Systems/blob/2b06c29673917dea06896951f21dd31a160ac905/demo_curvature_safe_summary.md) gives the following results, rounded here.

| Fixture | Absolute κ | Recognition residue | Reference classification |
| --- | ---: | ---: | --- |
| Clean | 6.165056 | 0 | ACTIONABLE_RESIDUE |
| Altered | 6.526711 | 0.51171875 | ACTIONABLE_RESIDUE |

The [TypeScript implementation](lib/setu-pq/src/curvature.ts) preserves this absolute calculation in `referenceCurvature` for comparison. Applying the demo's absolute cutoff would reject the clean example too. SETU therefore uses a separate comparison profile called EMK-1.

1. Compute the EMK packet for each path. Its two determinant components are Δ∥ = a² − b² and Δ⊥ = c² − d². The interior epoch and position digests jointly contribute to the phase input.
2. Compare corresponding phases with wrapped differences. Evaluate rotation curvature, holonomy of the phase offsets, transitive phase residue, adjacent sign changes, the difference in Δ⊥ and the normalized bit distance between the recomputed commitments.
3. Require recognition, an exact match for each of the five digests and an exact match for the supplied commitment. Even a zero curvature score cannot override a changed commitment. Malformed, shortened and reordered paths fail.

Equal paths have zero deviation by construction. The exact checks already enforce equality. The geometric quantities describe deviations and provide diagnostics. They supply no separate proof of quantum resistance. The security of pairing, signatures and message confidentiality depends on the underlying cryptography, trusted clients and key handling.

## Receipt and recovery

The [RNKE kernel](lib/rnke/src/kernel.ts) checks the authenticated body before committing state. Each accepted message records the path commitment, the obligations completed, the previous receipt hash and the new receipt hash. The local chain follows acceptance order, including messages arriving out of order. Every chat direction starts with its own checkpoint. The sender sees no claim of delivery.

The [client](lib/setu-pq/src/index.ts) stores the ratchet state and the latest receipt hash together before releasing text to the UI. A mismatch leaves that message's key and checkpoint untouched. A failed secure write releases no text. Receipts accompany received messages in separately encrypted local history. History and the secure state are separate writes, so an interrupted history save can leave a gap. The receipt is local evidence of what this client accepted. A compromised device can falsify local records. The chain offers no external timestamp or public ledger guarantee.

## Compatibility and review

Use a fresh EMK-1 invitation on both devices and compare all five safety-number groups. Previous live sessions stay read-only. Earlier ML-DSA-65 proofs and legacy Ed25519 proofs are labelled separately. A failed EMK proof never triggers a weaker verification attempt.

Run `pnpm test` from this folder. The [curvature cases](tests/setu-curvature.test.ts) exercise both reference fixtures, changed and missing stages, retries, restart, replay, storage failure, receipt modification and an independent OpenSSL document signer. The [local relay tests](tests/local-relay.test.ts) repeat a bidirectional exchange with the mobile storage adapter. See [setup, release checks and limits](README.md).

The [single-file experiment](index.html) illustrates the counter check with disposable local keys. Run the native test suite above to exercise the EMK-1 computations and RNKE chain.


## SCS-10 — computation-independent authorization safety (separate reference SDK)

[Written finite-model theorem, code-to-model refinement and complete assumptions](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/a02ce2868fe0b319c833569649f3e106fe3b68c7/sdk/SOVEREIGN_SAFETY.md) · [author verification and adverse controls](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/a02ce2868fe0b319c833569649f3e106fe3b68c7/sdk/SOVEREIGN_SAFETY_VERIFICATION.json) · [central SDK PR #82](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/pull/82). Under the independently protected local authorization and journal, complete effect mediation and atomic-append contracts, every admitted reference ledger effect preserves the declared invariant against arbitrary quantum-generated public byte inputs, irrespective of cryptographic hardness. This is a scoped integrity/authorization result, not an unconditional claim of message secrecy or unbreakable encryption. In particular no SETU handshake, ratchet, signatures, wallet, live assets or physical devices are changed or qualified by this result. A future operational SETU integration would need its own implementation refinement and complete mediation proof. Independently reproduce the central SDK using the pinned checkout and `python3.12 -B -m recognition_sdk.sovereign_safety --verify`. Independent proof review and physical qualification are not represented as completed.
