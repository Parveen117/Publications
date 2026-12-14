import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createHash, generateKeyPairSync, sign, verify } from 'node:crypto';
import { SecurityEventChain } from '../lib/rnke/src/event-chain';
import { GENESIS_HASH } from '../lib/rnke/src/certificate';
import {
  anchor,
  certifyPath,
  inspectPath,
  referenceCurvature,
  rotationCurvature,
  determinantHolonomy,
  phaseResidue,
  PROFILE,
  type Steps,
} from '../lib/setu-pq/src/curvature';
import { messageSteps, recognizeText, sealText } from '../lib/setu-pq/src/message-path';
import { ratchetEncrypt } from '../lib/setu-pq/src/ratchet';
import {
  newSeed,
  identityId,
  parseQRPayload,
  buildQRPayload,
  PairingClient,
  SUITE,
  isV2,
  verifySubmission,
  authorizeSubmission,
  verifyOffer,
  verifyAnswer,
  type Relay,
  type Session,
  type Vault,
  type WireMessage,
} from '../lib/setu-pq/src/index';
import { signProof, verifyProof, verifyPriorProof, PRIOR_PROOF_SCHEME } from '../lib/setu-pq/src/proofs';

// Digest inputs and numerical results of demo_curvature_certificate_{clean,tampered}.json,
// Parveen117/Cryptography-Recognition-Ledger-Systems@2b06c29673917dea06896951f21dd31a160ac905.
// No Python signing material is required or imported.
const vectors = [
  {
    name: 'clean',
    inputs: [
      'dc52609713d67094980e42f726390cd39f64cd19c2304b807af22ab1bdf0f66c',
      '9a5e6585b4f06cb2c1ea7c76d04c8715e6c4669e1821366ab60eba76edfb9705',
      'da0a43f304ef2304be15bde70c08604098cf437f4dd4dde33d02ab8d88f7e5fa',
      'dc52609713d67094980e42f726390cd39f64cd19c2304b807af22ab1bdf0f66c',
      1,
    ],
    visible: '1130cb90ec435ec83003939ce672122d035afd4dc4463cf0f71f75ad37ae695f',
    classification: 'ACTIONABLE_RESIDUE',
    values: {
      a: 0.9303159890534161,
      b: 0.10339679414252678,
      c: 0.1212596269024675,
      d: -0.17534599230283546,
      parallel: 0.8547969424494837,
      perpendicular: -0.016042319900140413,
      determinant: 0.8387546225493433,
      rotation: 1.9086941449382486,
      holonomy: 1.9911381181985706,
      phaseGap: 2.491182757089856,
      signGap: 0,
      residue: 0,
      memory: 4.498363195188567,
      kappa: 6.165056180631243,
    },
  },
  {
    name: 'tampered',
    inputs: [
      'dc52609713d67094980e42f726390cd39f64cd19c2304b807af22ab1bdf0f66c',
      '9a5e6585b4f06cb2c1ea7c76d04c8715e6c4669e1821366ab60eba76edfb9705',
      'da0a43f304ef2304be15bde70c08604098cf437f4dd4dde33d02ab8d88f7e5fa',
      'd229616c2e61bdf1c0b7220240991b5851c236012bdd45b959ee425fb4cde3c4',
      1,
    ],
    visible: '1130cb90ec435ec83003939ce672122d035afd4dc4463cf0f71f75ad37ae695f',
    classification: 'ACTIONABLE_RESIDUE',
    values: {
      a: 0.9303159890534161,
      b: 0.10339679414252678,
      c: 0.1212596269024675,
      d: -0.12383188770009015,
      parallel: 0.8547969424494837,
      perpendicular: -0.0006304392948421195,
      determinant: 0.8541665031546416,
      rotation: 1.7840104248995385,
      holonomy: 1.9896297855023004,
      phaseGap: 2.491182757089856,
      signGap: 0,
      residue: 0.51171875,
      memory: 4.481442981886999,
      kappa: 6.52671089064018,
    },
  },
] as const;
for (const v of vectors) {
  test('Matches the published EMK packet and diagnostics for ' + v.name, () => {
    const [root, template, phase, observed, sign] = v.inputs;
    const result = referenceCurvature(root, template, phase, observed, sign);
    assert.equal(result.visible, v.visible);
    assert.equal(result.classification, v.classification);
    const scalars = { ...result.packet, ...result };
    for (const [field, expected] of Object.entries(v.values)) {
      const value = scalars[field as keyof typeof v.values];
      assert.ok(Math.abs(value - expected) < 1e-11, field + ' ' + value + ' != ' + expected);
    }
  });
}
test('Phase and determinant diagnostics distinguish drift from closure', () => {
  assert.ok(rotationCurvature([0, 0.2, 0.4, 0.6]) < 1e-12);
  assert.ok(rotationCurvature([0, 0.2, 1.4, 0.6]) > 0.5);
  assert.ok(determinantHolonomy([0.3, -0.3, 2 * Math.PI]) < 1e-12);
  assert.ok(determinantHolonomy([Math.PI]) > 1.99);
  assert.ok(phaseResidue(0.2, 0.3, 0.5) < 1e-12);
  assert.ok(phaseResidue(0.2, 0.3, 0.6) > 0.09);
});
const route = {
  pairing: anchor('pairing', 'test'),
  sender: 'Alice',
  recipient: 'Bob',
  counter: 1,
  header: { dh: 'initial', n: 0, pn: 0 },
};
const text = 'Same endpoint · सेतु 🌉';
const steps = messageSteps(route, text);
test('A changed intermediate step cannot pass by recalculating the path commitment', () => {
  const same = inspectPath(steps, certifyPath(steps))!;
  assert.ok(same.ok);
  assert.equal(same.kappa, 0);
  assert.equal(same.holonomy, 0);
  assert.equal(same.firstDifference, -1);
  for (let i = 0; i < 5; i++) {
    const changed = [...steps] as [string, string, string, string, string];
    changed[i] = anchor('changed', i);
    if (i !== 4) assert.equal(changed[4], steps[4]);
    const other = certifyPath(changed);
    const verdict = inspectPath(steps, other)!;
    assert.ok(!verdict.ok);
    assert.equal(verdict.firstDifference, i);
    assert.ok(verdict.kappa > 0);
    assert.equal(recognizeText(route, JSON.stringify([text, other])), null);
  }
  const parityOnly = [...steps] as [string, string, string, string, string];
  const last = Number.parseInt(parityOnly[1].slice(-1), 16);
  parityOnly[1] = parityOnly[1].slice(0, -1) + (last ^ 1).toString(16);
  const flip = inspectPath(steps, certifyPath(parityOnly))!;
  assert.equal(flip.holonomy, 0);
  assert.equal(flip.rotation, 0);
  assert.equal(flip.signGap, 1);
  assert.deepEqual(flip.transitions, [true, true, false, false]);
  assert.equal(flip.ok, false);
  const zero = inspectPath(steps, { ...certifyPath(steps), commitment: '0'.repeat(64) })!;
  assert.equal(zero.kappa, 0);
  assert.equal(zero.ok, false);
});
test('Text needs the exact pairing, direction, position, endpoint and five canonical steps', () => {
  const body = sealText(route, text);
  const proof = certifyPath(steps);
  assert.deepEqual(recognizeText(route, body), { text, commitment: proof.commitment });
  for (const delta of [
    { sender: route.recipient, recipient: route.sender },
    { pairing: anchor('other') },
    { counter: 2 },
    { counter: 0 },
    { counter: NaN },
    { header: { ...route.header, pn: 2 } },
    { header: { ...route.header, n: 2 } },
    { header: { ...route.header, dh: 'new' } },
  ]) {
    assert.equal(recognizeText({ ...route, ...delta }, body), null);
  }
  for (const invalid of [
    text,
    body + ' ',
    JSON.stringify([text + '!', proof]),
    JSON.stringify([text, proof, null]),
    ...[
      { extra: true },
      { profile: 'other' },
      { steps: steps.slice(1) },
      { steps: [...steps].reverse() },
      { steps: [...steps, steps[0]] },
      { steps: Array(5).fill('') },
      { steps: null },
    ].map((x) => JSON.stringify([text, { ...proof, ...x }])),
  ]) {
    assert.equal(recognizeText(route, invalid), null);
  }
  assert.throws(() => certifyPath(Array(5) as unknown as Steps));
});
test('An older PQ-only invitation or session cannot select a downgraded profile', () => {
  const id = identityId(newSeed());
  const { c, ...old } = JSON.parse(buildQRPayload(id, 'Alice'));
  assert.equal(c, PROFILE);
  assert.equal(parseQRPayload(JSON.stringify(old)), null);
  assert.equal(parseQRPayload(JSON.stringify({ ...old, c: 'EMK-0' })), null);
  assert.equal(
    isV2({ suite: SUITE.replace('/EMK-1', ''), drReady: true, sessionId: 'a'.repeat(64) }),
    false,
  );
});

