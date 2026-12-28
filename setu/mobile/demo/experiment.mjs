/**
 * Two local, disposable participants. This independent experiment has no
 * SETU network endpoints, app credentials or production wire compatibility.
 */
import { ml_kem768_x25519 as hybrid } from '@noble/post-quantum/hybrid.js';
import { ml_dsa65 as dsa } from '@noble/post-quantum/ml-dsa.js';
import { sha256 } from '@noble/hashes/sha2.js';
import { bytesToHex, concatBytes } from '@noble/hashes/utils.js';
import nacl from 'tweetnacl';

const utf = new TextEncoder();
const read = new TextDecoder('utf-8', { fatal: true });
const pack = (v) => utf.encode(JSON.stringify(v));
const digest = (v) => bytesToHex(sha256(v));
const scope = 'SETU-LOCAL-DEMO-1';
const id = (publicKey) => digest(concatBytes(utf.encode(scope), publicKey));
const transcript = (mail) =>
  pack([
    scope,
    mail.sender,
    mail.receiver,
    mail.epoch,
    mail.counter,
    digest(mail.nonce),
    digest(mail.box),
  ]);

export function createLab() {
  if (typeof globalThis.crypto?.getRandomValues !== 'function')
    throw Error('Secure randomness unavailable');
  const sender = dsa.keygen();
  const receiver = hybrid.keygen();
  const session = hybrid.encapsulate(receiver.publicKey);
  const openedKey = hybrid.decapsulate(session.cipherText, receiver.secretKey);
  receiver.secretKey.fill(0);
  if (!nacl.verify(openedKey, session.sharedSecret)) throw Error('Key agreement failed');
  const from = id(sender.publicKey),
    to = id(receiver.publicKey);
  const epoch = digest(session.cipherText);
  const binding = digest(pack([scope, from, to, epoch]));
  let sequence = 0;
  let active = true;
  const stages = (counter, text) => [
    binding,
    digest(pack([from, to])),
    epoch,
    digest(pack([scope, counter])),
    digest(pack([scope, text])),
  ];
  function prepare(text) {
    if (!active || typeof text !== 'string' || !text.trim() || text.length > 180)
      throw Error('Invalid sample');
    const counter = ++sequence;
    const nonce = globalThis.crypto.getRandomValues(new Uint8Array(24));
    const body = pack({ text, stages: stages(counter, text) });
    const box = nacl.secretbox(body, nonce, session.sharedSecret);
    body.fill(0);
    const mail = { sender: from, receiver: to, epoch, counter, nonce, box };
    const frame = transcript(mail);
    const signature = dsa.sign(frame, sender.secretKey);
    if (!dsa.verify(signature, frame, sender.publicKey)) throw Error('Submission signature failed');
    // Our local relay checks the signature, then forwards only the delivery fields.
    return mail;
  }
  function inspect(mail) {
    if (!active) throw Error('Closed');
    if (mail.sender !== from || mail.receiver !== to || mail.epoch !== epoch)
      return { ok: false, reason: 'session' };
    const decoded = nacl.secretbox.open(mail.box, mail.nonce, openedKey);
    if (!decoded) return { ok: false, reason: 'authentication' };
    try {
      const value = JSON.parse(read.decode(decoded));
      const expected = stages(mail.counter, value.text);
      const index = expected.findIndex((step, i) => step !== value.stages[i]);
      if (index >= 0) return { ok: false, reason: 'path', index };
      return {
        ok: true,
        text: value.text,
        receipt: digest(pack([scope, ...expected, digest(mail.box)])),
      };
    } finally {
      decoded.fill(0);
    }
  }
  return {
    invitation: scope + '/' + from,
    prepare,
    inspect,
    fingerprint: (mail) => digest(mail.box),
    close() {
      active = false;
      sender.secretKey.fill(0);
      openedKey.fill(0);
      session.sharedSecret.fill(0);
    },
  };
}
