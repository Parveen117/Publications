import { isV2, buildQRPayload } from '@workspace/setu-pq';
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
import Animated, { FadeInDown } from 'react-native-reanimated';

export default function ProfileScreen() {
  const colors = useColors();
  const insets = useSafeAreaInsets();
  const { identity, connections, clearIdentity, removeConnection } = useSetu();
  const [copied, setCopied] = useState(false);
  const isWeb = Platform.OS === 'web';
  const tabBarHeight = isWeb ? 84 : insets.bottom + 60;

  const acceptedCount = connections.filter((c) => c.status === 'accepted').length;
  const pendingCount = connections.filter((c) => c.status === 'pending').length;
  const vouchCount = connections
    .filter((c) => c.status === 'accepted')
    .reduce((sum, c) => sum + c.vouches, 0);

  async function handleCopyCode() {
    if (!identity?.code) return;
    await Clipboard.setStringAsync(buildQRPayload(identity.publicKey,identity.name));
    await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  }

  function handleRemoveConnection(id: string, name: string) {
    Alert.alert(
      `Remove ${name}?`,
      'This will remove the connection and clear its message history.',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Remove',
          style: 'destructive',
          onPress: async () => {
            await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Warning);
            removeConnection(id);
          },
        },
      ]
    );
  }

  function handleReset() {
    Alert.alert(
      'Delete your identity?',
      'This will permanently delete your SETU code, name, and every connection. Anyone who had your code will no longer be able to reach you. This cannot be undone.',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Delete permanently',
          style: 'destructive',
          onPress: async () => {
            await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Warning);
            await clearIdentity();
            router.replace('/');
          },
        },
      ]
    );
  }

  if (!identity) {
    return (
      <View style={[styles.container, { backgroundColor: colors.background }]}>
        <View
          style={[
            styles.header,
            {
              paddingTop: isWeb ? 67 + 14 : insets.top + 14,
              borderBottomColor: colors.border,
            },
          ]}
        >
          <Text style={[styles.title, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
            Profile
          </Text>
        </View>
        <View style={styles.emptyState}>
          <Feather name="user" size={32} color={colors.mutedForeground} />
          <Text style={[styles.emptyText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
            No identity found
          </Text>
        </View>
      </View>
    );
  }

  const initials = identity.name
    .split(' ')
    .map((w) => w[0])
    .slice(0, 2)
    .join('')
    .toUpperCase();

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
        <Text style={[styles.title, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
          Profile
        </Text>
      </View>

      <ScrollView
        style={styles.scroll}
        contentContainerStyle={[styles.scrollContent, { paddingBottom: tabBarHeight + 24 }]}
        showsVerticalScrollIndicator={false}
      >
        {/* Avatar + name */}
        <Animated.View entering={FadeInDown.delay(80).duration(500)} style={styles.profileBlock}>
          <View style={[styles.avatarLarge, { backgroundColor: colors.secondary, borderColor: colors.border }]}>
            <Text style={[styles.avatarText, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
              {initials}
            </Text>
          </View>
          <Text style={[styles.name, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
            {identity.name}
          </Text>
          <TouchableOpacity accessibilityLabel="Copy full invitation" onPress={handleCopyCode} style={styles.codeRow} testID="copy-code">
            <Text style={[styles.code, { color: colors.primary, fontFamily: 'DMSans_500Medium' }]}>
              {identity.code}
            </Text>
            <Feather
              name={copied ? 'check' : 'copy'}
              size={14}
              color={copied ? colors.primary : colors.mutedForeground}
            />
          </TouchableOpacity>
        </Animated.View>

        {/* Stats */}
        <Animated.View
          entering={FadeInDown.delay(150).duration(500)}
          style={[styles.statsRow, { borderColor: colors.border, backgroundColor: colors.card }]}
        >
          <View style={styles.stat}>
            <Text style={[styles.statNum, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
              {acceptedCount}
            </Text>
            <Text style={[styles.statLabel, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
              Connected
            </Text>
          </View>
          <View style={[styles.statDivider, { backgroundColor: colors.border }]} />
          <View style={styles.stat}>
            <Text style={[styles.statNum, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
              {pendingCount}
            </Text>
            <Text style={[styles.statLabel, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
              Pending
            </Text>
          </View>
          <View style={[styles.statDivider, { backgroundColor: colors.border }]} />
          <View style={styles.stat}>
            <Text style={[styles.statNum, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
              {vouchCount}
            </Text>
            <Text style={[styles.statLabel, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
              Vouches
            </Text>
          </View>
        </Animated.View>

        {/* Real person shield */}
        <Animated.View
          entering={FadeInDown.delay(220).duration(500)}
          style={[styles.shieldCard, { backgroundColor: colors.card, borderColor: colors.border }]}
        >
          <View style={styles.shieldIcon}>
            <Feather name="shield" size={22} color={colors.primary} />
          </View>
          <View style={styles.shieldInfo}>
            <Text style={[styles.shieldTitle, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
              Real person
            </Text>
            <Text style={[styles.shieldSub, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
              Your connections vouch for you. No bots, no fake accounts.
            </Text>
          </View>
        </Animated.View>

        {/* Connections list */}
        {connections.length > 0 && (
          <Animated.View entering={FadeInDown.delay(290).duration(500)}>
            <Text style={[styles.sectionTitle, { color: colors.mutedForeground, fontFamily: 'PlayfairDisplay_400Regular' }]}>
              Your connections
            </Text>
            {connections.map((conn) => (
              <View
                key={conn.id}
                style={[styles.connRow, { borderBottomColor: colors.border }]}
              >
                <View style={[styles.connAvatar, { backgroundColor: colors.secondary, borderColor: colors.border }]}>
                  <Text style={[styles.connAvatarText, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
                    {conn.name[0]}
                  </Text>
                </View>
                <View style={styles.connInfo}>
                  <Text style={[styles.connName, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
                    {conn.name}
                  </Text>
                  <Text style={[styles.connDetail, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                    {conn.status === 'accepted'
                      ? isV2(conn) ? (conn.confirmed ? 'Safety number verified' : 'Compare safety numbers') : 'No v2 pairing'
                      : 'Awaiting acceptance'}
                  </Text>
                </View>
                <TouchableOpacity
                  onPress={() => handleRemoveConnection(conn.id, conn.name)}
                  style={styles.removeBtn}
                  testID={`remove-connection-${conn.id}`}
                  hitSlop={{ top: 8, bottom: 8, left: 8, right: 8 }}
                >
                  <Feather name="x" size={16} color={colors.destructive} />
                </TouchableOpacity>
              </View>
            ))}
          </Animated.View>
        )}

        {/* Encryption info */}
        <Animated.View
          entering={FadeInDown.delay(360).duration(500)}
          style={[styles.encCard, { backgroundColor: colors.card, borderColor: colors.border }]}
        >
          <Feather name="lock" size={15} color={colors.mutedForeground} />
          <Text style={[styles.encText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
            Verified SETU v2 text chats use hybrid post-quantum pairing. Message history remains on this device.
          </Text>
        </Animated.View>

        {/* Reset */}
        <Pressable
          onPress={handleReset}
          style={({ pressed }) => [
            styles.resetBtn,
            { borderColor: colors.destructive },
            pressed && styles.resetBtnPressed,
          ]}
          testID="reset-identity"
        >
          <Feather name="trash-2" size={15} color={colors.destructive} />
          <Text style={[styles.resetText, { color: colors.destructive, fontFamily: 'DMSans_400Regular' }]}>
            Reset identity
          </Text>
        </Pressable>
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  header: {
    paddingHorizontal: 24,
    paddingBottom: 14,
    borderBottomWidth: 1,
  },
  title: { fontSize: 26, letterSpacing: 3 },
  scroll: { flex: 1 },
  scrollContent: { paddingHorizontal: 20, paddingTop: 24, gap: 20 },
  emptyState: { flex: 1, alignItems: 'center', justifyContent: 'center', gap: 10 },
  emptyText: { fontSize: 15 },
  profileBlock: { alignItems: 'center', gap: 10, paddingVertical: 8 },
  avatarLarge: {
    width: 80,
    height: 80,
    borderRadius: 40,
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 1,
  },
  avatarText: { fontSize: 30 },
  name: { fontSize: 26 },
  codeRow: { flexDirection: 'row', alignItems: 'center', gap: 8, marginTop: 2 },
  code: { fontSize: 15, letterSpacing: 1.5 },
  statsRow: {
    flexDirection: 'row',
    borderRadius: 3,
    borderWidth: 1,
    paddingVertical: 16,
  },
  stat: { flex: 1, alignItems: 'center', gap: 4 },
  statNum: { fontSize: 24 },
  statLabel: { fontSize: 12 },
  statDivider: { width: 1, marginVertical: 4 },
  shieldCard: {
    flexDirection: 'row',
    gap: 14,
    alignItems: 'flex-start',
    padding: 16,
    borderRadius: 3,
    borderWidth: 1,
  },
  shieldIcon: { marginTop: 2 },
  shieldInfo: { flex: 1, gap: 4 },
  shieldTitle: { fontSize: 15 },
  shieldSub: { fontSize: 13, lineHeight: 19 },
  sectionTitle: {
    fontSize: 14,
    letterSpacing: 0.5,
    marginBottom: 4,
    marginTop: 4,
  },
  connRow: {
    flexDirection: 'row',
    alignItems: 'center',
    paddingVertical: 12,
    paddingHorizontal: 2,
    borderBottomWidth: 1,
    gap: 12,
  },
  connAvatar: {
    width: 38,
    height: 38,
    borderRadius: 19,
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 1,
  },
  connAvatarText: { fontSize: 16 },
  connInfo: { flex: 1, gap: 2 },
  connName: { fontSize: 14 },
  connDetail: { fontSize: 12 },
  statusDot: {
    width: 8,
    height: 8,
    borderRadius: 4,
  },
  statusDotPending: {
    width: 8,
    height: 8,
    borderRadius: 4,
    opacity: 0.4,
  },
  encCard: {
    flexDirection: 'row',
    gap: 10,
    alignItems: 'flex-start',
    padding: 14,
    borderRadius: 3,
    borderWidth: 1,
  },
  encText: { flex: 1, fontSize: 12, lineHeight: 18 },
  removeBtn: {
    padding: 4,
  },
  resetBtn: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 8,
    paddingVertical: 14,
    borderRadius: 2,
    borderWidth: 1,
    marginTop: 4,
    marginBottom: 8,
  },
  resetBtnPressed: { opacity: 0.7 },
  resetText: { fontSize: 14 },
});
