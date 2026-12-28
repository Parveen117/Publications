/**
 * SETU v2 pairing and message authorization. Keep all private keys on the device.
 * The routing ID is a fingerprint of an ML-DSA-65 public key. A display
 * name or six-character label is never an authenticator.
 */
import { PROFILE, anchor } from './curvature';
import { ml_kem768_x25519 as kem } from '@noble/post-quantum/hybrid.js';
import { ml_dsa65 as sig } from '@noble/post-quantum/ml-dsa.js';
import { sha256 } from '@noble/hashes/sha2.js';
import { hkdf } from '@noble/hashes/hkdf.js';
import { hmac } from '@noble/hashes/hmac.js';
import { bytesToHex } from '@noble/hashes/utils.js';
import nacl from 'tweetnacl';
import util from 'tweetnacl-util';
const { encodeBase64: b64, decodeBase64, decodeUTF8: utf8 } = util;

export const SUITE = 'SETU-2/XWing-MLKEM768-X25519/MLDSA65/HKDF-SHA256/EMK-1' as const;
export type Invite = { v: 2; c: typeof PROFILE; p: string; n: string };
export type KeyPair = { pub: string; sec: string };
export interface Offer {
  suite: typeof SUITE;
  initiatorPub: string;
  responderPub: string;
  initiatorRatchetPub: string;
  signingKey: string;
  kemKey: string;
  signature: string;
}
export interface Answer {
  suite: typeof SUITE;
  sessionId: string;
  responderRatchetPub: string;
  signingKey: string;
  kemCiphertext: string;
  confirmation: string;
  signature: string;
}
export interface Session {
  id: string;
  status: 'pending' | 'active';
  offer: Offer;
  answer?: Answer;
}
export interface Pending {
  id: string;
  peer: string;
  me: string;
  kemSecret: string;
  ratchet: KeyPair;
}

function check(ok: unknown): asserts ok {
  if (!ok) throw new Error('Invalid SETU v2 pairing');
}
function exactFields(o: unknown, keys: string[]) {
  check(o && typeof o === 'object' && !Array.isArray(o));
  check(
    Object.keys(o).length === keys.length &&
      keys.every((k) => Object.prototype.hasOwnProperty.call(o, k)),
  );
}
function bytes(s: string, len: number) {
  check(typeof s === 'string' && s.length === 4 * Math.ceil(len / 3));
  const raw = decodeBase64(s);
  check(raw.length === len && b64(raw) === s);
  return raw;
}
function requireDH(p: string) {
  // Reject non-canonical encodings and low-order X25519 inputs.
  const u = bytes(p, 32);
  check((u[31] & 128) === 0);
  check(u[31] !== 127 || u[0] < 237 || u.subarray(1, 31).some((b) => b !== 255));
  check(nacl.scalarMult(new Uint8Array(32), u).some(Boolean));
}
function digest(purpose: string, ...fields: string[]) {
  // Ordered, length-delimited by JSON string escaping. All cryptographic
  // fields are fixed-length canonical base64 or hexadecimal.
  return sha256(utf8(JSON.stringify([SUITE, purpose, ...fields])));
}
const fingerprint = (pk: string) => b64(digest('identity', pk));
export const newSeed = () => b64(nacl.randomBytes(32));
function withSigningKey<T>(seed: string, use: (key: KeyPairBytes) => T) {
  const raw = bytes(seed, 32);
  try {
    const key = sig.keygen(raw);
    try {
      return use(key);
    } finally {
      key.secretKey.fill(0);
    }
  } finally {
    raw.fill(0);
  }
}
type KeyPairBytes = ReturnType<typeof sig.keygen>;
export const identityId = (seed: string) =>
  withSigningKey(seed, (key) => fingerprint(b64(key.publicKey)));

