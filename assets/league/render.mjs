const ORIGIN = "https://fizkult.ai";
const TELEGRAM = "https://t.me/fizkult_ai_bot?start=";
// Club registration tail; `_utm_<label>` lands raw in users.acquisition_source (backend parse_create:
// label is [A-Za-z0-9-]{1,24}, no underscores). The label marks arrivals from this showcase, per language.
const CREATE_TAIL = { ru: "league_create_utm_site-clubs", en: "league_create_utm_site-clubs-en" };
const SLUG = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const STORY_PERIOD_SLUG = /^([a-z0-9]+(?:-[a-z0-9]+)*)--(\d{4}-\d{2}-\d{2})$/;
const DATE_ONLY = /^\d{4}-\d{2}-\d{2}$/;

export const leagueText = {
  ru: {
    product: "Лига клубов", cities: "Города", clubs: "Клубы", trainers: "Тренеры", stories: "Истории",
    city: "Город", club: "Клуб", trainer: "Тренер", story: "История",
    cityIntro: "Города по числу активных участников Физкульта в зачёте.",
    clubIntro: "Клубы сравниваются по числу активных спортсменов. При равенстве выше клуб с большим числом зачётных тренировок за раунд.",
    trainerIntro: "Тренеры по активности спортсменов, которые дали согласие на связь с тренером.",
    storyIntro: "Клубы и города в цифрах за выбранный период.",
    rank: "Место", active: "Активные", eligible: "В зачёте", percent: "Доля активных", clubCount: "Клубы",
    current: "Текущий раунд", previous: "Прошлый раунд", open: "Текущий зачёт", closed: "Итог раунда",
    empty: "Данных для публикации за этот период пока нет.",
    noPublishedResult: "В этом раунде пока нет опубликованного результата.",
    emptyFiltered: "В этом городе пока нет опубликованных результатов в выбранном разделе.",
    noPeriod: "Период ещё формируется.",
    loading: "Загружаем результаты…", unavailable: "Результаты сейчас недоступны. Попробуйте обновить страницу.",
    retry: "Повторить", notFound: "Страница не найдена",
    missing: "Этот результат отсутствует за выбранный период или больше не публикуется.",
    leadership: "Показатели рассчитаны по синхронизированным тренировкам, которые вошли в зачёт Физкульта.",
    methodology: "Как считается рейтинг",
    about: "Учитываются публичные результаты участвующих клубов и тренеров. Числа отражают только данные Физкульта. Раунд длится четыре недели. В зачёт активности идут спортсмены, тренировавшиеся хотя бы в трёх из них. При нулевом результате место не присваивается. Результаты текущего раунда могут меняться.",
    join: "Вступить в клуб",
    share: "Поделиться", copy: "Скопировать ссылку", telegram: "Отправить в Telegram", copied: "Ссылка скопирована",
    copyPrompt: "Скопируйте ссылку", allCities: "Все города", cityStory: "Город за раунд", clubStory: "Ритм клуба",
    storyLabel: "История Физкульта", personalStory: "Четыре недели тренировок", weeksActive: "Недель с тренировками", weeksTotal: "Всего недель",
  },
  en: {
    product: "Club League", cities: "Cities", clubs: "Clubs", trainers: "Coaches", stories: "Stories",
    city: "City", club: "Club", trainer: "Coach", story: "Story",
    cityIntro: "Cities ranked by the number of active Fizkult participants in the standings.",
    clubIntro: "Clubs are ranked by the number of active athletes. When tied, the club with more qualifying workouts in the round ranks higher.",
    trainerIntro: "Coaches ranked by workout activity among athletes who granted them access.",
    storyIntro: "Club and city activity from the selected period.",
    rank: "Rank", active: "Active", eligible: "Eligible", percent: "Active share", clubCount: "Clubs",
    current: "Current round", previous: "Previous round", open: "Standings in progress", closed: "Round results",
    empty: "There are no published results for this period yet.",
    noPublishedResult: "There is no published result for this round yet.",
    emptyFiltered: "There are no published results for this city in the selected section yet.",
    noPeriod: "This period is still being set up.",
    loading: "Loading results…", unavailable: "Results are unavailable right now. Try refreshing the page.",
    retry: "Try again", notFound: "Page not found",
    missing: "This result is unavailable for the selected period or is no longer published.",
    leadership: "These figures are based on synced workouts counted in the Fizkult standings.",
    methodology: "How the rankings work",
    about: "Rankings include public results from participating clubs and coaches. Figures cover Fizkult data only. A round lasts four weeks. An athlete counts as active after training in at least three of those weeks. A result of zero has no rank. Current standings may change.",
    join: "Join the club",
    share: "Share", copy: "Copy link", telegram: "Send in Telegram", copied: "Link copied",
    copyPrompt: "Copy the link", allCities: "All cities", cityStory: "City this round", clubStory: "Club activity",
    storyLabel: "Fizkult story", personalStory: "Four weeks of workouts", weeksActive: "Weeks with workouts", weeksTotal: "Total weeks",
  },
};

