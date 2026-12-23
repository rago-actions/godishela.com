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
boxes = J.boxes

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

frags["eks-resources"] = [floor(),
  awning(40, 400), table(56, 368, fill=T2),
  f'<rect x="70" y="232" width="180" height="22" fill="{T1}" stroke="{AC}" stroke-width="2" stroke-dasharray="5 4"/>',
  f'<text x="200" y="247" text-anchor="middle" font-size="9" font-weight="800" fill="{AC}">REQUEST</text>',
  f'<line x1="300" y1="196" x2="300" y2="262" stroke="{AC}" stroke-width="3" stroke-dasharray="6 4"/>',
  boxes([(258,234,22,20),(312,236,20,18)]),
  f'<text x="380" y="248" text-anchor="middle" font-size="10" font-weight="800" fill="{MU}">unbooked</text>',
  cook(110, arms=((20,250),(40,250))),
  cook(530, arms=((-14,268),(14,268))), watch(586, 222, r=14),
  bubble(470, 130, 120, "wait your turn", 520, 182, size=11),
  cook(650, arms=((30,244),(26,236)), hat="cap"),
  cook(700, arms=((-14,268),(14,268))),
  f'<path d="M716 200 L 734 200 M728 194 L 734 200 L 728 206" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  door(740, 40),
]

frags["eks-hpa"] = [floor(),
  cook(70, arms=((22,236),(-14,268)), hat="cap"),
  f'<rect x="88" y="226" width="12" height="16" rx="2" fill="{MU}" stroke="{FG}" stroke-width="2"/>',
  watch(70, 150, r=16), f'<text x="70" y="120" text-anchor="middle" font-size="9" font-weight="800" fill="{MU}">every 15 s</text>',
  f'<circle cx="150" cy="142" r="30" fill="{W}" stroke="{FG}" stroke-width="3"/>',
  f'<line x1="150" y1="142" x2="130" y2="126" stroke="{FG}" stroke-width="3"/><line x1="170" y1="120" x2="176" y2="114" stroke="{AC}" stroke-width="4"/>',
  f'<text x="150" y="164" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">40%</text>',
  f'<text x="150" y="190" text-anchor="middle" font-size="10" font-weight="800" fill="{AC}">target 60%</text>',
  table(220, 90, fill=T2), table(330, 90, fill=T2), table(440, 90, fill=T2),
  sign(230, 140, 70, "OPEN"), sign(340, 140, 70, "OPEN"), sign(450, 140, 70, "CLOSED", on=False),
  cook(265, arms=((-16,250),(16,250))), cook(375, arms=((-16,250),(16,250))),
  f'<g stroke="{FG}" stroke-width="3"><rect x="560" y="254" width="44" height="78" fill="{T1}"/></g>',
  f'<text x="582" y="276" text-anchor="middle" font-size="9" font-weight="800" fill="{AC}">TILL</text>',
  "".join(cook(x, arms=((-10,270),(10,270)), hat=None) for x in (636, 676, 716, 756)),
]

frags["eks-nodes"] = [floor(),
  "".join(awning(30+i*82, 76) + table(38+i*82, 60, fill=T2) for i in range(3)),
  cook(320, arms=((-24,236),(-14,268)), hat="cap"),
  bubble(270, 120, 120, "+1 same stall", 320, 178, size=11),
  cook(420, arms=((-20,250),(-14,262)), hat="cap"), clipboard(386, 238),
  f'<path d="M436 230 L 462 230 M454 222 L 462 230 L 454 238" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  awning(476, 164), table(484, 148, fill=T2),
  cook(530, arms=((-16,250),(16,250))), cook(600, arms=((-16,250),(16,250))),
  awning(668, 112), table(676, 96, fill=T1), sign(688, 118, 70, "SPOT"),
  watch(724, 212, r=16), f'<text x="724" y="246" text-anchor="middle" font-size="10" font-weight="800" fill="{AC}">2 min</text>',
]

def lot():
    s = [f'<rect x="380" y="150" width="400" height="182" fill="#ece9f2" stroke="{FG}" stroke-width="3"/>',
         f'<text x="580" y="172" text-anchor="middle" font-size="10" font-weight="800" fill="{MU}">SUBNET 10.0.3.0/24 · FULL</text>']
    for i, (lab, col) in enumerate((("ENI 1", AC), ("ENI 2", AC), ("other", MU))):
        y = 184 + i*48
        s.append(f'<text x="405" y="{y+22}" text-anchor="middle" font-size="9" font-weight="800" fill="{col}">{lab}</text>')
        s.append(f'<rect x="430" y="{y}" width="340" height="36" fill="{W}" stroke="{col}" stroke-width="2.5"/>')
        for j in range(5):
            x = 430 + j*68
            if j: s.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+36}" stroke="{MU}" stroke-width="1.5"/>')
            s.append(f'<rect x="{x+14}" y="{y+8}" width="40" height="20" rx="4" fill="{col}" stroke="{FG}" stroke-width="2"/>')
    return "".join(s)

