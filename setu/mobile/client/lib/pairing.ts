import { EncryptedHistory } from '@workspace/setu-pq/history';
import * as SecureStore from 'expo-secure-store';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { PairingClient, type Vault } from '@workspace/setu-pq';
import { mobileVault } from '@workspace/setu-pq/mobile-vault';
import { DocumentSigner } from '@workspace/setu-pq/proofs';
import * as api from './api';

const secure: Vault = {
  get: (key) => SecureStore.getItemAsync(key),
  set: (key, value) =>
    SecureStore.setItemAsync(key, value, {
      keychainAccessible: SecureStore.WHEN_UNLOCKED_THIS_DEVICE_ONLY,
    }),
  remove: (key) => SecureStore.deleteItemAsync(key),
};
const disk: Vault = {
  get: (key) => AsyncStorage.getItem(key),
  set: (key, value) => AsyncStorage.setItem(key, value),
  remove: (key) => AsyncStorage.removeItem(key),
};
export const pairing = new PairingClient(mobileVault(secure, disk), api);
export const historyStore = new EncryptedHistory(secure, disk);
export const documents = new DocumentSigner(secure);
