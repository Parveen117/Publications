import { anchor, certifyPath, inspectPath, type Steps } from './curvature';
import type { RatchetHeader } from './ratchet';

export type Route = {
  pairing: string;
  sender: string;
  recipient: string;
  counter: number;
  header: RatchetHeader;
};

/** This describes the protocol path, independent of network delivery order. */
export function messageSteps(route: Route, text: string): Steps {
  const { pairing, sender, recipient, header, counter } = route;
  if (!Number.isSafeInteger(counter) || counter < 1 || counter > 0x7fffffff)
    throw new Error('Invalid sender counter');
  return [
    pairing,
    anchor('direction', pairing, sender, recipient),
    anchor('epoch', header.dh, header.pn),
    anchor('position', header.n, counter),
    anchor('text', text),
  ];
}

/** Both the stage digests and the text stay inside authenticated encryption. */
export function sealText(route: Route, text: string) {
  return JSON.stringify([text, certifyPath(messageSteps(route, text))]);
}
export function recognizeText(route: Route, body: string) {
  try {
    const value: unknown = JSON.parse(body);
    if (!Array.isArray(value) || value.length !== 2 || JSON.stringify(value) !== body) return null;
    const [text, certificate] = value;
    if (typeof text !== 'string' || !text.length) return null;
    const result = inspectPath(messageSteps(route, text), certificate);
    if (!result?.ok) return null;
    return { text, commitment: certificate.commitment as string };
  } catch {
    return null;
  }
}
