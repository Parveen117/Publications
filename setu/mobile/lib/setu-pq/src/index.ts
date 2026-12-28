/** One state machine for native and browser clients. The relay only gets public handshake fields. */
import { recognitionReceive } from '@workspace/rnke/kernel';
import { SecurityEventChain } from '@workspace/rnke/event-chain';
import { GENESIS_HASH, type RecognitionCertificate } from '@workspace/rnke/certificate';
import { anchor } from './curvature';
import { sealText, recognizeText } from './message-path';
import {
  pairingAnchor,
  SUITE,
  newSeed,
  identityId,
  createOffer,
  verifyOffer,
  answerOffer,
  finishOffer,
  authorizeSubmission,
  verifyAnswer,
  type Submission,
  type WireMessage,
  type Session,
  type Answer,
  type Offer,
  type Pending,
} from './handshake';
import {
  generateRatchetKeyPair,
  initRatchetAsSender,
  initRatchetAsReceiver,
  ratchetEncrypt,
  ratchetDecrypt,
  type RatchetState,
} from './ratchet';
export * from './handshake';

export interface Vault {
  get(key: string): Promise<string | null>;
  set(key: string, value: string): Promise<void>;
  remove(key: string): Promise<void>;
  lock?<T>(name: string, op: () => Promise<T>): Promise<T>;
}
export interface Relay {
  createSessionRequest(offer: Offer): Promise<{ sessionId: string; suite: string }>;
  getSession(id: string): Promise<Session>;
  acceptSession(id: string, answer: Answer): Promise<Session>;
  sendEncryptedMessage(msg: Submission): Promise<unknown>;
}
type Active = {
  suite: typeof SUITE;
  id: string;
  me: string;
  peer: string;
  safetyNumber: string;
  confirmed: boolean;
  counter: number;
  binding: string;
  receivedHead: string;
  dr: RatchetState;
};
const seedKey = 'setu_mldsa65_seed_v2';
const recordKey = (id: string) => {
  ensure(/^[0-9a-f]{64}$/.test(id));
  return 'setu_pair_v2_' + id;
};
function ensure(ok: unknown): asserts ok {
  if (!ok) throw new Error('SETU v2 verification failed. Please pair again.');
}
export function incomingPeer(s: Session, me: string) {
  ensure(s.status === 'pending' && !s.answer && s.id === verifyOffer(s.offer, me));
  return s.offer.initiatorPub;
}
export const isV2 = (c: { suite?: string; isDemo?: boolean; sessionId?: string; drReady?: boolean }) =>
  !c.isDemo && c.suite === SUITE && !!c.drReady && !!c.sessionId && /^[a-f0-9]{64}$/.test(c.sessionId);

export class PairingClient {
  private queues = new Map<string, Promise<unknown>>();
  constructor(
    private vault: Vault,
    private relay: Relay,
  ) {}

  // Serialize send, receive, pairing and deletion per session. Browser clients
  // also use a cross-tab Web Lock to prevent reuse of the same chain state.
  private async exclusive<T>(name: string, op: () => Promise<T>) {
    if (this.vault.lock) return this.vault.lock(name, op);
    const task = (this.queues.get(name) ?? Promise.resolve()).catch(() => {}).then(op);
    this.queues.set(name, task);
    try {
      return await task;
    } finally {
      if (this.queues.get(name) === task) this.queues.delete(name);
    }
  }

  identity() {
    return this.exclusive(seedKey, async () => {
      let seed = await this.vault.get(seedKey);
      if (seed === null) {
        seed = newSeed();
        await this.vault.set(seedKey, seed);
      }
      return identityId(seed);
    });
  }
  resetIdentity() {
    return this.exclusive(seedKey, () => this.vault.remove(seedKey));
  }
  private async seed() {
    const seed = await this.vault.get(seedKey);
    ensure(seed);
    return seed;
  }

