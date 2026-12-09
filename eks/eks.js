// EKS Food Court: chapter order, prev/next links, and visited tracking (localStorage only).
const CHAPTERS = [
  ["kubectl.html", "kubectl & cluster access"],
  ["pods.html", "Pod lifecycle"],
  ["scheduling.html", "Scheduling"],
  ["probes.html", "Probes & rollouts"],
  ["resources.html", "Requests, limits & QoS"],
  ["hpa.html", "Pod autoscaling"],
  ["nodes.html", "Nodes, Karpenter & Spot"],
  ["vpc-cni.html", "VPC CNI & pod IPs"],
  ["dns.html", "Services & CoreDNS"],
  ["load-balancers.html", "ALB & NLB"],
  ["iam.html", "IAM for pods"],
  ["storage.html", "EBS & EFS storage"],
  ["observability.html", "Observability"],
  ["upgrades.html", "Cluster upgrades"],
];
const KEY = "eks-food-court-visited";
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
