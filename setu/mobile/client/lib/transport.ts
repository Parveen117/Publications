/**
 * SETU API Client
 *
 * Typed wrappers around the relay API. All message bodies are opaque
 * to this client — no plaintext ever passes through these functions.
 */

// ─── Types ────────────────────────────────────────────────────────────────

import type { Offer, Answer, Session, Submission } from '@workspace/setu-pq/handshake';
export type { Session } from '@workspace/setu-pq/handshake';

export interface MessageRecord {
  id: string;
  sessionId: string;
  senderPub: string;
  /** Sender's current DR ratchet public key */
  ratchetPub: string;
  /** DR header: messages in previous sending chain */
  pn: number;
  /** DR header: 0-based position in current sending chain */
  msgN: number;
  nonce: string;
  ciphertext: string;
  counter: number;
  createdAt: number;
}

// ─── Helpers ──────────────────────────────────────────────────────────────

export function mobileApi(base: string) {
  async function apiFetch<T>(path: string, init?: RequestInit, retries = 2): Promise<T> {
    if (!base) throw new Error('SETU relay domain is missing from this build.');
    let lastError: unknown;
    for (let attempt = 0; attempt <= retries; attempt++) {
      try {
        const res = await fetch(`${base}${path}`, {
          headers: { 'Content-Type': 'application/json' },
          ...init,
        });
        if (!res.ok) {
          throw new Error(`Test relay returned ${res.status}`);
        }
        return (await res.json()) as T;
      } catch (err) {
        lastError = err;
        if (attempt < retries) await new Promise((r) => setTimeout(r, 300 * (attempt + 1)));
      }
    }
    throw lastError;
  }

  // ─── Sessions ─────────────────────────────────────────────────────────────

  function createSessionRequest(offer: Offer) {
    return apiFetch<{ sessionId: string; suite: string }>('/sessions/request', {
      method: 'POST',
      body: JSON.stringify(offer),
    });
  }
  function getSession(id: string) {
    return apiFetch<Session>('/sessions/' + encodeURIComponent(id));
  }
  function getIncomingRequests(id: string) {
    return apiFetch<{ sessions: Session[] }>('/sessions/requests?pub=' + encodeURIComponent(id));
  }
  function acceptSession(id: string, answer: Answer) {
    return apiFetch<Session>('/sessions/' + encodeURIComponent(id) + '/accept', {
      method: 'POST',
      body: JSON.stringify(answer),
    });
  }

  async function sendEncryptedMessage(
    envelope: Submission,
  ): Promise<{ id: string; createdAt: number }> {
    return apiFetch('/messages', { method: 'POST', body: JSON.stringify(envelope) });
  }

  /**
   * Poll for new messages in a session.
   * Returns only messages NOT sent by myPub and newer than `since` (unix ms).
   */
  async function pollMessages(
    sessionId: string,
    myPub: string,
    since: number,
  ): Promise<{ messages: MessageRecord[] }> {
    return apiFetch(`/messages/poll/${sessionId}?pub=${encodeURIComponent(myPub)}&since=${since}`);
  }

  return {
    createSessionRequest,
    getSession,
    getIncomingRequests,
    acceptSession,
    sendEncryptedMessage,
    pollMessages,
  };
}
