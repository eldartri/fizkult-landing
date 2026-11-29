import {
  apiPeriodFrom, entityMetadata, escapeHTML, leaguePath, normalizeLeague, pagePath, personalStorySlug,
  readPage, renderDirectory, renderEntity, storyPeriod, text,
} from "../assets/league/render.mjs";

const API_PATH = "/api/public/club-league/v1";
const DEFAULT_API_ORIGIN = "https://go.fizkult.ai";
const PUBLIC_ORIGIN = "https://fizkult.ai";
const RESPONSE_HEADERS = { "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" };

export async function loadPublicLeague(env, lang, period, story = "") {
  const origin = new URL(env.FIZKULT_LEAGUE_API_ORIGIN || DEFAULT_API_ORIGIN);
  if (!["https:", "http:"].includes(origin.protocol) || origin.username || origin.password) {
    throw new Error("Invalid league API origin");
  }
  const url = new URL(API_PATH, origin);
  url.searchParams.set("lang", lang);
  if (story) url.searchParams.set("story", story);
  else url.searchParams.set("period", period);
  const response = await fetch(url, {
    headers: { Accept: "application/json" },
    redirect: "error",
    signal: AbortSignal.timeout(4500),
  });
  if (response.status === 404 && story) return null;
  if (!response.ok) throw new Error(`League upstream returned ${response.status}`);
  const result = normalizeLeague(await response.json());
  if (story) {
    const item = result.stories.find(({ slug, kind }) => slug === story && kind === "athlete_activity");
    if (!item) return null;
    const cities = result.cities.filter(({ slug }) => slug === item.city_slug);
    const clubs = result.clubs.filter(({ slug }) => slug === item.club_slug);
    return { round: result.round, cities, clubs, trainers: [], stories: [item] };
  }
  result.stories = result.stories.filter(({ kind }) => kind === "club_activity" || kind === "city_activity");
  return result;
}

export async function handleLeagueAPI({ request, env }) {
  if (request.method !== "GET" && request.method !== "HEAD") {
    return new Response(null, { status: 405, headers: { ...RESPONSE_HEADERS, Allow: "GET, HEAD" } });
  }
  const params = new URL(request.url).searchParams;
  const lang = params.get("lang") === "en" ? "en" : "ru";
  const period = apiPeriodFrom(params.get("period"));
  const story = personalStorySlug("story", params.get("story"));
  const headers = params.has("story") ? { ...RESPONSE_HEADERS, "X-Robots-Tag": "noindex" } : RESPONSE_HEADERS;
  if (params.has("story") && !story) return notFoundJSON(request.method, headers);
  try {
    const result = await loadPublicLeague(env, lang, period, story);
    if (!result) return notFoundJSON(request.method, headers);
    if (request.method === "HEAD") {
      return new Response(null, { headers: { ...headers, "Content-Type": "application/json" } });
    }
    return Response.json(result, { headers });
  } catch {
    return new Response(request.method === "HEAD" ? null : '{"error":"league_unavailable"}', {
      status: 503,
      headers: { ...headers, "Content-Type": "application/json", "Retry-After": "30" },
    });
  }
}

function notFoundJSON(method, headers) {
  return new Response(method === "HEAD" ? null : '{"error":"story_not_found"}', {
    status: 404,
    headers: { ...headers, "Content-Type": "application/json" },
  });
}

function fillContent(html, markup, state, data = null) {
  const bootstrap = data ? `<script type="application/json" id="league-bootstrap">${JSON.stringify(data)
    .replace(/</g, "\\u003c").replace(/>/g, "\\u003e").replace(/&/g, "\\u0026")}</script>` : "";
  return html.replace(/<!-- LEAGUE_CONTENT_START -->[\s\S]*?<!-- LEAGUE_CONTENT_END -->/,
    () => `<div id="league-content" data-state="${state}">${markup}</div>${bootstrap}`);
}

