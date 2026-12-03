const CACHE_CONTROL = 'private, no-store';
const SESSION = '__Host-fizkult-athlete=';
const METHODS = new Set(['GET', 'HEAD', 'POST', 'DELETE']);
const PUBLIC_SITE = 'https://fizkult.ai';
const PUBLIC_API = 'https://go.fizkult.ai';

function reply(status, body = null) {
  return new Response(body, {status, headers: {'Cache-Control': CACHE_CONTROL}});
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

export async function onRequest({request, env}) {
  const incoming = new URL(request.url);
  if (!METHODS.has(request.method)) return reply(405);
  if (incoming.pathname === '/athlete' && ['GET', 'HEAD'].includes(request.method)) {
    const response = reply(308);
    response.headers.set('Location', '/athlete/' + incoming.search);
    return response;
  }
  if (!incoming.pathname.startsWith('/athlete/')) return reply(404);
  const configuredOrigin = env.ATHLETE_API_ORIGIN;
  const origin = configuredOrigin === undefined && incoming.origin === PUBLIC_SITE
    ? PUBLIC_API
    : athleteApiOrigin(configuredOrigin);
  if (!origin) return reply(503);

  const target = new URL(origin);
  target.pathname = incoming.pathname;
  if (incoming.pathname === '/athlete/api/progress' && request.method === 'GET') {
    for (const key of ['day', 'activity_id']) {
      const value = incoming.searchParams.get(key);
      if (value !== null) target.searchParams.set(key, value);
    }
  }
  const headers = new Headers();
  for (const name of ['Accept', 'Content-Type', 'Origin']) {
    if (request.headers.has(name)) headers.set(name, request.headers.get(name));
  }
  const cookie = (request.headers.get('Cookie') || '').split(';').map(value => value.trim())
    .find(value => value.startsWith(SESSION));
  if (cookie) headers.set('Cookie', cookie);

  try {
    const upstream = await fetch(target, {
      method: request.method, headers, body: request.body, redirect: 'manual',
    });
    const outgoing = new Headers(upstream.headers);
    if (upstream.status >= 300 && upstream.status < 400) return reply(404);
    outgoing.set('Cache-Control', CACHE_CONTROL);
    return new Response(upstream.body, {status: upstream.status, headers: outgoing});
  } catch {
    return reply(502);
  }
}
