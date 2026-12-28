/**
 * Port of the EMK packet and default scoring equations in
 * Parveen117/Cryptography-Recognition-Ledger-Systems
 * crypto_native_ledger_pro/curvature_safe.py @ 2b06c29673917dea06896951f21dd31a160ac905.
 *
 * The original absolute score is exposed for reference checks. SETU measures
 * deviation from an independently reconstructed path. Only exact discrete
 * anchors cross the wire. No float is signed, sent or used as a cryptographic key.
 */
import { sha256 } from '@noble/hashes/sha2.js';
import { bytesToHex } from '@noble/hashes/utils.js';

export const PROFILE = 'EMK-1' as const;
const TAU = 2 * Math.PI;
const encoder = new TextEncoder();
const hash = (text: string) => bytesToHex(sha256(encoder.encode(text)));
const valid = (d: unknown): d is string => typeof d === 'string' && /^[0-9a-f]{64}$/.test(d);
const phase = (d: string) => (parseInt(d.slice(0, 16), 16) / 2 ** 64) * TAU;
const sign = (d: string) => (parseInt(d.slice(-2), 16) % 2 === 0 ? 1 : -1);
function wrap(x: number) {
  const n = (x + Math.PI) % TAU;
  return (n < 0 ? n + TAU : n) - Math.PI;
}

export function emkPacket(root: string, template: string, phaseHash: string, observed: string) {
  if (![root, template, phaseHash, observed].every(valid)) throw new Error('Invalid EMK digest');
  const unit = (s: string, i: number) => 2 * (parseInt(s.slice(i, i + 8), 16) / 0xffffffff) - 1;
  const a = 0.75 + 0.25 * unit(root, 0),
    b = 0.25 * unit(template, 8);
  const c = 0.25 * unit(phaseHash, 16),
    d = 0.25 * unit(observed, 24);
  const parallel = a * a - b * b,
    perpendicular = c * c - d * d;
  return { a, b, c, d, parallel, perpendicular, determinant: parallel + perpendicular };
}

export function rotationCurvature(theta: readonly number[]) {
  if (theta.length < 3) return 0;
  let sum = 0;
  for (let i = 2; i < theta.length; i++) {
    sum += Math.abs(wrap(wrap(theta[i] - theta[i - 1]) - wrap(theta[i - 1] - theta[i - 2])));
  }
  return sum / (theta.length - 2);
}
export function determinantHolonomy(steps: readonly number[]) {
  return 2 * Math.abs(Math.sin(wrap(steps.reduce((a, b) => a + b, 0)) / 2));
}
export function phaseResidue(first: number, second: number, direct: number) {
  return Math.abs(wrap(direct - first - second));
}
function distance(a: string, b: string) {
  let bits = 0;
  for (let i = 0; i < 64; i += 2) {
    let n = parseInt(a.slice(i, i + 2), 16) ^ parseInt(b.slice(i, i + 2), 16);
    while (n) {
      bits++;
      n &= n - 1;
    }
  }
  return bits / 256;
}
function score(
  rotation: number,
  perpendicular: number,
  holonomy: number,
  phaseGap: number,
  signGap: number,
  residue: number,
) {
  const offSeam = Math.abs(perpendicular);
  const memory = offSeam + holonomy + phaseGap + signGap;
  const kappa = rotation + offSeam + holonomy + residue + 0.5 * memory;
  const recognized =
    kappa <= 0.35 && offSeam <= 0.08 && holonomy <= 0.08 && phaseGap <= 0.08 && signGap === 0;
  const bounded = kappa <= 0.7 && holonomy <= 0.7 && phaseGap <= 0.7 && signGap <= 1;
  const classification = recognized
    ? 'RECOGNITION'
    : bounded
      ? offSeam <= 0.7
        ? 'BOUNDED_RESIDUE'
        : 'LEDGERED_RESIDUE'
      : 'ACTIONABLE_RESIDUE';
  return {
    rotation,
    perpendicular,
    holonomy,
    phaseGap,
    signGap,
    residue,
    memory,
    kappa,
    classification,
  } as const;
}

/** Original Python default path, from the four stored SHA-256 digest anchors. */
export function referenceCurvature(
  root: string,
  template: string,
  phaseHash: string,
  observed: string,
  expectedSign: 1 | -1 = 1,
) {
  const packet = emkPacket(root, template, phaseHash, observed);
  const visible = hash(JSON.stringify({ phase: phaseHash, root, template }));
  const phi = [phase(root), phase(template), phase(visible), phase(observed)];
  const gap = phaseResidue(phi[0], phi[1], phi[2]);
  const holonomy = determinantHolonomy([packet.parallel, packet.perpendicular, gap]);
  return {
    packet,
    visible,
    ...score(
      rotationCurvature(phi),
      packet.perpendicular,
      holonomy,
      gap,
      Number(sign(root) * sign(observed) !== expectedSign),
      distance(root, observed),
    ),
  };
}

export type Steps = readonly [string, string, string, string, string];
export type PathCertificate = { profile: typeof PROFILE; steps: Steps; commitment: string };
export function anchor(stage: string, ...values: (number | string)[]) {
  return hash(JSON.stringify([PROFILE, stage, ...values]));
}
export function certifyPath(steps: Steps): PathCertificate {
  if (!Array.isArray(steps) || steps.length !== 5 || !Array.from(steps).every(valid))
    throw new Error('Invalid path anchors');
  return {
    profile: PROFILE,
    steps: [steps[0], steps[1], steps[2], steps[3], steps[4]],
    commitment: anchor('path', ...steps),
  };
}
function checkShape(value: unknown): value is PathCertificate {
  if (!value || typeof value !== 'object' || Object.keys(value).length !== 3) return false;
  const c = value as PathCertificate;
  return (
    c.profile === PROFILE &&
    Array.isArray(c.steps) &&
    c.steps.length === 5 &&
    Array.from(c.steps).every(valid) &&
    valid(c.commitment)
  );
}
function packetFor(s: Steps) {
  // Both interior stages contribute to the off-seam channel.
  return emkPacket(s[0], s[1], anchor('phase', s[2], s[3]), s[4]);
}

/** Compare ordered stage anchors, including interior changes with a fixed endpoint. */
export function inspectPath(expected: Steps, candidate: unknown) {
  if (!checkShape(candidate)) return null;
  const actual = candidate.steps;
  const trusted = certifyPath(expected).commitment;
  const observed = certifyPath(actual).commitment;
  const offsets = actual.map((d, i) => wrap(phase(d) - phase(expected[i])));
  const transitions = actual
    .slice(1)
    .map((d, i) => sign(actual[i]) * sign(d) !== sign(expected[i]) * sign(expected[i + 1]));
  const expectedPacket = packetFor(expected),
    observedPacket = packetFor(actual);
  const direct = wrap(phase(observed) - phase(trusted));
  const gap = phaseResidue(offsets[0] + offsets[1], offsets[2] + offsets[3] + offsets[4], direct);
  const result = score(
    rotationCurvature(offsets),
    observedPacket.perpendicular - expectedPacket.perpendicular,
    determinantHolonomy(offsets),
    gap,
    Number(transitions.some(Boolean)),
    distance(trusted, observed),
  );
  const firstDifference = actual.findIndex((d, i) => d !== expected[i]);
  // A low score cannot excuse a mismatched anchor, even at a phase collision.
  const ok =
    firstDifference === -1 &&
    candidate.commitment === observed &&
    observed === trusted &&
    result.classification === 'RECOGNITION';
  return { ok, firstDifference, expectedPacket, observedPacket, transitions, ...result };
}
