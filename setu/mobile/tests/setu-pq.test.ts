import { EncryptedHistory } from '../lib/setu-pq/src/history';
import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  createHash,
  createHmac,
  createPublicKey,
  generateKeyPairSync,
  encapsulate,
  hkdfSync,
  diffieHellman,
  sign,
  verify,
} from 'node:crypto';
import {
  PairingClient,
  newSeed,
  identityId,
  SUITE,
  buildQRPayload,
  parseQRPayload,
  displayCode,
  verifyOffer,
  createOffer,
  answerOffer,
  finishOffer,
  incomingPeer,
  type Vault,
  type Relay,
  type Session,
  type WireMessage,
  type Answer,
} from '../lib/setu-pq/src/index';
import { generateRatchetKeyPair as ratchet } from '../lib/setu-pq/src/ratchet';
import {
  signProof,
  verifyProof,
  verifyLegacyProof,
  proofFingerprint,
  DocumentSigner,
} from '../lib/setu-pq/src/proofs';
import { mobileVault } from '../lib/setu-pq/src/mobile-vault';

function flip(s: string) {
  const b = Buffer.from(s, 'base64');
  b[0] ^= 1;
  return b.toString('base64');
}
function exchange() {
  const a = newSeed(),
    b = newSeed(),
    peer = identityId(b);
  const { offer, pending } = createOffer(a, peer, ratchet());
  const result = answerOffer(b, pending.id, offer, ratchet());
  const session: Session = { id: pending.id, offer, status: 'active', answer: result.answer };
  return { a, b, peer, pending, offer, session, ...result };
}

test('QR pins a full public fingerprint. Short labels, extra fields and v1 codes have no authority', () => {
  const id = identityId(newSeed());
  const qr = buildQRPayload(id, '  सेतु 🌉  ');
  assert.deepEqual(parseQRPayload(qr), { v: 2, c: 'EMK-1', p: id, n: 'सेतु 🌉' });
  assert.equal(parseQRPayload(displayCode(id)), null);
  for (const change of [
    { v: 1 },
    { n: '  ' },
    { p: id.slice(0, -1) },
    { p: id + '=' },
    { extra: true },
  ]) {
    assert.equal(parseQRPayload(JSON.stringify({ ...JSON.parse(qr), ...change })), null);
  }
});

test('fresh hybrid keys, session IDs and safety numbers for the same pair', () => {
  const { a, b, pending, session, offer, peer, sessionKey, safetyNumber } = exchange();
  const result = finishOffer(pending, session);
  assert.equal(result.sessionKey, sessionKey);
  assert.equal(result.safetyNumber, safetyNumber);
  const next = createOffer(a, peer, ratchet());
  assert.notEqual(next.offer.kemKey, offer.kemKey);
  assert.notEqual(next.pending.id, pending.id);
  const response = answerOffer(b, next.pending.id, next.offer, ratchet());
  assert.notEqual(response.sessionKey, sessionKey);
  assert.notEqual(response.safetyNumber, safetyNumber);
  assert.throws(() => finishOffer(pending, { ...session, answer: response.answer }));
  for (const secret of [a, b, sessionKey, pending.kemSecret, pending.ratchet.sec, safetyNumber])
    assert.ok(!JSON.stringify(session).includes(secret));
});

test('reject tampering with either half of the handshake, wrong peer, self, replay and missing KEM secret', () => {
  const { a, pending, session, offer, answer, peer } = exchange();
  for (const k of [
    'initiatorPub',
    'responderPub',
    'initiatorRatchetPub',
    'kemKey',
    'signature',
    'signingKey',
  ] as const)
    assert.throws(() => verifyOffer({ ...offer, [k]: flip(offer[k]) }));
  for (const k of [
    'responderRatchetPub',
    'signingKey',
    'kemCiphertext',
    'confirmation',
    'signature',
  ] as const)
    assert.throws(() =>
      finishOffer(pending, { ...session, answer: { ...answer, [k]: flip(answer[k]) } }),
    );
  assert.throws(() =>
    verifyOffer({ ...offer, initiatorRatchetPub: Buffer.alloc(32).toString('base64') }),
  );
  assert.throws(() => verifyOffer({ ...offer, suite: 'v1' } as never));
  assert.throws(() => verifyOffer({ ...offer, extra: true } as never));
  assert.throws(() => createOffer(a, identityId(a), ratchet()));
  assert.throws(() => answerOffer(newSeed(), pending.id, offer, ratchet()));
  assert.throws(() => incomingPeer(session, peer));
  assert.throws(() => finishOffer({ ...pending, peer: newSeed() }, session));
  assert.throws(() => finishOffer({ ...pending, kemSecret: newSeed() }, session));
  assert.throws(() => finishOffer({ ...pending, kemSecret: '' }, session));
  assert.throws(() => finishOffer(pending, { ...session, status: 'pending' }));
});