class Memory implements Vault {
  values = new Map<string, string>();
  fail = false;
  async get(k: string) {
    return this.values.get(k) ?? null;
  }
  async set(k: string, s: string) {
    if (this.fail) throw Error('storage failure');
    this.values.set(k, s);
  }
  async remove(k: string) {
    this.values.delete(k);
  }
}
async function paired() {
  const left = new Memory(),
    right = new Memory();
  const sent: WireMessage[] = [];
  let session: Session;
  const relay: Relay = {
    async createSessionRequest(offer) {
      const id = verifyOffer(offer);
      session = { id, offer, status: 'pending' };
      return { sessionId: id, suite: SUITE };
    },
    async getSession() {
      return structuredClone(session);
    },
    async acceptSession(id, answer) {
      verifyAnswer(id, session.offer.responderPub, answer);
      session = { ...session, answer, status: 'active' };
      return structuredClone(session);
    },
    async sendEncryptedMessage(submission) {
      sent.push(verifySubmission(session, submission));
    },
  };
  const alice = new PairingClient(left, relay),
    bob = () => new PairingClient(right, relay);
  const a = await alice.identity(),
    b = await bob().identity();
  const id = await alice.begin(a, b);
  const number = await bob().accept(id, b, a);
  assert.equal(await alice.complete(id, a, b), number);
  await alice.confirm(id, a, b, number);
  await bob().confirm(id, b, a, number);
  return { left, right, alice, bob, a, b, id, relay, sent, key: 'setu_pair_v2_' + id };
}
test('A changed relay counter with identical ciphertext is withheld. The original remains decryptable', async () => {
  const { a, b, alice, bob, id, sent, right, key } = await paired();
  const before = await right.get(key);
  await alice.send(id, a, b, text);
  const wire = sent[0];
  assert.doesNotMatch(JSON.stringify(wire), /Same endpoint|commitment|receipt|steps|EMK-1/);
  let warnings = 0;
  const rejected = await bob().receive(
    id,
    b,
    a,
    [{ ...wire, counter: wire.counter + 1 }],
    () => warnings++,
  );
  assert.deepEqual(rejected, []);
  assert.equal(warnings, 1);
  assert.equal(await right.get(key), before);
  const [accepted] = await bob().receive(id, b, a, [wire]);
  assert.equal(accepted.text, text);
  assert.equal(accepted.receipt.previousCertHash, GENESIS_HASH);
  assert.match(accepted.receipt.pathCommitment!, /^[a-f0-9]{64}$/);
  assert.deepEqual(accepted.receipt.closedObligations.slice(-3), [
    'DECRYPTABLE',
    'PATH_RECOGNIZED',
    'COMMITTED',
  ]);
  assert.doesNotMatch(JSON.stringify(accepted.receipt), /Same endpoint|सेतु/);
  assert.deepEqual(await bob().receive(id, b, a, [wire]), []);
});

