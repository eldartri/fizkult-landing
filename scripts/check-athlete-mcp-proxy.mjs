import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import test from 'node:test';
import {onRequest} from '../functions/[[path]].js';

const publicSite = 'https://fizkult.ai';
const publicApi = 'https://go.fizkult.ai';
const authorization = '/mcp/oauth/authorize';
const revoke = '/athlete/mcp/revoke';
const discovery = [
  '/.well-known/oauth-authorization-server',
  '/.well-known/oauth-protected-resource',
  '/.well-known/oauth-protected-resource/mcp',
];
const session = '__Host-fizkult-athlete=test-session';
const credentials = {Cookie: 'other=abc; ' + session, Authorization: 'Bearer test-token'};

function proxy(path, options = {}, env = {}, origin = publicSite) {
  return onRequest({request: new Request(origin + path, options), env});
}

function mockFetch(context, reply = () => new Response('body')) {
  const requests = [];
  context.mock.method(globalThis, 'fetch', async (target, options) => {
    requests.push({
      path: target.pathname,
      url: target.href,
      query: target.search,
      headers: options.headers,
      method: options.method,
      redirect: options.redirect,
      cache: options.cache,
      body: options.body ? await new Response(options.body).text() : null,
    });
    return reply(target, options);
  });
  return requests;
}

test('Pages routes include the exact MCP and OAuth paths', async () => {
  const routes = JSON.parse(await readFile(new URL('../_routes.json', import.meta.url), 'utf8'));
  assert.deepEqual(routes, {
    version: 1,
    include: [
      '/clubs', '/clubs/*', '/en/clubs', '/en/clubs/*', '/api/public/club-league/v1',
      '/athlete', '/athlete/*', '/mcp', '/mcp/oauth/register', authorization,
      '/mcp/oauth/token', ...discovery,
    ],
    exclude: [],
  });
});

test('the existing cabinet keeps same-origin session and staging isolation', async context => {
  const requests = mockFetch(context, () => new Response('cabinet', {
    headers: {'Set-Cookie': session + '; Secure; HttpOnly; SameSite=strict'},
  }));
  const result = await proxy('/athlete/api/me?ui=1', {headers: credentials});
  assert.equal(result.status, 200);
  assert.equal(result.headers.get('Cache-Control'), 'private, no-store');
  assert.equal(result.headers.get('Set-Cookie'), null);
  assert.equal(requests[0].url, publicApi + '/athlete/api/me');
  assert.equal(requests[0].headers.get('Cookie'), session);
  assert.equal(requests[0].headers.get('Authorization'), null);

  const login = await proxy('/athlete/api/session', {method: 'POST'});
  assert.match(login.headers.get('Set-Cookie'), /^__Host-fizkult-athlete=/);
  assert.equal((await proxy('/athlete')).headers.get('Location'), '/athlete/');

  assert.equal((await proxy('/athlete/', {}, {}, 'https://preview.pages.dev')).status, 503);
  assert.equal((await proxy('/athlete/', {}, {ATHLETE_API_ORIGIN: 'http://go.fizkult.ai'})).status, 503);
  assert.equal((await proxy('/athlete/', {}, {ATHLETE_API_ORIGIN: publicApi + '/bad'})).status, 503);
  assert.equal(requests.length, 2);

  const staging = {ATHLETE_API_ORIGIN: 'https://api-stage.example.test'};
  assert.equal((await proxy('/athlete/', {}, staging, 'https://preview.pages.dev')).status, 200);
  assert.equal(requests[2].url, staging.ATHLETE_API_ORIGIN + '/athlete/');
});

test('MCP preserves protocol and challenge headers without cabinet cookies', async context => {
  const challenge = 'Bearer resource_metadata="' + publicSite + discovery[2] + '"';
  const requests = mockFetch(context, () => new Response('{}', {
    status: 401,
    headers: {
      'Content-Type': 'application/json',
      'WWW-Authenticate': challenge,
      'Cache-Control': 'public',
      'Set-Cookie': session,
    },
  }));
  const headers = {
    ...credentials,
    Accept: 'application/json, text/event-stream',
    'Content-Type': 'application/json',
    Origin: publicSite,
    'MCP-Protocol-Version': '2026-07-28',
    'Mcp-Method': 'tools/call',
    'Mcp-Name': 'list_recent_workouts',
    'Mcp-Param-Days': '7',
    'Mcp-Session-Id': 'older-client',
    'Last-Event-ID': 'last-event',
    'X-Forwarded-Host': 'other.example.test',
  };
  const body = '{"jsonrpc":"2.0"}';
  const result = await proxy('/mcp?ignore=yes', {method: 'POST', headers, body});
  assert.equal(result.status, 401);
  assert.equal(result.headers.get('Content-Type'), 'application/json');
  assert.equal(result.headers.get('WWW-Authenticate'), challenge);
  assert.equal(result.headers.get('Cache-Control'), 'private, no-store');
  assert.equal(result.headers.get('Set-Cookie'), null);
  assert.equal(await result.text(), '{}');
  const [request] = requests;
  assert.equal(request.url, publicApi + '/mcp');
  assert.equal(request.body, body);
  assert.equal(request.cache, 'no-store');
  assert.equal(request.redirect, 'manual');
  assert.equal(request.headers.get('Cookie'), null);
  assert.equal(request.headers.get('X-Forwarded-Host'), null);
  for (const [name, value] of Object.entries(headers)) {
    if (name !== 'Cookie' && name !== 'X-Forwarded-Host') {
      assert.equal(request.headers.get(name), value, name);
    }
  }
  await proxy('/mcp', {method: 'POST', headers: {Authorization: 'Basic dGVzdA=='}});
  assert.equal(requests[1].headers.get('Authorization'), null);
});