frags["eks-vpc-cni"] = [floor(),
  awning(30, 220), table(40, 200, fill=T2),
  cook(80, arms=((-16,250),(16,250))), cook(140, arms=((-16,250),(16,250))),
  f'<text x="200" y="248" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">empty</text>',
  cook(300, arms=((-14,268),(14,268))),
  f'<rect x="280" y="262" width="40" height="30" rx="2" fill="{BOX}" stroke="{FG}" stroke-width="2"/>',
  bubble(244, 108, 120, "no spot left", 300, 180, size=11),
  lot(),
]

frags["eks-dns"] = [floor(),
  note(40, 120, 130, 66, [("DIRECTORY",AC),("Payments → 17",FG),("Orders → 18",MU)], size=10, fill=W),
  f'<line x1="105" y1="186" x2="105" y2="332" stroke="{FG}" stroke-width="3"/>',
  table(200, 100, fill=T2), sign(205, 128, 90, "COUNTER 17"),
  cook(250, arms=((40,232),(-14,250)), hat="cap"),
  f'<path d="M300 300 L 334 300 M326 292 L 334 300 L 326 308" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  table(344, 110, fill=T2),
  cook(372, arms=((-16,250),(16,250))), cook(428, arms=((-16,250),(16,250))),
  cook(560, arms=((24,226),(-14,268)), hat=None),
  note(600, 110, 180, 100, [("stripe.com.ns.svc… ✗",MU),("stripe.com.svc… ✗",MU),("stripe.com.cluster.local ✗",MU),("stripe.com.ec2.internal ✗",MU),("stripe.com ✓",AC)], size=9, fill=W),
]

GOLD = "#f5c518"

frags["eks-load-balancers"] = [floor(),
  door(30, 40),
  cook(130, arms=((-20,250),(-14,262)), hat="cap"), clipboard(96, 238),
  note(90, 110, 100, 62, [("TARGETS",AC),("A ✓   B ✓",FG),("C ✓",MU)], size=10, fill=W),
  f'<path d="M160 176 Q 320 100 490 136" stroke="{MU}" stroke-width="2" fill="none" stroke-dasharray="4 5"/>',
  f'<path d="M480 128 L 490 136 L 479 141" stroke="{MU}" stroke-width="2" fill="none"/>',
  table(220, 100, fill=T2), cook(270, arms=((-16,250),(16,250))),
  table(340, 100, fill=T2), cook(390, arms=((-16,250),(16,250))),
  table(460, 100, fill=T2), boxes([(480,234,24,20),(512,236,22,18)]), sign(475, 140, 70, "CLOSED", on=False),
  cook(605, arms=((-14,268),(14,268)), hat=None),
  f'<path d="M590 300 L 572 300 M580 292 L 572 300 L 580 308" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  bubble(560, 124, 90, "502!", 600, 180, size=14),
  table(664, 106, fill=T2), cook(717, arms=((-16,250),(16,250))), sign(667, 140, 100, "CLOSING IN 15s", on=False),
]

def pantry(x, title, mark, col):
    return (f'<rect x="{x}" y="170" width="100" height="162" fill="{W}" stroke="{FG}" stroke-width="3"/>'
            f'<text x="{x+50}" y="190" text-anchor="middle" font-size="10" font-weight="800" fill="{MU}">{title}</text>'
            f'<rect x="{x+82}" y="240" width="12" height="18" rx="2" fill="{FG}"/><circle cx="{x+88}" cy="246" r="2.5" fill="{col}"/>'
            f'<text x="{x+50}" y="286" text-anchor="middle" font-size="26" font-weight="800" fill="{col}">{mark}</text>')

frags["eks-iam"] = [floor(),
  awning(30, 300), table(40, 280, fill=T2),
  f'<rect x="160" y="290" width="34" height="20" rx="2" fill="{GOLD}" stroke="{FG}" stroke-width="2"/><text x="177" y="304" text-anchor="middle" font-size="8" font-weight="800" fill="{FG}">NODE</text>',
  cook(90, arms=((-16,250),(16,250)), card=AC),
  cook(240, arms=((-40,296),(16,250))),
  bubble(250, 112, 140, "AccessDenied", 246, 180, size=12),
  pantry(430, "ORDERS DB", "✓", AC), pantry(590, "S3 BUCKET", "✗", MU),
  cook(740, arms=((-22,246),(-14,268)), hat="cap", card=GOLD),
]

