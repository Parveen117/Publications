# SETU — full web messaging app

[Open the live SETU web app](https://connect-code-montydabas.replit.app/) · [Open the Publications launch page](index.html)

SETU is a browser-based messaging app. It lets a person create an identity with a display name, exchange a SETU code, make a mutual connection and converse in the browser without entering a phone number. The live web app and its relay service are hosted together at the first link. The HTML launch page in this folder is the public entry under Publications; it does **not** contain or host the relay or the private application source.

## How to use

1. Open the live app and create your identity.
2. Exchange SETU codes with the person you want to talk to.
3. Confirm the connection in the app and open the conversation.

## Scope and provenance

- **Application:** full browser frontend and relay are maintained separately in the owner's private `Connect-Code` project. This publication points to the running service and does not expose private backend, credentials or key material.
- **Public inspection:** the independent [SETU Connect v1 protocol challenge](https://github.com/Parveen117/Red-team-Challenge/tree/main/setu_connect_v1) publishes a standalone browser demonstration, attack rules and executable tests. It is a bounded demonstration, not a certification of the live messaging service.
- **Availability:** the app link depends on the separately hosted SETU service; the publication page alone cannot send or receive messages. The web app was opened and its onboarding was observed on 8 December 2026.