test('Even sender-authenticated encrypted text with a valid signature fails on an inconsistent interior path or missing proof', async () => {
  const { a, b, alice, bob, id, relay, sent, left, right, key } = await paired();
  const before = await right.get(key);
  const initial = JSON.parse((await left.get(key))!);
  const seed = (await left.get('setu_mldsa65_seed_v2'))!;
  for (const missing of [false, true]) {
    // Construct a deliberately inconsistent packet in the test sender. Its
    // ratchet tag and submission signature both verify for the test keys.
    const { envelope: e } = ratchetEncrypt(initial.dr, (header) => {
      if (missing) return text;
      const real = messageSteps(
        { pairing: initial.binding, sender: a, recipient: b, header, counter: 1 },
        text,
      );
      const changed: Steps = [real[0], real[1], anchor('epoch', 'wrong'), real[3], real[4]];
      return JSON.stringify([text, certifyPath(changed)]);
    });
    await relay.sendEncryptedMessage(
      authorizeSubmission(seed, {
        sessionId: id,
        senderPub: a,
        ratchetPub: e.header.dh,
        pn: e.header.pn,
        msgN: e.header.n,
        counter: 1,
        nonce: e.nonce,
        ciphertext: e.ciphertext,
      }),
    );
    let warnings = 0;
    assert.deepEqual(await bob().receive(id, b, a, [sent.at(-1)!], () => warnings++), []);
    assert.equal(warnings, 1);
    assert.equal(await right.get(key), before);
  }
  await alice.send(id, a, b, text);
  assert.equal((await bob().receive(id, b, a, [sent.at(-1)!]))[0].text, text);
});
test('RNKE receipts survive restart and skipped messages. Failure to persist releases nothing', async () => {
  const { a, b, alice, bob, id, sent, right, key } = await paired();
  const before = await right.get(key);
  for (const value of ['first', 'second', 'third']) await alice.send(id, a, b, value);
  right.fail = true;
  await assert.rejects(bob().receive(id, b, a, [sent[1]]), /storage failure/);
  assert.equal(await right.get(key), before);
  right.fail = false;
  const [second] = await bob().receive(id, b, a, [sent[1]]);
  const saved = JSON.parse((await right.get(key))!);
  assert.equal(saved.receivedHead, second.receipt.currentCertHash);
  const [first, third] = await bob().receive(id, b, a, [sent[0], sent[1], sent[2]]);
  assert.deepEqual([first.text, second.text, third.text], ['first', 'second', 'third']);
  assert.equal(first.receipt.previousCertHash, second.receipt.currentCertHash);
  assert.equal(third.receipt.previousCertHash, first.receipt.currentCertHash);
  assert.equal(JSON.parse((await right.get(key))!).receivedHead, third.receipt.currentCertHash);
  const chain = new SecurityEventChain();
  for (const message of [second, first, third]) chain.appendCert(message.receipt);
  assert.equal(chain.verifyChain(), null);
  first.receipt.pathCommitment = anchor('substitution');
  assert.equal(chain.verifyChain(), 1);
  assert.deepEqual(await bob().receive(id, b, a, sent), []);
});

