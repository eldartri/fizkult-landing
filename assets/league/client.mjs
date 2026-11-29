import {
  createUrl, escapeHTML, leaguePath, normalizeLeague, pagePath, readPage,
  renderDirectory, text,
} from "./render.mjs";

const page = readPage(new URL(location.href));
const words = text(page.lang);
const content = document.querySelector("#league-content");
const filters = document.querySelector(".league-filters");
const langLink = document.querySelector(".lang");
const otherLang = page.lang === "en" ? "ru" : "en";
let data = null;
let pending;

function configureJoinButtons() {
  document.querySelectorAll("[data-create]").forEach((button) => {
    button.href = createUrl(page.citySlug || document.body.dataset.city);
  });
}

function setViewURL() {
  const url = new URL(location.href);
  const otherUrl = new URL(leaguePath(otherLang), url.origin);
  for (const target of [url, otherUrl]) {
    if (page.period === "previous") target.searchParams.set("period", "previous");
    else target.searchParams.delete("period");
    if (page.citySlug) target.searchParams.set("city", page.citySlug);
    else target.searchParams.delete("city");
  }
  history.replaceState(null, "", url);
  langLink.href = otherUrl.pathname + otherUrl.search + url.hash;
}

function showDirectory(syncURL = false) {
  const city = filters.elements.city;
  const visibleCities = data.cities.filter((item) => item.name);
  if (!visibleCities.some((item) => item.slug === page.citySlug)) page.citySlug = "";
  const options = visibleCities.map((item) => new Option(item.name, item.slug));
  city.replaceChildren(new Option(words.allCities, ""), ...options);
  city.value = page.citySlug;
  if (syncURL) setViewURL();
  filters.hidden = false;
  content.dataset.state = "ready";
  content.innerHTML = renderDirectory(data, page);
  content.removeAttribute("aria-busy");
  configureJoinButtons();
}

async function loadDirectory() {
  pending?.abort();
  const request = new AbortController();
  pending = request;
  const api = new URL("/api/public/club-league/v1", location.origin);
  api.searchParams.set("lang", page.lang);
  api.searchParams.set("period", page.period);
  filters.elements.city.disabled = true;
  content.dataset.state = "loading";
  content.setAttribute("aria-busy", "true");
  content.innerHTML = `<p class="notice" role="status">${words.loading}</p>`;
  try {
    const response = await fetch(api, { signal: request.signal, headers: { Accept: "application/json" } });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const result = normalizeLeague(await response.json());
    if (pending !== request) return;
    data = result;
    showDirectory(true);
    const anchor = document.getElementById(location.hash.slice(1));
    if (anchor) anchor.scrollIntoView();
  } catch {
    if (pending !== request || request.signal.aborted) return;
    data = null;
    filters.hidden = false;
    content.removeAttribute("aria-busy");
    content.dataset.state = "error";
    content.innerHTML = `<div class="notice"><p role="status">${words.unavailable}</p>
      <button class="button button-quiet" type="button" data-retry>${words.retry}</button></div>`;
  } finally {
    if (pending === request) filters.elements.city.disabled = false;
  }
}

function startDirectory() {
  filters.elements.period.value = page.period;
  const bootstrap = document.querySelector("#league-bootstrap");
  if (bootstrap) {
    try {
      data = normalizeLeague(JSON.parse(bootstrap.textContent));
      showDirectory(true);
    } catch {
      void loadDirectory();
    }
  } else {
    void loadDirectory();
  }
  filters.addEventListener("submit", (event) => event.preventDefault());
  filters.addEventListener("change", (event) => {
    if (event.target === filters.elements.period) {
      page.period = filters.elements.period.value;
      setViewURL();
      void loadDirectory();
    } else if (event.target === filters.elements.city && data) {
      page.citySlug = filters.elements.city.value;
      showDirectory(true);
    }
  });
  content.addEventListener("click", (event) => {
    if (event.target.closest("[data-retry]")) void loadDirectory();
  });
}

function startShare() {
  if (typeof navigator.share === "function") {
    content.querySelectorAll("[data-share]").forEach((button) => { button.hidden = false; });
  }
  if (navigator.clipboard) {
    content.querySelectorAll("[data-copy]").forEach((button) => { button.hidden = false; });
  }
  content.addEventListener("click", async (event) => {
    const button = event.target.closest("[data-share], [data-copy]");
    if (!button) return;
    const status = button.closest(".share-panel").querySelector(".share-status");
    const url = button.dataset.shareUrl;
    try {
      if (button.hasAttribute("data-share")) {
        await navigator.share({ title: button.dataset.shareTitle, url });
      } else {
        await navigator.clipboard.writeText(url);
        status.textContent = words.copied;
      }
    } catch (error) {
      if (error.name !== "AbortError") status.textContent = `${words.copyPrompt}: ${url}`;
    }
  });
}

if (page.entity) {
  if (content.dataset.state === "loading") {
    // Give a statically hosted fallback a useful message if the route is misconfigured.
    content.innerHTML = `<p class="notice">${words.unavailable}
      <a href="${escapeHTML(pagePath(page.lang, null, "", page.period))}">${words.product}</a></p>`;
  }
  startShare();
  configureJoinButtons();
} else {
  startDirectory();
}

window.addEventListener("pageshow", (event) => {
  if (event.persisted) location.reload();
});
