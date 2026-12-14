/** Offline document proofs use their own seed, independent of messaging. */
import { ml_dsa65 } from '@noble/post-quantum/ml-dsa.js';
import { sha256 } from '@noble/hashes/sha2.js';
import { bytesToHex } from '@noble/hashes/utils.js';
import nacl from 'tweetnacl';
import util from 'tweetnacl-util';
import { anchor, certifyPath, inspectPath, PROFILE, type PathCertificate, type Steps } from './curvature';
import { newSeed } from './handshake';
import type { Vault } from './index';

const { encodeBase64: b64, decodeBase64: decode } = util;
export const PRIOR_PROOF_SCHEME = 'SETU-DOCUMENT-2/ML-DSA-65/SHA-512';
const scheme = `${PRIOR_PROOF_SCHEME}/${PROFILE}` as const;
const keyName = 'setu_document_seed_v2';
type Metadata = { fileName: string; fileSize: number; signerName: string; signedAt: string };
type Fields = Metadata & { sha512: string; signerPublicKey: string };
export type PriorDocumentCertificate = Fields & {
  v: 2;
  scheme: typeof PRIOR_PROOF_SCHEME;
  signature: string;
};
export type DocumentCertificate = Fields & {
  v: 2;
  scheme: typeof scheme;
  path: PathCertificate;
  signature: string;
};
export type LegacyCertificate = Fields & { v: 1; signature: string };
function documentSteps(c: Fields): Steps {
  return [
    anchor('document', scheme),
    anchor('signer', c.signerPublicKey),
    anchor('file', c.fileName, c.fileSize),
    anchor('attestation', c.signerName, c.signedAt),
    anchor('sha512', c.sha512),
  ];
}

function payload(c: Fields, path: PathCertificate | null) {
  if (
    ![c.fileName, c.signerName, c.signedAt].every(
      (x) => typeof x === 'string' && x.length > 0 && x.length <= 1024,
    ) ||
    !Number.isSafeInteger(c.fileSize) ||
    c.fileSize < 0 ||
    new Date(c.signedAt).toISOString() !== c.signedAt
  ) {
    throw new Error('Invalid certificate metadata');
  }
  return new TextEncoder().encode(
    JSON.stringify([
      path ? scheme : PRIOR_PROOF_SCHEME,
      c.fileName,
      c.fileSize,
      c.sha512,
      c.signerPublicKey,
      c.signerName,
      c.signedAt,
      ...(path ? [path.profile, path.steps, path.commitment] : []),
    ]),
  );
}
export function proofFingerprint(cert: Pick<Fields, 'signerPublicKey'>) {
  return bytesToHex(sha256(decode(cert.signerPublicKey)))
    .toUpperCase()
    .match(/.{8}/g)!
    .join(' ');
}
export function signProof(seed: string, hash: Uint8Array, meta: Metadata): DocumentCertificate {
  if (hash.length !== 64) throw new Error('Expected SHA-512');
  const raw = decode(seed);
  try {
    const pair = ml_dsa65.keygen(raw);
    try {
      const fields: Fields = {
        fileName: meta.fileName,
        fileSize: meta.fileSize,
        signerName: meta.signerName,
        signedAt: meta.signedAt,
        sha512: b64(hash),
        signerPublicKey: b64(pair.publicKey),
      };
      const path = certifyPath(documentSteps(fields));
      const signature = b64(ml_dsa65.sign(payload(fields, path), pair.secretKey));
      return { ...fields, v: 2, scheme, path, signature };
    } finally {
      pair.secretKey.fill(0);
    }
  } finally {
    raw.fill(0);
  }
}
export function verifyProof(cert: DocumentCertificate, hash: Uint8Array, size: number) {
  return verifyDocument(cert, hash, size, scheme);
}
// Separate read-only verifier. A failed EMK check never triggers a legacy retry.
export function verifyPriorProof(cert: PriorDocumentCertificate, hash: Uint8Array, size: number) {
  return verifyDocument(cert, hash, size, PRIOR_PROOF_SCHEME);
}
function verifyDocument(
  cert: DocumentCertificate | PriorDocumentCertificate,
  hash: Uint8Array,
  size: number,
  required: typeof scheme | typeof PRIOR_PROOF_SCHEME,
) {
  try {
    if (
      cert.v !== 2 ||
      cert.scheme !== required ||
      hash.length !== 64 ||
      b64(hash) !== cert.sha512 ||
      cert.fileSize !== size ||
      Object.keys(cert).length !== (required === scheme ? 10 : 9) ||
      cert.signerPublicKey.length !== 2604 ||
      cert.signature.length !== 4412
    )
      return false;
    const path = cert.scheme === scheme ? cert.path : null;
    if (required === scheme && !inspectPath(documentSteps(cert), path)?.ok) return false;
    const pk = decode(cert.signerPublicKey),
      signature = decode(cert.signature);
    return (
      pk.length === 1952 &&
      signature.length === 3309 &&
      b64(pk) === cert.signerPublicKey &&
      b64(signature) === cert.signature &&
      ml_dsa65.verify(signature, payload(cert, path), pk)
    );
  } catch {
    return false;
  }
}
// V1 signed only the digest. Never display its name or dates as authenticated.
export function verifyLegacyProof(cert: LegacyCertificate, hash: Uint8Array) {
  try {
    return (
      cert.v === 1 &&
      !('scheme' in cert) &&
      hash.length === 64 &&
      b64(hash) === cert.sha512 &&
      nacl.sign.detached.verify(hash, decode(cert.signature), decode(cert.signerPublicKey))
    );
  } catch {
    return false;
  }
}
export class DocumentSigner {
  private queue: Promise<unknown> = Promise.resolve();
  constructor(private vault: Vault) {}
  private run<T>(fn: () => Promise<T>) {
    const next = this.queue.catch(() => {}).then(fn);
    this.queue = next;
    return next;
  }
  sign(hash: Uint8Array, meta: Metadata) {
    return this.run(async () => {
      let seed = await this.vault.get(keyName);
      if (seed === null) {
        seed = newSeed();
        await this.vault.set(keyName, seed);
      }
      return signProof(seed, hash, meta);
    });
  }
  reset() {
    return this.run(() => this.vault.remove(keyName));
  }
}
