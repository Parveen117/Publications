/**
 * RNKE — Recognition-before-commit kernel public API.
 *
 * Consumers import from this entry point.  The ratchet implementations
 * (client/lib/ratchet.ts and lib/setu-pq/src/ratchet.ts)
 * are NOT imported here; callers inject their platform's ratchetDecrypt.
 */

export { RNKE_MAX_SKIP, RecognitionObligation } from './states.ts';
export type {
  WireEnvelope,
  RatchetStateShape,
  RecognitionContext,
  DecryptFn,
  RecognitionResult,
  RecognitionSuccess,
  RecognitionFailure,
  RejectionReason,
} from './states.ts';

export {
  GENESIS_HASH,
  PROTOCOL_VERSION,
  makeCertificate,
  hashMessageIdentity,
  hashKeyEpoch,
} from './certificate.ts';
export type { RecognitionCertificate } from './certificate.ts';

export {
  MAX_CHAIN_ENTRIES,
  SecurityEventChain,
  ChainTamperError,
} from './event-chain.ts';
export type { ChainEntry } from './event-chain.ts';

export { recognitionReceive, benchmarkRecognitionOverhead } from './kernel.ts';

export { Theorems } from './theorems.ts';
export type { TheoremCapsule, TheoremClassification, TheoremName } from './theorems.ts';