function fillDetailMetadata(html, page, metadata, citySlug) {
  const words = text(page.lang);
  const title = escapeHTML(`${metadata.title} · ${words.product}`);
  const description = escapeHTML(metadata.description);
  const canonical = PUBLIC_ORIGIN + pagePath(page.lang, page.entity, page.slug);
  const defaultURL = PUBLIC_ORIGIN + pagePath("ru", page.entity, page.slug);
  const englishURL = PUBLIC_ORIGIN + pagePath("en", page.entity, page.slug);
  const link = pagePath(page.lang === "en" ? "ru" : "en", page.entity, page.slug, page.period);
  return html
    .replace("<body>", `<body data-detail="true" data-city="${escapeHTML(citySlug)}">`)
    .replace(/<title>[\s\S]*?<\/title>/, () => `<title>${title}</title>`)
    .replace(/(<meta (?:name="description"|property="og:description") content=")[^"]+("?>)/g,
      (_, prefix, end) => prefix + description + end)
    .replace(/(<meta property="og:title" content=")[^"]+("?>)/, (_, prefix, end) => prefix + title + end)
    .replace(/(<meta property="og:url" content=")[^"]+("?>)/, (_, prefix, end) => prefix + canonical + end)
    .replace(/(<link rel="canonical" href=")[^"]+("?>)/, (_, prefix, end) => prefix + canonical + end)
    .replace(/(<link rel="alternate" hreflang="(ru|en|x-default)" href=")[^"]+("?>)/g,
      (_, prefix, lang, end) => prefix + (lang === "en" ? englishURL : defaultURL) + end)
    .replace(/(<a class="lang" href=")[^"]+(")/, (_, prefix, end) => prefix + link + end)
    .replace(/\s*<script type="application\/ld\+json">[\s\S]*?<\/script>/, "")
    .replace("</head>", metadata.found && !personalStorySlug(page.entity, page.slug) ? "</head>" : '  <meta name="robots" content="noindex">\n</head>');
}

function detailCity(data, page) {
  if (page.entity === "city") return page.slug;
  if (page.entity === "story") return data.stories.find((item) => item.slug === page.slug)?.city_slug;
  const clubSlug = page.entity === "trainer" ?
    data.trainers.find((item) => item.slug === page.slug)?.club_slug : page.slug;
  return data.clubs.find((item) => item.slug === clubSlug)?.city_slug;
}

function htmlResponse(html, status, head) {
  const headers = { ...RESPONSE_HEADERS, "Content-Type": "text/html; charset=utf-8" };
  if (status === 503) headers["Retry-After"] = "30";
  return new Response(head ? null : html, { status, headers });
}

export async function handleLeaguePage({ request, env, next }) {
  if (request.method !== "GET" && request.method !== "HEAD") return next();
  const url = new URL(request.url);
  const head = request.method === "HEAD";
  const path = url.pathname.endsWith("/") ? url.pathname : url.pathname + "/";
  const page = readPage(new URL(path + url.search, url));
  const directory = path === leaguePath(page.lang);
  if (!directory && (!page.entity || !page.slug)) return next();
  if (path !== url.pathname) {
    return new Response(null, { status: 308, headers: { Location: path + url.search } });
  }
  const shell = await env.ASSETS.fetch(new URL(leaguePath(page.lang), url));
  if (!shell.ok) return shell;
  const html = await shell.text();
  try {
    const story = personalStorySlug(page.entity, page.slug);
    const period = storyPeriod(page.entity, page.slug) || page.period;
    const data = await loadPublicLeague(env, page.lang, period, story) ??
      { round: null, cities: [], clubs: [], trainers: [], stories: [] };
    if (directory) {
      return htmlResponse(fillContent(html, renderDirectory(data, page), "ready", data), 200, head);
    }
    const meta = entityMetadata(data, page);
    return htmlResponse(fillDetailMetadata(fillContent(html, renderEntity(data, page), "ready"),
      page, meta, detailCity(data, page)), meta.found ? 200 : 404, head);
  } catch {
    if (directory) return htmlResponse(html, 200, head);
    const words = text(page.lang);
    const message = `<article class="entity"><h1>${words.product}</h1>
      <p class="intro">${words.unavailable}</p><a href="${leaguePath(page.lang)}">${words.product}</a></article>`;
    const metadata = { found: false, title: words.product, description: words.unavailable };
    return htmlResponse(fillDetailMetadata(fillContent(html, message, "error"), page, metadata), 503, head);
  }
}
