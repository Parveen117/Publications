import { SUITE } from '@workspace/setu-pq';
/**
 * Connect screen — two flows:
 *
 * ADD tab:  Scan another person's QR code (opens /scan modal).
 *           QR scan requests pairing through the relay.
 *
 * SHARE tab: Shows your own real QR code (encoding your signing key fingerprint).
 *            The other person can request a pairing.
 *
 * Incoming requests (pending sessions where you are the responder) are shown
 * as cards — Accept completes the key agreement; ✕ dismisses the request.
 */
import React, { useState } from 'react';
import {
  Alert,
  Platform,
  Pressable,
  ScrollView,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';
import { router } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useColors } from '@/hooks/useColors';
import { useSetu } from '@/context/SetuContext';
import { Feather } from '@expo/vector-icons';
import * as Clipboard from 'expo-clipboard';
import * as Haptics from 'expo-haptics';
import Animated, { FadeIn, FadeInDown } from 'react-native-reanimated';
import QRCode from 'react-native-qrcode-svg';
import { buildQRPayload, parseQRPayload } from '@/lib/crypto';

type Tab = 'add' | 'share';

export default function ConnectScreen() {
  const colors = useColors();
  const insets = useSafeAreaInsets();
  const {
    identity,
    addRealConnection,
    connections,
    acceptRealConnection,
    removeConnection,
  } = useSetu();

  const [activeTab, setActiveTab] = useState<Tab>('add');
  const [pasting, setPasting] = useState(false);
  const [copiedOwn, setCopiedOwn] = useState(false);
  const [acceptingId, setAcceptingId] = useState<string | null>(null);

  const isWeb = Platform.OS === 'web';
  const tabBarHeight = isWeb ? 84 : insets.bottom + 60;

  // Pending incoming sessions where we're the responder
  const incomingRequests = connections.filter(
    (c) => c.status === 'pending' && c.role === 'incoming' && c.suite === SUITE && c.sessionId && c.theirPub
  );

  const qrPayload = identity
    ? buildQRPayload(identity.publicKey, identity.name)
    : null;

  async function handleCopyOwnCode() {
    if (!identity?.code) return;
    await Clipboard.setStringAsync(buildQRPayload(identity.publicKey, identity.name));
    await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success).catch(() => {});
    setCopiedOwn(true);
    setTimeout(() => setCopiedOwn(false), 2000);
  }

  async function pasteInvitation() {
    if (pasting || !identity) return;
    setPasting(true);
    try {
      const invite = parseQRPayload((await Clipboard.getStringAsync()).trim());
      if (!invite || invite.p === identity.publicKey) {
        Alert.alert('Invitation required', 'Copy the full EMK-1 invitation from the other device.');
        return;
      }
      await addRealConnection(invite);
      Alert.alert('Request sent', 'Accept on the other device, then compare every safety number group.');
    } catch {
      Alert.alert('Pairing unavailable', 'Check the test relay and clipboard permission.');
    } finally {
      setPasting(false);
    }
  }

  async function handleAcceptReal(connectionId: string, sessionId: string) {
    setAcceptingId(connectionId);
    try {
      await acceptRealConnection(sessionId);
      await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success).catch(() => {});
      router.push({pathname:'/(tabs)/chat',params:{connectionId}});
    } catch (err) {
      const msg = err instanceof Error ? err.message : String(err);
      Alert.alert('Could not accept connection', msg + '\n\nPlease try again.');
    } finally {
      setAcceptingId(null);
    }
  }

  function handleDeclineReal(connectionId: string, name: string) {
    Alert.alert(
      `Decline request from ${name}?`,
      'This will remove the connection request.',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Decline',
          style: 'destructive',
          onPress: async () => {
            await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Warning).catch(() => {});
            removeConnection(connectionId);
          },
        },
      ]
    );
  }

  return (
    <View style={[styles.container, { backgroundColor: colors.background }]}>
      {/* Header */}
      <View
        style={[
          styles.header,
          {
            paddingTop: isWeb ? 67 + 14 : insets.top + 14,
            borderBottomColor: colors.border,
          },
        ]}
      >
        <Text
          style={[
            styles.title,
            { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' },
          ]}
        >
          Connect
        </Text>
      </View>

      {/* Incoming real requests */}
      {incomingRequests.map((req) => (
        <Animated.View
          key={req.id}
          entering={FadeIn.duration(400)}
          style={[
            styles.incomingCard,
            { backgroundColor: colors.card, borderColor: colors.primary },
          ]}
        >
          <View style={styles.incomingLeft}>
            <View
              style={[
                styles.incomingAvatar,
                { backgroundColor: colors.secondary, borderColor: colors.border },
              ]}
            >
              <Text
                style={[
                  styles.incomingAvatarText,
                  { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' },
                ]}
              >
                {req.code[5] ?? '?'}
              </Text>
            </View>
            <View style={styles.incomingInfo}>
              <View style={styles.incomingNameRow}>
                <Text
                  style={[
                    styles.incomingCode,
                    { color: colors.foreground, fontFamily: 'DMSans_500Medium' },
                  ]}
                >
                  {req.code}
                </Text>
                <Feather name="lock" size={10} color={colors.primary} />
              </View>
              <Text
                style={[
                  styles.incomingLabel,
                  { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' },
                ]}
              >
                requests a SETU v2 pairing
              </Text>
            </View>
          </View>
          <View style={styles.incomingActions}>
            <TouchableOpacity
              onPress={() => handleDeclineReal(req.id, req.code)}
              style={[styles.declineBtn, { borderColor: colors.border }]}
              hitSlop={{ top: 8, bottom: 8, left: 8, right: 8 }}
            >
              <Feather name="x" size={14} color={colors.mutedForeground} />
            </TouchableOpacity>
            <TouchableOpacity
              onPress={() => req.sessionId && handleAcceptReal(req.id, req.sessionId)}
              disabled={acceptingId === req.id}
              style={[styles.acceptBtn, { backgroundColor: colors.primary }]}
            >
              <Feather name="check" size={14} color={colors.primaryForeground} />
              <Text
                style={[
                  styles.acceptBtnText,
                  { color: colors.primaryForeground, fontFamily: 'DMSans_500Medium' },
                ]}
              >
                {acceptingId === req.id ? '…' : 'Accept'}
              </Text>
            </TouchableOpacity>
          </View>
        </Animated.View>
      ))}

      {/* Tab switcher */}
      <View style={[styles.tabRow, { borderBottomColor: colors.border }]}>
        {(['add', 'share'] as Tab[]).map((tab) => (
          <Pressable
            key={tab}
            onPress={() => setActiveTab(tab)}
            style={[
              styles.tabItem,
              activeTab === tab && [
                styles.tabItemActive,
                { borderBottomColor: colors.primary },
              ],
            ]}
          >
            <Text
              style={[
                styles.tabLabel,
                {
                  color:
                    activeTab === tab ? colors.primary : colors.mutedForeground,
                  fontFamily:
                    activeTab === tab ? 'DMSans_500Medium' : 'DMSans_400Regular',
                },
              ]}
            >
              {tab === 'add' ? 'Add Someone' : 'Share My Code'}
            </Text>
          </Pressable>
        ))}
      </View>

      <ScrollView
        style={styles.scroll}
        contentContainerStyle={[
          styles.scrollContent,
          { paddingBottom: tabBarHeight + 24 },
        ]}
        keyboardShouldPersistTaps="handled"
      >
        {/* ── ADD TAB ───────────────────────────────────────────────────── */}
        {activeTab === 'add' ? (
          <Animated.View entering={FadeInDown.duration(300)} style={styles.addTab}>
            {/* Primary action */}
            <TouchableOpacity
              onPress={() => router.push('/scan')}
              style={[styles.scanBtn, { backgroundColor: colors.primary }]}
              testID="open-scanner"
            >
              <Feather name="camera" size={22} color={colors.primaryForeground} />
              <Text
                style={[
                  styles.scanBtnText,
                  {
                    color: colors.primaryForeground,
                    fontFamily: 'PlayfairDisplay_700Bold',
                  },
                ]}
              >
                Scan QR Code
              </Text>
            </TouchableOpacity>

            <TouchableOpacity
              onPress={pasteInvitation}
              disabled={pasting}
              accessibilityRole="button"
              style={[styles.copyCodeBtn, { borderColor: colors.border, backgroundColor: colors.secondary }]}
              testID="paste-invitation"
            >
              <Feather name="clipboard" size={18} color={colors.foreground} />
              <Text style={{ color: colors.foreground, fontFamily: 'DMSans_500Medium' }}>
                {pasting ? 'Sending request…' : 'Paste invitation'}
              </Text>
            </TouchableOpacity>

            {/* Explanation */}
            <View
              style={[
                styles.hintCard,
                { backgroundColor: colors.card, borderColor: colors.border },
              ]}
            >
              <Feather name="info" size={14} color={colors.mutedForeground} />
              <Text
                style={[
                  styles.hintText,
                  { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' },
                ]}
              >
                Point your camera at another person's SETU QR code. They can show
                it from their Home or Connect → Share My Code screen. Once accepted, compare safety numbers before sending messages.
              </Text>
            </View>
          </Animated.View>
        ) : (
          /* ── SHARE TAB ───────────────────────────────────────────────── */
          <Animated.View
            entering={FadeInDown.duration(300)}
            style={styles.shareTab}
          >
            <View
              style={[
                styles.shareCard,
                { backgroundColor: colors.card, borderColor: colors.border },
              ]}
            >
              <Text
                style={[
                  styles.shareCardTitle,
                  {
                    color: colors.foreground,
                    fontFamily: 'PlayfairDisplay_400Regular',
                  },
                ]}
              >
                Your connect code
              </Text>
              {/* Real scannable QR */}
              <View
                style={[
                  styles.qrWrapper,
                  { backgroundColor: '#fff', borderRadius: 8 },
                ]}
              >
                {qrPayload ? (
                  <QRCode
                    value={qrPayload}
                    size={180}
                    color="#1a1612"
                    backgroundColor="#ffffff"
                  />
                ) : null}
              </View>
              <Text
                style={[
                  styles.shareCode,
                  { color: colors.primary, fontFamily: 'DMSans_500Medium' },
                ]}
              >
                {identity?.code ?? ''}
              </Text>
              <TouchableOpacity
                onPress={handleCopyOwnCode}
                style={[
                  styles.copyCodeBtn,
                  {
                    borderColor: colors.border,
                    backgroundColor: colors.secondary,
                  },
                ]}
              >
                <Feather
                  name={copiedOwn ? 'check' : 'copy'}
                  size={14}
                  color={copiedOwn ? colors.primary : colors.foreground}
                />
                <Text
                  style={[
                    styles.copyCodeText,
                    {
                      color: copiedOwn ? colors.primary : colors.foreground,
                      fontFamily: 'DMSans_400Regular',
                    },
                  ]}
                >
                  {copiedOwn ? 'Copied!' : 'Copy invitation'}
                </Text>
              </TouchableOpacity>
            </View>
            <Text
              style={[
                styles.shareHint,
                { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' },
              ]}
            >
              Scan this invitation in SETU v2. Compare safety numbers together after acceptance. No phone number is needed.
            </Text>
          </Animated.View>
        )}
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  header: { paddingHorizontal: 24, paddingBottom: 14, borderBottomWidth: 1 },
  title: { fontSize: 26, letterSpacing: 3 },
  incomingCard: {
    margin: 16,
    marginBottom: 4,
    borderRadius: 3,
    borderWidth: 1,
    padding: 14,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
  },
  incomingLeft: { flexDirection: 'row', alignItems: 'center', gap: 10, flex: 1 },
  incomingAvatar: {
    width: 38,
    height: 38,
    borderRadius: 19,
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 1,
  },
  incomingAvatarText: { fontSize: 16 },
  incomingInfo: { gap: 1, flex: 1 },
  incomingNameRow: { flexDirection: 'row', alignItems: 'center', gap: 5 },
  incomingCode: { fontSize: 13, letterSpacing: 1 },
  incomingLabel: { fontSize: 12 },
  incomingActions: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  declineBtn: {
    width: 34,
    height: 34,
    borderRadius: 17,
    borderWidth: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  acceptBtn: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 5,
    paddingHorizontal: 12,
    paddingVertical: 7,
    borderRadius: 17,
  },
  acceptBtnText: { fontSize: 13 },
  tabRow: { flexDirection: 'row', borderBottomWidth: 1, marginTop: 8 },
  tabItem: {
    flex: 1,
    alignItems: 'center',
    paddingVertical: 12,
    borderBottomWidth: 2,
    borderBottomColor: 'transparent',
  },
  tabItemActive: {},
  tabLabel: { fontSize: 14, letterSpacing: 0.2 },
  scroll: { flex: 1 },
  scrollContent: { padding: 24 },
  addTab: { gap: 20 },
  scanBtn: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 12,
    paddingVertical: 20,
    borderRadius: 2,
  },
  scanBtnText: { fontSize: 18, letterSpacing: 1 },
  hintCard: {
    flexDirection: 'row',
    gap: 10,
    padding: 16,
    borderRadius: 3,
    borderWidth: 1,
    alignItems: 'flex-start',
  },
  hintText: { flex: 1, fontSize: 13, lineHeight: 20 },
  shareTab: { gap: 16, alignItems: 'center' },
  shareCard: {
    borderRadius: 3,
    borderWidth: 1,
    padding: 24,
    alignItems: 'center',
    gap: 16,
    width: '100%',
  },
  shareCardTitle: { fontSize: 16 },
  qrWrapper: { padding: 16 },
  shareCode: { fontSize: 18, letterSpacing: 2 },
  copyCodeBtn: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 6,
    paddingHorizontal: 16,
    paddingVertical: 10,
    borderRadius: 2,
    borderWidth: 1,
  },
  copyCodeText: { fontSize: 14 },
  shareHint: {
    fontSize: 13,
    textAlign: 'center',
    lineHeight: 20,
    paddingHorizontal: 16,
  },
});