export function text(lang) {
  return leagueText[lang === "en" ? "en" : "ru"];
}

export function escapeHTML(value) {
  return String(value ?? "").replace(/[&<>"']/g, (character) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[character]);
}

export function cleanSlug(value) {
  return typeof value === "string" && value.length <= 52 && SLUG.test(value) ? value : "";
}

function cleanStorySlug(value) {
  if (typeof value !== "string") return "";
  const dated = STORY_PERIOD_SLUG.exec(value);
  return dated && dated[1].length <= 75 ? value : cleanSlug(value);
}

export function storyPeriod(entity, slug) {
  return entity === "story" ? STORY_PERIOD_SLUG.exec(cleanStorySlug(slug))?.[2] ?? "" : "";
}

export function apiPeriodFrom(value) {
  return typeof value === "string" && DATE_ONLY.test(value) ? value : periodFrom(value);
}

export function periodFrom(value) {
  return value === "previous" ? "previous" : "current";
}

export function leaguePath(lang) {
  return lang === "en" ? "/en/clubs/" : "/clubs/";
}

export function pagePath(lang, entity, slug = "", period = "current") {
  const base = leaguePath(lang);
  const cleaned = entity === "story" ? cleanStorySlug(slug) : cleanSlug(slug);
  const path = entity && cleaned ? `${base}${entity}/${cleaned}/` : base;
  const standalone = personalStorySlug(entity, slug) || storyPeriod(entity, slug);
  return period === "previous" && !standalone ? `${path}?period=previous` : path;
}

export function personalStorySlug(entity, slug) {
  return entity === "story" && slug?.startsWith("athlete-") ? cleanSlug(slug) : "";
}

export function readPage(url) {
  const lang = url.pathname.startsWith("/en/") ? "en" : "ru";
  const parts = url.pathname.slice(leaguePath(lang).length).split("/").filter(Boolean);
  const entity = parts.length === 2 && ["city", "club", "trainer", "story"].includes(parts[0])
    ? parts[0] : "";
  return {
    lang,
    entity,
    slug: entity === "story" ? cleanStorySlug(parts[1]) : entity ? cleanSlug(parts[1]) : "",
    period: periodFrom(url.searchParams.get("period")),
    citySlug: cleanSlug(url.searchParams.get("city")),
  };
}

function joinUrl(club, fromStory = false) {
  const slug = cleanSlug(club?.slug);
  if (!slug) return "";
  if (fromStory) return TELEGRAM + `league_story_${slug}`;
  if (typeof club.join_url === "string") {
    try {
      const parsed = new URL(club.join_url);
      if (parsed.protocol === "https:" && parsed.hostname === "t.me" &&
          parsed.pathname.toLowerCase() === "/fizkult_ai_bot" && !parsed.username &&
          !parsed.password && !parsed.port && !parsed.hash) {
        return parsed.href;
      }
    } catch {
      // A missing or malformed public join URL keeps the bot's standard route.
    }
  }
  return TELEGRAM + `league_join_${slug}`;
}

function list(value, fields, clean = cleanSlug) {
  return value.filter((item) => clean(item?.slug)).map((item) => Object.fromEntries(
    fields.map((field) => [field, ["string", "number"].includes(typeof item[field]) ? item[field] : null]),
  ));
}

// The invitation arrives ready-made (locale-resolved) from the backend; only its shape is checked here.
function enrollmentFrom(value) {
  const ok = (field) => typeof value?.[field] === "string" && value[field].trim() !== "";
  if (!(value && typeof value === "object" && ok("title") && ok("text"))) return null;
  return ok("action")
    ? { title: value.title, text: value.text, action: value.action }
    : { title: value.title, text: value.text };
}

export function normalizeLeague(data) {
  if (!data || !["cities", "clubs", "trainers", "stories"].every((key) => Array.isArray(data[key]))) {
    throw new TypeError("Invalid league response");
  }
  return {
    round: data.round ? {
      starts_at: typeof data.round.starts_at === "string" ? data.round.starts_at : null,
      ends_at: typeof data.round.ends_at === "string" ? data.round.ends_at : null,
      status: data.round.status === "closed" ? "closed" : "current",
    } : null,
    enrollment: enrollmentFrom(data.enrollment),
    cities: list(data.cities, ["slug", "name", "active", "clubs", "rank"]),
    clubs: list(data.clubs, ["slug", "name", "city_slug", "active", "eligible", "percent", "rank", "join_url"]),
    trainers: list(data.trainers, ["slug", "name", "club_slug", "active", "eligible", "rank"]),
    stories: list(data.stories, ["slug", "kind", "club_slug", "city_slug", "active", "eligible"], cleanStorySlug),
  };
}

function find(items, slug) {
  return items.find((item) => item.slug === slug);
}

function integer(value) {
  return typeof value === "number" && Number.isInteger(value) && value >= 0;
}

function number(value, lang) {
  return integer(value) ? Intl.NumberFormat(lang).format(value) : "—";
}

function percent(value, lang) {
  return typeof value === "number" && value >= 0 && value <= 100
    ? Intl.NumberFormat(lang, { maximumFractionDigits: 1, style: "percent" }).format(value / 100)
    : "—";
}

function shortDate(value, lang) {
  const date = new Date(typeof value === "string" ? value : "");
  return Number.isFinite(date.getTime())
    ? new Intl.DateTimeFormat(lang, { day: "numeric", month: "long", timeZone: "UTC" }).format(date)
    : "";
}

function roundText(round, lang) {
  const words = text(lang);
  const start = shortDate(round?.starts_at, lang);
  const end = shortDate(round?.ends_at, lang);
  const dates = start && end ? `${start} — ${end}` : words.noPeriod;
  const status = round?.status === "closed" ? words.closed : words.open;
  return start && end ? `${status} · ${dates}` : dates;
}

function section(sectionId, title, description, content) {
  return `<section class="league-block" id="${sectionId}" aria-labelledby="${sectionId}-title">
    <div class="section-heading"><h2 id="${sectionId}-title">${title}</h2><p>${description}</p></div>
    ${content}
  </section>`;
}

function action(label, href, quiet = false) {
  return href ? `<a class="button${quiet ? " button-quiet" : ""}" href="${escapeHTML(href)}">${label}</a>` : "";
}

function entityLink(page, entity, item, label) {
  if (!item || !item.name) return "";
  return `<a href="${pagePath(page.lang, entity, item.slug, page.period)}">${escapeHTML(label ?? item.name)}</a>`;
}

function cells(row, page, headers) {
  return headers.map(([field]) => {
    const className = field === "rank" && row.item.rank === 1 ? "num rank-first" : "num";
    if (field === "name") return `<th scope="row">${row.name}${row.meta ?? ""}</th>`;
    const value = field === "percent" ? percent(row.item[field], page.lang) : number(row.item[field], page.lang);
    return `<td class="${className}">${value}</td>`;
  }).join("");
}

function table(rows, headers, page, empty, label) {
  if (!rows.length) return `<p class="notice">${empty}</p>`;
  const items = [...rows].sort((left, right) =>
    (left.item.rank ?? Infinity) - (right.item.rank ?? Infinity) ||
    String(left.item.name ?? "").localeCompare(String(right.item.name ?? ""), page.lang));
  return `<div class="table-wrap"><table class="ranks" aria-label="${label}"><thead><tr>
    ${headers.map(([key, heading]) => `<th scope="col"${key === "name" ? "" : ' class="num"'}>${heading}</th>`).join("")}
    </tr></thead><tbody>${items.map((row) => `<tr>${cells(row, page, headers)}</tr>`).join("")}</tbody></table></div>`;
}

function columnHeaders(entity, words) {
  const name = [ "name", words[entity] ];
  const rank = [ "rank", words.rank ];
  const active = [ "active", words.active ];
  const eligible = [ "eligible", words.eligible ];
  if (entity === "city") return [rank, name, active, ["clubs", words.clubCount]];
  if (entity === "club") return [rank, name, active, eligible, ["percent", words.percent]];
  return [rank, name, active, eligible];
}

function tableFor(type, items, data, page, empty) {
  const words = text(page.lang);
  const rows = items.map((item) => {
    const parent = type === "club" ? find(data.cities, item.city_slug) :
      type === "trainer" ? find(data.clubs, item.club_slug) : null;
    return {
      item,
      name: entityLink(page, type, item),
      meta: parent?.name ? `<span class="cell-meta">${escapeHTML(parent.name)}</span>` : "",
    };
  });
  return table(rows, columnHeaders(type, words), page, empty, words[type + "s"]);
}

function storyInfo(item, data, lang) {
  const words = text(lang);
  const club = item.club_slug ? find(data.clubs, item.club_slug) : null;
  const city = item.city_slug ? find(data.cities, item.city_slug) : null;
  const kind = item.kind === "club_activity" ? words.clubStory :
    item.kind === "city_activity" ? words.cityStory : item.kind === "athlete_activity" ? words.personalStory : words.storyLabel;
  const subject = club?.name ?? city?.name ?? "";
  return { kind, subject, club, city, title: subject ? `${kind} · ${subject}` : kind };
}

function storyText(item, words, lang) {
  const count = number(item.active, lang);
  const label = item.kind === "athlete_activity" ? words.weeksActive : words.active;
  return integer(item.eligible)
    ? `${label} · ${count} / ${number(item.eligible, lang)}`
    : `${label} · ${count}`;
}

function storyCards(items, data, page, empty) {
  const words = text(page.lang);
  if (!items.length) return `<p class="notice">${empty}</p>`;
  return `<div class="card-grid">${items.map((item) => {
    const story = storyInfo(item, data, page.lang);
    return `<article class="story-card"><span class="story-kind">${story.kind}</span>
      <h3><a href="${pagePath(page.lang, "story", item.slug, page.period)}">${escapeHTML(story.subject || story.title)}</a></h3>
      <p>${escapeHTML(storyText(item, words, page.lang))}</p></article>`;
  }).join("")}</div>`;
}

export function renderDirectory(data, page) {
  const words = text(page.lang);
  const filter = Boolean(page.citySlug);
  const cityClubs = filter ? data.clubs.filter((item) => item.city_slug === page.citySlug) : data.clubs;
  const clubSlugs = new Set(cityClubs.map((club) => club.slug));
  const trainers = filter ? data.trainers.filter((item) => clubSlugs.has(item.club_slug)) : data.trainers;
  const stories = filter ? data.stories.filter((item) =>
    item.city_slug === page.citySlug || clubSlugs.has(item.club_slug)) : data.stories;
  const empty = filter ? words.emptyFiltered : words.empty;
  const invite = data.enrollment ? `<aside class="notice" id="enrollment" aria-labelledby="enrollment-title">
      <h2 id="enrollment-title">${escapeHTML(data.enrollment.title)}</h2><p>${escapeHTML(data.enrollment.text)}</p>
      ${action(escapeHTML(data.enrollment.action ?? ""), data.enrollment.action ? TELEGRAM + CREATE_TAIL[page.lang] : "")}
    </aside>` : "";
  return `<p class="period-note">${escapeHTML(roundText(data.round, page.lang))}</p>
    ${invite}
    ${section("cities", words.cities, words.cityIntro, tableFor("city", data.cities, data, page, words.empty))}
    ${section("clubs", words.clubs, words.clubIntro, tableFor("club", cityClubs, data, page, empty))}
    ${section("trainers", words.trainers, words.trainerIntro, tableFor("trainer", trainers, data, page, empty))}
    ${section("stories", words.stories, words.storyIntro, storyCards(stories, data, page, empty))}
    <section class="league-block" id="methodology" aria-labelledby="methodology-title">
      <div class="section-heading"><h2 id="methodology-title">${words.methodology}</h2><p>${words.about}</p></div>
    </section>`;
}

function entityItem(data, page) {
  switch (page.entity) {
    case "city": return find(data.cities, page.slug);
    case "club": return find(data.clubs, page.slug);
    case "trainer": return find(data.trainers, page.slug);
    case "story": return find(data.stories, page.slug);
    default: return null;
  }
}

export function entityMetadata(data, page) {
  const words = text(page.lang);
  const item = entityItem(data, page);
  if (!item) return { found: false, title: words.notFound, description: words.missing };
  if (page.entity === "story") {
    const story = storyInfo(item, data, page.lang);
    return { found: true, title: story.title, description: storyText(item, words, page.lang) };
  }
  const label = words[page.entity];
  return {
    found: true,
    title: item.name ?? label,
    description: integer(item.active)
      ? `${label} · ${words.active} · ${number(item.active, page.lang)}. ${words.leadership}`
      : words.noPublishedResult,
  };
}

function stats(item, page) {
  const words = text(page.lang);
  const personal = item.kind === "athlete_activity";
  const fields = [["rank", words.rank], ["active", personal ? words.weeksActive : words.active],
    ["eligible", personal ? words.weeksTotal : words.eligible],
    ["percent", words.percent], ["clubs", words.clubCount]];
  const visible = fields.filter(([field]) => typeof item[field] === "number");
  if (!visible.length) return "";
  return `<dl class="stats">${visible
    .map(([field, label]) => `<div><dt>${label}</dt><dd>${field === "percent" ?
      percent(item[field], page.lang) : number(item[field], page.lang)}</dd></div>`).join("")}</dl>`;
}

function shareControls(page, title) {
  const words = text(page.lang);
  const url = ORIGIN + pagePath(page.lang, page.entity, page.slug, page.period);
  const telegram = `https://t.me/share/url?url=${encodeURIComponent(url)}&text=${encodeURIComponent(title)}`;
  return `<div class="share-panel">
    <button type="button" class="button button-quiet" data-share data-share-title="${escapeHTML(title)}" data-share-url="${escapeHTML(url)}" hidden>${words.share}</button>
    <button type="button" class="button button-quiet" data-copy data-share-url="${escapeHTML(url)}" hidden>${words.copy}</button>
    ${action(words.telegram, telegram, true)}
    <span class="share-status" role="status"></span>
  </div>`;
}

function periodLinks(page, words) {
  return `<nav class="entity-periods" aria-label="${page.lang === "en" ? "Select period" : "Выбор периода"}">
    <a href="${pagePath(page.lang, page.entity, page.slug, "current")}"${page.period === "current" ? ' aria-current="true"' : ""}>${words.current}</a>
    <a href="${pagePath(page.lang, page.entity, page.slug, "previous")}"${page.period === "previous" ? ' aria-current="true"' : ""}>${words.previous}</a>
  </nav>`;
}

export function renderEntity(data, page) {
  const words = text(page.lang);
  const item = entityItem(data, page);
  const personal = Boolean(personalStorySlug(page.entity, page.slug));
  const standalone = personal || Boolean(storyPeriod(page.entity, page.slug));
  const meta = entityMetadata(data, page);
  const back = `<p class="breadcrumb"><a href="${pagePath(page.lang, null, "", page.period)}">${words.product}</a></p>`;
  if (!meta.found) {
    return `<article class="entity">${back}<h1>${words.notFound}</h1><p class="intro">${words.missing}</p>
      ${standalone ? "" : periodLinks(page, words)}</article>`;
  }

  const story = page.entity === "story" ? storyInfo(item, data, page.lang) : null;
  const club = page.entity === "club" ? item : page.entity === "trainer"
    ? find(data.clubs, item.club_slug) : story?.club;
  const city = page.entity === "city" ? item : find(data.cities, club?.city_slug) ?? story?.city;
  const linkToCity = page.entity !== "city" && entityLink(page, "city", city);
  const linkToClub = page.entity !== "club" && entityLink(page, "club", club);
  const related = [linkToCity, linkToClub].filter(Boolean).join(" · ");
  const details = page.entity === "city"
    ? section("clubs", words.clubs, words.clubIntro, tableFor("club",
      data.clubs.filter((candidate) => candidate.city_slug === page.slug), data, page, words.empty))
    : page.entity === "club"
      ? section("trainers", words.trainers, words.trainerIntro, tableFor("trainer",
        data.trainers.filter((candidate) => candidate.club_slug === page.slug), data, page, words.empty))
      : "";
  return `<article class="entity">
    ${back}
    ${story?.subject || !story ? `<span class="story-kind">${story?.kind ?? words[page.entity]}</span>` : ""}
    <h1>${escapeHTML(story?.subject || meta.title)}</h1>
    ${related ? `<p class="intro">${related}</p>` : ""}
    <p class="period-note">${escapeHTML(roundText(data.round, page.lang))}</p>
    <p class="intro">${integer(item.active) ? words.leadership : words.noPublishedResult}</p>
    ${stats(item, page)}
    ${!standalone ? periodLinks(page, words) : ""}
    ${club ? `<div class="actions">${action(words.join, joinUrl(club, page.entity === "story"))}</div>` : ""}
    ${shareControls(page, meta.title)}
    ${details}
  </article>`;
}
