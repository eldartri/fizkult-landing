import assert from 'node:assert/strict';
import {onRequest} from '../functions/athlete/[[path]].js';

const requests = [];
const originalFetch = globalThis.fetch;
globalThis.fetch = async (target, options) => {
  requests.push({target: target.href, cookie: options.headers.get('Cookie')});
  return new Response('athlete');
};

try {
  const path = '/athlete/api/me';
  const run = (origin, env = {}) => onRequest({
    request: new Request(origin + path, {
      headers: {Cookie: 'other=abc; __Host-fizkult-athlete=test-session'},
    }),
    env,
  });

  const production = await run('https://fizkult.ai');
  assert.equal(production.status, 200);
  assert.equal(production.headers.get('Cache-Control'), 'private, no-store');
  assert.deepEqual(requests[0], {
    target: 'https://go.fizkult.ai' + path,
    cookie: '__Host-fizkult-athlete=test-session',
  });
  assert.equal((await run('https://preview.pages.dev')).status, 503);
  assert.equal((await run('https://fizkult.ai', {ATHLETE_API_ORIGIN: 'http://go.fizkult.ai'})).status, 503);
  assert.equal(requests.length, 1);

  assert.equal((await run('https://preview.pages.dev', {
    ATHLETE_API_ORIGIN: 'https://api-stage.example.test',
  })).status, 200);
  assert.equal(requests[1].target, 'https://api-stage.example.test' + path);
  console.log('Athlete Pages proxy checks passed');
} finally {
  globalThis.fetch = originalFetch;
}
