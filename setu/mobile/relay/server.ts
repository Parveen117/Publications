/** Disposable, memory-only test fixture for the public mobile client. */
import { createServer, type IncomingMessage } from 'node:http';
import { randomUUID } from 'node:crypto';
import {
  SUITE,
  verifyOffer,
  verifyAnswer,
  verifySubmission,
  type Session,
  type Submission,
  type Answer,
  type Offer,
  type WireMessage,
} from '../lib/setu-pq/src/handshake.ts';

type Delivery = WireMessage & { id: string; createdAt: number };
type Room = {
  session: Session;
  messages: Delivery[];
  highWater: Map<string, number>;
};
class Problem extends Error {
  constructor(readonly status: number) {
    super();
  }
}
async function json(req: IncomingMessage) {
  if (!/^application\/json(?:;|$)/i.test(req.headers['content-type'] ?? '')) throw new Problem(415);
  const parts: Buffer[] = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > 256 * 1024) throw new Problem(413);
    parts.push(chunk);
  }
  return JSON.parse(Buffer.concat(parts).toString('utf8'));
}

export function createTestRelay() {
  const rooms = new Map<string, Room>();
  const room = (id: string) => {
    const entry = rooms.get(id);
    if (!entry) throw new Problem(404);
    return entry;
  };
  const server = createServer(async (req, res) => {
    const reply = (status: number, payload: unknown) => {
      res.writeHead(status, {
        'Content-Type': 'application/json',
        'Cache-Control': 'no-store',
        'X-Content-Type-Options': 'nosniff',
      });
      res.end(JSON.stringify(payload));
    };
    try {
      // Native clients use HTTP directly. Keep browser pages away from this local fixture.
      if (req.headers.origin || !/^(127\.0\.0\.1|localhost)(:\d+)?$/.test(req.headers.host ?? ''))
        throw new Problem(403);
      const url = new URL(req.url ?? '/', 'http://127.0.0.1');
      const path = url.pathname;
      const pub = url.searchParams.get('pub') ?? '';
      const route = req.method + ' ' + path;
      if (route === 'GET /api/health') return reply(200, { suite: SUITE, mode: 'local-test' });

      if (route === 'POST /api/sessions/request') {
        const offer: Offer = await json(req);
        const id = verifyOffer(offer);
        const existing = rooms.get(id);
        if (existing?.session.answer) throw new Problem(409);
        if (!existing) {
          if (rooms.size >= 16) throw new Problem(503);
          rooms.set(id, {
            session: { id, offer, status: 'pending' },
            messages: [],
            highWater: new Map(),
          });
        }
        return reply(201, { sessionId: id, suite: SUITE });
      }
      if (route === 'GET /api/sessions/requests') {
        const sessions = [...rooms.values()]
          .map((r) => r.session)
          .filter((s) => s.status === 'pending' && s.offer.responderPub === pub);
        return reply(200, { sessions });
      }
      const sessionPath = /^\/api\/sessions\/([0-9a-f]{64})(\/accept)?$/.exec(path);
      if (sessionPath && req.method === 'GET' && !sessionPath[2]) {
        return reply(200, room(sessionPath[1]).session);
      }
      if (sessionPath && req.method === 'POST' && sessionPath[2]) {
        const answer: Answer = await json(req);
        const { session } = room(sessionPath[1]);
        verifyAnswer(session.id, session.offer.responderPub, answer);
        if (session.answer && session.answer.signature !== answer.signature) throw new Problem(409);
        session.answer = answer;
        session.status = 'active';
        return reply(200, session);
      }
      if (route === 'POST /api/messages') {
        const submission: Submission = await json(req);
        const r = room(submission.sessionId);
        const wire = verifySubmission(r.session, submission);
        if (wire.counter <= (r.highWater.get(wire.senderPub) ?? 0)) throw new Problem(409);
        const delivery = { id: randomUUID(), createdAt: Date.now() };
        r.highWater.set(wire.senderPub, wire.counter);
        r.messages.push({ ...wire, ...delivery });
        if (r.messages.length > 32) r.messages.shift();
        return reply(201, delivery);
      }
      const poll = /^\/api\/messages\/poll\/([0-9a-f]{64})$/.exec(path);
      if (req.method === 'GET' && poll) {
        const r = room(poll[1]);
        const { initiatorPub, responderPub } = r.session.offer;
        if (!r.session.answer || ![initiatorPub, responderPub].includes(pub)) throw new Problem(403);
        const since = Number(url.searchParams.get('since') ?? 0);
        if (!Number.isSafeInteger(since) || since < 0) throw new Problem(400);
        return reply(200, {
          messages: r.messages.filter((m) => m.senderPub !== pub && m.createdAt > since),
        });
      }
      throw new Problem(404);
    } catch (err) {
      return reply(err instanceof Problem ? err.status : 400, { error: 'Test relay rejected request' });
    }
  });
  server.requestTimeout = 15000;
  server.headersTimeout = 10000;
  return server;
}
