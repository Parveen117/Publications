import qr from 'qrcode-generator';
import { createLab } from './experiment.mjs';

const $ = (id) => document.getElementById(id);
let lab, message;
function newIdentity() {
  lab?.close();
  lab = createLab();
  const code = qr(0, 'M');
  code.addData(lab.invitation, 'Byte');
  code.make();
  const canvas = $('qr');
  const cells = code.getModuleCount();
  const scale = 6;
  canvas.width = canvas.height = (cells + 8) * scale;
  const ctx = canvas.getContext('2d');
  ctx.fillStyle = '#fff';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = '#102e2b';
  for (let r = 0; r < cells; ++r)
    for (let c = 0; c < cells; ++c)
      if (code.isDark(r, c)) ctx.fillRect((c + 4) * scale, (r + 4) * scale, scale, scale);
  $('alias').textContent = lab.invitation
    .split('/')[1]
    .slice(0, 12)
    .toUpperCase()
    .match(/.{4}/g)
    .join(' · ');
  $('compose').hidden = false;
  $('result').hidden = true;
  $('intro').hidden = false;
  $('fatal').hidden = true;
  $('output').textContent = '';
  $('receipt').textContent = '';
  message = undefined;
}
function report(shift) {
  const wire = { ...message, counter: message.counter + (shift ? 1 : 0) };
  const outcome = lab.inspect(wire);
  $('result').hidden = false;
  $('intro').hidden = true;
  $('position').textContent = 'Sent ' + message.counter + '  ·  Received ' + wire.counter;
  $('hash').textContent = lab.fingerprint(wire).slice(0, 24) + '…';
  $('heading').textContent = outcome.ok ? 'Message accepted' : 'Message withheld';
  $('result').dataset.state = outcome.ok ? 'ok' : 'hold';
  $('output').textContent = outcome.ok
    ? outcome.text
    : 'Step 4 differs. The encrypted bytes are unchanged, but the counter has moved.';
  $('receipt').textContent = outcome.ok ? outcome.receipt : '';
  $('record').hidden = !outcome.ok;
  $('change').hidden = !outcome.ok;
  $('retry').hidden = outcome.ok;
  for (const [n, el] of [...document.querySelectorAll('#path li')].entries()) {
    el.dataset.state = n === outcome.index ? 'bad' : 'ok';
    el.querySelector('span').textContent = n === outcome.index ? 'Changed' : 'Match';
  }
}
function fail() {
  lab?.close();
  $('compose').hidden = true;
  $('result').hidden = true;
  $('intro').hidden = true;
  $('fatal').hidden = false;
}
function run(fn) {
  try {
    fn();
  } catch {
    fail();
  }
}
$('compose').addEventListener('submit', (e) => {
  e.preventDefault();
  if (!$('sample').value.trim()) {
    $('sample').focus();
    return;
  }
  run(() => {
    message = lab.prepare($('sample').value);
    report(false);
    $('heading').focus({ preventScroll: true });
    $('result').scrollIntoView({ block: 'nearest' });
  });
});
$('change').addEventListener('click', () =>
  run(() => {
    report(true);
    $('retry').focus();
  }),
);
$('retry').addEventListener('click', () =>
  run(() => {
    report(false);
    $('change').focus();
  }),
);
$('reset').addEventListener('click', () =>
  run(() => {
    $('compose').reset();
    newIdentity();
  }),
);
window.addEventListener('pagehide', () => lab?.close());
window.addEventListener('pageshow', (e) => {
  if (e.persisted) run(newIdentity);
});
run(newIdentity);