export function buildQRPayload(id: string, name: string) {
  bytes(id, 32);
  return JSON.stringify({ v: 2, c: PROFILE, p: id, n: Array.from(name.trim()).slice(0, 64).join('') });
}
export function parseQRPayload(text: string): Invite | null {
  try {
    check(typeof text === 'string' && text.length <= 1024);
    const q = JSON.parse(text) as Invite;
    exactFields(q, ['v', 'c', 'p', 'n']);
    check(
      q.v === 2 &&
        q.c === PROFILE &&
        typeof q.n === 'string' &&
        q.n.trim() &&
        Array.from(q.n).length <= 64,
    );
    bytes(q.p, 32);
    return q;
  } catch {
    return null;
  }
}
export function displayCode(id: string) {
  return 'SETU-' + bytesToHex(bytes(id, 32)).slice(0, 6).toUpperCase();
}
function offerDigest(o: Omit<Offer, 'signature'>) {
  return digest('offer', o.initiatorPub, o.responderPub, o.initiatorRatchetPub, o.signingKey, o.kemKey);
}
function transcript(a: Omit<Answer, 'confirmation' | 'signature'>) {
  // sessionId commits to the complete unsigned offer.
  return digest('answer', a.sessionId, a.responderRatchetPub, a.signingKey, a.kemCiphertext);
}
function signedAnswer(a: Omit<Answer, 'signature'>) {
  return digest('finished', b64(transcript(a)), a.confirmation);
}

// Bind both directions to the same verified offer digest and signed answer.
export function pairingAnchor(answer: Answer) {
  return anchor('pairing', SUITE, answer.sessionId, b64(signedAnswer(answer)));
}

export function verifyOffer(o: Offer, peer?: string) {
  exactFields(o, [
    'suite',
    'initiatorPub',
    'responderPub',
    'initiatorRatchetPub',
    'signingKey',
    'kemKey',
    'signature',
  ]);
  check(o.suite === SUITE && o.initiatorPub !== o.responderPub);
  check(peer === undefined || peer === o.responderPub);
  bytes(o.responderPub, 32);
  const pk = bytes(o.signingKey, 1952);
  check(fingerprint(o.signingKey) === o.initiatorPub);
  requireDH(o.initiatorRatchetPub);
  const k = bytes(o.kemKey, 1216);
  requireDH(b64(k.subarray(1184)));
  const hash = offerDigest(o);
  check(sig.verify(bytes(o.signature, 3309), hash, pk));
  return bytesToHex(hash);
}

export function verifyAnswer(id: string, responderId: string, a: Answer) {
  exactFields(a, [
    'suite',
    'sessionId',
    'responderRatchetPub',
    'signingKey',
    'kemCiphertext',
    'confirmation',
    'signature',
  ]);
  check(a.suite === SUITE && a.sessionId === id && /^[0-9a-f]{64}$/.test(id));
  const pk = bytes(a.signingKey, 1952);
  check(fingerprint(a.signingKey) === responderId);
  requireDH(a.responderRatchetPub);
  requireDH(b64(bytes(a.kemCiphertext, 1120).subarray(1088)));
  bytes(a.confirmation, 32);
  check(sig.verify(bytes(a.signature, 3309), signedAnswer(a), pk));
}

export function createOffer(seed: string, peer: string, ratchet: KeyPair) {
  bytes(peer, 32);
  return withSigningKey(seed, (key) => {
    const signingKey = b64(key.publicKey);
    const me = fingerprint(signingKey);
    check(peer !== me);
    const ephemeral = kem.keygen();
    try {
      const bare = {
        suite: SUITE,
        initiatorPub: me,
        responderPub: peer,
        signingKey,
        initiatorRatchetPub: ratchet.pub,
        kemKey: b64(ephemeral.publicKey),
      } as const;
      const hash = offerDigest(bare);
      const offer: Offer = { ...bare, signature: b64(sig.sign(hash, key.secretKey)) };
      const pending: Pending = {
        id: bytesToHex(hash),
        peer,
        me,
        ratchet,
        kemSecret: b64(ephemeral.secretKey),
      };
      return { offer, pending };
    } finally {
      ephemeral.secretKey.fill(0);
    }
  });
}

function derive(secret: Uint8Array, hash: Uint8Array) {
  const key = (label: string) => hkdf(sha256, secret, hash, utf8(SUITE + '/' + label), 32);
  const root = key('root'),
    confirm = key('confirmation'),
    compare = key('safety');
  try {
    return {
      sessionKey: b64(root),
      confirmation: b64(hmac(sha256, confirm, hash)),
      safetyNumber: bytesToHex(compare.subarray(0, 20)).toUpperCase().match(/.{8}/g)!.join(' '),
    };
  } finally {
    root.fill(0);
    confirm.fill(0);
    compare.fill(0);
    secret.fill(0);
  }
}

