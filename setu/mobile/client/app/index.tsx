import React, { useEffect, useState } from 'react';
import {
  Alert,
  Keyboard,
  KeyboardAvoidingView,
  Platform,
  Pressable,
  StyleSheet,
  Text,
  TextInput,
  View,
} from 'react-native';
import { router } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useColors } from '@/hooks/useColors';
import { useSetu } from '@/context/SetuContext';
import Animated, { FadeIn, FadeInDown, FadeInUp } from 'react-native-reanimated';
import * as Haptics from 'expo-haptics';
import { pairing } from '@/lib/pairing';
import { displayCode, SUITE } from '@workspace/setu-pq';

export default function OnboardingScreen() {
  const colors = useColors();
  const insets = useSafeAreaInsets();
  const { identity, setIdentity, cryptoReady } = useSetu();
  const [name, setName] = useState('');
  const [pressed, setPressed] = useState(false);
  const [loading, setLoading] = useState(false);
  const isWeb = Platform.OS === 'web';

  useEffect(() => {
    if (identity) {
      router.replace('/(tabs)/home');
    }
  }, [identity]);

  async function handleBegin() {
    const trimmed = name.trim();
    if (!cryptoReady || trimmed.length < 1 || loading) return;
    setLoading(true);
    try {
      await Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium).catch(() => {});
      const publicKey = await pairing.identity();
      const code = displayCode(publicKey);
      setIdentity({ name: trimmed, code, publicKey, suite: SUITE });
      router.replace('/(tabs)/home');
    } catch (err) {
      // Non-fatal: surface the message so failures are never silent, let the user retry.
      console.error('[SETU] handleBegin error:', err);
      const msg = err instanceof Error ? err.message : String(err);
      Alert.alert('Setup failed', msg + '\n\nPlease try again.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <Pressable onPress={Keyboard.dismiss} style={[styles.container, { backgroundColor: colors.background }]}>
      <View style={styles.flex}>
        <KeyboardAvoidingView
          style={[
            styles.inner,
            {
              paddingTop: isWeb ? 67 + 24 : insets.top + 24,
              paddingBottom: isWeb ? 34 + 24 : insets.bottom + 24,
            },
          ]}
          behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
        >
          {/* Logo block */}
          <Animated.View entering={FadeInDown.delay(100).duration(700)} style={styles.logoBlock}>
            <Text style={[styles.wordmark, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
              SETU
            </Text>
            <Text style={[styles.tagline, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
              Connect without giving yourself away
            </Text>
          </Animated.View>

          {/* Divider */}
          <Animated.View
            entering={FadeIn.delay(400).duration(500)}
            style={[styles.divider, { backgroundColor: colors.border }]}
          />

          {/* Form — plain View so onChangeText fires correctly on old-arch Android.
               Reanimated entering animations block JS-bridge callbacks on child views,
               which keeps `name` state empty and leaves the button permanently disabled. */}
          <View style={styles.form}>
            <Text style={[styles.label, { color: colors.foreground, fontFamily: 'PlayfairDisplay_400Regular' }]}>
              What shall we call you?
            </Text>
            <TextInput
              style={[
                styles.input,
                {
                  color: colors.foreground,
                  borderColor: colors.border,
                  backgroundColor: colors.card,
                  fontFamily: 'DMSans_400Regular',
                },
              ]}
              placeholder="Your name"
              placeholderTextColor={colors.mutedForeground}
              value={name}
              onChangeText={setName}
              onSubmitEditing={handleBegin}
              returnKeyType="done"
              autoCapitalize="words"
              autoCorrect={false}
              testID="name-input"
              editable={!loading}
            />

            <Pressable
              onPress={handleBegin}
              onPressIn={() => setPressed(true)}
              onPressOut={() => setPressed(false)}
              style={[
                styles.button,
                { backgroundColor: colors.primary },
                (!name.trim() || loading) && styles.buttonDisabled,
                pressed && styles.buttonPressed,
              ]}
              disabled={!cryptoReady || !name.trim() || loading}
              testID="begin-button"
            >
              <Text style={[styles.buttonText, { color: colors.primaryForeground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
                {!cryptoReady ? 'Waiting for key storage…' : loading ? 'Setting up…' : 'Begin'}
              </Text>
            </Pressable>
          </View>

          {/* Footer */}
          <Animated.View entering={FadeIn.delay(900).duration(600)} style={styles.footer}>
            <Text style={[styles.footerText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
              Public preview · Use a QR invitation without a phone number. Chat requires a reachable test relay.
            </Text>
          </Animated.View>
        </KeyboardAvoidingView>
      </View>
    </Pressable>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  flex: { flex: 1 },
  inner: {
    flex: 1,
    justifyContent: 'center',
    paddingHorizontal: 32,
    gap: 36,
  },
  logoBlock: { alignItems: 'center', gap: 10 },
  wordmark: { fontSize: 56, letterSpacing: 10 },
  tagline: { fontSize: 13, letterSpacing: 0.4, textAlign: 'center', lineHeight: 20 },
  divider: { height: 1, marginHorizontal: 40 },
  form: { gap: 14 },
  label: { fontSize: 19, marginBottom: 2 },
  input: {
    fontSize: 16,
    borderWidth: 1,
    paddingHorizontal: 16,
    paddingVertical: 15,
    borderRadius: 2,
  },
  button: {
    paddingVertical: 17,
    borderRadius: 2,
    alignItems: 'center',
    marginTop: 4,
  },
  buttonDisabled: { opacity: 0.35 },
  buttonPressed: { opacity: 0.82 },
  buttonText: { fontSize: 17, letterSpacing: 2 },
  footer: { alignItems: 'center' },
  footerText: { fontSize: 12, textAlign: 'center', lineHeight: 18 },
});
