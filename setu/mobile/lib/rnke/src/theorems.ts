/**
 * RNKE Theorem Capsules
 *
 * Each capsule names one security property and classifies it as one of:
 *
 *   MATHEMATICAL       — follows from the algorithm structure alone; no
 *                        assumptions about primitives, OS, or network.
 *   TESTED             — verified by the test suite but not formally proven.
 *   ASSUMED_PRIMITIVE  — relies on a cryptographic primitive being correct;
 *                        we import audited libraries but do not re-prove them.
 *   RUNTIME_DEPENDENT  — holds only under OS/runtime guarantees we cannot
 *                        prove in user-space (e.g. memory isolation).
 *
 * Each capsule provides an invariant() function that throws if the given
 * RecognitionResult violates the stated property.  Invariants are designed
 * to be called in tests, not on every production message.
 */

import type { RecognitionResult } from './states.ts';
import { RecognitionObligation } from './states.ts';

export type TheoremClassification =
  | 'MATHEMATICAL'
  | 'TESTED'
  | 'ASSUMED_PRIMITIVE'
  | 'RUNTIME_DEPENDENT';

export interface TheoremCapsule {
  name:           string;
  classification: TheoremClassification;
  statement:      string;
  /** Audited libraries or OS guarantees this theorem relies on (if any). */
  coveredBy:      string[];
  /** Throws AssertionError if the invariant is violated by the given result. */
  invariant(result: RecognitionResult): void;
}

function assertFalse(condition: boolean, message: string): void {
  if (condition) throw new Error(`Theorem violation: ${message}`);
}
function assertTrue(condition: boolean, message: string): void {
  if (!condition) throw new Error(`Theorem violation: ${message}`);
}