  async begin(me: string, peer: string) {
    const { offer, pending } = createOffer(await this.seed(), peer, generateRatchetKeyPair());
    ensure(pending.me === me);
    const key = recordKey(pending.id);
    return this.exclusive(key, async () => {
      ensure((await this.vault.get(key)) === null);
      await this.vault.set(key, JSON.stringify({ pending }));
      try {
        const reply = await this.relay.createSessionRequest(offer);
        ensure(reply.suite === SUITE && reply.sessionId === pending.id);
        return pending.id;
      } catch (e) {
        await this.vault.remove(key);
        throw e;
      }
    });
  }

  async accept(id: string, me: string, peer: string) {
    const key = recordKey(id);
    return this.exclusive(key, async () => {
      // Save the exact signed response and derived state before submitting.
      // A failed acknowledgement must never produce a second key for this offer.
      const prior = await this.vault.get(key);
      let staged: { state: Active; answer: Answer };
      if (prior) {
        const cached = JSON.parse(prior);
        if (cached.dr) return this.checked(cached, id, me, peer).safetyNumber;
        ensure(cached.staged);
        staged = cached.staged;
        this.checked(staged.state, id, me, peer);
      } else {
        const s = await this.relay.getSession(id);
        ensure(s.id === id && incomingPeer(s, me) === peer);
        const kp = generateRatchetKeyPair();
        const { answer, sessionKey, safetyNumber } = answerOffer(await this.seed(), id, s.offer, kp);
        const dr = initRatchetAsReceiver(sessionKey, kp, s.offer.initiatorRatchetPub);
        staged = {
          answer,
          state: {
            suite: SUITE,
            id,
            me,
            peer,
            dr,
            safetyNumber,
            confirmed: false,
            counter: 0,
            binding: pairingAnchor(answer),
            receivedHead: GENESIS_HASH,
          },
        };
        await this.vault.set(key, JSON.stringify({ staged }));
      }
      const receipt = await this.relay.acceptSession(id, staged.answer);
      ensure(
        receipt.id === id &&
          receipt.status === 'active' &&
          receipt.answer?.signature === staged.answer.signature,
      );
      ensure(
        receipt.answer && verifyOffer(receipt.offer, me) === id && receipt.offer.initiatorPub === peer,
      );
      verifyAnswer(id, me, receipt.answer);
      ensure(pairingAnchor(receipt.answer) === staged.state.binding);
      await this.vault.set(key, JSON.stringify(staged.state));
      return staged.state.safetyNumber;
    });
  }

  async complete(id: string, me: string, peer: string) {
    const key = recordKey(id);
    return this.exclusive(key, async () => {
      const saved = await this.vault.get(key);
      ensure(saved);
      const cached = JSON.parse(saved);
      if (cached.dr) return this.checked(cached, id, me, peer).safetyNumber;
      const pending: Pending = cached.pending;
      ensure(pending && pending.me === me && pending.peer === peer && pending.id === id);
      const session = await this.relay.getSession(id);
      if (session.status === 'pending') return null;
      const { sessionKey, safetyNumber, remote } = finishOffer(pending, session);
      const dr = initRatchetAsSender(sessionKey, pending.ratchet, remote);
      ensure(session.answer);
      const state: Active = {
        binding: pairingAnchor(session.answer),
        receivedHead: GENESIS_HASH,
        suite: SUITE,
        id,
        me,
        peer,
        dr,
        safetyNumber,
        confirmed: false,
        counter: 0,
      };
      // Overwrite the sole stored copy of the ephemeral KEM secret.
      await this.vault.set(key, JSON.stringify(state));
      return safetyNumber;
    });
  }

