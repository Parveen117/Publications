/**
 * RNKE Recognition States
 *
 * Defines the ordered obligation gate sequence for message recognition.
 * Every obligation must close in order before plaintext is released.
 *
 * Design: this module contains only types and enums — no crypto, no I/O.
 */

/** Maximum stored skipped-message keys — must match the value in the ratchet implementations. */
export const RNKE_MAX_SKIP = 50;

/**
 * Ordered recognition obligations. Each gate must close before the next
 * is attempted. Plaintext is returned only after COMMITTED closes.
 */
export enum RecognitionObligation {
  NULL               = 'NULL',
  RECEIVED           = 'RECEIVED',
  INTENDED_RECIPIENT = 'INTENDED_RECIPIENT',
  FRESH              = 'FRESH',
  VALID_KEY_EPOCH    = 'VALID_KEY_EPOCH',
  DECRYPTABLE        = 'DECRYPTABLE',
  PATH_RECOGNIZED    = 'PATH_RECOGNIZED',
  COMMITTED          = 'COMMITTED',
  /** Terminal: message rejected; session continues. */
  REFUTED            = 'REFUTED',
  /** Terminal: session cut; no further messages accepted. */
  CUT                = 'CUT',
}

/** Reasons a message can be rejected (REFUTED) or the session cut (CUT). */
export type RejectionReason =
  | 'MALFORMED'            // wire envelope missing required fields
  | 'NOT_RECIPIENT'        // myPub not in session participants
  | 'REPLAY'               // counter already processed (REFUTED)
  | 'KEY_EPOCH_EXCEEDED'   // skip count > RNKE_MAX_SKIP (CUT)
  | 'MAC_FAILURE'          // authentication failure (CUT)
  | 'PATH_MISMATCH'        // authenticated payload failed its required path check
  | 'PERSISTENCE_FAILURE'  // commit threw / returned false (CUT);
  | 'PROVIDER_FAILURE';    // injected decrypt function threw (CUT)

/**
 * Wire envelope matching RatchetEnvelope in
 * lib/setu-pq/src/ratchet.ts.
 * The caller injects its decrypt function.
 */
export interface WireEnvelope {
  header: {
    dh: string;  // sender's current DH ratchet public key (base64)
    pn: number;  // messages sent in previous sending chain
    n:  number;  // 0-based message number in current sending chain
  };
  nonce:      string; // base64, 24 bytes
  ciphertext: string; // base64, XSalsa20-Poly1305 output
}

/**
 * Minimal ratchet state shape required by the recognition kernel.
 * Duck-typed to accept both ratchet implementations without importing either.
 */
export interface RatchetStateShape {
  DHr:       string | null;
  Nr:        number;
  CKr:       string | null;
  MKSKIPPED: Record<string, string>;
  [key: string]: unknown; // DHs, RK, CKs, Ns, PN are present but not read here
}

/**
 * Context supplied by the caller for each recognition attempt.
 */
export interface RecognitionContext {
  /** Caller's public participant ID (base64). Used for INTENDED_RECIPIENT gate. */
  myPub: string;
  /**
   * All participants' public IDs for this session.
   * Pass [] to skip the INTENDED_RECIPIENT gate (e.g. in a 2-party session
   * where recipient exclusivity is guaranteed by the session key itself).
   */
  participants: string[];
  /**
   * Pseudonymous session identifier. Caller pre-hashes: e.g. sha256hex(sessionId).
   * Written into the certificate — never the raw sessionId.
   */
  sessionPseudonym: string;
  /** When installed, validate the authenticated body before advancing any state. */
  recognizePath?(body: string): { text: string; commitment: string } | null;
  /**
   * Persist the post-decryption state or stage it inside a private transaction.
   * With asynchronous storage, hold the entire result inside that transaction
   * until the ratchet and receipt checkpoint are durable.
   * MUST be called synchronously. Throw on failure; the kernel catches and
   * issues a CUT:PERSISTENCE_FAILURE certificate.
   */
  commit(newState: RatchetStateShape): void;
}

/**
 * Injectable decrypt function — matches the ratchetDecrypt signature from
 * both ratchet implementations.
 */
export type DecryptFn = (
  state: RatchetStateShape,
  wire:  WireEnvelope,
) => { state: RatchetStateShape; plaintext: string } | null;

/** Returned when recognition succeeds (obligation === COMMITTED). */
export interface RecognitionSuccess {
  ok:          true;
  obligation:  RecognitionObligation.COMMITTED;
  plaintext:   string;
  certHash:    string; // hex SHA-256 of the issued RecognitionCertificate
}

/** Returned when recognition fails at any gate. */
export interface RecognitionFailure {
  ok:              false;
  obligation:      RecognitionObligation.REFUTED | RecognitionObligation.CUT;
  rejectionReason: RejectionReason;
  certHash:        string;
}

export type RecognitionResult = RecognitionSuccess | RecognitionFailure;
