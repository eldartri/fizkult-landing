import assert from 'node:assert/strict';
import {test} from 'node:test';
import {onRequest} from '../functions/athlete/[[path]].js';

test('only progress API gets its navigation parameters and cabinet cookie', async ({mock}) => {
  const env = {ATHLETE_API_ORIGIN: 'https://api.fizkult.test'};
  const headers = {
    Cookie: 'other=ignored; __Host-fizkult-athlete=session',
    Authorization: 'Ignored',
  };
  const fetch = mock.method(globalThis, 'fetch', async () => new Response('OK'));
  const paths = [
    ['/athlete/api/progress?day=2026-11-29&activity_id=12&start=overview',
      '?day=2026-11-29&activity_id=12'],
    ['/athlete/progress/?tgWebAppStartParam=activity_12', ''],
    ['/athlete/api/me?day=2026-11-29', ''],
  ];

  for (const [index, [path, search]] of paths.entries()) {
    const response = await onRequest({request: new Request('https://fizkult.ai' + path, {headers}), env});
    assert.equal(response.status, 200);
    assert.equal(response.headers.get('cache-control'), 'private, no-store');
    const [target, options] = fetch.mock.calls[index].arguments;
    assert.equal(target.search, search);
    assert.equal(options.headers.get('cookie'), '__Host-fizkult-athlete=session');
    assert.equal(options.headers.get('authorization'), null);
  }
});

test('Telegram session cookie reaches progress and logout clears it', async context => {
  const token = '__Host-fizkult-athlete=test-session';
  const base = 'https://fizkult.ai';
  const calls = [];
  context.mock.method(globalThis, 'fetch', async (url, options) => {
    calls.push({path: url.pathname, method: options.method, query: url.search});
    if (url.pathname === '/athlete/api/telegram-session') {
      return new Response(null, {status: 204, headers: {'Set-Cookie': token + '; Secure; HttpOnly'}});
    }
    assert.equal(options.headers.get('Cookie'), token);
    if (options.method === 'DELETE') {
      return new Response(null, {status: 204, headers: {'Set-Cookie': '__Host-fizkult-athlete=; Max-Age=0'}});
    }
    return new Response('progress', {headers: {'Set-Cookie': 'other=should-not-forward'}});
  });
  const call = (path, options) => onRequest({request: new Request(base + path, options), env: {}});
  const login = await call('/athlete/api/telegram-session', {method: 'POST'});
  assert.equal(login.status, 204);
  const cookie = login.headers.get('Set-Cookie').split(';')[0];
  const progress = await call('/athlete/api/progress?day=2026-12-03&activity_id=7&other=8', {
    headers: {Cookie: cookie},
  });
  assert.equal(await progress.text(), 'progress');
  assert.equal(progress.headers.get('Set-Cookie'), null);
  const logout = await call('/athlete/api/session', {method: 'DELETE', headers: {Cookie: cookie}});
  assert.equal(logout.status, 204);
  assert.match(logout.headers.get('Set-Cookie'), /Max-Age=0/);
  assert.deepEqual(calls, [
    {path: '/athlete/api/telegram-session', method: 'POST', query: ''},
    {path: '/athlete/api/progress', method: 'GET', query: '?day=2026-12-03&activity_id=7'},
    {path: '/athlete/api/session', method: 'DELETE', query: ''},
  ]);
});
