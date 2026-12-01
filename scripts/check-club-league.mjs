import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { handleLeagueAPI, handleLeaguePage } from "../functions/_league.mjs";

const root = fileURLToPath(new URL("../", import.meta.url));
const hiddenMarker = "DO_NOT_LEAK_21582";
const sample = {
  round: { starts_at: "2026-11-23", ends_at: "2026-11-30", status: "current", ignored: hiddenMarker },
  cities: [
    { slug: "kazan", name: "Казань", active: 8, clubs: 1, rank: 1 },
    { slug: "moscow", name: "Москва", active: 1, clubs: 1, rank: 2 },
  ],
  clubs: [
    { slug: "alga", name: "ALGA < & Team", city_slug: "kazan", active: 8, eligible: 12, percent: 66.7, rank: 1, join_url: null, owner_id: hiddenMarker },
    { slug: "neva", name: "Neva", city_slug: "moscow", active: 1, eligible: 1, percent: 100, rank: 1, join_url: "javascript:alert(1)" },
    { slug: "new-club", name: "New Club", city_slug: "kazan", active: 0, eligible: 0, percent: 0, rank: null, join_url: null },
  ],
  trainers: [{ slug: "trainer-one", name: "Vera", club_slug: "neva", active: 1, eligible: 1, rank: 1 }],
  stories: [
    { slug: "alga--2026-11-23", kind: "club_activity", club_slug: "alga", city_slug: "kazan", active: 8, eligible: 12 },
    { slug: "athlete-share-demo", kind: "athlete_activity", club_slug: "alga", city_slug: "kazan", active: 3, eligible: 4, private_values: hiddenMarker },
  ],
};
const calls = [];
let revoked = false;
let outage = false;
globalThis.fetch = async (url, options) => {
  assert.equal(url.origin, "https://league-fixture.invalid");
  assert.equal(url.pathname, "/api/public/club-league/v1");
  assert.equal(options.headers.Accept, "application/json");
  calls.push(url);
  if (outage) return new Response("error", { status: 500 });
  if (url.searchParams.has("story")) {
    if (revoked || url.searchParams.get("story") !== "athlete-share-demo") return new Response(null, { status: 404 });
  }
  return Response.json(sample);
};
const env = {
  FIZKULT_LEAGUE_API_ORIGIN: "https://league-fixture.invalid",
  ASSETS: { fetch: async (url) => new Response(await readFile(root + url.pathname + "index.html")) },
};
const context = (path, init) => ({
  env,
  request: new Request("https://fizkult.ai" + path, init),
  next: () => new Response(null, { status: 404 }),
});

let response = await handleLeaguePage(context("/clubs/?city=kazan"));
let body = await response.text();
assert.equal(response.status, 200);
assert.equal(response.headers.get("Cache-Control"), "no-store");
assert.match(body, /Ритм клуба/);
assert.match(body, /Текущий раунд/);
assert.doesNotMatch(body, /Текущая неделя/);
assert.match(body, /ALGA &lt; &amp; Team/);
assert.match(body, /<script type="application\/json" id="league-bootstrap">/);
assert.doesNotMatch(body, new RegExp(hiddenMarker + "|athlete-share-demo|javascript:alert\\(1\\)[^\u0022]+href="));

