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
