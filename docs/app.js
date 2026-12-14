"use strict";
const search = document.querySelector("#search");
const filter = document.querySelector("#filter");
const category = document.querySelector("#category");
const results = document.querySelector("#results");
const count = document.querySelector("#count");
const loadMore = document.querySelector("#load-more");
const themeToggle = document.querySelector("#theme-toggle");

const PAGE_SIZE = 60;
let entries = [];
let filtered = [];
let shown = 0;

function categoryOf(slug) {
  if (/(chat|rag|llm|copilot|prompt|agent|assistant|bot|summar|writer)/.test(slug)) return "llm";
  if (/(data|financ|invoice|price|stock|csv|sql|metric|budget|crypto)/.test(slug)) return "data";
  if (/(sec|cyber|docker|git|devops|audit|test|schedule|sync|ops)/.test(slug)) return "ops";
  return "core";
}

function appendSlice() {
  const fragment = document.createDocumentFragment();
  const next = filtered.slice(shown, shown + PAGE_SIZE);
  for (const e of next) {
    const card = document.createElement("article");
    const heading = document.createElement("h2");
    const link = document.createElement("a");
    link.href = "https://github.com/RayeesYousufGenAi/awesome-ai-agents/tree/main/agents/" + encodeURIComponent(e.slug);
    link.textContent = e.name;
    heading.append(link);
    const status = document.createElement("p");
    status.textContent = e.source ? "Python source · runtime unverified" : "Documentation scaffold";
    card.append(heading, status);
    fragment.append(card);
  }
  results.append(fragment);
  shown += next.length;
  loadMore.hidden = shown >= filtered.length;
}

function render() {
  const q = search.value.trim().toLowerCase();
  const cat = category ? category.value : "all";
  filtered = entries.filter(e =>
    (e.name.toLowerCase().includes(q) || e.slug.includes(q)) &&
    (filter.value === "all" || e.source === (filter.value === "source")) &&
    (cat === "all" || categoryOf(e.slug) === cat)
  );
  count.textContent = filtered.length + " of " + entries.length + " entries";
  results.replaceChildren();
  shown = 0;
  appendSlice();
}

if (themeToggle) {
  themeToggle.addEventListener("click", () => {
    const light = document.documentElement.dataset.theme === "light";
    document.documentElement.dataset.theme = light ? "dark" : "light";
    themeToggle.textContent = light ? "Light mode" : "Dark mode";
  });
}

search.addEventListener("input", render);
filter.addEventListener("change", render);
if (category) category.addEventListener("change", render);
loadMore.addEventListener("click", appendSlice);

fetch("catalog.json")
  .then(r => { if (!r.ok) throw Error("Catalog unavailable"); return r.json(); })
  .then(data => { entries = data; render(); })
  .catch(() => { count.textContent = "Directory unavailable. Browse the GitHub repository instead."; });
