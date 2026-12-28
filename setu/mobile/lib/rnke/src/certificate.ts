/**
 * RNKE Recognition Certificate
 *
 * A privacy-preserving, tamper-evident record issued for every recognition
 * attempt (success or failure).  Contains no plaintext or key material.
 * All session/message identifiers are SHA-256 pseudonyms derived from data
 * already computed by the caller — no new cryptographic operations are
 * performed on secret material.
 *
 * The only crypto in this file is ONE SHA-256 call per certificate to produce
 * the currentCertHash from the other already-known fields.
 *
 * Primitive: sha256 from @noble/hashes — imported audited library.
 *   Audit citation: Trail of Bits (2022) — ASSUMED_PRIMITIVE per theorems.ts
 */

import { sha256 } from '@noble/hashes/sha2.js';
import type { RecognitionObligation, RejectionReason, WireEnvelope } from './states.ts';

/** Sentinel hash used as previousCertHash for the genesis certificate. */
export const GENESIS_HASH = '0'.repeat(64);

/** Original certificate format for recognition without an EMK commitment. */
export const PROTOCOL_VERSION = 'SETU-RNKE-v1';

/**
 * A privacy-preserving recognition certificate.
 * Written to the SecurityEventChain; never transmitted to the relay.
 */
export interface RecognitionCertificate {
  protocolVersion:   string;
  /** Local EMK path commitment, included only after successful path verification. */
  pathCommitment?: string;
  /** SHA-256 hex of the caller-supplied sessionPseudonym (pre-hashed by caller). */
  sessionPseudonym:  string;
  /** SHA-256 hex of (header.dh + ":" + header.n + ":" + nonce) — unique per message, no plaintext. */
  messageIdentity:   string;
  /** SHA-256 hex of header.dh — identifies the ratchet key epoch without revealing the key. */
  keyEpoch:          string;
  /** Message counter from the wire header (public in the DR spec). */
  counter:           number;
  /** Obligations that closed before this certificate was issued. */
  closedObligations: RecognitionObligation[];
  /** Present only on failure. */
  rejectionReason?:  RejectionReason;
  /** Hash of the preceding certificate in the chain (GENESIS_HASH if first). */
  previousCertHash:  string;
  /** SHA-256 hex of all above fields concatenated — produced by makeCertificate. */
  currentCertHash:   string;
  /** Milliseconds since Unix epoch at issuance — for log correlation only. */
  issuedAtMs:        number;
}

/** Hex-encode a Uint8Array. */
function toHex(bytes: Uint8Array): string {
  return Array.from(bytes, b => b.toString(16).padStart(2, '0')).join('');
}

/**
 * Derive pseudonymous message identity from wire envelope fields.
 * Inputs are all public-header values already known to the relay;
 * this hashes them together for a compact, unlinkable local identifier.
 * ONE sha256 call — no secret material involved.
 */
export function hashMessageIdentity(wire: WireEnvelope): string {
  const raw = `${wire.header.dh}:${wire.header.n}:${wire.nonce}`;
  return toHex(sha256(new TextEncoder().encode(raw)));
}

/**
 * Derive pseudonymous key-epoch identifier from the DH ratchet public key.
 * The public key is transmitted in plaintext by the DR spec; hashing it
 * gives a compact stable identifier without storing the raw key.
 * ONE sha256 call.
 */
export function hashKeyEpoch(dhPub: string): string {
  return toHex(sha256(new TextEncoder().encode(dhPub)));
}

/**
 * Issue a RecognitionCertificate.
 *
 * Performs exactly ONE sha256 call to compute currentCertHash over the
 * concatenation of all other fields.  All inputs are derived from data
 * already computed by the ratchet or supplied by the caller.
 */
export function makeCertificate(opts: {
  sessionPseudonym:  string;
  messageIdentity:   string;
  keyEpoch:          string;
  counter:           number;
  closedObligations: RecognitionObligation[];
  rejectionReason?:  RejectionReason;
  previousCertHash:  string;
  pathCommitment?: string;
}): RecognitionCertificate {
  const { pathCommitment } = opts;
  if (pathCommitment !== undefined && !/^[0-9a-f]{64}$/.test(pathCommitment)) {
    throw new Error('Invalid path commitment');
  }
  const fields = {
    ...opts,
    protocolVersion: pathCommitment === undefined ? PROTOCOL_VERSION : 'SETU-RNKE-v2/EMK-1',
    issuedAtMs: Date.now(),
  };
  return { ...fields, currentCertHash: certificateDigest(fields) };
}

/** Shared by issuance and event-chain replay. Preserve the v1 byte format. */
export function certificateDigest(c: Omit<RecognitionCertificate, 'currentCertHash'>): string {
  const fields = [
    c.protocolVersion, c.sessionPseudonym, c.messageIdentity, c.keyEpoch,
    c.counter, c.closedObligations.join(','), c.rejectionReason ?? '',
    c.previousCertHash, c.issuedAtMs,
  ];
  if (c.pathCommitment !== undefined) fields.push(c.pathCommitment);
  return toHex(sha256(new TextEncoder().encode(fields.join('|'))));
}
