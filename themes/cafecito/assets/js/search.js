const form = document.querySelector("#site-search");
const query = document.querySelector("#search-query");
const results = document.querySelector("#search-results");
const status = document.querySelector("#search-status");
const base = new URL(form.dataset.base, location.origin);
let pagefindPromise;
let request = 0;

function getPagefind() {
  if (!pagefindPromise) {
    pagefindPromise = import(form.dataset.bundle).then(async (pagefind) => {
      await pagefind.options({ baseUrl: base.pathname });
      return pagefind;
    }).catch((error) => { pagefindPromise = undefined; throw error; });
  }
  return pagefindPromise;
}

function addResult(data) {
  const url = new URL(data.url, location.origin);
  if (url.origin !== location.origin || !url.pathname.startsWith(base.pathname)) return;
  const li = document.createElement("li");
  const title = document.createElement("h2");
  const link = document.createElement("a");
  link.href = url.href;
  link.textContent = data.meta.title || "Read more";
  title.append(link);
  const snippet = document.createElement("p");
  // The search index emits markup for highlights. Only render its text.
  snippet.textContent = new DOMParser().parseFromString(data.excerpt, "text/html").body.textContent;
  li.append(title, snippet);
  results.append(li);
}

async function search(term) {
  const token = ++request;
  results.replaceChildren();
  if (!term) { status.textContent = ""; return; }
  status.textContent = "Searching…";
  try {
    const pagefind = await getPagefind();
    const response = await pagefind.search(term);
    const matches = await Promise.all(response.results.slice(0, 25).map((item) => item.data()));
    if (token !== request) return;
    matches.forEach(addResult);
    const count = response.results.length;
    status.textContent = count === 0 ? "No results. Try a different search." :
      count > 25 ? `Showing 25 of ${count} results.` : `${count} result${count === 1 ? "" : "s"}.`;
  } catch {
    if (token === request) status.textContent = "Search is currently unavailable. Browse the blog or projects below.";
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const term = query.value.trim();
  const url = new URL(location.href);
  if (term) url.searchParams.set("q", term); else url.searchParams.delete("q");
  history.replaceState(null, "", url);
  search(term);
});
const initial = new URL(location.href).searchParams.get("q");
if (initial) { query.value = initial.slice(0, 150); search(query.value.trim()); }
