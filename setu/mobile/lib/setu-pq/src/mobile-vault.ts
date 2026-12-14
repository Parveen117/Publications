import nacl from 'tweetnacl';
import util from 'tweetnacl-util';
import { bytesToHex } from '@noble/hashes/utils.js';
import type { Vault } from './index';

const { encodeBase64, decodeBase64 } = util;
const prefix = 'sealed-v2.';
type Pointer = { slot: string; key: string; nonce: string };
function pointer(value: string | null): Pointer | null {
  if (!value?.startsWith(prefix)) return null;
  const p = JSON.parse(value.slice(prefix.length)) as Pointer;
  if (!/^setu_blob_[0-9a-f]{48}$/.test(p.slot)) throw new Error('Invalid vault pointer.');
  return p;
}

/**
 * SecureStore has small item limits on some phones. Keep small records there.
 * For larger records write a new encrypted blob first, then atomically replace
 * the SecureStore pointer and one-use key. A partial write cannot rewind a chain.
 * PairingClient serializes updates to each record.
 */
export function mobileVault(secure: Vault, blobs: Vault): Vault {
  const cleanup = async (p: Pointer | null) => {
    if (p) await blobs.remove(p.slot).catch(() => {});
  };
  return {
    async get(name) {
      const value = await secure.get(name);
      const p = pointer(value);
      if (!p) return value;
      const blob = await blobs.get(p.slot);
      if (!blob) throw new Error('Missing encrypted state.');
      const key = decodeBase64(p.key);
      try {
        const opened = nacl.secretbox.open(decodeBase64(blob), decodeBase64(p.nonce), key);
        if (!opened) throw new Error('Invalid encrypted state.');
        try {
          return new TextDecoder().decode(opened);
        } finally {
          opened.fill(0);
        }
      } finally {
        key.fill(0);
      }
    },
    async set(name, value) {
      const old = pointer(await secure.get(name));
      const raw = new TextEncoder().encode(value);
      try {
        if (raw.length <= 1600 && !value.startsWith(prefix)) {
          await secure.set(name, value);
        } else {
          const nonce = nacl.randomBytes(24),
            key = nacl.randomBytes(32);
          try {
            const p: Pointer = {
              slot: 'setu_blob_' + bytesToHex(nonce),
              key: encodeBase64(key),
              nonce: encodeBase64(nonce),
            };
            await blobs.set(p.slot, encodeBase64(nacl.secretbox(raw, nonce, key)));
            // In case of an ambiguous SecureStore error leave the new blob
            // intact. Without a committed pointer it is unusable ciphertext.
            await secure.set(name, prefix + JSON.stringify(p));
          } finally {
            key.fill(0);
          }
        }
      } finally {
        raw.fill(0);
      }
      await cleanup(old);
    },
    async remove(name) {
      const old = pointer(await secure.get(name));
      await secure.remove(name);
      await cleanup(old);
    },
  };
}
