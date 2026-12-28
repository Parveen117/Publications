/**
 * Custom entry point.
 *
 * `react-native-get-random-values` MUST be the first import in the entire
 * app: it polyfills global crypto.getRandomValues, which tweetnacl reads
 * at module-load time to select its PRNG. Without it, nacl.box.keyPair()
 * throws "no PRNG" on native Android/iOS (web browsers provide
 * crypto.getRandomValues natively, which is why the web build worked).
 */
import 'react-native-get-random-values';
// The RNG polyfill may substitute Math.random in legacy remote debugging.
// Never start a SETU client when that fallback could be selected.
if (__DEV__ && require('react-native').Platform.OS !== 'web' &&
    !global.RN$Bridgeless && typeof global.nativeCallSyncHook === 'undefined') {
  throw new Error('Disable remote debugging before using SETU.');
}
require('expo-router/entry');
