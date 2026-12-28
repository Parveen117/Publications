import { test } from 'node:test';
import assert from 'node:assert/strict';
import { once } from 'node:events';
import { createTestRelay } from '../relay/server.ts';
import { mobileApi } from '../client/lib/transport.ts';
import {
  SUITE,
  PairingClient,
  buildQRPayload,
  parseQRPayload,
  type Vault,
  type Submission,
} from '../lib/setu-pq/src/index.ts';
import { mobileVault } from '../lib/setu-pq/src/mobile-vault.ts';

function storage(): Vault {
  const values = new Map<string, string>();
  return {
    async get(key) {
      return values.get(key) ?? null;
    },
    async set(key, value) {
      values.set(key, value);
    },
    async remove(key) {
      values.delete(key);
    },
  };
}

async function localRelay() {
  const server = createTestRelay();
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  const address = server.address();
  assert.ok(address && typeof address === 'object');
  const base = 'http://127.0.0.1:' + address.port + '/api';
  return {
    base,
    api: mobileApi(base),
    close: () => new Promise<void>((resolve) => server.close(() => resolve())),
  };
}

test('Two mobile adapters pair from the full invitation, restart and exchange verified replies over HTTP', async (t) => {
  const { base, api, close } = await localRelay();
  t.after(close);
  let last: Submission | undefined;
  const tap = {
    ...api,
    async sendEncryptedMessage(packet: Submission) {
      last = packet;
      return api.sendEncryptedMessage(packet);
    },
  };
  const phone = () => {
    const secure = storage(),
      blobs = storage();
    return () => new PairingClient(mobileVault(secure, blobs), tap);
  };
  const a = phone(),
    b = phone();
  const sender = await a().identity(),
    receiver = await b().identity();
  const invitation = parseQRPayload(buildQRPayload(receiver, 'सेतु'))!;
  const id = await a().begin(sender, invitation.p);
  assert.equal((await api.getIncomingRequests(receiver)).sessions[0].id, id);
  assert.equal((await api.getIncomingRequests(sender)).sessions.length, 0);
  const code = await b().accept(id, receiver, sender);
  assert.equal(await a().complete(id, sender, receiver), code);
  assert.equal((await api.getIncomingRequests(receiver)).sessions.length, 0);
  await assert.rejects(a().send(id, sender, receiver, 'before comparison'));
  await a().confirm(id, sender, receiver, code);
  await b().confirm(id, receiver, sender, code);
  const text = 'Test only · सेतु';
  await a().send(id, sender, receiver, text);
  const posted = last!;
  assert.ok(posted);
  const post = (packet: Submission) =>
    fetch(base + '/messages', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(packet),
    });
  assert.equal((await post({ ...posted, counter: 4 })).status, 400);
  assert.equal((await post(posted)).status, 409);
  const inbox = (await api.pollMessages(id, receiver, 0)).messages;
  assert.equal(inbox.length, 1);
  assert.doesNotMatch(JSON.stringify(inbox), /Test only|सेतु|pathCommitment|receipt|signature/);
  assert.deepEqual((await api.pollMessages(id, sender, 0)).messages, []);
  let refused = 0;
  assert.deepEqual(
    await b().receive(id, receiver, sender, [{ ...inbox[0], counter: 2 }], () => refused++),
    [],
  );
  assert.equal(refused, 1);
  const [one] = await b().receive(id, receiver, sender, inbox);
  assert.equal(one.text, text);
  assert.match(one.receipt.pathCommitment!, /^[0-9a-f]{64}$/);
  await b().send(id, receiver, sender, 'ack');
  const [reply] = await a().receive(
    id,
    sender,
    receiver,
    (await api.pollMessages(id, sender, 0)).messages,
  );
  assert.equal(reply.text, 'ack');
  await a().send(id, sender, receiver, 'new epoch');
  const more = await b().receive(
    id,
    receiver,
    sender,
    (await api.pollMessages(id, receiver, 0)).messages,
  );
  assert.equal(more.length, 1);
  assert.equal(more[0].text, 'new epoch');
  assert.notEqual(more[0].receipt.keyEpoch, one.receipt.keyEpoch);
  assert.equal(more[0].receipt.previousCertHash, one.receipt.currentCertHash);
});
test('The local-only relay uses the new suite and rejects malformed or browser submissions', async (t) => {
  const { base, close } = await localRelay();
  t.after(close);
  assert.deepEqual(await (await fetch(base + '/health')).json(), { suite: SUITE, mode: 'local-test' });
  const submit = (body: string, headers: Record<string, string> = {}) =>
    fetch(base + '/sessions/request', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', ...headers },
      body,
    });
  assert.equal((await submit('{}')).status, 400);
  assert.equal((await submit('{}', { origin: 'https://example.invalid' })).status, 403);
  assert.equal((await submit('x'.repeat(270000))).status, 413);
  assert.equal((await submit('not JSON', { 'Content-Type': 'text/plain' })).status, 415);
});
