const CACHE_CONTROL = 'private, no-store';
const SESSION = '__Host-fizkult-athlete=';
const PUBLIC_SITE = 'https://fizkult.ai';
const PUBLIC_API = 'https://go.fizkult.ai';
const ATHLETE_METHODS = ['GET', 'HEAD', 'POST', 'DELETE'];
const MCP_HEADERS = [
  'MCP-Protocol-Version', 'Mcp-Method', 'Mcp-Name', 'Mcp-Session-Id', 'Last-Event-ID',
];
const AUTHORIZE = '/mcp/oauth/authorize';
const REVOKE = '/athlete/mcp/revoke';
const SESSION_PATHS = new Set([
  '/athlete/api/session',
  '/athlete/api/telegram-session',
  '/athlete/api/max-session',
]);
const PROGRESS = '/athlete/api/progress';
const METHODS = new Map([
  ['/mcp', ['GET', 'POST', 'DELETE']],
  ['/mcp/oauth/register', ['POST']],
  [AUTHORIZE, ['GET', 'POST']],
  ['/mcp/oauth/token', ['POST']],
  ['/.well-known/oauth-authorization-server', ['GET', 'HEAD']],
  ['/.well-known/oauth-protected-resource', ['GET', 'HEAD']],
  ['/.well-known/oauth-protected-resource/mcp', ['GET', 'HEAD']],
  ['/athlete/mcp', ['GET']],
  [REVOKE, ['POST']],
]);

function reply(status, headers = {}) {
  return new Response(null, {status, headers: {...headers, 'Cache-Control': CACHE_CONTROL}});
}

function athleteApiOrigin(value) {
  try {
    const origin = new URL(value);
    if (origin.protocol === 'https:' && !origin.username && !origin.password &&
        origin.pathname === '/' && !origin.search && !origin.hash) return origin.origin;
  } catch {
    return null;
  }
  return null;
}

function callbackLocation(value) {
  if (!value || /[^\x21-\x7e]|[\\#]/.test(value)) return null;
  try {
    const url = new URL(value);
    const loopback = /^http:\/\/(?:127\.0\.0\.1|localhost|\[::1\])(?=[:/?]|$)/i.test(value);
    if (!url.username && !url.password && (/^https:\/\//i.test(value) || loopback)) return value;
  } catch {
    return null;
  }
  return null;
}

function upstreamHeaders(request, athlete, path) {
  const headers = new Headers();
  for (const name of ['Accept', 'Content-Type', 'Origin']) {
    if (request.headers.has(name)) headers.set(name, request.headers.get(name));
  }
  if (athlete || path === AUTHORIZE) {
    const language = request.headers.get('Accept-Language');
    if (language) headers.set('Accept-Language', language);
    const cookie = (request.headers.get('Cookie') || '').split(';').map(value => value.trim())
      .find(value => value.startsWith(SESSION));
    if (cookie) headers.set('Cookie', cookie);
  }
  if (path === '/mcp') {
    const auth = request.headers.get('Authorization');
    if (auth && /^Bearer [^\s,]+$/i.test(auth)) headers.set('Authorization', auth);
    for (const name of MCP_HEADERS) {
      if (request.headers.has(name)) headers.set(name, request.headers.get(name));
    }
    for (const [name, value] of request.headers) {
      if (name.startsWith('mcp-param-')) headers.set(name, value);
    }
  }
  return headers;
}

export async function proxyRequest({request, env}) {
  const incoming = new URL(request.url);
  const path = incoming.pathname;
  const athlete = path === '/athlete' || path.startsWith('/athlete/');
  const cabinet = athlete && !path.startsWith('/athlete/mcp/');
  const methods = METHODS.get(path) || (cabinet ? ATHLETE_METHODS : null);
  if (!methods) return reply(404);
  if (!methods.includes(request.method)) return reply(405, {Allow: methods.join(', ')});
  if (path === '/athlete') {
    return ['GET', 'HEAD'].includes(request.method)
      ? reply(308, {Location: '/athlete/' + incoming.search})
      : reply(404);
  }
  const configuredOrigin = env.ATHLETE_API_ORIGIN;
  const origin = configuredOrigin === undefined && incoming.origin === PUBLIC_SITE
    ? PUBLIC_API
    : athleteApiOrigin(configuredOrigin);
  if (!origin) return reply(503);

  const target = new URL(origin);
  target.pathname = path;
  if (path === AUTHORIZE) target.search = incoming.search;
  if (path === PROGRESS && request.method === 'GET') {
    for (const key of ['day', 'activity_id']) {
      const value = incoming.searchParams.get(key);
      if (value !== null) target.searchParams.set(key, value);
    }
  }
  try {
    const upstream = await fetch(target, {
      method: request.method,
      headers: upstreamHeaders(request, athlete, path),
      body: request.body,
      cache: 'no-store',
      redirect: 'manual',
    });
    const outgoing = new Headers(upstream.headers);
    outgoing.set('Cache-Control', CACHE_CONTROL);
    if (!SESSION_PATHS.has(path)) outgoing.delete('Set-Cookie');
    outgoing.delete('Location');

    if (upstream.status >= 300 && upstream.status < 400) {
      if (upstream.status !== 303 || request.method !== 'POST') return reply(404);
      const location = upstream.headers.get('Location');
      const redirect = path === AUTHORIZE ? callbackLocation(location)
        : (path === REVOKE && location === '/athlete/mcp' ? location : null);
      if (!redirect) return reply(404);
      outgoing.set('Location', redirect);
      return new Response(null, {status: 303, headers: outgoing});
    }
    return new Response(upstream.body, {status: upstream.status, headers: outgoing});
  } catch {
    return reply(502);
  }
}
