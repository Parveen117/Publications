/**
 * RNKE Security Event Chain
 *
 * Append-only, locally-retained chain of RecognitionCertificates linked
 * by SHA-256 hashes.  Provides tamper-evidence: mutating any stored
 * certificate breaks the chain and is detected by verifyChain().
 *
 * Bounded at MAX_CHAIN_ENTRIES (1000). After pruning, the retained suffix
 * can be checked internally. A trusted checkpoint covers its first link
 * only when the matching first entry is still present.
 *
 * This module performs NO cryptographic operations on secret material.
 * The only hash function used here is sha256 from @noble/hashes, applied
 * to the already-computed certificate fields — ASSUMED_PRIMITIVE per theorems.ts.
 */

import type { RecognitionCertificate } from './certificate.ts';
import { GENESIS_HASH, certificateDigest } from './certificate.ts';

/** Maximum number of entries retained before pruning. */
export const MAX_CHAIN_ENTRIES = 1000;

/** Portion of entries retained after a prune (kept from the tail). */
const RETAIN_ON_PRUNE = 800;

export interface ChainEntry {
  cert:       RecognitionCertificate;
  entryIndex: number;
}

export class ChainTamperError extends Error {
  constructor(public readonly brokenAtIndex: number) {
    super(`Security event chain tampered at entry index ${brokenAtIndex}`);
    this.name = 'ChainTamperError';
  }
}

export class SecurityEventChain {
  private entries: ChainEntry[] = [];
  private _lastHash: string;

  constructor(private readonly checkpoint: string = GENESIS_HASH) {
    if (!/^[0-9a-f]{64}$/.test(checkpoint)) throw new Error('Invalid RNKE checkpoint');
    this._lastHash = checkpoint;
  }
  private _totalAppended = 0;

  /** Hash of the most recently appended certificate (initial checkpoint if empty). */
  lastHash(): string {
    return this._lastHash;
  }

  /** Total certificates ever appended (including pruned ones). */
  get totalAppended(): number {
    return this._totalAppended;
  }

  /** Current number of retained entries. */
  get size(): number {
    return this.entries.length;
  }

  /**
   * Append a certificate to the chain.
   * Validates that cert.previousCertHash matches lastHash() before appending.
   * Throws ChainTamperError if the link is broken.
   * Prunes if size exceeds MAX_CHAIN_ENTRIES.
   */
  appendCert(cert: RecognitionCertificate): void {
    if (cert.previousCertHash !== this._lastHash) {
      throw new ChainTamperError(this._totalAppended);
    }
    const entry: ChainEntry = { cert, entryIndex: this._totalAppended };
    this.entries.push(entry);
    this._lastHash = cert.currentCertHash;
    this._totalAppended += 1;

    if (this.entries.length > MAX_CHAIN_ENTRIES) {
      this._prune();
    }
  }

  /**
   * Verify the integrity of the retained chain suffix.
   * Returns the index of the first broken entry, or null if intact.
   * Does not throw; purely read-only.
   */
  verifyChain(): number | null {
    for (let i = 0; i < this.entries.length; i++) {
      const entry = this.entries[i];
      if (entry.entryIndex === 0 && entry.cert.previousCertHash !== this.checkpoint) return 0;
      const recomputed = certificateDigest(entry.cert);
      if (recomputed !== entry.cert.currentCertHash) {
        return entry.entryIndex;
      }
      // Check link to predecessor within retained window
      if (i > 0) {
        const prev = this.entries[i - 1];
        if (entry.cert.previousCertHash !== prev.cert.currentCertHash) {
          return entry.entryIndex;
        }
      }
    }
    const last = this.entries[this.entries.length - 1];
    if (last && last.cert.currentCertHash !== this._lastHash) return last.entryIndex;
    return null;
  }

  /** Copy the entry list. Certificate objects remain shared. */
  getEntries(): ChainEntry[] {
    return this.entries.slice();
  }

  /** Prune oldest entries; retain RETAIN_ON_PRUNE from the tail. */
  private _prune(): void {
    this.entries = this.entries.slice(-RETAIN_ON_PRUNE);
  }
}
