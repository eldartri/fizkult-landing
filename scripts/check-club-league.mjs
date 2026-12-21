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
    { slug: "moscow", name: "Москва", active: null, clubs: 1, rank: null },
  ],
  clubs: [
    { slug: "alga", name: "ALGA < & Team", city_slug: "kazan", active: 8, eligible: 12, percent: 66.7, rank: 1, join_url: null, owner_id: hiddenMarker },
    { slug: "neva", name: "Neva", city_slug: "moscow", active: null, eligible: null, percent: null, rank: null, join_url: "javascript:alert(1)" },
    { slug: "new-club", name: "New Club", city_slug: "kazan", active: null, eligible: null, percent: null, rank: null, join_url: null },
    { slug: "quiet-club", name: "Quiet Club", city_slug: "kazan", active: 0, eligible: 3, percent: 0, rank: null, join_url: null },
  ],
  trainers: [{ slug: "trainer-one", name: "Vera", club_slug: "neva", active: null, eligible: null, rank: null }],
  stories: [
    { slug: "alga--2026-11-23", kind: "club_activity", club_slug: "alga", city_slug: "kazan", active: 8, eligible: 12 },
    { slug: "athlete-share-demo", kind: "athlete_activity", club_slug: "alga", city_slug: "kazan", active: 3, eligible: 4, private_values: hiddenMarker },
  ],
};
const calls = [];
let revoked = false;
let outage = false;
let enrollment; // undefined: key absent; otherwise function(lang) -> value
let redirect = false;
globalThis.fetch = async (url, options) => {
  if (options.redirect === "error") throw new TypeError("Unsupported redirect mode");
  assert.equal(options.redirect, "manual");
  assert.equal(url.origin, "https://league-fixture.invalid");
  assert.equal(url.pathname, "/api/public/club-league/v1");
  assert.equal(options.headers.Accept, "application/json");
  calls.push(url);
  if (redirect) return new Response(null, {
    status: 302, headers: { Location: "https://redirect-fixture.invalid/" },
  });
  if (outage) return new Response("error", { status: 500 });
  if (url.searchParams.has("story")) {
    if (revoked || url.searchParams.get("story") !== "athlete-share-demo") return new Response(null, { status: 404 });
  }
  if (enrollment === undefined) return Response.json(sample);
  return Response.json({ ...sample, enrollment: enrollment(url.searchParams.get("lang")) });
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

function resultCells(html, path) {
  const row = [...html.matchAll(/<tr>(.*?)<\/tr>/gs)].find((match) => match[1].includes(path));
  assert.ok(row, path);
  assert.doesNotMatch(row[1], /rank-first/);
  return [...row[1].matchAll(/<td[^>]*>(.*?)<\/td>/gs)].map((match) => match[1]);
}

for (const [prefix, lang, zeroShare, noResult] of [
  ["", "ru", /^0\s+%$/, "В этом раунде пока нет опубликованного результата."],
  ["/en", "en", /^0%$/, "There is no published result for this round yet."],
]) {
  const base = prefix + "/clubs/";
  response = await handleLeaguePage(context(base));
  body = await response.text();
  assert.equal(response.status, 200);
  assert.doesNotMatch(body, /league_create|data-create/);
  // Блок под рейтингом объясняет, КАК открыть клуб. До 21.12.2026 он говорил
  // «Подключение новых клубов ещё не открыто», пока живой API уже отдавал
  // `enrollment` с кнопкой набора: страница в один экран утверждала и то, и
  // обратное. Сторож держит заголовок, чтобы объяснение не пропало молча.
  assert.match(body, lang === "ru" ? /Как открыть клуб/ : /How to open a club/);
  assert.match(body, lang === "ru" ? /числу активных спортсменов.*?числом зачётных тренировок/ :
    /number of active athletes.*?more qualifying workouts/);
  assert.deepEqual(resultCells(body, base + "city/moscow/"), ["—", "—", "1"]);
  assert.deepEqual(resultCells(body, base + "club/neva/"), ["—", "—", "—", "—"]);
  assert.deepEqual(resultCells(body, base + "club/new-club/"), ["—", "—", "—", "—"]);
  assert.deepEqual(resultCells(body, base + "trainer/trainer-one/"), ["—", "—", "—"]);
  const quiet = resultCells(body, base + "club/quiet-club/");
  assert.deepEqual(quiet.slice(0, 3), ["—", "0", "3"]);
  assert.match(quiet[3], zeroShare);

  const feed = await handleLeagueAPI(context("/api/public/club-league/v1?lang=" + lang));
  const results = await feed.json();
  const neva = results.clubs.find(({ slug }) => slug === "neva");
  assert.deepEqual([neva.active, neva.eligible, neva.percent, neva.rank], [null, null, null, null]);

  for (const path of ["club/neva/", "trainer/trainer-one/", "city/moscow/"]) {
    response = await handleLeaguePage(context(base + path));
    body = await response.text();
    assert.equal(response.status, 200);
    assert.doesNotMatch(body, /league_create|data-create/);
    assert.ok(body.includes(`<meta property="og:description" content="${noResult}">`));
    assert.ok(body.includes(`<p class="intro">${noResult}</p>`));
    assert.doesNotMatch(body, /<dl class="stats"><\/dl>|<dt>(Активные|Active|Доля активных|Active share|Место|Rank)<\/dt>/);
  }
  response = await handleLeaguePage(context(base + "club/quiet-club/"));
  body = await response.text();
  assert.match(body, /og:description"[^>]+(?:Активные|Active) · 0\./);
  assert.match(body, /<dl class="stats">/);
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

// Enrollment invitation: passed through from upstream in the requested language, shape-checked, escaped.
const invite = (lang) => lang === "en"
  ? { title: "Season open <b>", text: "Add the bot to your club group & it will appear.", action: "Add the bot <i>", junk: hiddenMarker }
  : { title: "Сезон открыт", text: "Добавьте бота в группу клуба.", action: "Добавить бота в клуб", junk: hiddenMarker };
enrollment = invite;
response = await handleLeaguePage(context("/clubs/"));
body = await response.text();
assert.match(body, /id="enrollment"[\s\S]*Сезон открыт[\s\S]*Добавьте бота в группу клуба\./);
assert.ok(body.indexOf('id="enrollment"') < body.indexOf('id="cities"'), "invitation precedes the sections");
assert.doesNotMatch(body, new RegExp(hiddenMarker));
// The invitation ends in an action leading to the bot with the club-registration tail and the site label.
assert.match(body, /id="enrollment"[\s\S]*<a class="button" href="https:\/\/t\.me\/fizkult_ai_bot\?start=league_create_utm_site-clubs">Добавить бота в клуб<\/a>[\s\S]*<\/aside>/);
assert.ok(body.indexOf("league_create_utm_site-clubs") < body.indexOf('id="cities"'));
const tail = /start=(league_create_utm_[^"]+)"/.exec(body)[1];
assert.match(tail, /^league_create_utm_[A-Za-z0-9-]{1,24}$/, "tail must parse on the backend");
response = await handleLeaguePage(context("/en/clubs/"));
body = await response.text();
assert.equal(calls.at(-1).searchParams.get("lang"), "en");
assert.match(body, /Season open &lt;b&gt;/);
assert.match(body, /club group &amp; it will appear/);
assert.doesNotMatch(body, /Сезон открыт/);
assert.match(body, /href="https:\/\/t\.me\/fizkult_ai_bot\?start=league_create_utm_site-clubs-en">Add the bot &lt;i&gt;<\/a>/);
assert.match(body.match(/start=(league_create_utm_[^"]+)"/)[1], /^league_create_utm_[A-Za-z0-9-]{1,24}$/);
const api = await (await handleLeagueAPI(context("/api/public/club-league/v1?lang=en"))).json();
assert.deepEqual(Object.keys(api.enrollment), ["title", "text", "action"]);
for (const bad of [null, "x", [], { title: "t" }, { title: 1, text: "t" }, { title: "t", text: "  " }]) {
  enrollment = () => bad;
  body = await (await handleLeaguePage(context("/clubs/"))).text();
  assert.doesNotMatch(body, /id="enrollment"|class="notice"|league_create/, JSON.stringify(bad));
  assert.equal((await (await handleLeagueAPI(context("/api/public/club-league/v1"))).json()).enrollment, null);
}
// Invalid action: the invitation text stays, the link does not appear (no half-built button).
for (const badAction of [1, "  ", null, {}]) {
  enrollment = () => ({ title: "Сезон открыт", text: "Добавьте бота.", action: badAction });
  body = await (await handleLeaguePage(context("/clubs/"))).text();
  assert.match(body, /id="enrollment"/);
  assert.doesNotMatch(body, /league_create|class="button"[^>]*t\.me/, JSON.stringify(badAction));
  assert.deepEqual(Object.keys((await (await handleLeagueAPI(context("/api/public/club-league/v1"))).json()).enrollment), ["title", "text"]);
}
enrollment = undefined;
body = await (await handleLeaguePage(context("/clubs/"))).text();
assert.doesNotMatch(body, /id="enrollment"|league_create/);

redirect = true;
const callsBeforeRedirect = calls.length;
response = await handleLeagueAPI(context("/api/public/club-league/v1"));
assert.equal(response.status, 503);
assert.equal(response.headers.get("Location"), null);
assert.equal(calls.length, callsBeforeRedirect + 1);
redirect = false;

outage = true;
response = await handleLeaguePage(context("/clubs/"));
assert.equal(response.status, 200);
assert.match(await response.text(), /Загружаем результаты/);
assert.equal((await handleLeaguePage(context("/clubs/story/athlete-share-demo/"))).status, 503);
assert.equal((await handleLeagueAPI(context("/api/public/club-league/v1"))).status, 503);
assert.equal((await handleLeagueAPI(context("/api/public/club-league/v1", { method: "POST" }))).status, 405);
assert.equal((await handleLeaguePage(context("/clubs/club/alga"))).headers.get("Location"), "/clubs/club/alga/");
console.log("League RU/EN SSR, API allowlist, personal noindex + revoke, fallback links, outage, escaping and no-store passed");
