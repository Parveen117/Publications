/**
 * RNKE Recognition Kernel
 *
 * Lightweight fail-closed wrapper over the existing Double Ratchet.
 *
 * Key design rules (per spec):
 *   1. No crypto is re-executed solely to generate the certificate.
 *      FRESH and VALID_KEY_EPOCH gates use only counter arithmetic.
 *      DECRYPTABLE gate calls the injected decryptFn once — that is the
 *      same call that would happen without the kernel.
 *   2. Plaintext is returned only after COMMITTED closes.
 *   3. Any gate failure produces a certificate and returns immediately;
 *      no plaintext is ever returned on failure.
 *   4. The ratchet implementation is not imported here — callers inject
 *      their platform's ratchetDecrypt to avoid duplicate bundling.
 */

import { makeCertificate, hashMessageIdentity, hashKeyEpoch } from './certificate.ts';
import { SecurityEventChain } from './event-chain.ts';
import {
  RecognitionObligation,
  RNKE_MAX_SKIP,
  type DecryptFn,
  type WireEnvelope,
  type RatchetStateShape,
  type RecognitionContext,
  type RecognitionResult,
  type RejectionReason,
} from './states.ts';

// ─── Internal helpers ─────────────────────────────────────────────────────────

function isValidWire(w: unknown): w is WireEnvelope {
  if (!w || typeof w !== 'object') return false;
  const env = w as Record<string, unknown>;
  if (!env['header'] || typeof env['header'] !== 'object') return false;
  const h = env['header'] as Record<string, unknown>;
  return (
    typeof h['dh'] === 'string'    && h['dh'].length > 0 &&
    typeof h['pn'] === 'number'    && Number.isFinite(h['pn']) && h['pn'] >= 0 &&
    typeof h['n']  === 'number'    && Number.isFinite(h['n'])  && h['n']  >= 0 &&
    typeof env['nonce']      === 'string' && env['nonce'].length      > 0 &&
    typeof env['ciphertext'] === 'string' && env['ciphertext'].length > 0
  );
}

function buildResult(
  ok:              boolean,
  obligation:      RecognitionObligation,
  rejectionReason: RejectionReason | undefined,
  plaintext:       string | undefined,
  closedObligations: RecognitionObligation[],
  wire:            WireEnvelope | null,
  context:         RecognitionContext,
  chain:           SecurityEventChain,
  pathCommitment?: string,
): RecognitionResult {
  const sessionPseudonym = context.sessionPseudonym;
  const msgId    = wire ? hashMessageIdentity(wire) : '0'.repeat(64);
  const keyEpoch = wire ? hashKeyEpoch(wire.header.dh) : '0'.repeat(64);
  const counter  = wire?.header.n ?? -1;
  const prevHash = chain.lastHash();

  const cert = makeCertificate({
    sessionPseudonym,
    messageIdentity:   msgId,
    keyEpoch,
    counter,
    closedObligations,
    rejectionReason,
    previousCertHash:  prevHash,
    ...(pathCommitment === undefined ? {} : { pathCommitment }),
  });

  try {
    chain.appendCert(cert);
  } catch {
    // Chain tamper detected on append — do not suppress, let it propagate
    // to signal infrastructure-level integrity violation.
    throw new Error(`RNKE: event-chain integrity violation during certificate append (${cert.currentCertHash.slice(0, 8)}…)`);
  }

  if (ok) {
    return {
      ok:         true,
      obligation: RecognitionObligation.COMMITTED,
      plaintext:  plaintext!,
      certHash:   cert.currentCertHash,
    };
  }
  return {
    ok:              false,
    obligation:      obligation as RecognitionObligation.REFUTED | RecognitionObligation.CUT,
    rejectionReason: rejectionReason!,
    certHash:        cert.currentCertHash,
  };
}

// ─── Public API ───────────────────────────────────────────────────────────────

/**
 * Attempt to recognize a received wire envelope.
 *
 * Gates (in order):
 *   RECEIVED           — structural validation (no crypto)
 *   INTENDED_RECIPIENT — myPub ∈ participants (no crypto; skipped if participants is [])
 *   FRESH              — counter not behind Nr for this DH epoch (arithmetic only)
 *   VALID_KEY_EPOCH    — skip count ≤ RNKE_MAX_SKIP (arithmetic only)
 *   DECRYPTABLE        — decryptFn returns non-null (the single crypto call)
 *   PATH_RECOGNIZED    — required when the caller selects the EMK profile
 *   COMMITTED          — context.commit(newState) succeeds
 *
 * Returns RecognitionSuccess (plaintext included) or RecognitionFailure.
 * In both cases a RecognitionCertificate is appended to `chain`.
 *
 * @param state     Current ratchet state (not mutated — caller persists the new one via commit)
 * @param wire      Received envelope
 * @param context   Session context including commit callback
 * @param chain     Append-only security event chain for this session
 * @param decryptFn Injected ratchetDecrypt from the caller's platform ratchet implementation
 */
