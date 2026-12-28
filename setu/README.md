# SETU · Mobile and web

**[SETU Mobile v2 for Android and iOS](mobile/README.md)** is now available as a public source preview with a local test relay and 49 automated tests. The mobile client creates a random device identity. A full QR invitation and a safety-number comparison let two people pair without exchanging phone numbers.

[Run the mobile client](mobile/README.md#run-the-native-client) · [View the code](mobile/client/app/) · [Read the EMK checks](mobile/EMK.md) · [Download the offline demo](https://github.com/Parveen117/Publications/raw/refs/heads/main/setu/mobile/index.html)

## Choose what to try

| Version | What runs | Connection |
| --- | --- | --- |
| [Mobile v2 source](mobile/) | Android and iOS clients, hybrid pairing, encrypted text, EMK checks, RNKE receipts and document proofs | Chat uses a reachable test relay. Document signing works offline. |
| [Mobile browser experiment](mobile/index.html) | Two disposable identities on one device. Change the delivery counter and retry the original. | Works offline after download. Open the file in a browser. |
| [Existing SETU web app](https://connect-code-montydabas.replit.app/) | Separately hosted browser messaging | Requires the existing hosted service and relay. |
| [SETU Connect v1](https://github.com/Parveen117/Red-team-Challenge/tree/main/setu_connect_v1) | Earlier standalone protocol challenge | Follow the v1 instructions in that repository. |

## Web app

1. [Open the existing web app](https://connect-code-montydabas.replit.app/) and create a display name.
2. Exchange SETU codes with the person you want to talk to.
3. Confirm the connection and open the conversation.

The [launch page](index.html) links to the web service and mobile preview. The web app’s onboarding was observed on 8 December 2026. The mobile source publication does not upgrade that service or earlier APKs. The mobile test results apply to the source here. Physical-device validation and independent security review remain pending.
