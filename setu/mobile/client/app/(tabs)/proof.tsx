/** Offline ML-DSA-65 document certificates. V1 is available only for legacy verification. */
import React, { useState } from 'react';
import {
  Alert,
  Platform,
  Pressable,
  ScrollView,
  StyleSheet,
  Text,
  TextInput,
  TouchableOpacity,
  View,
} from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useColors } from '@/hooks/useColors';
import { useSetu } from '@/context/SetuContext';
import { Feather } from '@expo/vector-icons';
import * as Clipboard from 'expo-clipboard';
import * as Haptics from 'expo-haptics';
import * as DocumentPicker from 'expo-document-picker';
import * as FileSystem from 'expo-file-system/legacy';
import QRCode from 'react-native-qrcode-svg';
import nacl from 'tweetnacl';
import { encodeBase64, decodeBase64 } from 'tweetnacl-util';
import { documents } from '@/lib/pairing';
import {
  verifyProof, verifyPriorProof, verifyLegacyProof, proofFingerprint, PRIOR_PROOF_SCHEME,
  type DocumentCertificate, type PriorDocumentCertificate, type LegacyCertificate,
} from '@workspace/setu-pq/proofs';

// ─── Types ────────────────────────────────────────────────────────────────

type Mode = 'sign' | 'verify';
type SignState = 'idle' | 'hashing' | 'done';
type VerifyState = 'idle' | 'hashing' | 'pass' | 'fail';

interface PickedFile {
  uri: string;
  name: string;
  size: number;
}

// ─── Constants ────────────────────────────────────────────────────────────

const CHUNK_SIZE = 256 * 1024; // 256 KB — balances progress granularity vs overhead

// ─── Helpers ─────────────────────────────────────────────────────────────