test('only authorize carries the OAuth query and only consent routes carry the session', async context => {
  const requests = mockFetch(context);
  const query = '?redirect_uri=https%3A%2F%2Fclient.test%2Fcallback&state=a%2Bb';
  const headers = {...credentials, Origin: publicSite, 'Accept-Language': 'ru-RU,ru;q=0.9'};
  await proxy(authorization + query, {headers});
  await proxy(authorization + query, {method: 'POST', headers, body: 'request_id=secret'});
  await proxy('/athlete/mcp', {headers});
  await proxy(revoke, {method: 'POST', headers, body: 'connection_id=2'});
  for (const path of ['/mcp/oauth/register', '/mcp/oauth/token']) {
    await proxy(path, {method: 'POST', headers, body: 'key=value'});
  }
  for (const path of discovery) await proxy(path, {headers});
  assert.equal(requests.length, 9);
  assert.equal(requests[0].query, query);
  assert.equal(requests[1].query, query);
  assert.equal(requests[1].body, 'request_id=secret');
  assert.equal(requests[3].body, 'connection_id=2');
  for (const [index, request] of requests.entries()) {
    assert.equal(request.headers.get('Cookie'), index < 4 ? session : null);
    assert.equal(request.headers.get('Accept-Language'), index < 4 ? headers['Accept-Language'] : null);
    assert.equal(request.headers.get('Authorization'), null);
    assert.equal(request.headers.get('Origin'), publicSite);
    if (index >= 2) assert.equal(request.query, '');
  }
});

test('only explicit OAuth and revoke responses can redirect', async context => {
  const callback = 'https://client.test/callback?code=secret&state=value';
  let location = callback;
  let status = 303;
  const requests = mockFetch(context, () => new Response(null, {
    status, headers: {Location: location},
  }));
  const post = {method: 'POST'};
  const approved = await proxy(authorization, post);
  assert.equal(approved.status, 303);
  assert.equal(approved.headers.get('Location'), callback);
  assert.equal(approved.headers.get('Cache-Control'), 'private, no-store');
  assert.equal((await proxy(authorization)).status, 404);
  assert.equal((await proxy('/mcp', post)).status, 404);
  assert.equal((await proxy(revoke, post)).status, 404);
  location = '/athlete/mcp';
  assert.equal((await proxy(revoke, post)).headers.get('Location'), '/athlete/mcp');
  for (const host of ['127.0.0.1', 'localhost', '[::1]']) {
    location = 'http://' + host + ':1234/callback?code=secret';
    assert.equal((await proxy(authorization, post)).headers.get('Location'), location);
  }
  for (const invalid of [
    '//client.test', 'javascript:alert(1)', 'https://user@client.test',
    'https://client.test/#fragment', 'http://client.test', 'http://127.1',
  ]) {
    location = invalid;
    assert.equal((await proxy(authorization, post)).status, 404);
  }
  location = callback;
  status = 302;
  assert.equal((await proxy(authorization, post)).status, 404);
  assert.ok(requests.every(request => request.redirect === 'manual'));
});

test('unlisted MCP paths and methods never reach the API', async context => {
  const requests = mockFetch(context);
  for (const path of ['/mcp/', '/mcp/unknown', '/mcp/oauth/admin', revoke + '/', '/admin/roles']) {
    assert.equal((await proxy(path)).status, 404);
  }
  assert.equal((await proxy('/mcp/oauth/token')).status, 405);
  assert.equal((await proxy('/mcp/oauth/register')).headers.get('Allow'), 'POST');
  assert.equal((await proxy(revoke)).status, 405);
  assert.equal(requests.length, 0);
});

test('MCP streams responses and handles upstream failures without redirecting', async context => {
  const body = 'event: message\ndata: {"jsonrpc":"2.0"}\n\n';
  mockFetch(context, (_, options) => {
    if (options.method === 'GET') throw new Error('upstream unavailable');
    return new Response(body, {headers: {'Content-Type': 'text/event-stream'}});
  });
  const stream = await proxy('/mcp', {method: 'POST'});
  assert.equal(stream.status, 200);
  assert.equal(stream.headers.get('Content-Type'), 'text/event-stream');
  assert.equal(await stream.text(), body);
  const failure = await proxy('/mcp');
  assert.equal(failure.status, 502);
  assert.equal(failure.headers.get('Cache-Control'), 'private, no-store');
  assert.equal(await failure.text(), '');
});
