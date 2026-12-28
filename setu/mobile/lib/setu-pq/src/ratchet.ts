/** Shared SETU v2 message ratchet. Pairing supplies the hybrid root key. */
import { SUITE } from './handshake';
import nacl from 'tweetnacl';
import util from 'tweetnacl-util';
import { hmac } from '@noble/hashes/hmac.js';
import { sha256 } from '@noble/hashes/sha2.js';
import { hkdf } from '@noble/hashes/hkdf.js';

const { encodeBase64, decodeBase64 } = util;
export const MAX_SKIP = 50;

const ENC_RK = new TextEncoder().encode(SUITE + '/ratchet');

// secretbox has no AAD input. Bind the complete header through the
// message-key derivation so an edited previous-chain length also fails.
function messageInfo(header: RatchetHeader) {
  return new TextEncoder().encode(JSON.stringify([SUITE, 'message', header.dh, header.pn, header.n]));
}
const ZEROS32 = new Uint8Array(32);

export interface RatchetKeyPair {
  pub: string;
  sec: string;
}

export interface RatchetHeader {
  dh: string;
  pn: number;
  n: number;
}

export interface RatchetState {
  [key: string]: unknown;
  DHs: RatchetKeyPair;
  DHr: string | null;
  RK: string;
  CKs: string | null;
  CKr: string | null;
  Ns: number;
  Nr: number;
  PN: number;
  MKSKIPPED: Record<string, string>;
}

export interface RatchetEnvelope {
  header: RatchetHeader;
  nonce: string;
  ciphertext: string;
}

function kdfRK(rk: Uint8Array, dhOut: Uint8Array): { rk: Uint8Array; ck: Uint8Array } {
  const out = hkdf(sha256, dhOut, rk, ENC_RK, 64);
  return { rk: out.slice(0, 32), ck: out.slice(32) };
}

function kdfCK(ck: Uint8Array): { ck: Uint8Array; mk: Uint8Array } {
  const mk = hmac(sha256, ck, new Uint8Array([0x01]));
  const nextCK = hmac(sha256, ck, new Uint8Array([0x02]));
  return { ck: nextCK, mk };
}

function xdh(mySec: string, theirPub: string): Uint8Array {
  const dh = nacl.scalarMult(decodeBase64(mySec), decodeBase64(theirPub));
  if (!dh.some(Boolean)) throw new Error('Invalid ratchet key');
  return dh;
}

function encryptMK(
  mk: Uint8Array,
  plaintext: string,
  header: RatchetHeader,
): { nonce: string; ciphertext: string } {
  const ek = hkdf(sha256, mk, ZEROS32, messageInfo(header), 32);
  const nonce = nacl.randomBytes(nacl.secretbox.nonceLength);
  const ct = nacl.secretbox(new TextEncoder().encode(plaintext), nonce, ek);
  mk.fill(0);
  ek.fill(0);
  return { nonce: encodeBase64(nonce), ciphertext: encodeBase64(ct) };
}

function decryptMK(
  mk: Uint8Array,
  ciphertext: string,
  nonce: string,
  header: RatchetHeader,
): string | null {
  try {
    const ek = hkdf(sha256, mk, ZEROS32, messageInfo(header), 32);
    const opened = nacl.secretbox.open(decodeBase64(ciphertext), decodeBase64(nonce), ek);
    mk.fill(0);
    ek.fill(0);
    if (!opened) return null;
    return new TextDecoder().decode(opened);
  } catch {
    mk.fill(0);
    return null;
  }
}

export function generateRatchetKeyPair(): RatchetKeyPair {
  const kp = nacl.box.keyPair();
  return { pub: encodeBase64(kp.publicKey), sec: encodeBase64(kp.secretKey) };
}

export function initRatchetAsSender(
  sessionKey: string,
  myRatchetKP: RatchetKeyPair,
  theirRatchetPub: string,
): RatchetState {
  const dhOut = xdh(myRatchetKP.sec, theirRatchetPub);
  const { rk, ck } = kdfRK(decodeBase64(sessionKey), dhOut);
  dhOut.fill(0);
  return {
    DHs: myRatchetKP,
    DHr: theirRatchetPub,
    RK: encodeBase64(rk),
    CKs: encodeBase64(ck),
    CKr: null,
    Ns: 0,
    Nr: 0,
    PN: 0,
    MKSKIPPED: {},
  };
}

export function initRatchetAsReceiver(
  sessionKey: string,
  myRatchetKP: RatchetKeyPair,
  theirRatchetPub: string,
): RatchetState {
  const dhOut = xdh(myRatchetKP.sec, theirRatchetPub);
  const { rk, ck } = kdfRK(decodeBase64(sessionKey), dhOut);
  dhOut.fill(0);
  return {
    DHs: myRatchetKP,
    DHr: theirRatchetPub,
    RK: encodeBase64(rk),
    CKs: null,
    CKr: encodeBase64(ck),
    Ns: 0,
    Nr: 0,
    PN: 0,
    MKSKIPPED: {},
  };
}