function formatBytes(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

/**
 * Hash a file in chunks using nacl.hash (SHA-512).
 * Reads the file via expo-file-system in CHUNK_SIZE slices,
 * yielding between each chunk so the JS thread stays responsive.
 * Uses @noble/hashes-style accumulation with a final single nacl.hash call
 * for correctness (tweetnacl does not support streaming).
 *
 * Returns the 64-byte hash as a Uint8Array.
 */
async function hashFileInChunks(
  uri: string,
  totalSize: number,
  onProgress: (pct: number) => void,
): Promise<Uint8Array> {
  // For small files (< 4 MB) read whole file at once
  if (totalSize <= CHUNK_SIZE * 4) {
    const b64 = await FileSystem.readAsStringAsync(uri, {
      encoding: FileSystem.EncodingType.Base64,
    });
    const bytes = decodeBase64(b64);
    await new Promise<void>((r) => setTimeout(r, 10));
    onProgress(100);
    return nacl.hash(bytes);
  }

  // Large files: read in chunks, accumulate, hash once
  const chunks: Uint8Array[] = [];
  let offset = 0;

  while (offset < totalSize) {
    const length = Math.min(CHUNK_SIZE, totalSize - offset);
    const b64 = await (FileSystem.readAsStringAsync as (
      uri: string,
      options: { encoding: string; position: number; length: number },
    ) => Promise<string>)(uri, {
      encoding: FileSystem.EncodingType.Base64,
      position: offset,
      length,
    });
    chunks.push(decodeBase64(b64));
    offset += length;
    onProgress(Math.round((offset / totalSize) * 90)); // reserve last 10% for hash
    await new Promise<void>((r) => setTimeout(r, 0));
  }

  // Assemble full buffer
  const full = new Uint8Array(chunks.reduce((s, c) => s + c.length, 0));
  let pos = 0;
  for (const chunk of chunks) {
    full.set(chunk, pos);
    pos += chunk.length;
  }

  // Yield once more before synchronous SHA-512
  await new Promise<void>((r) => setTimeout(r, 10));
  onProgress(100);
  return nacl.hash(full);
}

// ─── Component ────────────────────────────────────────────────────────────

export default function ProofScreen() {
  const colors = useColors();
  const insets = useSafeAreaInsets();
  const { identity } = useSetu();
  const isWeb = Platform.OS === 'web';
  const tabBarHeight = isWeb ? 84 : insets.bottom + 60;

  const [mode, setMode] = useState<Mode>('sign');

  // — Sign state
  const [signFile, setSignFile] = useState<PickedFile | null>(null);
  const [signState, setSignState] = useState<SignState>('idle');
  const [signProgress, setSignProgress] = useState(0);
  const [certificate, setCertificate] = useState<DocumentCertificate | null>(null);
  const [certJson, setCertJson] = useState('');
  const [certCopied, setCertCopied] = useState(false);

  // — Verify state
  const [verifyFile, setVerifyFile] = useState<PickedFile | null>(null);
  const [certInput, setCertInput] = useState('');
  const [verifyState, setVerifyState] = useState<VerifyState>('idle');
  const [verifyProgress, setVerifyProgress] = useState(0);
  const [verifyInfo, setVerifyInfo] = useState<string>('');

  // ── Sign handlers ────────────────────────────────────────────────────

  async function handlePickSignFile() {
    try {
      const result = await DocumentPicker.getDocumentAsync({
        type: '*/*',
        copyToCacheDirectory: true,
        multiple: false,
      });
      if (result.canceled) return;
      const asset = result.assets[0];
      if (!asset) return;
      setSignFile({ uri: asset.uri, name: asset.name, size: asset.size ?? 0 });
      setCertificate(null);
      setCertJson('');
      setSignState('idle');
      setSignProgress(0);
    } catch (err) {
      Alert.alert('File picker error', err instanceof Error ? err.message : String(err));
    }
  }

  async function handleSign() {
    if (!signFile || !identity) return;
    if (signState === 'hashing') return;

    setSignState('hashing');
    setSignProgress(0);

    try {
      // Get actual file size from FileSystem (size from picker can be 0)
      const info = await FileSystem.getInfoAsync(signFile.uri);
      const actualSize = (info as { size?: number }).size ?? signFile.size;

      // Hash the file
      const hashBytes = await hashFileInChunks(signFile.uri, actualSize, setSignProgress);
      const cert = await documents.sign(hashBytes, {
        fileName: signFile.name,
        fileSize: actualSize,
        signerName: identity.name,
        signedAt: new Date().toISOString(),
      });
      const json = JSON.stringify(cert, null, 2);
      setCertificate(cert);
      setCertJson(json);
      setSignState('done');
      await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success).catch(() => {});
    } catch (err) {
      setSignState('idle');
      Alert.alert('Signing failed', err instanceof Error ? err.message : String(err));
    }
  }

  async function handleCopyCert() {
    if (!certJson) return;
    await Clipboard.setStringAsync(certJson);
    setCertCopied(true);
    setTimeout(() => setCertCopied(false), 2000);
  }

  function handleResetSign() {
    setSignFile(null);
    setCertificate(null);
    setCertJson('');
    setSignState('idle');
    setSignProgress(0);
  }

  // ── Verify handlers ──────────────────────────────────────────────────

  async function handlePickVerifyFile() {
    try {
      const result = await DocumentPicker.getDocumentAsync({
        type: '*/*',
        copyToCacheDirectory: true,
        multiple: false,
      });
      if (result.canceled) return;
      const asset = result.assets[0];
      if (!asset) return;
      setVerifyFile({ uri: asset.uri, name: asset.name, size: asset.size ?? 0 });
      setVerifyState('idle');
      setVerifyProgress(0);
    } catch (err) {
      Alert.alert('File picker error', err instanceof Error ? err.message : String(err));
    }
  }

  async function handleVerify() {
    if (!verifyFile || !certInput.trim()) {
      Alert.alert('Missing input', 'Please pick a file and paste the certificate.');
      return;
    }
    if (verifyState === 'hashing') return;

    setVerifyState('hashing');
    setVerifyProgress(0);
    setVerifyInfo('');

    let cert: DocumentCertificate | PriorDocumentCertificate | LegacyCertificate;
    try {
      if (certInput.length>32768) throw new Error('Certificate too large');
      cert = JSON.parse(certInput.trim()) as DocumentCertificate | PriorDocumentCertificate | LegacyCertificate;
      if (
        (cert.v !== 1 && cert.v !== 2) ||
        typeof cert.sha512 !== 'string' ||
        typeof cert.signature !== 'string' ||
        typeof cert.signerPublicKey !== 'string'
      ) {
        throw new Error('Certificate format invalid');
      }
    } catch (err) {
      setVerifyState('fail');
      setVerifyInfo('Certificate could not be parsed — ' + (err instanceof Error ? err.message : String(err)));
      await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Error).catch(() => {});
      return;
    }

    try {
      const info = await FileSystem.getInfoAsync(verifyFile.uri);
      const actualSize = (info as { size?: number }).size ?? verifyFile.size;

      const hashBytes = await hashFileInChunks(verifyFile.uri, actualSize, setVerifyProgress);
      const computedSha512 = encodeBase64(hashBytes);

      // 1. Check hash matches certificate
      if (computedSha512 !== cert.sha512) {
        setVerifyState('fail');
        setVerifyInfo('File hash does not match certificate — document was altered.');
        await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Error).catch(() => {});
        return;
      }

      // Verify only the declared scheme.
      const sigOk = cert.v===2
        ? cert.scheme === PRIOR_PROOF_SCHEME
          ? verifyPriorProof(cert, hashBytes, actualSize)
          : verifyProof(cert, hashBytes, actualSize)
        : verifyLegacyProof(cert,hashBytes);
      if (!sigOk) {
        setVerifyState('fail');
        setVerifyInfo('The signature or document path failed verification.');
        await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Error).catch(() => {});
        return;
      }

      // All checks passed
      setVerifyInfo(cert.v===2
        ? (cert.scheme === PRIOR_PROOF_SCHEME
          ? 'Earlier ML-DSA-65 signature valid. This proof has no EMK path.'
          : 'ML-DSA-65 signature and EMK document path verified.') +
          ' Compare this signing key fingerprint with the signer separately.\n' + proofFingerprint(cert)
        : 'Legacy Ed25519 signature matches the file hash. No post-quantum protection. Signer name and date are unverified.');
      setVerifyState('pass');
      await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success).catch(() => {});
    } catch (err) {
      setVerifyState('fail');
      setVerifyInfo('Verification error — ' + (err instanceof Error ? err.message : String(err)));
      await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Error).catch(() => {});
    }
  }

  function handleResetVerify() {
    setVerifyFile(null);
    setCertInput('');
    setVerifyState('idle');
    setVerifyProgress(0);
    setVerifyInfo('');
  }

  // ── Render ───────────────────────────────────────────────────────────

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
          Proof
        </Text>
        <Text
          style={[
            styles.subtitle,
            { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' },
          ]}
        >
          Sign or verify documents — offline, no network
        </Text>
      </View>

      {/* Mode toggle */}
      <View
        style={[
          styles.modeRow,
          { borderBottomColor: colors.border, backgroundColor: colors.background },
        ]}
      >
        {(['sign', 'verify'] as Mode[]).map((m) => (
          <TouchableOpacity
            key={m}
            onPress={() => setMode(m)}
            style={[
              styles.modeBtn,
              mode === m && { borderBottomColor: colors.primary, borderBottomWidth: 2 },
            ]}
          >
            <Text
              style={[
                styles.modeBtnText,
                {
                  color: mode === m ? colors.primary : colors.mutedForeground,
                  fontFamily: mode === m ? 'DMSans_500Medium' : 'DMSans_400Regular',
                },
              ]}
            >
              {m === 'sign' ? 'Sign' : 'Verify'}
            </Text>
          </TouchableOpacity>
        ))}
      </View>

      <ScrollView
        style={styles.scroll}
        contentContainerStyle={[styles.scrollContent, { paddingBottom: tabBarHeight + 24 }]}
        showsVerticalScrollIndicator={false}
        keyboardShouldPersistTaps="handled"
      >
        {mode === 'sign' ? (
          <SignPanel
            colors={colors}
            identity={identity}
            signFile={signFile}
            signState={signState}
            signProgress={signProgress}
            certificate={certificate}
            certJson={certJson}
            certCopied={certCopied}
            onPickFile={handlePickSignFile}
            onSign={handleSign}
            onCopyCert={handleCopyCert}
            onReset={handleResetSign}
          />
        ) : (
          <VerifyPanel
            colors={colors}
            verifyFile={verifyFile}
            certInput={certInput}
            verifyState={verifyState}
            verifyProgress={verifyProgress}
            verifyInfo={verifyInfo}
            onPickFile={handlePickVerifyFile}
            onCertInputChange={setCertInput}
            onVerify={handleVerify}
            onReset={handleResetVerify}
          />
        )}
      </ScrollView>
    </View>
  );
}

