// JVM Kitchen: chapter order, prev/next links, and visited tracking (localStorage only).
const CHAPTERS = [
  ["kubectl.html", "kubectl for JVM pods"],
  ["threads.html", "Java threads"],
  ["thread-dumps.html", "Thread dumps & jstack"],
  ["cpu.html", "CPU"],
  ["heap-dumps.html", "Heap & heap dumps"],
  ["gc.html", "Garbage collection"],
  ["jfr.html", "Java Flight Recorder"],
  ["file-descriptors.html", "File descriptors"],
  ["jetty.html", "Jetty"],
  ["connection-pool.html", "Connection pools"],
  ["timeouts.html", "Timeouts & retries"],
  ["native-memory.html", "Native memory & NMT"],
  ["profiling.html", "Profiling with async-profiler"],
  ["use-method.html", "The USE method"],
  ["perf.html", "perf & flame graphs"],
  ["ebpf.html", "eBPF & BCC tools"],
  ["jit.html", "The JIT compiler"],
  ["benchmarking.html", "Benchmarking with JMH"],
  ["load-testing.html", "Load testing & percentiles"],
  ["code-costs.html", "What everyday code costs"],
];
const KEY = "jvm-kitchen-visited";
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
      (next ? `<a class="next" href="${next[0]}"><small>Chapter ${i + 1} →</small>${next[1]}</a>` : `<a class="next" href="incidents.html"><small>Done →</small>Try the incidents</a>`);
  }
}

document.querySelectorAll(".path a[href]").forEach((a) => {
  if (visited.has(a.getAttribute("href"))) a.classList.add("done");
});

// Incidents: <div class="choices" data-answer="2"><button>…</button>…</div><p class="verdict" hidden>…</p>
document.querySelectorAll(".choices").forEach((box) => {
  const answer = Number(box.dataset.answer);
  const verdict = box.nextElementSibling;
  box.querySelectorAll("button").forEach((b, n) => b.addEventListener("click", () => {
    b.classList.add(n === answer ? "right" : "wrong");
    if (n === answer && verdict) verdict.hidden = false;
  }));
});

// Page-turn direction: going to an earlier chapter (or the hub) turns the page back.
window.addEventListener("pagereveal", (e) => {
  if (!e.viewTransition || !document.referrer) return;
  const order = (url) => {
    const f = new URL(url).pathname.split("/").pop() || "index.html";
    return f === "incidents.html" ? CHAPTERS.length : CHAPTERS.findIndex(([c]) => c === f);
  };
  if (order(location.href) < order(document.referrer)) e.viewTransition.types.add("back");
});