// Independent responder implemented with Node 24 / OpenSSL. No Noble calls for
// this peer's signature, encapsulation, X25519, transcript or key schedule.
test('OpenSSL verifies the initiator and independently produces a compatible hybrid response', () => {
  const digest = (...fields: string[]) =>
    createHash('sha256')
      .update(JSON.stringify([SUITE, ...fields]))
      .digest();
  const template = (kind: 'ml-kem-768' | 'x25519') => {
    const kp = kind === 'x25519' ? generateKeyPairSync('x25519') : generateKeyPairSync('ml-kem-768');
    return kp.publicKey.export({ format: 'der', type: 'spki' });
  };
  const fromRaw = (spki: Buffer, raw: Buffer) =>
    createPublicKey({
      key: Buffer.concat([spki.subarray(0, -raw.length), raw]),
      type: 'spki',
      format: 'der',
    });
  const signer = generateKeyPairSync('ml-dsa-65');
  const spki = signer.publicKey.export({ type: 'spki', format: 'der' });
  const signingKey = spki.subarray(-1952).toString('base64');
  const peer = digest('identity', signingKey).toString('base64');
  const { pending, offer } = createOffer(newSeed(), peer, ratchet());
  const id = digest(
    'offer',
    offer.initiatorPub,
    peer,
    offer.initiatorRatchetPub,
    offer.signingKey,
    offer.kemKey,
  );
  assert.equal(id.toString('hex'), pending.id);
  assert.ok(
    verify(
      null,
      id,
      fromRaw(spki, Buffer.from(offer.signingKey, 'base64')),
      Buffer.from(offer.signature, 'base64'),
    ),
  );
  const kem = Buffer.from(offer.kemKey, 'base64'),
    xpk = kem.subarray(1184);
  const pq = encapsulate(fromRaw(template('ml-kem-768'), kem.subarray(0, 1184)));
  const xk = generateKeyPairSync('x25519');
  const eph = generateKeyPairSync('x25519');
  const x = {
    ciphertext: eph.publicKey.export({ type: 'spki', format: 'der' }).subarray(-32),
    sharedKey: diffieHellman({ privateKey: eph.privateKey, publicKey: fromRaw(template('x25519'), xpk) }),
  };
  const responderRatchetPub = xk.publicKey
    .export({ type: 'spki', format: 'der' })
    .subarray(-32)
    .toString('base64');
  const kemCiphertext = Buffer.concat([pq.ciphertext, x.ciphertext]).toString('base64');
  const shared = createHash('sha3-256')
    .update(
      Buffer.concat([
        pq.sharedKey,
        x.sharedKey,
        x.ciphertext,
        xpk,
        Buffer.from([92, 46, 47, 47, 94, 92]),
      ]),
    )
    .digest();
  const hash = digest('answer', pending.id, responderRatchetPub, signingKey, kemCiphertext);
  const key = (purpose: string) =>
    Buffer.from(hkdfSync('sha256', shared, hash, SUITE + '/' + purpose, 32));
  const confirmation = createHmac('sha256', key('confirmation')).update(hash).digest('base64');
  const makeAnswer = (tag: string): Answer => ({
    suite: SUITE,
    sessionId: pending.id,
    signingKey,
    responderRatchetPub,
    kemCiphertext,
    confirmation: tag,
    signature: sign(null, digest('finished', hash.toString('base64'), tag), signer.privateKey).toString(
      'base64',
    ),
  });
  const session: Session = { offer, id: pending.id, status: 'active', answer: makeAnswer(confirmation) };
  assert.equal(finishOffer(pending, session).sessionKey, key('root').toString('base64'));
  // Even a genuine signature cannot substitute for KEM key confirmation.
  assert.throws(() => finishOffer(pending, { ...session, answer: makeAnswer(flip(confirmation)) }));
});

