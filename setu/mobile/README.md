# SETU Mobile v2

**A QR invitation starts a conversation without either person giving the other a phone number.** The two devices compare a safety number before chat opens. After pairing, the receiving device checks five parts of each message together, including the sender’s counter. A changed counter can stop the same encrypted bytes from reaching the chat screen.

**Android and iOS source preview · 14 December 2026**

[Mobile client](client/app/) · [Protocol](lib/setu-pq/src/) · [Tests](tests/) · [Local test relay](relay/) · [Download the one-file demo](https://github.com/Parveen117/Publications/raw/refs/heads/main/setu/mobile/index.html)

## Try it in a minute

Open [index.html](index.html) from your clone in a current browser. On a phone, download the HTML and open it in a browser that runs local JavaScript. Tap **Send locally**, **Change the counter**, then **Retry original**. Watch the ciphertext fingerprint stay fixed. The receiver withholds the altered delivery and accepts the original.

This [standalone experiment](demo/experiment.mjs) runs two disposable participants on one device. It performs the hybrid key exchange, signs a sample submission and checks five values. Its QR is a demo identifier. Pair real installations with the QR on the native app’s **Connect** screen. The full native client also runs a ratchet, EMK checks, a local RNKE receipt chain and offline document signing.

## Clone only SETU and run the tests

Use Git, Node.js 24 with ML-KEM and ML-DSA support, and pnpm 10.34.10. The package uses a single workspace and a pinned dependency lockfile. No service account, API key or production database is needed. The first install downloads public dependencies.

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/Parveen117/Publications.git
cd Publications
git sparse-checkout set setu/mobile
cd setu/mobile
pnpm install --frozen-lockfile
pnpm run typecheck
pnpm test
```

If you already have a full clone, pull the latest `main` and start at `cd setu/mobile` from the repository root. In an existing sparse checkout first run `git sparse-checkout add setu/mobile`.

## Run the native client

Use two test installations. The supplied relay binds only to `127.0.0.1:8787`. The quickest setup uses a Mac with Xcode and an iOS Simulator, plus an Android emulator with Android Studio, JDK 17 and the Android SDK. Two Android devices connected by USB also work. Run the commands below from `setu/mobile`.

1. Start `pnpm run relay` in its own terminal. Keep it running.
2. Start your Android emulator or connect a development phone. Run `adb reverse tcp:8787 tcp:8787` to forward the relay port, then `pnpm run android`. For multiple Android targets, use `adb -s SERIAL reverse tcp:8787 tcp:8787` for each and select the intended device when building.
3. On macOS, use `pnpm run ios` for the iOS Simulator. If Metro is already running, reuse it with `pnpm run ios --no-bundler`. The simulator can reach the host loopback address directly.
4. Allow the local build tools to generate native projects on first launch. The preview uses Expo SDK 54 development builds. For a separately managed test service, set `EXPO_PUBLIC_RELAY_URL` to its HTTPS origin without a path before starting Metro. Never put secrets in that public variable.

The relay holds up to 16 sessions and the latest 32 encrypted deliveries per session in memory. Restarting it clears those sessions. Pair again with a fresh request. Use test messages and sample documents only. This fixture lacks the access controls, abuse controls and durable storage needed for internet deployment.

### Pair and send

1. On each installation choose a display name. The device creates a random signing identity locally.
2. On B open **Connect → Share My Code**. On A choose **Scan QR Code** or copy the **full invitation** from B and use **Paste invitation** on A. The short SETU label alone cannot start a session.
3. Accept the incoming request on B. In **Chat**, compare all five safety-number groups through a trusted channel. Confirm a match on each device. Stop if any group differs.
4. Send a sample text. On the receiving device, tap **EMK path verified** under the message to inspect its local RNKE receipt hash.
5. In **Proof**, sign a sample file. Transfer the complete certificate JSON and file to the verifier. Compare the signing-key fingerprint separately. The QR on this screen represents the document signing key for comparison.

The QR carries a public fingerprint, display name and protocol profile. Pairing and chat need a reachable relay. The local test can run over loopback without public internet after setup. Document proofs work offline.

## What the code checks

| Component | What to inspect |
| --- | --- |
| [Hybrid pairing](lib/setu-pq/src/handshake.ts) | ML-KEM-768 and X25519 establish a shared secret. ML-DSA-65 signs the offer, response and relay submissions. HKDF separates keys and the safety number. |
| [Message encryption](lib/setu-pq/src/ratchet.ts) | The hybrid secret initializes the ratchet. Later key changes use X25519. XSalsa20-Poly1305 protects each message body. |
| [EMK path](lib/setu-pq/src/message-path.ts) | Pairing, direction, key epoch, message position and text each have a digest inside the encrypted body. |
| [Recognition before release](lib/rnke/src/kernel.ts) | RNKE checks the authenticated body. The [client](lib/setu-pq/src/index.ts) saves the new ratchet and receipt head together before releasing text. Rejection preserves the valid retry. |
| [Offline documents](lib/setu-pq/src/proofs.ts) | A separate ML-DSA-65 key signs the file’s SHA-512 digest, metadata and EMK path. Earlier proof formats are labelled separately. |

[Why the EMK calculation compares two paths](EMK.md) · [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final) · [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)

## Reproduce the public checks

```sh
pnpm run build:demo
pnpm run export:mobile
```

The first command regenerates the single-file HTML. The second exports Android and iOS JavaScript bundles into `client/dist`. A signed APK, IPA or store release requires a separate native build and signing process.

| Public check | Result on 14 December 2026 |
| --- | --- |
| TypeScript checks for client, protocol, RNKE and test relay | Passed |
| [Pairing and storage](tests/setu-pq.test.ts), [curvature](tests/setu-curvature.test.ts), [RNKE](tests/rnke.test.ts), [local HTTP relay](tests/local-relay.test.ts) and [browser experiment](demo/demo.test.mjs) | 49 passed, 0 failed |
| Browser experiment with network access blocked | Passed at 320, 390 and 1300 pixel widths |
| Android and iOS bundle exports and native project generation | Passed with the preview template. A custom launcher icon is still pending. |

The tests include an independent OpenSSL responder and a valid ML-DSA signature over inconsistent document stages. They also cover a change to the counter after submission, an unchanged ciphertext, an accepted retry, a restarted client, an invalid receipt and a failed storage write.

## Security and scope

This is a public research preview. Physical-device validation and independent cryptographic review are pending. The hybrid pairing does not guarantee continuing post-quantum recovery after device compromise. A compromised endpoint can expose messages and alter local records. The relay can see routing metadata and delay or drop deliveries. A local receipt cannot identify a human or prove the physical network route. Use a new EMK-1 invitation on both devices. The [separately hosted web app](../README.md) and [earlier v1 challenge](https://github.com/Parveen117/Red-team-Challenge/tree/main/setu_connect_v1) have different scopes.

The public package contains the mobile source and a purpose-built local test relay. Production infrastructure, credentials, signing material and private history are excluded. The package manifest’s `private` flag prevents accidental npm publication. See the repository [rights notice](../../PATENT_NOTICE.md) and third-party notices embedded in the browser demo.


## SCS-10 — computation-independent authorization safety (separate reference SDK)

[Written finite-model theorem, code-to-model refinement and complete assumptions](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/a02ce2868fe0b319c833569649f3e106fe3b68c7/sdk/SOVEREIGN_SAFETY.md) · [author verification and adverse controls](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/a02ce2868fe0b319c833569649f3e106fe3b68c7/sdk/SOVEREIGN_SAFETY_VERIFICATION.json) · [central SDK PR #82](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/pull/82). Under the independently protected local authorization and journal, complete effect mediation and atomic-append contracts, every admitted reference ledger effect preserves the declared invariant against arbitrary quantum-generated public byte inputs, irrespective of cryptographic hardness. This is a scoped integrity/authorization result, not an unconditional claim of message secrecy or unbreakable encryption. In particular no SETU handshake, ratchet, signatures, wallet, live assets or physical devices are changed or qualified by this result. A future operational SETU integration would need its own implementation refinement and complete mediation proof. Independently reproduce the central SDK using the pinned checkout and `python3.12 -B -m recognition_sdk.sovereign_safety --verify`. Independent proof review and physical qualification are not represented as completed.
