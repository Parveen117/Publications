import { createTestRelay } from './server.ts';

const server = createTestRelay();
server.listen(8787, '127.0.0.1', () => {
  console.log('SETU test relay on http://127.0.0.1:8787/api');
  console.log('Local test data disappears on restart. Pair again after restarting.');
});
