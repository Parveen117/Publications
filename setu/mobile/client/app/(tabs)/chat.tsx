import { isV2 } from '@workspace/setu-pq';
import React, { useEffect, useRef, useState } from 'react';
import {
  Alert,
  FlatList,
  Platform,
  Pressable,
  StyleSheet,
  Text,
  TextInput,
  TouchableOpacity,
  View,
} from 'react-native';
import { router, useLocalSearchParams } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { KeyboardAvoidingView } from 'react-native-keyboard-controller';
import { useColors } from '@/hooks/useColors';
import { useSetu, type Connection, type Message } from '@/context/SetuContext';
import { Feather } from '@expo/vector-icons';
import * as Haptics from 'expo-haptics';
import Animated, { FadeIn, FadeInDown } from 'react-native-reanimated';

function ChatConversation({
  connection,
  messages,
  onBack,
  colors,
  insets,
  isWeb,
}: {
  connection: Connection;
  messages: Message[];
  onBack: () => void;
  colors: ReturnType<typeof useColors>;
  insets: ReturnType<typeof useSafeAreaInsets>;
  isWeb: boolean;
}) {
  const { sendMessage, clearUnread } = useSetu();
  const [draft, setDraft] = useState('');
  const [sending, setSending] = useState(false);

  useEffect(() => {
    clearUnread(connection.id);
  }, [connection.id]);

  async function handleSend() {
    const trimmed = draft.trim();
    if (!trimmed || !canSend || sending) return;
    setSending(true);
    Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light);
    try {
      await sendMessage(connection.id, trimmed);
      setDraft('');
    } catch {
      Alert.alert('Delivery unconfirmed', 'Your draft is still here. Check the connection and your pairing before retrying.');
    } finally {
      setSending(false);
    }
  }

  const paired = isV2(connection);
  const isEncrypted = paired && !!connection.confirmed;
  const canSend = (connection.isDemo && !connection.sessionId) || isEncrypted;

  // Reverse for inverted FlatList
  const reversed = [...messages].reverse();

  const headerHeight = 56;

  function renderMessage({ item }: { item: Message }) {
    const isMe = item.from === 'me';
    return (
      <View
        style={[
          styles.bubbleRow,
          isMe ? styles.bubbleRowMe : styles.bubbleRowThem,
        ]}
      >
        <View
          style={[
            styles.bubble,
            isMe
              ? [styles.bubbleMe, { backgroundColor: colors.primary }]
              : [styles.bubbleThem, { backgroundColor: colors.card, borderColor: colors.border }],
          ]}
        >
          <Text
            style={[
              styles.bubbleText,
              {
                color: isMe ? colors.primaryForeground : colors.foreground,
                fontFamily: 'DMSans_400Regular',
              },
            ]}
          >
            {item.text}
          </Text>
          {paired && item.from === 'peer' && item.receipt?.pathCommitment && (
            <Pressable
              accessibilityRole="button"
              onPress={() => Alert.alert('Local RNKE receipt', item.receipt!.currentCertHash)}
              hitSlop={5}
            >
              <Text style={{ marginTop: 5, fontSize: 12, color: colors.mutedForeground }}>
                EMK path verified
              </Text>
            </Pressable>
          )}
          <Text
            style={[
              styles.bubbleTime,
              {
                color: isMe ? colors.primaryForeground : colors.mutedForeground,
                opacity: 0.7,
                fontFamily: 'DMSans_400Regular',
              },
            ]}
          >
            {item.time}
          </Text>
        </View>
      </View>
    );
  }

  return (
    <View style={[styles.conversationContainer, { backgroundColor: colors.background }]}>
      {/* Conversation header */}
      <View
        style={[
          styles.convHeader,
          {
            paddingTop: isWeb ? 67 : insets.top,
            height: (isWeb ? 67 : insets.top) + headerHeight,
            backgroundColor: colors.background,
            borderBottomColor: colors.border,
          },
        ]}
      >
        <TouchableOpacity onPress={onBack} style={styles.backBtn} testID="back-to-list">
          <Feather name="arrow-left" size={20} color={colors.foreground} />
        </TouchableOpacity>
        <View style={styles.convHeaderInfo}>
          <View style={[styles.convAvatar, { backgroundColor: colors.secondary, borderColor: colors.border }]}>
            <Text style={[styles.convAvatarText, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
              {connection.name[0]}
            </Text>
          </View>
          <View>
            <Text style={[styles.convName, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
              {connection.name}
            </Text>
            <View style={styles.realBadgeRow}>
              <Feather
                name={isEncrypted ? 'lock' : 'alert-circle'}
                size={9}
                color={isEncrypted ? colors.primary : colors.mutedForeground}
              />
              <Text style={[styles.realBadgeText, { color: isEncrypted ? colors.primary : colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                {isEncrypted ? 'Hybrid · verified' : paired ? 'Compare numbers' : connection.isDemo ? 'Local demo' : 'Earlier chat · read only'}
              </Text>
            </View>
          </View>
        </View>
        <View style={styles.convHeaderActions}>
          {/* Safety number — only for encrypted connections */}
          {paired && (
            <TouchableOpacity
              onPress={() =>
                router.push({ pathname: '/safety', params: { connectionId: connection.id } })
              }
              style={styles.callBtn}
              testID="safety-number-btn"
            >
              <Feather name="shield" size={19} color={colors.primary} />
            </TouchableOpacity>
          )}
        </View>
      </View>

      {/* Messages */}
      <KeyboardAvoidingView
        style={styles.flex}
        behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
        keyboardVerticalOffset={(isWeb ? 67 : insets.top) + headerHeight}
      >
        <FlatList
          data={reversed}
          keyExtractor={(item) => item.id}
          renderItem={renderMessage}
          inverted
          contentContainerStyle={styles.messagesList}
          showsVerticalScrollIndicator={false}
          keyboardDismissMode="interactive"
          keyboardShouldPersistTaps="handled"
          scrollEnabled={!!reversed.length}
          ListFooterComponent={
            <View style={styles.encryptionNote}>
              <Feather
                name={isEncrypted ? 'lock' : 'alert-circle'}
                size={10}
                color={colors.mutedForeground}
              />
              <Text style={[styles.encryptionText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                {isEncrypted
                  ? 'Encrypted text · SETU v2'
                  : paired ? 'Compare all five groups before sending.' : connection.isDemo ? 'Local demo only' : 'Pair again with a SETU v2 QR code.'}
              </Text>
            </View>
          }
        />

        {connection.pathError && (
          <Text accessibilityRole="alert" style={{ padding: 12, color: colors.foreground, backgroundColor: colors.secondary }}>
            {connection.pathError}
          </Text>
        )}
        {paired && !isEncrypted && (
          <TouchableOpacity
            testID="compare-before-sending"
            style={{ padding: 16, backgroundColor: colors.secondary }}
            onPress={() => router.push({ pathname: '/safety', params: { connectionId: connection.id } })}
          >
            <Text style={{ color: colors.foreground, textAlign: 'center' }}>Compare safety numbers to enable chat</Text>
          </TouchableOpacity>
        )}
        {/* Input bar */}
        <View
          style={[
            styles.inputBar,
            {
              backgroundColor: colors.background,
              borderTopColor: colors.border,
              paddingBottom: isWeb ? 34 : insets.bottom + 68,
            },
          ]}
        >
          <TextInput
            style={[
              styles.messageInput,
              {
                color: colors.foreground,
                backgroundColor: colors.card,
                borderColor: colors.border,
                fontFamily: 'DMSans_400Regular',
              },
            ]}
            placeholder="Write a message…"
            placeholderTextColor={colors.mutedForeground}
            value={draft}
            onChangeText={setDraft}
            multiline
            returnKeyType="send"
            blurOnSubmit={false}
            testID="message-input"
            editable={!!canSend && !sending}
          />
          <Pressable
            onPress={handleSend}
            disabled={!canSend || !draft.trim() || sending}
            style={({ pressed }) => [
              styles.sendBtn,
              { backgroundColor: colors.primary },
              (!canSend || !draft.trim() || sending) && styles.sendBtnDisabled,
              pressed && styles.sendBtnPressed,
            ]}
            testID="send-button"
          >
            <Feather name="send" size={17} color={colors.primaryForeground} />
          </Pressable>
        </View>
      </KeyboardAvoidingView>
    </View>
  );
}

export default function ChatScreen() {
  const colors = useColors();
  const insets = useSafeAreaInsets();
  const { connections, messages, removeConnection } = useSetu();
  const params = useLocalSearchParams<{ connectionId?: string }>();
  const [selectedId, setSelectedId] = useState<string | null>(params.connectionId ?? null);
  const isWeb = Platform.OS === 'web';
  const tabBarHeight = isWeb ? 84 : insets.bottom + 60;

  useEffect(() => {
    if (params.connectionId) setSelectedId(params.connectionId);
  }, [params.connectionId]);

  const accepted = connections.filter((c) => c.status === 'accepted');
  const selectedConnection = selectedId ? connections.find((c) => c.id === selectedId) : null;

  if (selectedConnection) {
    return (
      <ChatConversation
        connection={selectedConnection}
        messages={messages[selectedConnection.id] ?? []}
        onBack={() => setSelectedId(null)}
        colors={colors}
        insets={insets}
        isWeb={isWeb}
      />
    );
  }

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
        <Text style={[styles.headerTitle, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
          Messages
        </Text>
      </View>

      {accepted.length === 0 ? (
        <View style={styles.emptyState}>
          <Feather name="message-circle" size={32} color={colors.mutedForeground} />
          <Text style={[styles.emptyTitle, { color: colors.foreground, fontFamily: 'PlayfairDisplay_400Regular' }]}>
            No conversations yet
          </Text>
          <Text style={[styles.emptyText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
            Accept a connection request to start chatting
          </Text>
        </View>
      ) : (
        <FlatList
          data={accepted}
          keyExtractor={(item) => item.id}
          contentContainerStyle={{ paddingBottom: tabBarHeight }}
          renderItem={({ item }) => {
            const convMessages = messages[item.id] ?? [];
            const lastMsg = convMessages[convMessages.length - 1];
            const isEncrypted = isV2(item) && item.confirmed;
            return (
              <Pressable
                onPress={() => setSelectedId(item.id)}
                onLongPress={() => {
                  Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium);
                  Alert.alert(
                    item.name,
                    'Remove this connection? Their message history will also be cleared.',
                    [
                      { text: 'Cancel', style: 'cancel' },
                      {
                        text: 'Remove',
                        style: 'destructive',
                        onPress: () => {
                          Haptics.notificationAsync(Haptics.NotificationFeedbackType.Warning);
                          removeConnection(item.id);
                        },
                      },
                    ]
                  );
                }}
                delayLongPress={400}
                style={({ pressed }) => [
                  styles.connRow,
                  { borderBottomColor: colors.border },
                  pressed && styles.connRowPressed,
                ]}
              >
                <View style={[styles.avatar, { backgroundColor: colors.secondary, borderColor: colors.border }]}>
                  <Text style={[styles.avatarText, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
                    {item.name[0]}
                  </Text>
                </View>
                <View style={styles.connInfo}>
                  <View style={styles.connTop}>
                    <View style={styles.nameRow}>
                      <Text style={[styles.connName, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
                        {item.name}
                      </Text>
                      {isEncrypted && (
                        <Feather name="lock" size={11} color={colors.primary} />
                      )}
                    </View>
                    {lastMsg && (
                      <Text style={[styles.connTime, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                        {lastMsg.time}
                      </Text>
                    )}
                  </View>
                  <Text
                    style={[styles.connPreview, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}
                    numberOfLines={1}
                  >
                    {lastMsg
                      ? lastMsg.from === 'me'
                        ? `You: ${lastMsg.text}`
                        : lastMsg.text
                      : 'No messages yet'}
                  </Text>
                </View>
                {item.unread > 0 && (
                  <View style={[styles.unreadBadge, { backgroundColor: colors.primary }]}>
                    <Text style={[styles.unreadText, { color: colors.primaryForeground, fontFamily: 'DMSans_700Bold' }]}>
                      {item.unread}
                    </Text>
                  </View>
                )}
              </Pressable>
            );
          }}
        />
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  flex: { flex: 1 },
  header: { paddingHorizontal: 24, paddingBottom: 14, borderBottomWidth: 1 },
  headerTitle: { fontSize: 26, letterSpacing: 3 },
  emptyState: {
    flex: 1, alignItems: 'center', justifyContent: 'center',
    gap: 10, paddingHorizontal: 32,
  },
  emptyTitle: { fontSize: 19, marginTop: 4 },
  emptyText: { fontSize: 13, textAlign: 'center', lineHeight: 20 },
  connRow: {
    flexDirection: 'row', alignItems: 'center',
    paddingHorizontal: 20, paddingVertical: 14,
    borderBottomWidth: 1, gap: 12,
  },
  connRowPressed: { opacity: 0.65 },
  avatar: {
    width: 48, height: 48, borderRadius: 24,
    alignItems: 'center', justifyContent: 'center', borderWidth: 1,
  },
  avatarText: { fontSize: 20 },
  connInfo: { flex: 1, gap: 2 },
  connTop: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'baseline' },
  nameRow: { flexDirection: 'row', alignItems: 'center', gap: 5 },
  connName: { fontSize: 15 },
  connTime: { fontSize: 11 },
  connPreview: { fontSize: 13 },
  unreadBadge: {
    borderRadius: 10, minWidth: 20, height: 20,
    alignItems: 'center', justifyContent: 'center', paddingHorizontal: 5,
  },
  unreadText: { fontSize: 11 },
  conversationContainer: { flex: 1 },
  convHeader: {
    flexDirection: 'row', alignItems: 'flex-end',
    paddingHorizontal: 12, paddingBottom: 10,
    borderBottomWidth: 1, gap: 8,
  },
  backBtn: { padding: 8 },
  convHeaderInfo: { flex: 1, flexDirection: 'row', alignItems: 'center', gap: 10 },
  convAvatar: {
    width: 36, height: 36, borderRadius: 18,
    alignItems: 'center', justifyContent: 'center', borderWidth: 1,
  },
  convAvatarText: { fontSize: 15 },
  convName: { fontSize: 15 },
  realBadgeRow: { flexDirection: 'row', alignItems: 'center', gap: 3 },
  realBadgeText: { fontSize: 10, letterSpacing: 0.3 },
  convHeaderActions: { flexDirection: 'row', alignItems: 'center', gap: 4 },
  callBtn: { padding: 8 },
  messagesList: { paddingHorizontal: 16, paddingVertical: 12, gap: 6 },
  bubbleRow: { marginVertical: 2 },
  bubbleRowMe: { alignItems: 'flex-end' },
  bubbleRowThem: { alignItems: 'flex-start' },
  bubble: { maxWidth: '78%', paddingHorizontal: 14, paddingVertical: 10, borderRadius: 3, gap: 4 },
  bubbleMe: {},
  bubbleThem: { borderWidth: 1 },
  bubbleText: { fontSize: 15, lineHeight: 22 },
  bubbleTime: { fontSize: 10, alignSelf: 'flex-end' },
  encryptionNote: {
    flexDirection: 'row', alignItems: 'center', justifyContent: 'center',
    gap: 5, paddingVertical: 12,
  },
  encryptionText: { fontSize: 11 },
  inputBar: {
    flexDirection: 'row', alignItems: 'flex-end',
    paddingHorizontal: 12, paddingTop: 8,
    borderTopWidth: 1, gap: 8,
  },
  messageInput: {
    flex: 1, borderWidth: 1, borderRadius: 2,
    paddingHorizontal: 14, paddingVertical: 10,
    fontSize: 15, maxHeight: 100, lineHeight: 22,
  },
  sendBtn: {
    width: 44, height: 44, borderRadius: 22,
    alignItems: 'center', justifyContent: 'center',
  },
  sendBtnDisabled: { opacity: 0.35 },
  sendBtnPressed: { opacity: 0.82 },
});
