/** Mobile SETU v2. Only verified sessions may exchange encrypted texts. */
import React, { createContext, useContext, useEffect, useRef, useState } from 'react';
import { Alert, AppState } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import * as SecureStore from 'expo-secure-store';

import { displayCode, SUITE, type Invite } from '@workspace/setu-pq';
import { conversations, type Connection, type Message } from '@workspace/setu-pq/conversations';
export type { Connection, Message } from '@workspace/setu-pq/conversations';
import * as api from '../lib/api';
import { pairing, historyStore } from '../lib/pairing';

export interface Identity {
  name: string;
  code: string;
  publicKey: string; // Fingerprint of the ML-DSA-65 verification key
  suite?: typeof SUITE;
}

import { clearKeyPair, clearSigningKeyPair } from '@/lib/crypto';

async function deleteDRState(id: string) {
  if (/^[0-9a-f]{64}$/.test(id)) return pairing.forget(id);
  await Promise.all(['setu_dr_v1_', 'setu_rk_sec_v1_'].map((k) => SecureStore.deleteItemAsync(k + id)));
}

interface SetuContextType {
  identity: Identity | null;
  connections: Connection[];
  messages: Record<string, Message[]>;
  raviDismissed: boolean;
  cryptoReady: boolean;

  setIdentity: (identity: Identity) => void;
  clearIdentity: () => Promise<void>;

  addRealConnection: (invite: Invite) => Promise<void>;
  verifyConnection: (connection: Connection) => Promise<void>;
  acceptRealConnection: (sessionId: string) => Promise<void>;
  removeConnection: (id: string) => void;

  sendMessage: (connectionId: string, text: string) => Promise<void>;
  clearUnread: (connectionId: string) => void;
  dismissRavi: () => void;
}

const SetuContext = createContext<SetuContextType | null>(null);

// ─── Storage keys ─────────────────────────────────────────────────────────

const KEYS = {
  IDENTITY: 'setu_identity_v2',
  CONNECTIONS: 'setu_connections_v2',
  RAVI_DISMISSED: 'setu_ravi_dismissed',
} as const;

// ─── Helpers ──────────────────────────────────────────────────────────────

function displayTime(): string {
  const now = new Date();
  const h = now.getHours() % 12 || 12;
  const m = now.getMinutes().toString().padStart(2, '0');
  const ampm = now.getHours() >= 12 ? 'PM' : 'AM';
  return `${h}:${m} ${ampm}`;
}

// Reduce network activity when the OS keeps a background JS task running.
const BG_POLL_MS = 30000;

// ─── Provider ─────────────────────────────────────────────────────────────

export function SetuProvider({ children }: { children: React.ReactNode }) {
  const [identity, setIdentityState] = useState<Identity | null>(null);
  const [connections, setConnections] = useState<Connection[]>([]);
  const [messages, setMessages] = useState<Record<string, Message[]>>({});
  const [raviDismissed, setRaviDismissed] = useState(false);
  const [loaded, setLoaded] = useState(false);
  const [cryptoReady, setCryptoReady] = useState(false);

  // ── Load persisted state ───────────────────────────────────────────────

  useEffect(() => {
    async function load() {
      try {
        const [idRaw, connRaw, msgRaw, raviRaw] = await Promise.all([
          AsyncStorage.getItem(KEYS.IDENTITY),
          AsyncStorage.getItem(KEYS.CONNECTIONS),
          historyStore.read(),
          AsyncStorage.getItem(KEYS.RAVI_DISMISSED),
        ]);
        if (idRaw) {
          const saved: Identity = JSON.parse(idRaw);
          const publicKey = await pairing.identity();
          setIdentityState({ ...saved, suite: SUITE, publicKey, code: displayCode(publicKey) });
        }
        if (connRaw) setConnections(JSON.parse(connRaw) as Connection[]);
        setMessages(msgRaw);
        if (raviRaw === 'true') setRaviDismissed(true);
      } catch {
        // A locked key store must not trigger a fresh identity or erase history.
        setCryptoReady(false);
        Alert.alert(
          'Storage unavailable',
          'Unlock your device and reopen SETU to load your keys and history.',
        );
        return;
      }
      setLoaded(true);
      setCryptoReady(true);
    }
    load();
  }, []);

  useEffect(() => {
    if (!loaded) return;
    if (identity) AsyncStorage.setItem(KEYS.IDENTITY, JSON.stringify(identity)).catch(() => {});
    else AsyncStorage.removeItem(KEYS.IDENTITY).catch(() => {});
  }, [identity, loaded]);

  useEffect(() => {
    if (!loaded) return;
    AsyncStorage.setItem(KEYS.CONNECTIONS, JSON.stringify(connections)).catch(() => {});
  }, [connections, loaded]);

  useEffect(() => {
    if (!loaded) return;
    historyStore
      .write(messages)
      .catch(() => Alert.alert('History was not saved', 'Unlock your device or check free space.'));
  }, [messages, loaded]);

  const me = identity?.publicKey;

  const latest = useRef(connections);
  useEffect(() => {
    latest.current = connections;
  }, [connections]);
  const actions = conversations({
    me: me ?? '',
    client: pairing,
    api,
    connections: () => latest.current,
    update: setConnections,
    messages: setMessages,
    time: displayTime,
  });
  useEffect(() => {
    return me ? actions.watch(() => (AppState.currentState === 'active' ? 0 : BG_POLL_MS)) : undefined;
  }, [me]);
  // ─── Actions ────────────────────────────────────────────────────────────

  function setIdentity(id: Identity) {
    setIdentityState(id);
  }

  async function clearIdentity() {
    await Promise.all(connections.map((c) => c.sessionId && deleteDRState(c.sessionId)));
    await historyStore.clear();
    await pairing.resetIdentity();
    setIdentityState(null);
    setConnections([]);
    setMessages({});
    setRaviDismissed(false);
    await clearKeyPair();
    await clearSigningKeyPair();
    await Promise.all([
      AsyncStorage.removeItem(KEYS.IDENTITY),
      AsyncStorage.removeItem(KEYS.CONNECTIONS),
      AsyncStorage.removeItem(KEYS.RAVI_DISMISSED),
    ]).catch(() => {});
  }

  function removeConnection(id: string) {
    const conn = connections.find((c) => c.id === id);
    if (conn?.sessionId) deleteDRState(conn.sessionId).catch(() => {});
    setConnections((prev) => prev.filter((c) => c.id !== id));
    // Clear message history for this connection
    setMessages((prev) => {
      const next = { ...prev };
      delete next[id];
      return next;
    });
  }

  function clearUnread(connectionId: string) {
    setConnections((prev) => prev.map((c) => (c.id === connectionId ? { ...c, unread: 0 } : c)));
  }

  function dismissRavi() {
    setRaviDismissed(true);
    AsyncStorage.setItem(KEYS.RAVI_DISMISSED, 'true').catch(() => {});
  }

  return (
    <SetuContext.Provider
      value={{
        identity,
        connections,
        messages,
        raviDismissed,
        cryptoReady,
        setIdentity,
        clearIdentity,
        addRealConnection: actions.initiate,
        verifyConnection: actions.verify,
        acceptRealConnection: actions.accept,
        sendMessage: actions.send,
        removeConnection,
        clearUnread,
        dismissRavi,
      }}
    >
      {children}
    </SetuContext.Provider>
  );
}

export function useSetu() {
  const ctx = useContext(SetuContext);
  if (!ctx) throw new Error('useSetu must be used within SetuProvider');
  return ctx;
}