class Memory implements Vault {
  data = new Map<string, string>();
  rejectWrites = false;
  async get(n: string) {
    return this.data.get(n) ?? null;
  }
  async set(n: string, v: string) {
    if (this.rejectWrites) throw new Error('storage failure');
    this.data.set(n, v);
  }
  async remove(n: string) {
    this.data.delete(n);
  }
}
function localRelay() {
  let session: Session;
  const sent: WireMessage[] = [];
  const flags = { failSend: false, failAck: false };
  const relay: Relay = {
    async createSessionRequest(offer) {
      const id = verifyOffer(offer);
      session = { offer, id, status: 'pending' };
      return { suite: SUITE, sessionId: id };
    },
    async getSession() {
      return structuredClone(session);
    },
    async acceptSession(id, answer) {
      if (session.answer) assert.deepEqual(answer, session.answer);
      session = { ...session, id, answer, status: 'active' };
      if (flags.failAck) throw new Error('lost acknowledgement');
      return structuredClone(session);
    },
    async sendEncryptedMessage(e) {
      if (flags.failSend) throw new Error('network failure');
      sent.push(e);
    },
  };
  return { relay, sent, flags };
}
test('state survives restart, requires confirmation, advances safely on network loss and rejects replay', async () => {
  const { relay, sent, flags } = localRelay();
  const vault = new Memory(),
    secure = new Memory(),
    blobs = new Memory();
  const alice = () => new PairingClient(vault, relay);
  const bob = () => new PairingClient(mobileVault(secure, blobs), relay);
  const a = await alice().identity(),
    b = await bob().identity();
  const id = await alice().begin(a, b);
  assert.equal(await alice().identity(), a);
  assert.equal(await alice().complete(id, a, b), null);
  flags.failAck = true;
  await assert.rejects(bob().accept(id, b, a), /lost acknowledgement/);
  assert.equal(blobs.data.size, 1);
  assert.ok([...secure.data.values()].every((v) => v.length <= 1600));
  flags.failAck = false;
  const number = await bob().accept(id, b, a);
  assert.equal(blobs.data.size, 0);
  assert.equal(await alice().complete(id, a, b), number);
  assert.ok(![...vault.data.values()].some((v) => v.includes('kemSecret')));
  await assert.rejects(alice().send(id, a, b, 'before comparison'));
  await assert.rejects(alice().confirm(id, a, b, number + 'F'));
  await assert.rejects(alice().confirm(id, a, newSeed(), number));
  assert.equal(sent.length, 0);
  await alice().confirm(id, a, b, number);
  vault.rejectWrites = true;
  await assert.rejects(alice().send(id, a, b, 'never on wire'), /storage failure/);
  assert.equal(sent.length, 0);
  vault.rejectWrites = false;
  flags.failSend = true;
  await assert.rejects(alice().send(id, a, b, 'lost'), /network failure/);
  flags.failSend = false;
  const client = alice();
  await Promise.all(['one', 'two', 'three'].map((t) => client.send(id, a, b, t)));
  assert.deepEqual(
    sent.map((x) => x.counter),
    [2, 3, 4],
  );
  assert.deepEqual(
    sent.map((x) => x.msgN),
    [1, 2, 3],
  );
  await assert.rejects(bob().receive(id, b, a, sent));
  await bob().confirm(id, b, a, number);
  for (const mod of [
    { pn: 1 },
    { msgN: 1000 },
    { msgN: -1 },
    { nonce: flip(sent[0].nonce) },
    { senderPub: b },
    { sessionId: 'other' },
    { ciphertext: flip(sent[0].ciphertext) },
  ]) {
    assert.deepEqual(await bob().receive(id, b, a, [{ ...sent[0], ...mod }]), []);
  }
  const opened = await bob().receive(id, b, a, [sent[2], sent[0], sent[1]]);
  assert.deepEqual(
    opened.map((x) => x.text),
    ['three', 'one', 'two'],
  );
  assert.deepEqual(await bob().receive(id, b, a, sent), []);
  await bob().send(id, b, a, 'नमस्ते 🌉');
  assert.equal((await alice().receive(id, a, b, sent))[0].text, 'नमस्ते 🌉');
  await alice().forget(id);
  await assert.rejects(alice().send(id, a, b, 'removed'));
});
test('a legacy relay cannot downgrade the pairing', async () => {
  const { relay, sent } = localRelay();
  relay.createSessionRequest = async () => ({ suite: 'X25519', sessionId: 'old' });
  const v = new Memory(),
    a = new PairingClient(v, relay);
  await assert.rejects(a.begin(await a.identity(), identityId(newSeed())));
  assert.equal(v.data.size, 1);
  assert.equal(sent.length, 0);
});
test('mobile encrypted overflow fails closed on corrupted blobs and interrupted secure writes', async () => {
  const secure = new Memory(),
    blobs = new Memory(),
    v = mobileVault(secure, blobs);
  const secret = 'private state'.repeat(900);
  await v.set('test', secret);
  assert.equal(await v.get('test'), secret);
  const [key, cipher] = [...blobs.data][0];
  assert.ok(!cipher.includes('private state'));
  secure.rejectWrites = true;
  await assert.rejects(v.set('test', secret + 'x'));
  assert.equal(await v.get('test'), secret);
  blobs.data.set(key, flip(cipher));
  await assert.rejects(v.get('test'));
  blobs.data.delete(key);
  await assert.rejects(v.get('test'));
});
test('new document proofs cover file and metadata and use a separate key', async () => {
  const meta = {
    fileName: 'report.pdf',
    fileSize: 3,
    signerName: 'Test',
    signedAt: new Date().toISOString(),
  };
  const hash = createHash('sha512').update('abc').digest();
  const v = new Memory(),
    signer = new DocumentSigner(v);
  const proof = await signer.sign(hash, meta);
  assert.equal(verifyProof(proof, hash, 3), true);
  assert.equal(verifyProof(proof, hash, 4), false);
  assert.equal(verifyProof(proof, createHash('sha512').update('def').digest(), 3), false);
  assert.equal(proofFingerprint(proof), proofFingerprint(await signer.sign(hash, meta)));
  for (const change of [
    { signerName: 'Other' },
    { fileName: 'other' },
    { v: 1 },
    { scheme: 'other' },
    { signedAt: 'invalid' },
    { signature: flip(proof.signature) },
    { signerPublicKey: flip(proof.signerPublicKey) },
  ])
    assert.equal(verifyProof({ ...proof, ...change } as never, hash, 3), false);
  assert.equal(verifyLegacyProof({ ...proof, v: 1 }, hash), false);
  await signer.reset();
  assert.notEqual(proofFingerprint(proof), proofFingerprint(await signer.sign(hash, meta)));
  assert.throws(() => signProof(newSeed(), hash.subarray(0, 32), meta));
});