const fileHash = createHash('sha512').update('abc').digest();
const meta = {
  fileName: 'report.pdf',
  fileSize: 3,
  signerName: 'Test',
  signedAt: '2026-12-14T07:00:00.000Z',
};
test('Document path, file and all signed metadata are mandatory. Older schemes cannot absorb changed proofs', () => {
  const proof = signProof(newSeed(), fileHash, meta);
  assert.equal(proof.path.profile, PROFILE);
  assert.equal(verifyProof(proof, fileHash, 3), true);
  const { path, ...stripped } = proof;
  const [s0, s1, s2, s3, s4] = path.steps;
  for (const bad of [
    stripped,
    { ...proof, path: undefined },
    { ...proof, path: { ...path, extra: 1 } },
    { ...proof, path: certifyPath([s0, s1, s3, s2, s4]) },
    { ...proof, path: certifyPath([s0, s1, s2, anchor('timestamp', 'other'), s4]) },
    { ...proof, extra: true },
    { ...proof, scheme: PRIOR_PROOF_SCHEME },
  ]) {
    assert.equal(verifyProof(bad as typeof proof, fileHash, 3), false);
  }
  assert.equal(verifyPriorProof({ ...stripped, scheme: PRIOR_PROOF_SCHEME }, fileHash, 3), false);
});
test('An independent OpenSSL signer cannot bypass EMK with a valid signature on the wrong path', () => {
  const { publicKey, privateKey } = generateKeyPairSync('ml-dsa-65');
  const signerPublicKey = publicKey
    .export({ format: 'der', type: 'spki' })
    .subarray(-1952)
    .toString('base64');
  const fields = { ...meta, sha512: fileHash.toString('base64'), signerPublicKey, v: 2 as const };
  const { fileName, fileSize, sha512, signerName, signedAt } = fields;
  const array = [fileName, fileSize, sha512, signerPublicKey, signerName, signedAt];
  const scheme = 'SETU-DOCUMENT-2/ML-DSA-65/SHA-512/EMK-1' as const;
  const steps: Steps = [
    anchor('document', scheme),
    anchor('signer', signerPublicKey),
    anchor('file', fileName, fileSize),
    anchor('attestation', signerName, signedAt),
    anchor('sha512', sha512),
  ];
  for (const valid of [true, false]) {
    const path = certifyPath(
      valid ? steps : [steps[0], steps[1], anchor('file', 'different', fileSize), steps[3], steps[4]],
    );
    const bytes = Buffer.from(
      JSON.stringify([scheme, ...array, path.profile, path.steps, path.commitment]),
    );
    const sig = sign(null, bytes, privateKey);
    assert.ok(verify(null, bytes, publicKey, sig));
    const proof = { ...fields, scheme, path, signature: sig.toString('base64') };
    assert.equal(verifyProof(proof, fileHash, 3), valid);
  }
  const priorBytes = Buffer.from(JSON.stringify([PRIOR_PROOF_SCHEME, ...array]));
  const prior = {
    ...fields,
    scheme: PRIOR_PROOF_SCHEME,
    signature: sign(null, priorBytes, privateKey).toString('base64'),
  } as const;
  assert.equal(verifyPriorProof(prior, fileHash, 3), true);
  assert.equal(verifyPriorProof({ ...prior, signerName: 'different' }, fileHash, 3), false);
  assert.equal(verifyProof(prior as never, fileHash, 3), false);
});