response = await handleLeaguePage(context("/en/clubs/club/alga/?period=previous"));
body = await response.text();
assert.equal(response.status, 200);
assert.match(body, /<html lang="en">/);
assert.match(body, /<h1>ALGA &lt; &amp; Team<\/h1>/);
assert.match(body, /<meta property="og:title" content="ALGA &lt; &amp; Team · Club League">/);
assert.match(body, /hreflang="ru" href="https:\/\/fizkult.ai\/clubs\/club\/alga\//);
assert.match(body, /https:\/\/t.me\/fizkult_ai_bot\?start=league_join_alga/);
assert.equal(calls.at(-1).searchParams.get("period"), "previous");

for (const [prefix, zeroShare, methodology] of [
  ["", /0\s+%/, /При нулевом результате место не присваивается/],
  ["/en", /0%/, /A result of zero has no rank/],
]) {
  response = await handleLeaguePage(context(prefix + "/clubs/"));
  body = await response.text();
  assert.equal(response.status, 200);
  assert.match(body, methodology);
  assert.match(body, /<td class="num rank-first">1<\/td><th scope="row">[^<]*<a[^>]*>Neva<\/a>/);
  assert.match(body, /<td class="num rank-first">1<\/td><th scope="row">[^<]*<a[^>]*>Vera<\/a>/);
  const emptyRow = body.match(/<tr><td class="num">—<\/td><th scope="row">[^<]*<a[^>]*>New Club<\/a>.*?<\/tr>/)?.[0];
  assert.ok(emptyRow);
  assert.match(emptyRow, /<td class="num">0<\/td><td class="num">0<\/td>/);
  assert.match(emptyRow, zeroShare);
}

response = await handleLeaguePage(context("/clubs/story/alga--2026-11-23/?period=previous"));
body = await response.text();
assert.equal(response.status, 200);
assert.equal(calls.at(-1).searchParams.get("period"), "2026-11-23");
assert.match(body, /Ритм клуба · ALGA/);
assert.match(body, /start=league_story_alga/);
assert.doesNotMatch(body, /Выбор периода/);
assert.match(body, /https:\/\/fizkult.ai\/clubs\/story\/alga--2026-11-23\//);

response = await handleLeaguePage(context("/clubs/club/neva/"));
body = await response.text();
assert.match(body, /start=league_join_neva/);
assert.doesNotMatch(body, /javascript:alert/);

response = await handleLeaguePage(context("/clubs/story/athlete-share-demo/?period=previous"));
body = await response.text();
assert.equal(response.status, 200);
assert.equal(calls.at(-1).searchParams.get("story"), "athlete-share-demo");
assert.equal(calls.at(-1).searchParams.has("period"), false);
assert.match(body, /Четыре недели тренировок/);
assert.match(body, /Недель с тренировками/);
assert.match(body, /meta name="robots" content="noindex"/);
assert.match(body, /start=league_story_alga/);
assert.doesNotMatch(body, /Выбор периода|Vera/);

response = await handleLeagueAPI(context("/api/public/club-league/v1?story=athlete-share-demo"));
const direct = await response.json();
assert.equal(response.headers.get("X-Robots-Tag"), "noindex");
assert.equal(direct.cities.length, 1);
assert.equal(direct.cities[0].slug, "kazan");
assert.equal(direct.clubs.length, 1);
assert.equal(direct.clubs[0].slug, "alga");
assert.equal(direct.trainers.length, 0);
assert.equal(direct.stories[0].active, 3);
assert.equal(direct.stories.length, 1);
assert.doesNotMatch(JSON.stringify(direct), new RegExp(hiddenMarker));

revoked = true;
response = await handleLeaguePage(context("/clubs/story/athlete-share-demo/"));
body = await response.text();
assert.equal(response.status, 404);
assert.equal(response.headers.get("Cache-Control"), "no-store");
assert.doesNotMatch(body, /Четыре недели тренировок|Недель с тренировками/);
assert.equal((await handleLeagueAPI(context("/api/public/club-league/v1?story=athlete-share-demo"))).status, 404);
assert.equal((await handleLeagueAPI(context("/api/public/club-league/v1?story=bad_slug"))).status, 404);

outage = true;
response = await handleLeaguePage(context("/clubs/"));
assert.equal(response.status, 200);
assert.match(await response.text(), /Загружаем результаты/);
assert.equal((await handleLeaguePage(context("/clubs/story/athlete-share-demo/"))).status, 503);
assert.equal((await handleLeagueAPI(context("/api/public/club-league/v1"))).status, 503);
assert.equal((await handleLeagueAPI(context("/api/public/club-league/v1", { method: "POST" }))).status, 405);
assert.equal((await handleLeaguePage(context("/clubs/club/alga"))).headers.get("Location"), "/clubs/club/alga/");
console.log("League RU/EN SSR, API allowlist, personal noindex + revoke, fallback links, outage, escaping and no-store passed");
