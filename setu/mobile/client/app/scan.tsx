/**
 * QR Scanner screen — opened as a modal from the Connect tab.
 *
 * Uses expo-camera CameraView with onBarcodeScanned to read SETU QR codes.
 * On a valid scan it creates a session on the server and adds the connection,
 * then navigates back to Home.
 */
import React, { useState, useEffect, useRef } from 'react';
import { StyleSheet, Text, TouchableOpacity, View, Alert, Platform } from 'react-native';
import { router } from 'expo-router';
import { CameraView, useCameraPermissions } from 'expo-camera';
import * as Haptics from 'expo-haptics';
import { Feather } from '@expo/vector-icons';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useColors } from '@/hooks/useColors';
import { useSetu } from '@/context/SetuContext';
import { parseQRPayload } from '@/lib/crypto';

export default function ScanScreen() {
  const colors = useColors();
  const insets = useSafeAreaInsets();
  const { identity, addRealConnection } = useSetu();
  const [permission, requestPermission] = useCameraPermissions();
  const [scanning, setScanning] = useState(true);
  const [status, setStatus] = useState<'idle' | 'processing' | 'done' | 'error'>('idle');
  const [errorMsg, setErrorMsg] = useState('');
  const handledRef = useRef(false);

  useEffect(() => {
    if (!permission?.granted) {
      requestPermission();
    }
  }, []);

  async function handleBarcode({ data }: { data: string }) {
    if (!scanning || handledRef.current) return;
    if (!identity) {
      setErrorMsg('No identity found. Please restart the app.');
      setStatus('error');
      return;
    }

    handledRef.current = true;
    setScanning(false);
    setStatus('processing');

    const payload = parseQRPayload(data);
    if (!payload) {
      setStatus('error');
      setErrorMsg('Scan a SETU v2 code. Earlier codes cannot start an encrypted chat.');
      handledRef.current = false;
      setScanning(true);
      return;
    }

    if (payload.p === identity.publicKey) {
      setStatus('error');
      setErrorMsg("That's your own QR code!");
      handledRef.current = false;
      setScanning(true);
      return;
    }

    try {
      await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success).catch(() => {});
      await addRealConnection(payload);
      setStatus('done');
      setTimeout(() => {
        router.replace('/(tabs)/home');
      }, 1500);
    } catch (err) {
      setStatus('error');
      setErrorMsg('Pairing failed. Check your connection and use a current SETU v2 code.');
      handledRef.current = false;
      setScanning(true);
    }
  }

  if (!permission) {
    return (
      <View style={[styles.center, { backgroundColor: colors.background }]}>
        <Text style={[styles.text, { color: colors.mutedForeground }]}>
          Requesting camera permission…
        </Text>
      </View>
    );
  }

  if (!permission.granted) {
    return (
      <View style={[styles.center, { backgroundColor: colors.background, padding: 32 }]}>
        <Feather name="camera-off" size={36} color={colors.mutedForeground} />
        <Text style={[styles.title, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold', marginTop: 16 }]}>
          Camera permission needed
        </Text>
        <Text style={[styles.text, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular', marginTop: 8, textAlign: 'center' }]}>
          SETU needs camera access to scan QR codes.
        </Text>
        <TouchableOpacity
          onPress={requestPermission}
          style={[styles.btn, { backgroundColor: colors.primary, marginTop: 20 }]}
        >
          <Text style={[styles.btnText, { color: colors.primaryForeground, fontFamily: 'DMSans_500Medium' }]}>
            Grant permission
          </Text>
        </TouchableOpacity>
        <TouchableOpacity onPress={() => router.back()} style={{ marginTop: 16 }}>
          <Text style={[styles.text, { color: colors.mutedForeground }]}>Cancel</Text>
        </TouchableOpacity>
      </View>
    );
  }

  return (
    <View style={[styles.container, { backgroundColor: '#000' }]}>
      <CameraView
        style={StyleSheet.absoluteFillObject}
        onBarcodeScanned={scanning ? handleBarcode : undefined}
        barcodeScannerSettings={{ barcodeTypes: ['qr'] }}
      />

      {/* Overlay */}
      <View style={styles.overlay}>
        {/* Top bar */}
        <View style={[styles.topBar, { paddingTop: insets.top + 12 }]}>
          <TouchableOpacity onPress={() => router.back()} style={styles.closeBtn}>
            <Feather name="x" size={22} color="#fff" />
          </TouchableOpacity>
          <Text style={styles.topTitle}>Scan Connect Code</Text>
          <View style={{ width: 40 }} />
        </View>

        {/* Finder frame */}
        <View style={styles.finderWrapper}>
          <View style={styles.finder}>
            <View style={[styles.corner, styles.cornerTL]} />
            <View style={[styles.corner, styles.cornerTR]} />
            <View style={[styles.corner, styles.cornerBL]} />
            <View style={[styles.corner, styles.cornerBR]} />
          </View>
        </View>

        {/* Status */}
        <View style={styles.bottomArea}>
          {status === 'idle' && (
            <Text style={styles.hint}>Point at someone's SETU QR code</Text>
          )}
          {status === 'processing' && (
            <Text style={styles.hint}>Connecting…</Text>
          )}
          {status === 'done' && (
            <View style={styles.successRow}>
              <Feather name="check-circle" size={18} color="#4ade80" />
              <Text style={[styles.hint, { color: '#4ade80' }]}>Request sent</Text>
            </View>
          )}
          {status === 'error' && (
            <Text style={[styles.hint, { color: '#f87171' }]}>{errorMsg}</Text>
          )}
        </View>
      </View>
    </View>
  );
}

const CORNER = 20;
const BORDER = 3;

const styles = StyleSheet.create({
  container: { flex: 1 },
  center: { flex: 1, alignItems: 'center', justifyContent: 'center', gap: 12 },
  title: { fontSize: 20 },
  text: { fontSize: 14, lineHeight: 20 },
  btn: { paddingHorizontal: 24, paddingVertical: 13, borderRadius: 2 },
  btnText: { fontSize: 15, letterSpacing: 0.3 },
  overlay: { flex: 1 },
  topBar: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    paddingHorizontal: 16,
    paddingBottom: 12,
  },
  closeBtn: {
    width: 40,
    height: 40,
    borderRadius: 20,
    backgroundColor: 'rgba(0,0,0,0.4)',
    alignItems: 'center',
    justifyContent: 'center',
  },
  topTitle: { color: '#fff', fontSize: 16, fontWeight: '500' },
  finderWrapper: { flex: 1, alignItems: 'center', justifyContent: 'center' },
  finder: { width: 240, height: 240 },
  corner: {
    position: 'absolute',
    width: CORNER,
    height: CORNER,
    borderColor: '#fff',
    borderRadius: 2,
  },
  cornerTL: { top: 0, left: 0, borderTopWidth: BORDER, borderLeftWidth: BORDER },
  cornerTR: { top: 0, right: 0, borderTopWidth: BORDER, borderRightWidth: BORDER },
  cornerBL: { bottom: 0, left: 0, borderBottomWidth: BORDER, borderLeftWidth: BORDER },
  cornerBR: { bottom: 0, right: 0, borderBottomWidth: BORDER, borderRightWidth: BORDER },
  bottomArea: {
    paddingBottom: 60,
    alignItems: 'center',
    paddingHorizontal: 32,
    minHeight: 80,
    justifyContent: 'flex-start',
    paddingTop: 24,
  },
  hint: { color: 'rgba(255,255,255,0.85)', fontSize: 14, textAlign: 'center' },
  successRow: { flexDirection: 'row', alignItems: 'center', gap: 8 },
});
