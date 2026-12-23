"""Drawing fragments for the EKS food-court sketches. Run from the repo root: python3 sketches/eks_parts.py && python3 sketches/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jvm_parts as J

# EKS palette; the shared helpers read these module globals at call time.
FG = J.FG = "#1c1433"; MU = J.MU = "#5a5275"; AC = J.AC = "#5b21b6"
T1 = J.T1 = "#e0d4ff"; T2 = J.T2 = "#d3f1ec"
W, SK, BL, BOX = J.W, J.SK, J.BL, J.BOX
cook, table, note, door, truck, clipboard, binder, bubble, watch = (
    J.cook, J.table, J.note, J.door, J.truck, J.clipboard, J.binder, J.bubble, J.watch)

floor = J.floor

def awning(x, w, y=150):
    n = int(w // 20)
    s = f'<g stroke="{FG}" stroke-width="2.5">' + "".join(
        f'<rect x="{x+i*w/n}" y="{y}" width="{w/n}" height="18" fill="{T1 if i%2 else W}"/>' for i in range(n)) + '</g>'
    return s + f'<g stroke="{FG}" stroke-width="3"><line x1="{x+4}" y1="{y+18}" x2="{x+4}" y2="332"/><line x1="{x+w-4}" y1="{y+18}" x2="{x+w-4}" y2="332"/></g>'

def sign(x, y, w, text, on=True):
    return (f'<line x1="{x+w/2}" y1="{y-10}" x2="{x+w/2}" y2="{y}" stroke="{FG}" stroke-width="2"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="3" fill="{AC if on else "#d6d3df"}" stroke="{FG}" stroke-width="2.5"/>'
            f'<text x="{x+w/2}" y="{y+15}" text-anchor="middle" font-size="10" font-weight="800" fill="{W if on else MU}">{text}</text>')

def radio(x, y):
    return (f'<g stroke="{FG}" stroke-width="2.5"><line x1="{x+6}" y1="{y}" x2="{x+6}" y2="{y-14}"/>'
            f'<rect x="{x}" y="{y}" width="16" height="26" rx="3" fill="{MU}"/><rect x="{x+3}" y="{y+4}" width="10" height="7" fill="{T2}" stroke-width="1"/></g>')

def waves(x, y):
    return f'<path d="M{x} {y-8} q 8 8 0 16 M{x+8} {y-14} q 12 14 0 28" stroke="{AC}" stroke-width="2.5" fill="none"/>'

frags = {}

frags["eks-overview"] = [floor(),
  cook(40, arms=((16,236),(-10,270)), hat=None), radio(52, 222), waves(76, 230),
  f'<rect x="96" y="110" width="604" height="222" fill="#fbfaff" stroke="{FG}" stroke-width="3"/>',
  f'<rect x="96" y="92" width="604" height="18" fill="{MU}" stroke="{FG}" stroke-width="3"/>',
  f'<text x="398" y="106" text-anchor="middle" font-size="11" font-weight="800" fill="{W}">AWS: THE BUILDING</text>',
  door(104, 40),
  f'<g stroke="{FG}" stroke-width="2"><rect x="150" y="262" width="14" height="20" rx="2" fill="{FG}"/><circle cx="157" cy="268" r="2.5" fill="#22c55e"/></g>',
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="150" y="128" width="64" height="62" rx="3" fill="{W}"/><line x1="182" y1="190" x2="182" y2="226"/></g>',
  "".join(f'<line x1="158" y1="{144+i*12}" x2="{200-i*6}" y2="{144+i*12}" stroke="{MU}" stroke-width="3"/>' for i in range(4)),
  awning(232, 180), cook(285, arms=((-14,250),(14,250))), cook(360, arms=((-14,250),(14,250))),
  table(240, 164, fill=T2),
  f'<line x1="322" y1="262" x2="322" y2="332" stroke="{FG}" stroke-width="2" stroke-dasharray="4 4"/>',
  awning(428, 140), cook(498, arms=((-14,250),(14,250))), table(436, 124, fill=T2),
  cook(605, arms=((-20,250),(-14,262)), hat="cap"), clipboard(570, 238),
  f'<g stroke="{FG}" stroke-width="3"><rect x="636" y="196" width="56" height="136" rx="3" fill="{BL}"/><line x1="682" y1="240" x2="682" y2="280"/></g>',
  f'<text x="664" y="222" text-anchor="middle" font-size="16" fill="{AC}">❄</text>',
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="712" y="230" width="68" height="102" fill="#ece9f2"/>'
  + "".join(f'<line x1="712" y1="{255+i*25}" x2="780" y2="{255+i*25}"/>' for i in range(3)) + '</g>',
  "".join(f'<text x="726" y="{248+i*25}" font-size="10" font-weight="800" fill="{MU}">{i+1}</text>' for i in range(4)),
  f'<rect x="740" y="284" width="30" height="16" rx="4" fill="{AC}" stroke="{FG}" stroke-width="2"/>',
]

frags["eks-kubectl"] = [floor(),
  cook(110, arms=((20,230),(-14,268)), hat=None, card=W), radio(124, 216), waves(150, 226),
  f'<text x="110" y="255" text-anchor="middle" font-size="7" font-weight="800" fill="{AC}">AWS</text>',
  note(170, 120, 130, 84, [("RADIO CHANNELS",AC),("dev",MU),("stage",MU),("▶ prod",FG)], size=11, fill=W),
  f'<path d="M180 230 Q 330 170 480 220" stroke="{MU}" stroke-width="2" fill="none" stroke-dasharray="4 5"/>',
  f'<rect x="300" y="236" width="110" height="34" rx="4" fill="{FG}" stroke="{FG}" stroke-width="2"/><text x="355" y="258" text-anchor="middle" font-size="11" font-weight="800" fill="#9be59b">ctx: prod</text>',
  f'<g stroke="{FG}" stroke-width="3"><path d="M470 150 L 615 110 L 760 150 Z" fill="{T1}"/><rect x="480" y="150" width="270" height="182" fill="#fbfaff"/></g>',
  f'<text x="615" y="142" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">PROD MALL OFFICE</text>',
  door(540, 44),
  note(600, 176, 96, 56, [("GUEST LIST",AC),("you: edit ✓",FG),("ci: view ✓",MU)], size=10, fill=W),
  cook(720, arms=((-18,250),(-12,268)), hat="cap"),
]

frags["eks-pods"] = [floor(),
  cook(60, arms=((30,230),(-12,268)), hat="cap"), clipboard(20, 244),
  f'<path d="M96 230 L 120 230 M112 222 L 120 230 L 112 238" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  truck(138),
  f'<rect x="148" y="286" width="24" height="18" fill="{BOX}" stroke="{FG}" stroke-width="2"/>',
  f'<g stroke="{FG}" stroke-width="3"><line x1="268" y1="226" x2="268" y2="332"/><rect x="236" y="190" width="64" height="36" rx="3" fill="{W}"/></g>',
  f'<text x="268" y="206" text-anchor="middle" font-size="9" font-weight="800" fill="{MU}">SPOT</text><text x="268" y="220" text-anchor="middle" font-size="10" font-weight="800" fill="{AC}">10.0.3.17</text>',
  table(324, 120, fill=T2), binder(334, 222),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="392" y="216" width="40" height="38" rx="3" fill="{MU}"/><circle cx="412" cy="235" r="9" fill="{W}"/><line x1="412" y1="235" x2="418" y2="230"/></g>',
  awning(470, 130), cook(535, arms=((-18,244),(18,244))), J.stove(490, w=90),
  sign(500, 128, 70, "RUNNING"),
  door(700, 44),
  cook(660, arms=((-22,252),(22,252)), hat="chef"),
  f'<path d="M640 196 l -10 -8 M646 186 l -4 -12" stroke="{MU}" stroke-width="2"/>',
  watch(730, 150),
  f'<text x="730" y="196" text-anchor="middle" font-size="10" font-weight="800" fill="{AC}">10s · 20s · 40s</text>',
]

frags["eks-scheduling"] = [floor(),
  awning(30, 480),
  "".join(table(44+i*116, 100, fill=T2) for i in range(4)),
  "".join(f'<rect x="{68+i*116}" y="270" width="52" height="18" rx="2" fill="{W}" stroke="{FG}" stroke-width="2"/><text x="{94+i*116}" y="283" text-anchor="middle" font-size="9" font-weight="800" fill="{AC}">BOOKED</text>' for i in range(4)),
  cook(94, arms=((-16,250),(16,250))), cook(210, arms=((-16,250),(16,250))),
  f'<g fill="{T2}" stroke="{FG}" stroke-width="2"><rect x="70" y="236" width="20" height="14"/><rect x="190" y="236" width="20" height="14"/></g>',
  f'<text x="326" y="246" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">empty</text>',
  f'<text x="442" y="246" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">empty</text>',
  cook(590, arms=((-22,236),(-16,250)), hat="cap"),
  note(530, 110, 120, 80, [("BOOKING SHEET",AC),("A ✓   B ✓",FG),("C ✓   D ✓",FG),("FULL",AC)], size=10, fill=W),
  f'<rect x="556" y="226" width="22" height="28" rx="2" fill="{W}" stroke="{FG}" stroke-width="2"/>',
  cook(712, arms=((-14,268),(14,268)), hat="chef"),
  f'<rect x="692" y="262" width="40" height="30" rx="2" fill="{BOX}" stroke="{FG}" stroke-width="2"/>',
  bubble(660, 136, 110, "no space?", 704, 180, size=11),
]

frags["eks-probes"] = [floor(),
  awning(28, 150), cook(103, arms=((-16,250),(16,250))), table(38, 130, fill=T2), sign(68, 118, 70, "OPEN"),
  cook(196, arms=((-12,268),(12,268)), hat=None),
  f'<path d="M226 300 L 186 300 M194 292 L 186 300 L 194 308" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  awning(212, 150), cook(287, arms=((-16,250),(16,250))), table(222, 130, fill=T2), sign(252, 118, 70, "CLOSED", on=False),
  awning(396, 150), cook(470, arms=((-20,262),(20,262))), sign(422, 118, 96, "SETTING UP"),
  f'<rect x="432" y="270" width="56" height="40" rx="2" fill="{BOX}" stroke="{FG}" stroke-width="2"/>',
  f'<g stroke="{FG}" stroke-width="1.5"><rect x="496" y="296" width="24" height="5" fill="#c0c6cc"/><rect x="488" y="295" width="10" height="7" fill="{MU}"/></g>',
  cook(590, arms=((22,248),(-14,268)), hat="cap"), clipboard(606, 234),
  bubble(560, 124, 120, "✗  ✗  ✗", 590, 186, size=14),
  door(720, 44),
  cook(690, arms=((-20,256),(20,256))),
  f'<path d="M710 210 L 724 210 M718 204 L 724 210 L 718 216" stroke="{AC}" stroke-width="2.5" fill="none"/>',
]

if __name__ == "__main__":
    for k, v in frags.items():
        open(f"sketches/{k}.svg", "w").write("  " + "\n  ".join(v) + "\n")