  private checked(state: Active, id: string, me: string, peer: string) {
    ensure(
      state.dr &&
        state.suite === SUITE &&
        state.id === id &&
        state.me === me &&
        state.peer === peer &&
        /^[a-f0-9]{64}$/.test(state.binding) &&
        /^[a-f0-9]{64}$/.test(state.receivedHead),
    );
    return state;
  }
  private async active(id: string, me: string, peer: string) {
    const saved = await this.vault.get(recordKey(id));
    ensure(saved);
    return this.checked(JSON.parse(saved), id, me, peer);
  }
  confirm(id: string, me: string, peer: string, number: string) {
    const key = recordKey(id);
    return this.exclusive(key, async () => {
      const state = await this.active(id, me, peer);
      ensure(number && number === state.safetyNumber);
      await this.vault.set(key, JSON.stringify({ ...state, confirmed: true }));
    });
  }
  send(id: string, me: string, peer: string, text: string) {
    const key = recordKey(id);
    return this.exclusive(key, async () => {
      const state = await this.active(id, me, peer);
      ensure(state.confirmed && text.length > 0);
      const counter = state.counter + 1;
      const { state: dr, envelope: e } = ratchetEncrypt(state.dr, (header) =>
        sealText({ pairing: state.binding, sender: me, recipient: peer, counter, header }, text),
      );
      ensure(e.ciphertext.length <= 240000 && counter <= 0x7fffffff);
      const submission = authorizeSubmission(await this.seed(), {
        sessionId: id,
        senderPub: me,
        ratchetPub: e.header.dh,
        pn: e.header.pn,
        msgN: e.header.n,
        nonce: e.nonce,
        ciphertext: e.ciphertext,
        counter,
      });
      // Persist before transmission. A failed write aborts the send.
      // A lost network reply cannot rewind this chain key or counter.
      await this.vault.set(key, JSON.stringify({ ...state, dr, counter }));
      await this.relay.sendEncryptedMessage(submission);
    });
  }
  receive<T extends WireMessage>(
    id: string,
    me: string,
    peer: string,
    batch: T[],
    onPathRejected?: () => void,
  ) {
    const key = recordKey(id);
    return this.exclusive(key, async () => {
      const state = await this.active(id, me, peer);
      ensure(state.confirmed);
      const opened: { record: T; text: string; receipt: RecognitionCertificate }[] = [];
      const sessionPseudonym = anchor('inbound', state.binding, peer, me);
      let pathRejected = false;
      for (const record of batch) {
        if (!record || record.sessionId !== id || record.senderPub !== peer) continue;
        const envelope = {
          header: { dh: record.ratchetPub, pn: record.pn, n: record.msgN },
          nonce: record.nonce,
          ciphertext: record.ciphertext,
        };
        // Stage each transition privately. Rejected branches never become the
        // checkpoint for a later message, even on an out-of-order delivery.
        const chain = new SecurityEventChain(state.receivedHead);
        const result = recognitionReceive(
          state.dr,
          envelope,
          {
            sessionPseudonym,
            myPub: me,
            participants: [state.me, state.peer],
            recognizePath: (body) =>
              recognizeText(
                {
                  pairing: state.binding,
                  sender: peer,
                  recipient: me,
                  counter: record.counter,
                  header: envelope.header,
                },
                body,
              ),
            commit: (next) => {
              state.dr = next as RatchetState;
            },
          },
          chain,
          (dr, wire) => ratchetDecrypt(dr as RatchetState, wire),
        );
        if (!result.ok) {
          if (result.rejectionReason === 'PATH_MISMATCH') pathRejected = true;
          continue;
        }
        const receipt = chain.getEntries()[0].cert;
        ensure(
          receipt.pathCommitment &&
            chain.verifyChain() === null &&
            receipt.previousCertHash === state.receivedHead,
        );
        state.receivedHead = result.certHash;
        opened.push({ record, text: result.plaintext, receipt });
      }
      // The outer transaction is the release boundary. The ratchet AND the
      // receipt head must be written together before any text reaches the UI.
      if (opened.length) await this.vault.set(key, JSON.stringify(state));
      if (pathRejected) onPathRejected?.();
      return opened;
    });
  }
  forget(id: string) {
    const key = recordKey(id);
    return this.exclusive(key, () => this.vault.remove(key));
  }
}