frags["eks-storage"] = [floor(),
  f'<text x="200" y="104" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">FLOOR 1 · us-east-1a</text>',
  f'<text x="600" y="104" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">FLOOR 2 · us-east-1b</text>',
  f'<line x1="400" y1="92" x2="400" y2="332" stroke="{MU}" stroke-width="2.5" stroke-dasharray="8 6"/>',
  f'<g stroke="{FG}" stroke-width="3"><rect x="40" y="196" width="60" height="136" rx="3" fill="{BL}"/><line x1="90" y1="240" x2="90" y2="280"/></g>',
  f'<text x="70" y="222" text-anchor="middle" font-size="16" fill="{AC}">❄</text>',
  f'<g fill="{FG}"><rect x="34" y="324" width="12" height="8"/><rect x="94" y="324" width="12" height="8"/></g>',
  awning(140, 150), table(150, 130, fill=T2), sign(170, 118, 90, "CLOSED", on=False),
  cook(330, arms=((-14,268),(14,268))),
  f'<rect x="310" y="262" width="40" height="30" rx="2" fill="{BOX}" stroke="{FG}" stroke-width="2"/>',
  awning(440, 160), table(450, 140, fill=T2), sign(475, 118, 90, "OPEN"),
  cook(690, arms=((-20,250),(-14,262)), hat="cap"), clipboard(656, 238),
  bubble(630, 126, 140, "not this floor", 680, 180, size=11),
]

frags["eks-observability"] = [floor(),
  note(40, 120, 200, 110, [("EVENTS",AC),("Pulled image",MU),("BackOff",MU),("FailedScheduling",MU)], size=10, fill=W),
  f'<text x="140" y="250" text-anchor="middle" font-size="10" font-weight="800" fill="{AC}">wiped after 1 h</text>',
  cook(280, arms=((-36,196),(-14,268)), hat="cap"),
  f'<rect x="232" y="188" width="18" height="12" rx="2" fill="{BOX}" stroke="{FG}" stroke-width="2"/>',
  f'<g stroke="{FG}" stroke-width="4"><line x1="405" y1="184" x2="405" y2="332"/><line x1="405" y1="262" x2="444" y2="252"/><line x1="405" y1="262" x2="372" y2="276"/></g>',
  f'<rect x="360" y="150" width="90" height="34" rx="4" fill="{FG}" stroke="{FG}" stroke-width="2"/><text x="405" y="173" text-anchor="middle" font-size="14" font-weight="800" fill="#9be59b">1,284</text>',
  cook(476, arms=((-14,268),(14,268)), hat=None),
  f'<rect x="560" y="140" width="140" height="192" fill="#fbfaff" stroke="{FG}" stroke-width="3"/>',
  door(610, 40),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="590" y="160" width="40" height="20" rx="3" fill="{MU}"/><circle cx="590" cy="170" r="6" fill="{W}"/></g>',
  f'<text x="612" y="198" text-anchor="middle" font-size="9" font-weight="800" fill="{MU}">REC OFF</text>',
  f'<rect x="712" y="232" width="18" height="26" rx="2" fill="{W}" stroke="{FG}" stroke-width="2"/><text x="721" y="249" text-anchor="middle" font-size="7" font-weight="800" fill="{MU}">OFF</text>',
  cook(756, arms=((-26,246),(-14,268)), hat="cap"),
]

frags["eks-upgrades"] = [floor(),
  "".join(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="10" font-weight="800" fill="{AC}">STEP {i+1}</text>' for i,(x,y) in enumerate(((85,140),(285,140),(620,112)))),
  f'<rect x="40" y="150" width="90" height="130" rx="3" fill="{MU}" stroke="{FG}" stroke-width="3"/>',
  f'<text x="85" y="174" text-anchor="middle" font-size="12" font-weight="800" fill="{W}">v1.31</text>',
  "".join(f'<line x1="52" y1="{192+i*20}" x2="118" y2="{192+i*20}" stroke="{W}" stroke-width="2.5"/>' for i in range(4)),
  cook(166, arms=((-30,226),(-14,268)), hat="cap"),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="230" y="150" width="70" height="50" rx="3" fill="{W}"/><line x1="265" y1="200" x2="265" y2="332"/></g>',
  "".join(f'<line x1="240" y1="{164+i*12}" x2="{290-i*8}" y2="{164+i*12}" stroke="{MU}" stroke-width="3"/>' for i in range(3)),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="320" y="160" width="30" height="30" rx="3" fill="{AC}"/><line x1="335" y1="190" x2="335" y2="332"/></g>',
  f'<text x="335" y="181" text-anchor="middle" font-size="16" font-weight="800" fill="{W}">P</text>',
  awning(420, 120), table(430, 100, fill=T2), sign(445, 118, 70, "OLD", on=False),
  awning(560, 120), table(570, 100, fill=T2), cook(620, arms=((-16,250),(16,250))),
  f'<path d="M500 220 L 586 220 M578 212 L 586 220 L 578 228" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  table(700, 80, fill=T2),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="712" y="190" width="28" height="24" rx="3" fill="{W}"/><line x1="721" y1="197" x2="721" y2="207"/><line x1="731" y1="197" x2="731" y2="207"/><rect x="742" y="196" width="16" height="12" rx="2" fill="{MU}"/></g>',
  f'<text x="770" y="210" text-anchor="middle" font-size="16" fill="{AC}">⚡</text>',
  f'<text x="740" y="240" text-anchor="middle" font-size="9" font-weight="800" fill="{MU}">old API</text>',
]

if __name__ == "__main__":
    for k, v in frags.items():
        open(f"sketches/{k}.svg", "w").write("  " + "\n  ".join(v) + "\n")