export function ratchetEncrypt(
  state: RatchetState,
  plaintext: string | ((header: Readonly<RatchetHeader>) => string),
): { state: RatchetState; envelope: RatchetEnvelope } {
  let s = clone(state);
  if (s.CKs === null) {
    s.PN = s.Ns;
    s.Ns = 0;
    const freshKP = generateRatchetKeyPair();
    const dhOut = xdh(freshKP.sec, s.DHr!);
    const { rk, ck } = kdfRK(decodeBase64(s.RK), dhOut);
    dhOut.fill(0);
    s.DHs = freshKP;
    s.RK = encodeBase64(rk);
    s.CKs = encodeBase64(ck);
  }
  const { ck: nextCKs, mk } = kdfCK(decodeBase64(s.CKs!));
  const header: RatchetHeader = { dh: s.DHs.pub, pn: s.PN, n: s.Ns };
  s.CKs = encodeBase64(nextCKs);
  s.Ns += 1;
  // Compose the authenticated body only after the actual sending epoch is known.
  try {
    const body = typeof plaintext === 'string' ? plaintext : plaintext(header);
    const { nonce, ciphertext } = encryptMK(mk, body, header);
    return { state: s, envelope: { header, nonce, ciphertext } };
  } finally {
    mk.fill(0);
  }
}

export function ratchetDecrypt(
  state: RatchetState,
  envelope: RatchetEnvelope,
): { state: RatchetState; plaintext: string } | null {
  const { header, nonce, ciphertext } = envelope;
  if (![header.pn, header.n].every((v) => Number.isSafeInteger(v) && v >= 0 && v <= 0x7fffffff))
    return null;
  try {
    if (
      header.dh.length !== 44 ||
      encodeBase64(decodeBase64(header.dh)) !== header.dh ||
      decodeBase64(header.dh).length !== 32 ||
      !nacl.scalarMult(new Uint8Array(32), decodeBase64(header.dh)).some(Boolean)
    )
      return null;
  } catch {
    return null;
  }
  let s = clone(state);

  const skipKey = `${header.dh}:${header.n}`;
  if (Object.prototype.hasOwnProperty.call(s.MKSKIPPED, skipKey)) {
    const mk = decodeBase64(s.MKSKIPPED[skipKey]);
    delete s.MKSKIPPED[skipKey];
    const pt = decryptMK(mk, ciphertext, nonce, header);
    return pt === null ? null : { state: s, plaintext: pt };
  }

  if (header.dh !== s.DHr) {
    if (s.CKr !== null) {
      const skipped = skipKeys(s, s.DHr!, header.pn);
      if (skipped === null) return null;
      s = skipped;
    }
    s.PN = s.Ns;
    s.Ns = 0;
    s.Nr = 0;
    s.DHr = header.dh;
    const dhOut1 = xdh(s.DHs.sec, s.DHr);
    const { rk: rk1, ck: ck1 } = kdfRK(decodeBase64(s.RK), dhOut1);
    dhOut1.fill(0);
    s.RK = encodeBase64(rk1);
    s.CKr = encodeBase64(ck1);
    const freshKP = generateRatchetKeyPair();
    const dhOut2 = xdh(freshKP.sec, s.DHr);
    const { rk: rk2, ck: ck2 } = kdfRK(decodeBase64(s.RK), dhOut2);
    dhOut2.fill(0);
    s.DHs = freshKP;
    s.RK = encodeBase64(rk2);
    s.CKs = encodeBase64(ck2);
  }

  if (header.n > s.Nr) {
    const skipped = skipKeys(s, header.dh, header.n);
    if (skipped === null) return null;
    s = skipped;
  }
  if (header.n !== s.Nr) return null;
  if (s.CKr === null) return null;

  const { ck: nextCKr, mk } = kdfCK(decodeBase64(s.CKr));
  s.CKr = encodeBase64(nextCKr);
  s.Nr += 1;
  const pt = decryptMK(mk, ciphertext, nonce, header);
  return pt === null ? null : { state: s, plaintext: pt };
}

function skipKeys(state: RatchetState, dhKey: string, targetN: number): RatchetState | null {
  if (state.CKr === null) return state;
  if (targetN - state.Nr > MAX_SKIP) return null;
  const s = clone(state);
  let ck = decodeBase64(s.CKr!);
  while (s.Nr < targetN) {
    if (Object.keys(s.MKSKIPPED).length >= MAX_SKIP) {
      const oldest = Object.keys(s.MKSKIPPED)[0];
      decodeBase64(s.MKSKIPPED[oldest]).fill(0);
      delete s.MKSKIPPED[oldest];
    }
    const { ck: nextCK, mk } = kdfCK(ck);
    s.MKSKIPPED[`${dhKey}:${s.Nr}`] = encodeBase64(mk);
    mk.fill(0);
    ck = nextCK;
    s.Nr += 1;
  }
  s.CKr = encodeBase64(ck);
  return s;
}

function clone(s: RatchetState): RatchetState {
  return {
    DHs: { pub: s.DHs.pub, sec: s.DHs.sec },
    DHr: s.DHr,
    RK: s.RK,
    CKs: s.CKs,
    CKr: s.CKr,
    Ns: s.Ns,
    Nr: s.Nr,
    PN: s.PN,
    MKSKIPPED: { ...s.MKSKIPPED },
  };
}
