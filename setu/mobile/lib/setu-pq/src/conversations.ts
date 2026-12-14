import { PROFILE } from './curvature';
import type { RecognitionCertificate } from '@workspace/rnke/certificate';
// Adapter shared by the two UI providers. Persistent UI metadata has no
// authority to start encryption. PairingClient also checks the secure record.
import {
  PairingClient,
  SUITE,
  type Invite,
  displayCode,
  incomingPeer,
  isV2,
  type Session,
  type WireMessage,
} from './index';

export interface Connection {
  id: string;
  sessionId?: string;
  name: string;
  code: string;
  theirPub?: string;
  status: 'accepted' | 'pending';
  unread: number;
  vouches: number;
  vouchedBy: string[];
  myCounter: number;
  lastReceivedAt: number;
  drReady?: boolean;
  isDemo?: boolean;
  suite?: typeof SUITE;
  role?: 'incoming' | 'outgoing';
  safetyNumber?: string;
  confirmed?: boolean;
  pairingError?: string;
  pathError?: string;
}
export interface Message {
  id: string;
  from: string;
  text: string;
  time: string;
  type: 'text' | 'image';
  receipt?: RecognitionCertificate;
}
type Api = {
  getIncomingRequests(id: string): Promise<{ sessions: Session[] }>;
  pollMessages(
    id: string,
    p: string,
    since: number,
  ): Promise<{ messages: (WireMessage & { id: string; createdAt: number })[] }>;
};
type Update<T> = (fn: (previous: T) => T) => void;
type State = {
  me: string;
  client: PairingClient;
  api: Api;
  connections: () => Connection[];
  update: Update<Connection[]>;
  messages: Update<Record<string, Message[]>>;
  time: () => string;
};

export function conversations({ me, client, api, connections, update, messages, time }: State) {
  function add(id: string, peer: string, role: 'incoming' | 'outgoing', name: string) {
    const item: Connection = {
      id: 'pair-' + id,
      sessionId: id,
      suite: SUITE,
      role,
      name,
      theirPub: peer,
      code: displayCode(peer),
      status: 'pending',
      unread: 0,
      vouches: 0,
      vouchedBy: [],
      myCounter: 0,
      lastReceivedAt: 0,
    };
    update((list) => (list.some((c) => c.sessionId === id) ? list : [item, ...list]));
  }
  function change(id: string, data: Partial<Connection>) {
    update((list) => list.map((c) => (c.sessionId === id ? { ...c, ...data } : c)));
  }
  function ready(id: string, safetyNumber: string) {
    change(id, { status: 'accepted', drReady: true, safetyNumber, pairingError: undefined });
  }
  async function initiate(invite: Invite) {
    if (!me || invite.v !== 2 || invite.c !== PROFILE || me === invite.p)
      throw new Error('Use another device’s SETU v2 invitation.');
    const id = await client.begin(me, invite.p);
    add(id, invite.p, 'outgoing', invite.n);
  }
  async function accept(id: string) {
    const c = connections().find((x) => x.sessionId === id && x.role === 'incoming');
    if (!me || c?.suite !== SUITE || !c.theirPub || c.status !== 'pending')
      throw new Error('Pair again with SETU v2.');
    ready(id, await client.accept(id, me, c.theirPub));
  }
  async function verify(c: Connection) {
    if (!isV2(c) || !c.sessionId || !c.theirPub || !c.safetyNumber)
      throw new Error('Pair again with SETU v2.');
    await client.confirm(c.sessionId, me, c.theirPub, c.safetyNumber);
    change(c.sessionId, { confirmed: true });
  }
  async function send(id: string, text: string, type: 'text' | 'image' = 'text') {
    const c = connections().find((x) => x.id === id);
    if (!c || c.status !== 'accepted') throw new Error('Connection unavailable');
    if (!c.isDemo || c.sessionId) {
      if (!isV2(c) || !c.confirmed || !c.sessionId || !c.theirPub || type !== 'text')
        throw new Error('Pair and verify the safety number before sending text.');
      await client.send(c.sessionId, me, c.theirPub, text);
    }
    const item = { id: Date.now().toString(36) + '-' + id, from: 'me', time: time(), text, type };
    messages((prev) => ({ ...prev, [id]: [...(prev[id] ?? []), item] }));
  }

  function watch(backgroundDelay: () => number = () => 0) {
    let stopped = false;
    let requests: ReturnType<typeof setTimeout>, inbox: ReturnType<typeof setTimeout>;
    let backoff = 2000;
    async function pollPairs() {
      try {
        const { sessions } = await api.getIncomingRequests(me);
        for (const s of sessions) {
          if (stopped) return;
          if (connections().some((c) => c.sessionId === s.id)) continue;
          try {
            const peer = incomingPeer(s, me);
            add(s.id, peer, 'incoming', displayCode(peer));
          } catch {
            /* Ignore unverified invitations. */
          }
        }
      } catch {
        /* Retry when the relay is reachable. */
      }
      for (const c of connections()) {
        if (stopped) return;
        if (
          c.status !== 'pending' ||
          c.role !== 'outgoing' ||
          !c.sessionId ||
          !c.theirPub ||
          c.suite !== SUITE
        )
          continue;
        try {
          const number = await client.complete(c.sessionId, me, c.theirPub);
          if (!stopped && number) ready(c.sessionId, number);
        } catch {
          if (!stopped)
            change(c.sessionId, {
              pairingError: 'Pairing unavailable. Check the connection or re-pair.',
            });
        }
      }
      if (!stopped) requests = setTimeout(pollPairs, Math.max(5000, backgroundDelay()));
    }
    async function pollInbox() {
      let failed = false;
      for (const c of connections()) {
        if (stopped) return;
        if (!isV2(c) || !c.confirmed || !c.sessionId || !c.theirPub) continue;
        try {
          const batch = await api.pollMessages(c.sessionId, me, Math.max(0, c.lastReceivedAt - 1));
          if (stopped || !batch.messages.length) continue;
          // Include the previous millisecond to catch messages with an identical timestamp.
          // Replayed envelopes cannot consume an already-used key.
          const valid = batch.messages.filter(
            (m) => m && Number.isSafeInteger(m.createdAt) && typeof m.id === 'string',
          );
          const sessionId = c.sessionId;
          const opened = await client.receive(sessionId, me, c.theirPub, valid, () => {
            if (!stopped && !c.pathError)
              change(sessionId, {
                pathError: 'SETU withheld a message because its EMK path did not match.',
              });
          });
          if (stopped || !opened.length) continue;
          const items = opened.map(({ record, text, receipt }): Message => ({
            receipt,
            id: record.id,
            from: 'peer',
            time: time(),
            text,
            type: 'text',
          }));
          const last = Math.max(c.lastReceivedAt, ...opened.map((x) => x.record.createdAt));
          messages((prev) => ({ ...prev, [c.id]: [...(prev[c.id] ?? []), ...items] }));
          update((list) =>
            list.map((x) =>
              x.id === c.id ? { ...x, lastReceivedAt: last, unread: x.unread + items.length } : x,
            ),
          );
        } catch {
          failed = true;
        }
      }
      backoff = failed ? Math.min(backoff * 2, 30000) : 2000;
      if (!stopped) inbox = setTimeout(pollInbox, Math.max(backoff, backgroundDelay()));
    }
    requests = setTimeout(pollPairs, Math.max(1000, backgroundDelay()));
    inbox = setTimeout(pollInbox, Math.max(backoff, backgroundDelay()));
    return () => {
      stopped = true;
      clearTimeout(requests);
      clearTimeout(inbox);
    };
  }
  return { initiate, accept, verify, send, watch };
}