// ─── Sub-panels ───────────────────────────────────────────────────────────

interface Colors {
  background: string;
  foreground: string;
  card: string;
  border: string;
  primary: string;
  primaryForeground: string;
  mutedForeground: string;
  destructive: string;
  secondary: string;
}

function SignPanel({
  colors,
  identity,
  signFile,
  signState,
  signProgress,
  certificate,
  certJson,
  certCopied,
  onPickFile,
  onSign,
  onCopyCert,
  onReset,
}: {
  colors: Colors;
  identity: { name: string; code: string; publicKey: string } | null;
  signFile: PickedFile | null;
  signState: SignState;
  signProgress: number;
  certificate: DocumentCertificate | null;
  certJson: string;
  certCopied: boolean;
  onPickFile: () => void;
  onSign: () => void;
  onCopyCert: () => void;
  onReset: () => void;
}) {
  if (!identity) {
    return (
      <View style={styles.emptyBlock}>
        <Feather name="user-x" size={28} color={colors.mutedForeground} />
        <Text style={[styles.emptyText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
          Set up your identity first
        </Text>
      </View>
    );
  }

  return (
    <View style={styles.panel}>
      {/* Info card */}
      <View style={[styles.infoCard, { backgroundColor: colors.card, borderColor: colors.border }]}>
        <Feather name="edit-3" size={16} color={colors.primary} />
        <Text style={[styles.infoText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
          SETU signs the file’s SHA-512 digest and the EMK path covering the signer and document details with a separate ML-DSA-65 key. The file stays on your device.
        </Text>
      </View>

      {/* File picker */}
      {!certificate ? (
        <>
          <TouchableOpacity
            onPress={onPickFile}
            style={[styles.pickBtn, { borderColor: colors.border, backgroundColor: colors.card }]}
            disabled={signState === 'hashing'}
          >
            <Feather name="file" size={20} color={colors.primary} />
            <Text style={[styles.pickBtnText, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
              {signFile ? signFile.name : 'Pick a file'}
            </Text>
            {signFile && (
              <Text style={[styles.fileMeta, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                {formatBytes(signFile.size)}
              </Text>
            )}
          </TouchableOpacity>

          {/* Progress */}
          {signState === 'hashing' && (
            <View style={styles.progressBlock}>
              <View style={[styles.progressTrack, { backgroundColor: colors.border }]}>
                <View
                  style={[
                    styles.progressFill,
                    { backgroundColor: colors.primary, width: `${signProgress}%` as `${number}%` },
                  ]}
                />
              </View>
              <Text style={[styles.progressText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
                Hashing… {signProgress}%
              </Text>
            </View>
          )}

          {/* Sign button */}
          {signFile && signState !== 'hashing' && (
            <Pressable
              onPress={onSign}
              style={({ pressed }) => [
                styles.actionBtn,
                { backgroundColor: colors.primary },
                pressed && { opacity: 0.82 },
              ]}
            >
              <Feather name="shield" size={16} color={colors.primaryForeground} />
              <Text style={[styles.actionBtnText, { color: colors.primaryForeground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
                Sign document
              </Text>
            </Pressable>
          )}
        </>
      ) : (
        /* Certificate display */
        <View style={styles.certBlock}>
          <View style={[styles.certHeader, { borderBottomColor: colors.border }]}>
            <Feather name="check-circle" size={18} color="#16a34a" />
            <Text style={[styles.certTitle, { color: colors.foreground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
              ML-DSA-65 certificate with EMK path issued
            </Text>
          </View>

          <Text style={[styles.certMeta, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
            {certificate.fileName} · {formatBytes(certificate.fileSize)}
          </Text>

          {/* QR code */}
          <View style={[styles.qrWrap, { backgroundColor: '#fff', borderColor: colors.border }]}>
            <QRCode
              value={proofFingerprint(certificate)}
              size={220}
              color="#000"
              backgroundColor="#fff"
            />
          </View>

          <Text style={[styles.qrHint, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
            Signing key fingerprint · {proofFingerprint(certificate)}{'\n'}
            Use the full certificate JSON below to verify the file.
          </Text>

          {/* Copy button */}
          <TouchableOpacity
            onPress={onCopyCert}
            style={[styles.copyBtn, { borderColor: colors.border, backgroundColor: colors.card }]}
          >
            <Feather
              name={certCopied ? 'check' : 'copy'}
              size={15}
              color={certCopied ? '#16a34a' : colors.primary}
            />
            <Text style={[styles.copyBtnText, { color: certCopied ? '#16a34a' : colors.primary, fontFamily: 'DMSans_500Medium' }]}>
              {certCopied ? 'Copied!' : 'Copy certificate JSON'}
            </Text>
          </TouchableOpacity>

          {/* Reset */}
          <Pressable
            onPress={onReset}
            style={({ pressed }) => [styles.resetBtn, { borderColor: colors.border }, pressed && { opacity: 0.7 }]}
          >
            <Text style={[styles.resetText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
              Sign another document
            </Text>
          </Pressable>
        </View>
      )}
    </View>
  );
}

function VerifyPanel({
  colors,
  verifyFile,
  certInput,
  verifyState,
  verifyProgress,
  verifyInfo,
  onPickFile,
  onCertInputChange,
  onVerify,
  onReset,
}: {
  colors: Colors;
  verifyFile: PickedFile | null;
  certInput: string;
  verifyState: VerifyState;
  verifyProgress: number;
  verifyInfo: string;
  onPickFile: () => void;
  onCertInputChange: (s: string) => void;
  onVerify: () => void;
  onReset: () => void;
}) {
  const isDone = verifyState === 'pass' || verifyState === 'fail';

  return (
    <View style={styles.panel}>
      {/* Info card */}
      <View style={[styles.infoCard, { backgroundColor: colors.card, borderColor: colors.border }]}>
        <Feather name="search" size={16} color={colors.primary} />
        <Text style={[styles.infoText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
          Pick the original file and paste the certificate JSON. The app recomputes the hash and checks the signature — no network required.
        </Text>
      </View>

      {/* File picker */}
      <TouchableOpacity
        onPress={onPickFile}
        style={[styles.pickBtn, { borderColor: colors.border, backgroundColor: colors.card }]}
        disabled={verifyState === 'hashing'}
      >
        <Feather name="file" size={20} color={verifyFile ? colors.primary : colors.mutedForeground} />
        <Text
          style={[
            styles.pickBtnText,
            { color: verifyFile ? colors.foreground : colors.mutedForeground, fontFamily: 'DMSans_500Medium' },
          ]}
        >
          {verifyFile ? verifyFile.name : 'Pick the original file'}
        </Text>
        {verifyFile && (
          <Text style={[styles.fileMeta, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
            {formatBytes(verifyFile.size)}
          </Text>
        )}
      </TouchableOpacity>

      {/* Certificate paste area */}
      <Text style={[styles.inputLabel, { color: colors.foreground, fontFamily: 'DMSans_500Medium' }]}>
        Paste certificate JSON
      </Text>
      <TextInput
        style={[
          styles.certInput,
          {
            backgroundColor: colors.card,
            borderColor: colors.border,
            color: colors.foreground,
            fontFamily: 'DMSans_400Regular',
          },
        ]}
        value={certInput}
        onChangeText={onCertInputChange}
        placeholder={'{\n  "v": 2,\n  "fileName": "...",\n  ...\n}'}
        placeholderTextColor={colors.mutedForeground}
        multiline
        numberOfLines={6}
        textAlignVertical="top"
        autoCapitalize="none"
        autoCorrect={false}
        editable={verifyState !== 'hashing'}
      />

      {/* Progress */}
      {verifyState === 'hashing' && (
        <View style={styles.progressBlock}>
          <View style={[styles.progressTrack, { backgroundColor: colors.border }]}>
            <View
              style={[
                styles.progressFill,
                { backgroundColor: colors.primary, width: `${verifyProgress}%` as `${number}%` },
              ]}
            />
          </View>
          <Text style={[styles.progressText, { color: colors.mutedForeground, fontFamily: 'DMSans_400Regular' }]}>
            Verifying… {verifyProgress}%
          </Text>
        </View>
      )}

      {/* Verify button */}
      {!isDone && verifyState !== 'hashing' && (
        <Pressable
          onPress={onVerify}
          style={({ pressed }) => [
            styles.actionBtn,
            { backgroundColor: colors.primary },
            pressed && { opacity: 0.82 },
          ]}
          disabled={!verifyFile || !certInput.trim()}
        >
          <Feather name="check-square" size={16} color={colors.primaryForeground} />
          <Text style={[styles.actionBtnText, { color: colors.primaryForeground, fontFamily: 'PlayfairDisplay_700Bold' }]}>
            Verify document
          </Text>
        </Pressable>
      )}

      {/* Verdict */}
      {isDone && (
        <View
          style={[
            styles.verdictCard,
            {
              backgroundColor: verifyState === 'pass' ? '#dcfce7' : '#fee2e2',
              borderColor: verifyState === 'pass' ? '#16a34a' : '#dc2626',
            },
          ]}
        >
          <Feather
            name={verifyState === 'pass' ? 'check-circle' : 'x-circle'}
            size={32}
            color={verifyState === 'pass' ? '#16a34a' : '#dc2626'}
          />
          <Text
            style={[
              styles.verdictTitle,
              {
                color: verifyState === 'pass' ? '#16a34a' : '#dc2626',
                fontFamily: 'PlayfairDisplay_700Bold',
              },
            ]}
          >
            {verifyState === 'pass' ? 'PASS' : 'FAIL'}
          </Text>
          <Text
            style={[
              styles.verdictSub,
              {
                color: verifyState === 'pass' ? '#15803d' : '#b91c1c',
                fontFamily: 'DMSans_400Regular',
              },
            ]}
          >
            {verifyState === 'pass'
              ? `${verifyInfo}`
              : `Verification failed — ${verifyInfo || 'document altered or signature invalid'}`}
          </Text>

          <Pressable
            onPress={onReset}
            style={({ pressed }) => [styles.resetBtn, { borderColor: '#00000020' }, pressed && { opacity: 0.7 }]}
          >
            <Text
              style={[
                styles.resetText,
                {
                  color: verifyState === 'pass' ? '#15803d' : '#b91c1c',
                  fontFamily: 'DMSans_400Regular',
                },
              ]}
            >
              Verify another
            </Text>
          </Pressable>
        </View>
      )}
    </View>
  );
}

// ─── Styles ───────────────────────────────────────────────────────────────

const styles = StyleSheet.create({
  container: { flex: 1 },
  header: {
    paddingHorizontal: 24,
    paddingBottom: 14,
    borderBottomWidth: 1,
    gap: 4,
  },
  title: { fontSize: 26, letterSpacing: 3 },
  subtitle: { fontSize: 12, letterSpacing: 0.3 },
  modeRow: {
    flexDirection: 'row',
    borderBottomWidth: 1,
    paddingHorizontal: 24,
  },
  modeBtn: {
    paddingVertical: 13,
    paddingHorizontal: 20,
    marginBottom: -1,
  },
  modeBtnText: { fontSize: 15 },
  scroll: { flex: 1 },
  scrollContent: { paddingHorizontal: 20, paddingTop: 20, gap: 16 },
  panel: { gap: 16 },
  emptyBlock: { alignItems: 'center', justifyContent: 'center', paddingVertical: 60, gap: 12 },
  emptyText: { fontSize: 14 },
  infoCard: {
    flexDirection: 'row',
    gap: 10,
    padding: 14,
    borderRadius: 3,
    borderWidth: 1,
    alignItems: 'flex-start',
  },
  infoText: { flex: 1, fontSize: 12, lineHeight: 18 },
  pickBtn: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
    padding: 16,
    borderRadius: 3,
    borderWidth: 1,
  },
  pickBtnText: { flex: 1, fontSize: 14 },
  fileMeta: { fontSize: 11 },
  progressBlock: { gap: 8 },
  progressTrack: {
    height: 4,
    borderRadius: 2,
    overflow: 'hidden',
  },
  progressFill: { height: '100%', borderRadius: 2 },
  progressText: { fontSize: 12, textAlign: 'center' },
  actionBtn: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 10,
    paddingVertical: 16,
    borderRadius: 2,
  },
  actionBtnText: { fontSize: 16, letterSpacing: 1 },
  certBlock: { gap: 16 },
  certHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 10,
    paddingBottom: 12,
    borderBottomWidth: 1,
  },
  certTitle: { fontSize: 16 },
  certMeta: { fontSize: 12, textAlign: 'center' },
  qrWrap: {
    alignSelf: 'center',
    padding: 16,
    borderRadius: 4,
    borderWidth: 1,
  },
  qrHint: { fontSize: 11, textAlign: 'center' },
  copyBtn: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 8,
    paddingVertical: 13,
    borderRadius: 2,
    borderWidth: 1,
  },
  copyBtnText: { fontSize: 14 },
  resetBtn: {
    alignItems: 'center',
    paddingVertical: 12,
    borderRadius: 2,
    borderWidth: 1,
  },
  resetText: { fontSize: 13 },
  inputLabel: { fontSize: 14, marginBottom: -8 },
  certInput: {
    borderWidth: 1,
    borderRadius: 3,
    padding: 12,
    fontSize: 12,
    lineHeight: 18,
    minHeight: 140,
  },
  verdictCard: {
    alignItems: 'center',
    padding: 28,
    borderRadius: 4,
    borderWidth: 2,
    gap: 12,
  },
  verdictTitle: { fontSize: 36, letterSpacing: 4 },
  verdictSub: { fontSize: 13, lineHeight: 20, textAlign: 'center' },
});
