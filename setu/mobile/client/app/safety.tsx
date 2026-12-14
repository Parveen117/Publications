import { isV2 } from '@workspace/setu-pq';
import React from 'react';
import {
  Alert,
  ScrollView,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';
import { router, useLocalSearchParams } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useColors } from '@/hooks/useColors';
import { useSetu } from '@/context/SetuContext';
import { Feather } from '@expo/vector-icons';

export default function SafetyScreen() {
  const colors = useColors();
  const insets = useSafeAreaInsets();
  const { connectionId } = useLocalSearchParams<{ connectionId: string }>();
  const { connections, verifyConnection } = useSetu();

  const conn = connections.find((c) => c.id === connectionId);

  return (
    <View style={[styles.container, { backgroundColor: colors.background }]}>
      {/* Header */}
      <View
        style={[
          styles.header,
          {
            paddingTop: insets.top + 12,
            borderBottomColor: colors.border,
          },
        ]}
      >
        <TouchableOpacity onPress={() => router.back()} style={styles.backBtn}>
          <Feather name="arrow-left" size={20} color={colors.foreground} />
        </TouchableOpacity>
        <Text style={[styles.headerTitle, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
          Safety Number
        </Text>
        <View style={{ width: 40 }} />
      </View>

      <ScrollView contentContainerStyle={[styles.content, { paddingBottom: insets.bottom + 32 }]}>
        {!conn ? (
          <Text style={[styles.body, { color: colors.mutedForeground }]}>
            Connection not found.
          </Text>
        ) : !isV2(conn) || !conn.safetyNumber ? (
          <View style={styles.centeredMsg}>
            <Feather name="lock" size={32} color={colors.mutedForeground} />
            <Text style={[styles.subheading, { color: colors.foreground, fontFamily: 'PlayfairDisplay_400Regular' }]}>
              Not yet verified
            </Text>
            <Text style={[styles.body, { color: colors.mutedForeground }]}>
              Complete a new SETU v2 pairing to compare safety numbers.
            </Text>
          </View>
        ) : (
          <>
            {/* With whom */}
            <View style={styles.withRow}>
              <View style={[styles.avatar, { backgroundColor: colors.secondary, borderColor: colors.border }]}>
                <Text style={[styles.avatarText, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
                  {conn.name[0]}
                </Text>
              </View>
              <View>
                <Text style={[styles.withName, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
                  {conn.name}
                </Text>
                <Text style={[styles.withCode, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                  {conn.code}
                </Text>
              </View>
            </View>

            {/* Safety number display */}
            <View style={[styles.numberCard, { backgroundColor: colors.card, borderColor: colors.border }]}>
              <Text style={[styles.numberLabel, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                YOUR SAFETY NUMBER
              </Text>
              <Text style={[styles.numberValue, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
                {conn.safetyNumber}
              </Text>
            </View>

            {/* Instructions */}
            <Text style={[styles.sectionTitle, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
              How to verify
            </Text>

            <View style={styles.steps}>
              {[
                { n: '1', text: 'Compare this number with the one shown on your contact\'s device.' },
                { n: '2', text: 'Use a separate trusted channel or compare both screens in person.' },
                { n: '3', text: 'Both people must check all five groups. Confirm only an exact match.' },
                { n: '4', text: 'If any group differs, stop. Verify the contact and pair again.' },
              ].map((step) => (
                <View key={step.n} style={styles.step}>
                  <View style={[styles.stepNum, { backgroundColor: colors.secondary }]}>
                    <Text style={[styles.stepNumText, { color: colors.foreground, fontFamily: 'DMSans_700Bold' }]}>
                      {step.n}
                    </Text>
                  </View>
                  <Text style={[styles.stepText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                    {step.text}
                  </Text>
                </View>
              ))}
            </View>

            {conn.confirmed ? (
              <Text style={[styles.body, {color: colors.foreground}]}>Verified on this device</Text>
            ) : (
              <TouchableOpacity
                style={{backgroundColor: colors.secondary, padding: 16, borderRadius: 12}}
                testID="verify-safety-number"
                onPress={async () => {
                  try {
                    await verifyConnection(conn);
                    router.back();
                  } catch {
                    Alert.alert('Could not verify', 'Check this pairing and compare again.');
                  }
                }}
              >
                <Text style={{color: colors.foreground, textAlign: 'center'}}>I compared all five groups and they match</Text>
              </TouchableOpacity>
            )}
            {/* Technical detail */}
            <View style={[styles.techBox, { backgroundColor: colors.card, borderColor: colors.border }]}>
              <Feather name="info" size={13} color={colors.mutedForeground} />
              <Text style={[styles.techText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                SETU derives these 160 bits from the hybrid shared secret and the signed pairing details. A fresh pairing gives you a new number.
              </Text>
            </View>
          </>
        )}
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    paddingHorizontal: 12,
    paddingBottom: 12,
    borderBottomWidth: 1,
  },
  backBtn: { width: 40, height: 40, alignItems: 'center', justifyContent: 'center' },
  headerTitle: { flex: 1, textAlign: 'center', fontSize: 17, letterSpacing: 1 },
  content: { padding: 24, gap: 20 },
  centeredMsg: { alignItems: 'center', gap: 12, paddingTop: 40 },
  withRow: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 14,
    paddingVertical: 8,
  },
  avatar: {
    width: 44,
    height: 44,
    borderRadius: 22,
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 1,
  },
  avatarText: { fontSize: 18 },
  withName: { fontSize: 16 },
  withCode: { fontSize: 12, marginTop: 2 },
  numberCard: {
    borderWidth: 1,
    borderRadius: 4,
    padding: 20,
    alignItems: 'center',
    gap: 10,
  },
  numberLabel: { fontSize: 10, letterSpacing: 1.5 },
  numberValue: {
    fontSize: 16,
    letterSpacing: 2,
    lineHeight: 26,
    textAlign: 'center',
    fontVariant: ['tabular-nums'],
  },
  sectionTitle: { fontSize: 16, marginTop: 4 },
  steps: { gap: 14 },
  step: { flexDirection: 'row', gap: 12, alignItems: 'flex-start' },
  stepNum: {
    width: 26,
    height: 26,
    borderRadius: 13,
    alignItems: 'center',
    justifyContent: 'center',
    flexShrink: 0,
    marginTop: 1,
  },
  stepNumText: { fontSize: 12 },
  stepText: { flex: 1, fontSize: 14, lineHeight: 20 },
  techBox: {
    borderWidth: 1,
    borderRadius: 3,
    padding: 14,
    flexDirection: 'row',
    gap: 10,
    alignItems: 'flex-start',
  },
  techText: { flex: 1, fontSize: 12, lineHeight: 18 },
  subheading: { fontSize: 18 },
  body: { fontSize: 14, lineHeight: 20, textAlign: 'center' },
});
