import { mobileApi } from './transport';

// A debug simulator can reach the loopback fixture. For two phones use a
// dedicated HTTPS test origin. No shared host or credentials ship here.
const origin = process.env.EXPO_PUBLIC_RELAY_URL?.replace(/\/$/, '');
if (origin && !/^https:\/\/[A-Za-z0-9.-]+(?::[0-9]{1,5})?$/.test(origin)) {
  throw new Error('EXPO_PUBLIC_RELAY_URL must be an HTTPS origin with no path or credentials.');
}
const base = origin ? origin + '/api' : __DEV__ ? 'http://127.0.0.1:8787/api' : '';
export const {
  createSessionRequest,
  getSession,
  getIncomingRequests,
  acceptSession,
  sendEncryptedMessage,
  pollMessages,
} = mobileApi(base);
