import { build } from 'esbuild';
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
const read = (path) => readFileSync(path, 'utf8');
const output = await build({
  entryPoints: ['ui.mjs'],
  bundle: true,
  platform: 'browser',
  write: false,
  minify: true,
  target: ['es2022'],
  charset: 'ascii',
  legalComments: 'none',
});
const js = output.outputFiles[0].text.trim();
const license = (specifier) => read(new URL('./LICENSE', import.meta.resolve(specifier)));
const credits =
  license('@noble/curves/ed25519.js')
    .replace(
      'Copyright (c) 2022',
      'Noble hashes and curves, copyright (c) 2022 Paul Miller\nNoble post-quantum, copyright (c) 2024',
    )
    .replace(
      'Permission is hereby',
      'QR Code Generator for JavaScript, copyright (c) 2009 Kazuhiko Arase\nThe word QR Code is a registered trademark of DENSO WAVE INCORPORATED.\n\nPermission is hereby',
    ) +
  '\nTweetNaCl.js\n' +
  license('tweetnacl');
const csp = createHash('sha256').update(js).digest('base64');
const html = read('page.html')
  .replace('SCRIPT_HASH', () => csp)
  .replace('/* INLINE_DEMO */', () => js)
  .replace('CREDITS_HERE', () => credits.replaceAll('&', '&amp;').replaceAll('<', '&lt;'));
writeFileSync('../index.html', html);
console.log('SHA-256', createHash('sha256').update(html).digest('hex'));