export function answerOffer(seed: string, id: string, o: Offer, ratchet: KeyPair) {
  return withSigningKey(seed, (key) => {
    const signingKey = b64(key.publicKey);
    check(id === verifyOffer(o, fingerprint(signingKey)));
    const result = kem.encapsulate(bytes(o.kemKey, 1216));
    const bare = {
      suite: SUITE,
      sessionId: id,
      signingKey,
      responderRatchetPub: ratchet.pub,
      kemCiphertext: b64(result.cipherText),
    } as const;
    const { sessionKey, safetyNumber, confirmation } = derive(result.sharedSecret, transcript(bare));
    const confirmed = { ...bare, confirmation };
    const answer: Answer = {
      ...confirmed,
      signature: b64(sig.sign(signedAnswer(confirmed), key.secretKey)),
    };
    return { answer, sessionKey, safetyNumber };
  });
}

export function finishOffer(pending: Pending, session: Session) {
  const { id, offer, answer } = session;
  check(id === pending.id && session.status === 'active' && answer);
  check(offer.initiatorPub === pending.me && offer.initiatorRatchetPub === pending.ratchet.pub);
  check(verifyOffer(offer, pending.peer) === id);
  verifyAnswer(id, pending.peer, answer);
  const secret = bytes(pending.kemSecret, 32);
  try {
    const shared = kem.decapsulate(bytes(answer.kemCiphertext, 1120), secret);
    const { sessionKey, safetyNumber, confirmation } = derive(shared, transcript(answer));
    check(nacl.verify(bytes(answer.confirmation, 32), bytes(confirmation, 32)));
    return { sessionKey, safetyNumber, remote: answer.responderRatchetPub };
  } finally {
    secret.fill(0);
  }
}

// An observer of the relay knows both public routing identifiers. Authenticate
// writes before the relay advances counters. The receiver still authenticates
// the ciphertext end to end with the message key.
export interface WireMessage {
  sessionId: string;
  senderPub: string;
  ratchetPub: string;
  pn: number;
  msgN: number;
  nonce: string;
  ciphertext: string;
  counter: number;
}
export type Submission = WireMessage & { signature: string };
function submissionDigest(m: WireMessage) {
  return digest(
    'submit',
    m.sessionId,
    m.senderPub,
    m.ratchetPub,
    String(m.pn),
    String(m.msgN),
    m.nonce,
    m.ciphertext,
    String(m.counter),
  );
}
export function authorizeSubmission(seed: string, m: WireMessage): Submission {
  return withSigningKey(seed, (key) => {
    check(fingerprint(b64(key.publicKey)) === m.senderPub);
    return { ...m, signature: b64(sig.sign(submissionDigest(m), key.secretKey)) };
  });
}
export function verifySubmission(session: Session, m: Submission): WireMessage {
  exactFields(m, [
    'sessionId',
    'senderPub',
    'ratchetPub',
    'pn',
    'msgN',
    'nonce',
    'ciphertext',
    'counter',
    'signature',
  ]);
  check(session.status === 'active' && session.answer && session.id === m.sessionId);
  const { offer, answer } = session;
  check(offer.suite === SUITE && answer.suite === SUITE && answer.sessionId === m.sessionId);
  const signingKey = m.senderPub === offer.initiatorPub ? offer.signingKey : answer.signingKey;
  check(
    (m.senderPub === offer.initiatorPub || m.senderPub === offer.responderPub) &&
      fingerprint(signingKey) === m.senderPub,
  );
  check([m.pn, m.msgN, m.counter].every((n) => Number.isSafeInteger(n) && n >= 0 && n <= 0x7fffffff));
  check(m.counter > 0);
  bytes(m.nonce, 24);
  requireDH(m.ratchetPub);
  check(typeof m.ciphertext === 'string' && m.ciphertext.length >= 24 && m.ciphertext.length <= 240000);
  const ct = decodeBase64(m.ciphertext);
  check(ct.length >= 16 && b64(ct) === m.ciphertext);
  const { signature, ...wire } = m;
  check(sig.verify(bytes(signature, 3309), submissionDigest(wire), bytes(signingKey, 1952)));
  return wire;
}