test('local history migrates, authenticates, survives reload and refuses stale writes', async () => {
  const vault = new Memory(),
    disk = new Memory();
  const legacy = {
    old: [{ id: 'one', text: 'private note', time: '1pm', from: 'me', type: 'text' as const }],
  };
  disk.data.set('setu_messages', JSON.stringify(legacy));
  const h = new EncryptedHistory(vault, disk);
  assert.deepEqual(await h.read(), legacy);
  disk.rejectWrites = true;
  await assert.rejects(h.write(legacy));
  disk.rejectWrites = false;
  assert.deepEqual(await h.read(), legacy);
  await h.write(legacy);
  const box = disk.data.get('setu_messages')!;
  assert.ok(!box.includes('private note'));
  const other = new EncryptedHistory(vault, disk);
  assert.deepEqual(await other.read(), legacy);
  await other.write(legacy);
  assert.notEqual(disk.data.get('setu_messages'), box);
  await assert.rejects(h.write(legacy));
  await assert.rejects(new EncryptedHistory(new Memory(), disk).read());
  disk.data.set('setu_messages', box.replace(/\..*$/, '.' + flip(box.split('.')[1])));
  await assert.rejects(other.read());
  await assert.rejects(other.write({}));
  await other.clear();
  assert.equal(vault.data.size, 0);
  assert.equal(disk.data.size, 0);
});
