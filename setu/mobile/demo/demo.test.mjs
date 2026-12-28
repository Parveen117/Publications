import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createLab } from './experiment.mjs';

test('fresh local sessions use unrelated QR fingerprints and different ciphertexts', () => {
  const x = createLab(),
    y = createLab();
  try {
    assert.match(x.invitation, /^SETU-LOCAL-DEMO-1\/[a-f0-9]{64}$/);
    assert.notEqual(x.invitation, y.invitation);
    const message = x.prepare('सेतु');
    assert.notEqual(x.fingerprint(message), x.fingerprint(x.prepare('सेतु')));
    assert.deepEqual(y.inspect(message), { ok: false, reason: 'session' });
    assert.throws(() => x.prepare('  '));
    assert.throws(() => x.prepare('a'.repeat(181)));
  } finally {
    x.close();
    y.close();
  }
});
test('same encrypted body, altered position, original retry', () => {
  const lab = createLab();
  const sample = 'Hello, सेतु 🌉';
  const msg = lab.prepare(sample);
  const changed = { ...msg, counter: msg.counter + 1 };
  assert.equal(lab.fingerprint(msg), lab.fingerprint(changed));
  assert.deepEqual(lab.inspect(changed), { ok: false, reason: 'path', index: 3 });
  const clean = lab.inspect(msg);
  assert.equal(clean.text, sample);
  assert.match(clean.receipt, /^[a-f0-9]{64}$/);
  const altered = msg.box.slice();
  altered[0] ^= 1;
  assert.deepEqual(lab.inspect({ ...msg, box: altered }), { ok: false, reason: 'authentication' });
  lab.close();
  assert.throws(() => lab.inspect(msg));
});
