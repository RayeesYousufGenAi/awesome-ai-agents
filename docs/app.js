"use strict";
const search = document.querySelector("#search");
const filter = document.querySelector("#filter");
const results = document.querySelector("#results");
const count = document.querySelector("#count");
let entries = [];
function render() {
  const q = search.value.trim().toLowerCase();
  const matches = entries.filter(e => (e.name.toLowerCase().includes(q) || e.slug.includes(q)) && (filter.value === "all" || e.source === (filter.value === "source")));
  count.textContent = matches.length + " of " + entries.length + " entries";
  const fragment = document.createDocumentFragment();
  for (const e of matches) {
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
  results.replaceChildren(fragment);
}
search.addEventListener("input", render);
filter.addEventListener("change", render);
fetch("catalog.json").then(r => { if (!r.ok) throw Error("Catalog unavailable"); return r.json(); }).then(data => { entries = data; render(); }).catch(() => { count.textContent = "Directory unavailable. Browse the GitHub repository instead."; });
