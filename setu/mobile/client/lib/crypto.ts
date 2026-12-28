/** Key removal for pre-v2 installations. */
import * as SecureStore from 'expo-secure-store';
import { documents } from './pairing';

export async function clearKeyPair() {
  await Promise.all(
    ['setu_x25519_secret_v1', 'setu_x25519_public_v1'].map((key) => SecureStore.deleteItemAsync(key)),
  );
}
export async function clearSigningKeyPair() {
  await documents.reset();
  await Promise.all(
    ['setu_ed25519_sec_v1', 'setu_ed25519_pub_v1'].map((key) => SecureStore.deleteItemAsync(key)),
  );
}
export { buildQRPayload, parseQRPayload } from '@workspace/setu-pq';
