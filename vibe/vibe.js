// Vibe Coding Studio: chapter order, prev/next links, and visited tracking (localStorage only).
const CHAPTERS = [
  ["intro.html", "Agents & vibe coding"],
  ["tools.html", "Tools & interoperability"],
  ["skills.html", "Skills, memory & context"],
  ["security.html", "Security & evaluation"],
  ["production.html", "Spec-driven production"],
  ["capstone.html", "Capstone project"],
];
const KEY = "vibe-studio-visited";
const visited = new Set(JSON.parse(localStorage.getItem(KEY) || "[]"));
const page = location.pathname.split("/").pop() || "index.html";
const i = CHAPTERS.findIndex(([f]) => f === page);

if (i >= 0) {
  visited.add(page);
  localStorage.setItem(KEY, JSON.stringify([...visited]));
  const nav = document.getElementById("chapter-nav");
  if (nav) {
    const prev = CHAPTERS[i - 1], next = CHAPTERS[i + 1];
    nav.innerHTML =
      (prev ? `<a href="${prev[0]}"><small>← Chapter ${i - 1}</small>${prev[1]}</a>` : `<a href="index.html"><small>←</small>All chapters</a>`) +
      (next ? `<a class="next" href="${next[0]}"><small>Chapter ${i + 1} →</small>${next[1]}</a>` : `<a class="next" href="index.html#reading"><small>Done →</small>Reading list</a>`);
  }
}

document.querySelectorAll(".path a[href]").forEach((a) => {
  if (visited.has(a.getAttribute("href"))) a.classList.add("done");
});
