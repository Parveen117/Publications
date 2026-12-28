import nacl from 'tweetnacl';
import util from 'tweetnacl-util';
import type { Vault } from './index';
import type { Message } from './conversations';

const { encodeBase64: b64, decodeBase64: decode } = util;
const dataName = 'setu_messages',
  keyName = 'setu_history_key_v2';
const prefix = 'SETU-HISTORY-2.';
type History = Record<string, Message[]>;

/** The OS key store or IndexedDB holds the key. App data contains a sealed snapshot. */
export class EncryptedHistory {
  private tail: Promise<unknown> = Promise.resolve();
  private revision: string | null | undefined;
  constructor(
    private vault: Vault,
    private disk: Vault,
  ) {}
  private run<T>(fn: () => Promise<T>) {
    const next = this.tail
      .catch(() => {})
      .then(() => (this.vault.lock ? this.vault.lock(keyName, fn) : fn()));
    this.tail = next.then(
      () => {},
      () => {},
    );
    return next;
  }
  read() {
    return this.run(async (): Promise<History> => {
      const raw = await this.disk.get(dataName);
      this.revision = undefined;
      if (raw === null) {
        this.revision = null;
        return {};
      }
      const key = await this.vault.get(keyName);
      let json: string;
      if (raw.startsWith(prefix)) {
        if (!key) throw new Error('Missing history key');
        const box = decode(raw.slice(prefix.length));
        const k = decode(key);
        try {
          const plain = nacl.secretbox.open(box.subarray(24), box.subarray(0, 24), k);
          if (!plain) throw new Error('History authentication failed');
          try {
            json = new TextDecoder().decode(plain);
          } finally {
            plain.fill(0);
          }
        } finally {
          k.fill(0);
        }
      } else {
        if (key) throw new Error('Unsealed history after upgrade');
        json = raw;
      }
      const data = JSON.parse(json);
      // Preserve older flat archives without attaching them to a new peer.
      const parsed = Array.isArray(data) ? { legacyUnassigned: data } : data;
      if (!parsed || typeof parsed !== 'object' || !Object.values(parsed).every(Array.isArray))
        throw new Error('Unrecognized local history');
      if (!raw.startsWith(prefix) && Object.keys(parsed).some((id) => id.startsWith('pair-')))
        throw new Error('Unsealed v2 history');
      this.revision = raw;
      return parsed;
    });
  }
  write(history: History) {
    return this.run(async () => {
      if (this.revision === undefined || (await this.disk.get(dataName)) !== this.revision)
        throw new Error('History changed. Reopen this client.');
      if (!Object.keys(history).length) {
        await this.disk.remove(dataName);
        this.revision = null;
        return;
      }
      let saved = await this.vault.get(keyName);
      const creating = saved === null;
      if (!saved && this.revision?.startsWith(prefix)) throw new Error('Missing history key');
      if (!saved) saved = b64(nacl.randomBytes(32));
      const key = decode(saved);
      const bytes = new TextEncoder().encode(JSON.stringify(history));
      try {
        const nonce = nacl.randomBytes(24);
        const ciphertext = nacl.secretbox(bytes, nonce, key);
        const box = new Uint8Array(24 + ciphertext.length);
        box.set(nonce);
        box.set(ciphertext, 24);
        const next = prefix + b64(box);
        if (creating) await this.vault.set(keyName, saved);
        try {
          await this.disk.set(dataName, next);
        } catch (err) {
          // Keep a failed first migration readable if storage was full.
          if (creating && (await this.disk.get(dataName)) === this.revision)
            await this.vault.remove(keyName);
          throw err;
        }
        this.revision = next;
      } finally {
        bytes.fill(0);
        key.fill(0);
      }
    });
  }
  clear() {
    return this.run(async () => {
      await this.disk.remove(dataName);
      await this.vault.remove(keyName);
      this.revision = null;
    });
  }
}
