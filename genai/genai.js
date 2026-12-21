// GenAI Lab: chapter order, prev/next links, and visited tracking (localStorage only).
const CHAPTERS = [
  ["foundations.html", "Foundation models & prompting"],
  ["embeddings.html", "Embeddings & vector stores"],
  ["agents.html", "Generative AI agents"],
  ["domain.html", "Domain-specific LLMs"],
  ["mlops.html", "MLOps for generative AI"],
  ["capstone.html", "Capstone project"],
];
const KEY = "genai-lab-visited";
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
