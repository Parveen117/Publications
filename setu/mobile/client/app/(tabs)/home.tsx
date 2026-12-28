import { isV2, SUITE } from '@workspace/setu-pq';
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
import { useSetu, type Connection } from '@/context/SetuContext';
import { Feather } from '@expo/vector-icons';
import * as Clipboard from 'expo-clipboard';
import * as Haptics from 'expo-haptics';
import Animated, { FadeIn, FadeInDown } from 'react-native-reanimated';
import QRCode from 'react-native-qrcode-svg';
import { buildQRPayload } from '@/lib/crypto';

export default function HomeScreen() {
  const colors = useColors();
  const insets = useSafeAreaInsets();
  const { identity, connections, removeConnection } = useSetu();
  const [copied, setCopied] = useState(false);
  const isWeb = Platform.OS === 'web';

  async function handleCopyCode() {
    if (!identity?.code) return;
    await Clipboard.setStringAsync(buildQRPayload(identity.publicKey, identity.name));
    await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  }

  function handleConnectionPress(conn: Connection) {
    if (conn.status === 'accepted') {
      router.push({ pathname: '/(tabs)/chat', params: { connectionId: conn.id } });
    } else {
      router.push('/(tabs)/connect');
    }
  }

  function handleConnectionLongPress(conn: Connection) {
    Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium);
    Alert.alert(
      conn.name,
      'Remove this connection? Their message history will also be cleared.',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Remove',
          style: 'destructive',
          onPress: () => {
            Haptics.notificationAsync(Haptics.NotificationFeedbackType.Warning);
            removeConnection(conn.id);
          },
        },
      ]
    );
  }

  const tabBarHeight = isWeb ? 84 : insets.bottom + 60;

  // The invitation pins the signing key fingerprint.
  const qrPayload = identity
    ? buildQRPayload(identity.publicKey, identity.name)
    : null;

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
        <View>
          <Text style={[styles.wordmark, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
            SETU
          </Text>
        </View>
        <Text style={[styles.headerSub, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
          your private channel
        </Text>
      </View>

      <ScrollView
        style={styles.scroll}
        contentContainerStyle={[styles.scrollContent, { paddingBottom: tabBarHeight + 24 }]}
        showsVerticalScrollIndicator={false}
      >
        {/* Identity Card */}
        {identity && (
          <Animated.View
            entering={FadeInDown.delay(80).duration(500)}
            style={[styles.card, { backgroundColor: colors.card, borderColor: colors.border }]}
          >
            {/* Watermark */}
            <Text
              style={[styles.cardWatermark, { color: colors.border, fontFamily: 'PlayfairDisplay_700Bold' }]}
              aria-hidden
            >
              SETU
            </Text>

            <View style={styles.cardBody}>
              <View style={styles.cardLeft}>
                <Text style={[styles.cardName, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
                  {identity.name}
                </Text>
                <Text style={[styles.cardLabel, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                  your identity
                </Text>
                <View style={styles.codeRow}>
                  <Text style={[styles.code, { color: colors.primary, fontFamily: 'DMSans_500Medium' }]} numberOfLines={1}>
                    {identity.code}
                  </Text>
                  <TouchableOpacity onPress={handleCopyCode} style={styles.copyBtn} testID="copy-code">
                    <Feather
                      name={copied ? 'check' : 'copy'}
                      size={13}
                      color={copied ? colors.primary : colors.mutedForeground}
                    />
                  </TouchableOpacity>
                </View>
              </View>
              {/* Scan from the SETU v2 Connect screen. */}
              <View style={[styles.cardRight, { backgroundColor: '#fff', padding: 6, borderRadius: 4 }]}>
                {qrPayload ? (
                  <QRCode
                    value={qrPayload}
                    size={80}
                    color="#1a1612"
                    backgroundColor="#ffffff"
                  />
                ) : null}
              </View>
            </View>

            <View style={[styles.cardFooter, { borderTopColor: colors.border }]}>
              <Feather name="lock" size={11} color={colors.primary} />
              <Text style={[styles.cardFooterText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                SETU v2 · hybrid post-quantum pairing
              </Text>
            </View>
          </Animated.View>
        )}

        {/* Connections section */}
        <Animated.View entering={FadeIn.delay(200).duration(500)}>
          <Text style={[styles.sectionTitle, { color: colors.mutedForeground, fontFamily: 'PlayfairDisplay_400Regular' }]}>
            Connections
          </Text>

          {connections.length === 0 ? (
            <View style={styles.emptyState}>
              <Feather name="users" size={30} color={colors.mutedForeground} />
              <Text style={[styles.emptyTitle, { color: colors.foreground, fontFamily: 'PlayfairDisplay_400Regular' }]}>
                No connections yet
              </Text>
              <Text style={[styles.emptyText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                Tap + to connect with someone using their SETU v2 QR code
              </Text>
            </View>
          ) : (
            <>
            {connections.map((conn) => (
              <Pressable
                key={conn.id}
                onPress={() => handleConnectionPress(conn)}
                onLongPress={() => handleConnectionLongPress(conn)}
                delayLongPress={400}
                style={({ pressed }) => [
                  styles.connRow,
                  { borderBottomColor: colors.border },
                  pressed && styles.connRowPressed,
                ]}
              >
                <View style={[styles.connAvatar, { backgroundColor: colors.secondary, borderColor: colors.border }]}>
                  <Text style={[styles.connAvatarText, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
                    {conn.name[0]}
                  </Text>
                </View>
                <View style={styles.connInfo}>
                  <View style={styles.connNameRow}>
                    <Text style={[styles.connName, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
                      {conn.name}
                    </Text>
                    {isV2(conn) && conn.confirmed && (
                      <Feather name="lock" size={11} color={colors.primary} />
                    )}
                  </View>
                  <Text style={[styles.connSub, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                    {conn.status === 'accepted'
                      ? conn.isDemo
                        ? 'Demo connection'
                        : !isV2(conn) ? 'Pair again with v2' : conn.confirmed ? 'Hybrid encryption' : 'Compare safety numbers'
                      : conn.pairingError ?? (conn.role === 'incoming' ? 'Review request' : 'Request sent')}
                  </Text>
                </View>
                <View style={styles.connRight}>
                  {conn.unread > 0 && (
                    <View style={[styles.badge, { backgroundColor: colors.primary }]}>
                      <Text style={[styles.badgeText, { color: colors.primaryForeground, fontFamily: 'DMSans_700Bold' }]}>
                        {conn.unread}
                      </Text>
                    </View>
                  )}
                  {conn.status === 'pending' && (
                    <View style={[styles.pendingPill, { backgroundColor: colors.muted }]}>
                      <Text style={[styles.pendingPillText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                        pending
                      </Text>
                    </View>
                  )}
                  <Feather name="chevron-right" size={16} color={colors.mutedForeground} />
                </View>
              </Pressable>
            ))}
            <Text style={[styles.hintText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
              Long-press a connection to remove it
            </Text>
            </>
          )}
        </Animated.View>
      </ScrollView>

      {/* FAB */}
      <TouchableOpacity
        style={[
          styles.fab,
          {
            backgroundColor: colors.primary,
            bottom: tabBarHeight + 12,
            shadowColor: colors.foreground,
          },
        ]}
        onPress={() => router.push('/(tabs)/connect')}
        testID="add-connection-fab"
      >
        <Feather name="user-plus" size={20} color={colors.primaryForeground} />
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  header: {
    paddingHorizontal: 24,
    paddingBottom: 14,
    borderBottomWidth: 1,
    flexDirection: 'row',
    alignItems: 'baseline',
    gap: 10,
  },
  wordmark: { fontSize: 26, letterSpacing: 5 },
  headerSub: { fontSize: 12, letterSpacing: 0.2 },
  scroll: { flex: 1 },
  scrollContent: { paddingHorizontal: 20, paddingTop: 20 },
  card: {
    borderRadius: 3,
    borderWidth: 1,
    padding: 20,
    marginBottom: 28,
    overflow: 'hidden',
  },
  cardWatermark: {
    position: 'absolute',
    right: -10,
    top: -8,
    fontSize: 72,
    letterSpacing: 4,
    opacity: 0.6,
  },
  cardBody: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'flex-start',
    marginBottom: 16,
  },
  cardLeft: { flex: 1, gap: 5 },
  cardRight: { marginLeft: 16 },
  cardName: { fontSize: 24 },
  cardLabel: { fontSize: 11, letterSpacing: 0.3 },
  codeRow: { flexDirection: 'row', alignItems: 'center', gap: 8, marginTop: 6 },
  code: { fontSize: 13, letterSpacing: 1 },
  copyBtn: { padding: 4 },
  cardFooter: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 5,
    borderTopWidth: 1,
    paddingTop: 12,
  },
  cardFooterText: { fontSize: 11, letterSpacing: 0.2 },
  sectionTitle: { fontSize: 14, letterSpacing: 0.5, marginBottom: 4 },
  emptyState: { alignItems: 'center', gap: 10, paddingVertical: 40 },
  emptyTitle: { fontSize: 18, marginTop: 4 },
  emptyText: { fontSize: 13, textAlign: 'center', paddingHorizontal: 24, lineHeight: 19 },
  connRow: {
    flexDirection: 'row',
    alignItems: 'center',
    paddingVertical: 14,
    paddingHorizontal: 2,
    borderBottomWidth: 1,
    gap: 12,
  },
  connRowPressed: { opacity: 0.65 },
  connAvatar: {
    width: 44,
    height: 44,
    borderRadius: 22,
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 1,
  },
  connAvatarText: { fontSize: 18 },
  connInfo: { flex: 1, gap: 2 },
  connNameRow: { flexDirection: 'row', alignItems: 'center', gap: 5 },
  connName: { fontSize: 15 },
  connSub: { fontSize: 12 },
  connRight: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  badge: {
    borderRadius: 10,
    minWidth: 20,
    height: 20,
    alignItems: 'center',
    justifyContent: 'center',
    paddingHorizontal: 5,
  },
  badgeText: { fontSize: 11 },
  pendingPill: { borderRadius: 10, paddingHorizontal: 8, paddingVertical: 3 },
  pendingPillText: { fontSize: 11 },
  hintText: { fontSize: 11, textAlign: 'center', marginTop: 16, letterSpacing: 0.2 },
  fab: {
    position: 'absolute',
    right: 20,
    width: 52,
    height: 52,
    borderRadius: 26,
    alignItems: 'center',
    justifyContent: 'center',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.18,
    shadowRadius: 6,
    elevation: 4,
  },
});