export function recognitionReceive(
  state:     RatchetStateShape,
  wire:      unknown,
  context:   RecognitionContext,
  chain:     SecurityEventChain,
  decryptFn: DecryptFn,
): RecognitionResult {
  const closed: RecognitionObligation[] = [RecognitionObligation.NULL];

  // ── Gate: RECEIVED ─────────────────────────────────────────────────────────
  if (!isValidWire(wire)) {
    return buildResult(false, RecognitionObligation.REFUTED, 'MALFORMED', undefined, closed, null, context, chain);
  }
  closed.push(RecognitionObligation.RECEIVED);

  // ── Gate: INTENDED_RECIPIENT ───────────────────────────────────────────────
  // Skipped when participants array is empty (2-party session; exclusivity is
  // guaranteed by the session key binding both identities).
  if (context.participants.length > 0 && !context.participants.includes(context.myPub)) {
    return buildResult(false, RecognitionObligation.REFUTED, 'NOT_RECIPIENT', undefined, closed, wire, context, chain);
  }
  closed.push(RecognitionObligation.INTENDED_RECIPIENT);

  // ── Gates: FRESH + VALID_KEY_EPOCH (arithmetic only, no crypto) ────────────
  const skipKey = `${wire.header.dh}:${wire.header.n}`;
  const inCache = Object.prototype.hasOwnProperty.call(state.MKSKIPPED, skipKey);

  if (!inCache) {
    const isDhStep = wire.header.dh !== (state.DHr ?? '');

    if (!isDhStep) {
      // Same DH epoch —————————————————————————————————————————
      if (wire.header.n < state.Nr) {
        // Definite replay: counter is behind the current receiver index.
        return buildResult(false, RecognitionObligation.REFUTED, 'REPLAY', undefined, closed, wire, context, chain);
      }
      if (wire.header.n - state.Nr > RNKE_MAX_SKIP) {
        return buildResult(false, RecognitionObligation.CUT, 'KEY_EPOCH_EXCEEDED', undefined, closed, wire, context, chain);
      }
    } else {
      // DH ratchet step ————————————————————————————————————————
      // Check skip in current receiving chain up to header.pn.
      if (state.CKr !== null) {
        const prevSkip = wire.header.pn - state.Nr;
        if (prevSkip > RNKE_MAX_SKIP) {
          return buildResult(false, RecognitionObligation.CUT, 'KEY_EPOCH_EXCEEDED', undefined, closed, wire, context, chain);
        }
      }
      // After DH step Nr resets to 0; check skip in the new chain.
      if (wire.header.n > RNKE_MAX_SKIP) {
        return buildResult(false, RecognitionObligation.CUT, 'KEY_EPOCH_EXCEEDED', undefined, closed, wire, context, chain);
      }
    }
  }
  closed.push(RecognitionObligation.FRESH);
  closed.push(RecognitionObligation.VALID_KEY_EPOCH);

  // ── Gate: DECRYPTABLE (single ratchet call — same call as without RNKE) ────
  let decryptResult: { state: RatchetStateShape; plaintext: string } | null;
  try {
    decryptResult = decryptFn(state, wire);
  } catch (err) {
    // decryptFn must not throw under normal operation; if it does,
    // treat as a provider failure and cut the session.
    return buildResult(false, RecognitionObligation.CUT, 'PROVIDER_FAILURE', undefined, closed, wire, context, chain);
  }

  if (decryptResult === null) {
    // ratchetDecrypt returns null for: MAC failure, replay (double-check by ratchet),
    // or MAX_SKIP exceeded. Our arithmetic pre-checks above handle KEY_EPOCH and
    // FRESH; reaching here with null means the MAC failed.
    return buildResult(false, RecognitionObligation.CUT, 'MAC_FAILURE', undefined, closed, wire, context, chain);
  }
  closed.push(RecognitionObligation.DECRYPTABLE);

  let text = decryptResult.plaintext;
  let commitment: string | undefined;
  if (context.recognizePath) {
    let path: { text: string; commitment: string } | null;
    try {
      path = context.recognizePath(text);
    } catch {
      return buildResult(false, RecognitionObligation.CUT, 'PROVIDER_FAILURE', undefined, closed, wire, context, chain);
    }
    if (
      !path || typeof path.text !== 'string' || typeof path.commitment !== 'string' ||
      !/^[a-f0-9]{64}$/.test(path.commitment)
    ) {
      return buildResult(false, RecognitionObligation.REFUTED, 'PATH_MISMATCH', undefined, closed, wire, context, chain);
    }
    text = path.text;
    commitment = path.commitment;
    closed.push(RecognitionObligation.PATH_RECOGNIZED);
  }

  // ── Gate: COMMITTED ────────────────────────────────────────────────────────
  try {
    context.commit(decryptResult.state);
  } catch {
    return buildResult(false, RecognitionObligation.CUT, 'PERSISTENCE_FAILURE', undefined, closed, wire, context, chain);
  }
  closed.push(RecognitionObligation.COMMITTED);

  return buildResult(true, RecognitionObligation.COMMITTED, undefined, text, closed, wire, context, chain, commitment);
}

/**
 * Benchmark helper: measure per-message recognition overhead in microseconds.
 * Excludes network latency and ratchet crypto (those are measured separately).
 * Returns { p50, p95, p99, maxUs, iterations }.
 */
export function benchmarkRecognitionOverhead(
  iterations: number,
  sampleFn:   () => void,
): { p50: number; p95: number; p99: number; maxUs: number; iterations: number } {
  const samples: number[] = [];
  for (let i = 0; i < iterations; i++) {
    const t0 = performance.now();
    sampleFn();
    samples.push((performance.now() - t0) * 1000); // microseconds
  }
  samples.sort((a, b) => a - b);
  const pct = (p: number) => samples[Math.floor(samples.length * p / 100)] ?? 0;
  return {
    p50:        pct(50),
    p95:        pct(95),
    p99:        pct(99),
    maxUs:      samples[samples.length - 1] ?? 0,
    iterations,
  };
}
