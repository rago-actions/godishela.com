"""Build the labelled analogy sketches.

Each sketch is a drawing fragment (sketches/<name>.svg, 800x460 canvas) plus a
label list below. Two files are written per sketch:
  <out>.svg    desktop: labels around the drawing with dashed leader lines
  <out>-m.svg  phone: numbered badges on the drawing, large legend underneath

Run: python3 sketches/build.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT = "Inter, -apple-system, 'Segoe UI', sans-serif"

# label: (term, eq, desc, (lx, ly), [anchors]); desc None = no second line.
# optional 6th item: "stack" puts "= eq" under the term, "nodesc" hides desc;
# both only affect desktop (the phone legend always shows desc).
SKETCHES = {
    "harness": dict(
        out="harness/stable", title="Harness engineering as a horse and cart",
        fg="#2a1a0b", muted="#6a5440", accent="#8a4b14", crop=(100, 405), size=14,
        labels=[
            ("You", "the driver", "you hold the reins", (160, 100), [(160, 136)]),
            ("Feedback loops", "reins", "tests, lints, hooks pull it back", (380, 58), [(380, 128)]),
            ("Context", "blinkers + map", "what it sees, where it's going", (600, 58), [(538, 148), (610, 196)]),
            ("Progress notes", "relay logbook", "where the last session stopped", (725, 146), [(725, 258)], "stack"),
            ("Sandbox", "fenced paddock", "where it can roam safely", (305, 352), [(305, 372)], "nodesc"),
            ("Tools", "cart + implements", "shell, search, browser", (150, 432), [(190, 258)]),
            ("Model", "horse", "all power, no sense of the road", (420, 432), [(420, 270)]),
            ("Harness", "collar + straps", "everything around the model", (660, 432), [(500, 236)]),
        ]),
    "agents": dict(
        out="agents/studio", title="AI agents as a recording studio",
        fg="#0f1b33", muted="#4a5672", accent="#1d4ed8", crop=(74, 345), size=13,
        labels=[
            ("You", "producer", "you write the brief", (95, 52), [(42, 102)]),
            ("Skills", "sheet-music binder", "opened only for this song", (290, 52), [(300, 202)]),
            ("A2A", "band cueing each other", "agents talking to agents", (510, 52), [(520, 120)]),
            ("Memory", "session notes", "what happened last time", (705, 52), [(735, 106)]),
            ("Evals", "playback", "listen before release", (90, 425), [(158, 258)]),
            ("Agent", "session musician", "turns the brief into music", (250, 425), [(368, 210)]),
            ("Tools", "instruments", "what it plays with", (410, 425), [(405, 252)]),
            ("MCP", "standard jack", "any instrument plugs in", (565, 425), [(474, 301)]),
            ("Guardrails", "limiter", "nothing blows the speakers", (722, 425), [(549, 241)]),
        ]),
    "genai": dict(
        out="genai/lab", title="Generative AI as an intern in a lab",
        fg="#0f2421", muted="#4d625e", accent="#0b6b62", crop=(78, 345), size=14,
        labels=[
            ("LLM", "the intern", "read everything, guesses the next word", (200, 52), [(276, 224)]),
            ("Domain LLM", "specialist school", "medical, legal, security", (430, 52), [(314, 180)]),
            ("Embeddings", "coordinates", "similar meanings sit close", (688, 52), [(690, 100)]),
            ("Prompt", "the brief", "what you hand over", (90, 425), [(136, 262)]),
            ("Agent", "intern with tools", "phone, browser, to-do list", (300, 425), [(360, 256)]),
            ("Vector DB", "library index", "finds the nearest meaning", (500, 425), [(565, 300)]),
            ("MLOps", "staying reliable", "once customers are watching", (690, 425), [(705, 300)]),
        ]),
    "vibe": dict(
        out="vibe/workshop", title="Vibe coding as a woodworking workshop",
        fg="#2a0f22", muted="#6a4a60", accent="#a3137f", crop=(92, 345), size=13,
        labels=[
            ("You", "foreman", "describe, then check", (70, 52), [(80, 196)]),
            ("Agent", "apprentice", "fast, tireless, literal", (230, 52), [(270, 196)]),
            ("AGENTS.md", "shop rules", "read every shift", (415, 52), [(420, 100)]),
            ("Skills", "jigs", "for jobs you repeat", (565, 52), [(560, 100)]),
            ("Vibe coding", "no checks", "wobbly, unchecked joints", (708, 52), [(705, 186)]),
            ("Spec", "blueprint", "agree before building", (80, 425), [(128, 262)]),
            ("MCP", "standard battery", "fits every tool", (228, 425), [(312, 280)]),
            ("Tools", "power tools", "what it can use", (392, 425), [(350, 238)]),
            ("Guardrails", "blade guard", "can't touch the blade", (553, 425), [(480, 238)]),
            ("Tests", "measure twice", "then cut once", (718, 425), [(600, 252)]),
        ]),
    "evals": dict(
        out="evals/proving-ground", title="AI evals as a car proving ground",
        fg="#10240f", muted="#4a6047", accent="#1d6a22", crop=(98, 372), size=13,
        labels=[
            ("Rules", "test standard", "written before anyone drives", (92, 52), [(92, 118)]),
            ("Simulated users", "crash-test dummies", "stand in for customers", (300, 52), [(335, 266)], "stack"),
            ("LLM judge", "inspector", "grades what code can't", (520, 52), [(530, 180)]),
            ("Benchmark", "safety rating", "every new model must earn it", (705, 52), [(737, 108)]),
            ("Environment", "closed track", "nothing real at risk", (90, 425), [(120, 352)], "stack"),
            ("Trajectory", "black box", "read it after a crash", (245, 425), [(245, 290)], "stack"),
            ("Agent", "the car", "what's under test", (400, 425), [(300, 300)], "stack"),
            ("Code checks", "sensors", "same answer every run", (555, 425), [(430, 300)], "stack"),
            ("Calibration", "senior engineer", "keeps the inspector honest", (710, 425), [(640, 186)], "stack"),
        ]),
}


def label_desktop(s, lab):
    term, eq, desc, (lx, ly), anchors, *rest = lab
    mode = rest[0] if rest else ""
    stack = mode == "stack"
    if mode == "nodesc":
        desc = None
    fg, muted, accent, size = s["fg"], s["muted"], s["accent"], s["size"]
    out = []
    if stack:
        out.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" font-weight="800">{escape(term)}</text>')
        out.append(f'<text x="{lx}" y="{ly + 18}" text-anchor="middle">= {escape(eq)}</text>')
        bottom = ly + 24
    else:
        out.append(f'<text x="{lx}" y="{ly}" text-anchor="middle"><tspan font-weight="800">{escape(term)}</tspan> = {escape(eq)}</text>')
        bottom = ly + 6
        if desc:
            out.append(f'<text x="{lx}" y="{ly + 18}" text-anchor="middle" font-size="{size - 2}" fill="{muted}">{escape(desc)}</text>')
            bottom = ly + 24
    for ax, ay in anchors:
        sy = bottom if ay > ly else ly - size - 2
        out.append(f'<line x1="{lx}" y1="{sy}" x2="{ax}" y2="{ay}" stroke="{accent}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    return "\n    ".join(out)


def build(name, s):
    drawing = (ROOT / "sketches" / f"{name}.svg").read_text()
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {{h}}" font-family="{FONT}" font-size="{s["size"]}" stroke-linecap="round" stroke-linejoin="round">\n  <title>{escape(s["title"])}</title>\n'

    labels = "\n    ".join(label_desktop(s, lab) for lab in s["labels"])
    desktop = head.format(h=460) + drawing + f'  <g fill="{s["fg"]}">\n    {labels}\n  </g>\n</svg>\n'
    (ROOT / f'{s["out"]}.svg').write_text(desktop)

    # Phone: crop the drawing, badge each part, list labels underneath at readable size.
    y0, y1 = s["crop"]
    ch = y1 - y0
    rows = len(s["labels"])
    h = ch + 30 + rows * 92
    badges, legend = [], []
    for i, (term, eq, desc, _, anchors, *_r) in enumerate(s["labels"], 1):
        ax, ay = anchors[0]
        badges.append(f'<g transform="translate({ax} {ay - y0})"><circle r="17" fill="{s["accent"]}" stroke="#fff" stroke-width="3"/><text y="7" text-anchor="middle" font-size="19" font-weight="800" fill="#fff">{i}</text></g>')
        ry = ch + 30 + (i - 1) * 92 + 34
        legend.append(f'<circle cx="40" cy="{ry - 10}" r="22" fill="{s["accent"]}"/><text x="40" y="{ry - 1}" text-anchor="middle" font-size="24" font-weight="800" fill="#fff">{i}</text>')
        legend.append(f'<text x="80" y="{ry}" font-size="31" fill="{s["fg"]}"><tspan font-weight="800">{escape(term)}</tspan> = {escape(eq)}</text>')
        if desc:
            legend.append(f'<text x="80" y="{ry + 34}" font-size="25" fill="{s["muted"]}">{escape(desc)}</text>')
    phone = (head.format(h=h)
             + f'  <svg y="0" width="800" height="{ch}" viewBox="0 {y0} 800 {ch}" overflow="hidden">\n{drawing}  </svg>\n'
             + "  " + "\n  ".join(badges) + "\n  " + "\n  ".join(legend) + "\n</svg>\n")
    (ROOT / f'{s["out"]}-m.svg').write_text(phone)


if __name__ == "__main__":
    for name, spec in SKETCHES.items():
        if (ROOT / "sketches" / f"{name}.svg").exists():
            build(name, spec)
            print("built", spec["out"])