export const Theorems = {

  RECOGNITION_BEFORE_COMMIT: {
    name:           'RECOGNITION_BEFORE_COMMIT',
    classification: 'MATHEMATICAL',
    statement:      'Plaintext is returned if and only if the COMMITTED obligation has closed.',
    coveredBy:      [],
    invariant(result) {
      if (result.ok) {
        assertTrue(result.obligation === RecognitionObligation.COMMITTED,
          'ok result must have obligation COMMITTED');
        assertTrue(typeof result.plaintext === 'string',
          'ok result must include plaintext');
      } else {
        assertFalse(
          'plaintext' in result && (result as { plaintext?: unknown }).plaintext !== undefined,
          'failure result must not include plaintext');
      }
    },
  } satisfies TheoremCapsule,

  TAMPER_CUT: {
    name:           'TAMPER_CUT',
    classification: 'ASSUMED_PRIMITIVE',
    statement:      'A message with a modified ciphertext or nonce produces a MAC failure ' +
                    'and CUT:MAC_FAILURE; the session is terminated.',
    coveredBy:      ['tweetnacl (NaCl XSalsa20-Poly1305) — NaCl audit; widely reviewed',
                     '@noble/hashes HKDF-SHA256 — Trail of Bits audit 2022'],
    invariant(result) {
      // Invariant: if a result is CUT with MAC_FAILURE, ok must be false.
      if (!result.ok && result.rejectionReason === 'MAC_FAILURE') {
        assertTrue(result.obligation === RecognitionObligation.CUT,
          'MAC_FAILURE must produce CUT not REFUTED');
      }
    },
  } satisfies TheoremCapsule,

  REPLAY_CUT: {
    name:           'REPLAY_CUT',
    classification: 'MATHEMATICAL',
    statement:      'A replayed message (counter < Nr for the same DH epoch) is rejected ' +
                    'with REFUTED:REPLAY before reaching the decrypt call.',
    coveredBy:      [],
    invariant(result) {
      if (!result.ok && result.rejectionReason === 'REPLAY') {
        assertTrue(result.obligation === RecognitionObligation.REFUTED,
          'REPLAY must produce REFUTED');
      }
    },
  } satisfies TheoremCapsule,

  RECIPIENT_EXCLUSIVITY: {
    name:           'RECIPIENT_EXCLUSIVITY',
    classification: 'TESTED',
    statement:      'When participants is non-empty, a message received by a party whose ' +
                    'public key is not in participants is rejected with REFUTED:NOT_RECIPIENT.',
    coveredBy:      ['X25519 session key binding (tweetnacl scalarMult)'],
    invariant(result) {
      if (!result.ok && result.rejectionReason === 'NOT_RECIPIENT') {
        assertTrue(result.obligation === RecognitionObligation.REFUTED,
          'NOT_RECIPIENT must produce REFUTED');
      }
    },
  } satisfies TheoremCapsule,

  VALID_KEY_EPOCH: {
    name:           'VALID_KEY_EPOCH',
    classification: 'MATHEMATICAL',
    statement:      'A skip count exceeding RNKE_MAX_SKIP (50) produces CUT:KEY_EPOCH_EXCEEDED ' +
                    'before reaching the decrypt call.',
    coveredBy:      [],
    invariant(result) {
      if (!result.ok && result.rejectionReason === 'KEY_EPOCH_EXCEEDED') {
        assertTrue(result.obligation === RecognitionObligation.CUT,
          'KEY_EPOCH_EXCEEDED must produce CUT');
      }
    },
  } satisfies TheoremCapsule,

  FORWARD_SECRECY: {
    name:           'FORWARD_SECRECY',
    classification: 'ASSUMED_PRIMITIVE',
    statement:      'Compromising the current ratchet state does not reveal past message keys, ' +
                    'because each chain key is advanced by HMAC and erased after use.',
    coveredBy:      ['Signal Double Ratchet spec §2.2',
                     '@noble/hashes HMAC-SHA256 — Trail of Bits audit 2022',
                     'tweetnacl secretbox erase (fill(0)) — RUNTIME_DEPENDENT on GC timing'],
    invariant(_result) {
      // Forward secrecy is a state-evolution property, not per-result.
      // Verified by the compromise-snapshot test in tests/rnke.test.ts.
    },
  } satisfies TheoremCapsule,

  POST_COMPROMISE_RECOVERY: {
    name:           'POST_COMPROMISE_RECOVERY',
    classification: 'ASSUMED_PRIMITIVE',
    statement:      'After a DH ratchet step both chain keys are renewed from fresh ephemeral ' +
                    'DH output; an adversary who captured the previous state cannot derive ' +
                    'future message keys.',
    coveredBy:      ['Signal Double Ratchet spec §2.3',
                     'X25519 computational Diffie-Hellman assumption (tweetnacl scalarMult)'],
    invariant(_result) {
      // PCR is a state-evolution property verified by the DR test suite.
    },
  } satisfies TheoremCapsule,

  RELAY_BLINDNESS: {
    name:           'RELAY_BLINDNESS',
    classification: 'MATHEMATICAL',
    statement:      'The relay API server receives only ciphertext + nonce + public header; ' +
                    'plaintext and private key material never reach the relay.',
    coveredBy:      ['E2EE design: encryption at source before transit'],
    invariant(_result) {
      // Architectural property; cannot be asserted on a per-result basis.
    },
  } satisfies TheoremCapsule,

  CERT_CHAIN_TAMPER: {
    name:           'CERT_CHAIN_TAMPER',
    classification: 'TESTED',
    statement:      'Mutating any retained certificate breaks the SHA-256 hash chain; ' +
                    'verifyChain() returns the broken index and appendCert() throws ' +
                    'ChainTamperError on a mismatched previousCertHash.',
    coveredBy:      ['SHA-256 collision resistance — ASSUMED_PRIMITIVE',
                     '@noble/hashes sha256 — Trail of Bits audit 2022'],
    invariant(_result) {
      // Chain tamper is a chain-state property; tested by the cert-chain-tamper suite.
    },
  } satisfies TheoremCapsule,

  PROVIDER_FAILURE: {
    name:           'PROVIDER_FAILURE',
    classification: 'TESTED',
    statement:      'If the injected decryptFn throws, the kernel issues CUT:PROVIDER_FAILURE ' +
                    'and returns a failure result; no plaintext is returned.',
    coveredBy:      [],
    invariant(result) {
      if (!result.ok && result.rejectionReason === 'PROVIDER_FAILURE') {
        assertTrue(result.obligation === RecognitionObligation.CUT,
          'PROVIDER_FAILURE must produce CUT');
        assertFalse(
          'plaintext' in result,
          'PROVIDER_FAILURE result must not include plaintext');
      }
    },
  } satisfies TheoremCapsule,

  MONOTONIC_OBLIGATIONS: {
    name:           'MONOTONIC_OBLIGATIONS',
    classification: 'MATHEMATICAL',
    statement:      'Each selected obligation closes in order. EMK sessions require PATH_RECOGNIZED ' +
                    'between DECRYPTABLE and COMMITTED.',
    coveredBy:      [],
    invariant(result) {
      const ORDER = [
        RecognitionObligation.NULL,
        RecognitionObligation.RECEIVED,
        RecognitionObligation.INTENDED_RECIPIENT,
        RecognitionObligation.FRESH,
        RecognitionObligation.VALID_KEY_EPOCH,
        RecognitionObligation.DECRYPTABLE,
        RecognitionObligation.PATH_RECOGNIZED,
        RecognitionObligation.COMMITTED,
      ];
      // A successful result must end with COMMITTED as the last obligation.
      if (result.ok) {
        assertTrue(result.obligation === RecognitionObligation.COMMITTED,
          'successful recognition must reach COMMITTED');
      }
      // Inspect the certHash only if available — we cannot re-derive closedObligations
      // from the hash alone, so this invariant is exercised in unit tests.
    },
  } satisfies TheoremCapsule,

  PERSISTENCE_BEFORE_ACK: {
    name:           'PERSISTENCE_BEFORE_ACK',
    classification: 'MATHEMATICAL',
    statement:      'context.commit(newState) is called and must succeed before plaintext ' +
                    'is returned to the caller.  If commit throws, the kernel returns ' +
                    'CUT:PERSISTENCE_FAILURE with no plaintext.',
    coveredBy:      [],
    invariant(result) {
      if (!result.ok && result.rejectionReason === 'PERSISTENCE_FAILURE') {
        assertTrue(result.obligation === RecognitionObligation.CUT,
          'PERSISTENCE_FAILURE must produce CUT');
        assertFalse('plaintext' in result, 'PERSISTENCE_FAILURE must not expose plaintext');
      }
    },
  } satisfies TheoremCapsule,

} as const satisfies Record<string, TheoremCapsule>;

export type TheoremName = keyof typeof Theorems;
