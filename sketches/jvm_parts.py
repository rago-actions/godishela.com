"""Drawing fragments for the JVM kitchen sketches. Run from the repo root: python3 sketches/jvm_parts.py && python3 sketches/build.py"""
FG="#2a1610"; MU="#6b4f43"; AC="#b52b0c"; T1="#ffd9c9"; T2="#ffe7a8"; SK="#f6dcbf"; W="#ffffff"; BL="#d9ecf7"; FL="#e6d6c3"; BOX="#e8c9a0"

def floor(): return f'<line x1="20" y1="332" x2="780" y2="332" stroke="{FL}" stroke-width="8"/>'

def cook(x, arms=((-18,268),(18,268)), hat="chef", card=None, legs=True):
    s=[f'<g stroke="{FG}" stroke-width="3" fill="none">',
       f'<line x1="{x}" y1="224" x2="{x}" y2="282"/>']
    if legs: s.append(f'<line x1="{x}" y1="282" x2="{x-14}" y2="332"/><line x1="{x}" y1="282" x2="{x+14}" y2="332"/>')
    for dx,y in arms: s.append(f'<line x1="{x}" y1="240" x2="{x+dx}" y2="{y}"/>')
    s.append(f'<circle cx="{x}" cy="210" r="14" fill="{SK}"/>')
    if hat=="chef":
        s.append(f'<g fill="{W}" stroke-width="2.5"><circle cx="{x-7}" cy="184" r="7"/><circle cx="{x+7}" cy="184" r="7"/><circle cx="{x}" cy="180" r="8"/><rect x="{x-10}" y="186" width="20" height="10" rx="1"/></g>')
    elif hat=="fire":
        s.append(f'<path d="M{x-17} 206 Q {x} 182 {x+17} 206 Z" fill="{AC}"/><line x1="{x-21}" y1="206" x2="{x+21}" y2="206"/>')
    elif hat=="cap":
        s.append(f'<path d="M{x-15} 204 A 15 13 0 0 1 {x+15} 204 Z" fill="{BL}"/>')
    s.append('</g>')
    if card:
        s.append(f'<rect x="{x-11}" y="244" width="22" height="15" rx="2" fill="{card}" stroke="{FG}" stroke-width="2"/>')
    return "\n  ".join(s)

def stove(x, w=90, on=True, pot=True):
    s=[f'<g stroke="{FG}" stroke-width="3">',
       f'<rect x="{x}" y="268" width="{w}" height="64" rx="3" fill="#fffaf3"/>',
       f'<rect x="{x-4}" y="260" width="{w+8}" height="9" rx="2" fill="{MU}"/>',
       f'<rect x="{x+12}" y="282" width="{w-24}" height="36" rx="3" fill="{T1}" stroke-width="2"/>',
       f'<circle cx="{x+18}" cy="275" r="2.5" fill="{FG}" stroke="none"/><circle cx="{x+w-18}" cy="275" r="2.5" fill="{FG}" stroke="none"/>']
    if pot: s.append(f'<rect x="{x+w/2-24}" y="228" width="48" height="24" rx="3" fill="{T2}"/><line x1="{x+w/2-30}" y1="232" x2="{x+w/2-24}" y2="232"/>')
    s.append('</g>')
    if on: s.append(f'<path d="M{x+w/2-16} 260 q 3 -9 6 0 M{x+w/2-3} 260 q 3 -9 6 0 M{x+w/2+10} 260 q 3 -9 6 0" stroke="#f59e0b" stroke-width="2.5" fill="none"/>')
    return "\n  ".join(s)

def bubble(x, y, w, text, tx, ty, size=12, right=False):
    b = x + w - 34 if right else x + 16
    return (f'<g stroke="{FG}" stroke-width="2.5"><path d="M{b} {y+28} L {tx} {ty} L {b+18} {y+28}" fill="{W}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="14" fill="{W}"/></g>'
            f'<line x1="{b+1}" y1="{y+28}" x2="{b+17}" y2="{y+28}" stroke="{W}" stroke-width="3"/>'
            f'<text x="{x+w/2}" y="{y+18.5}" text-anchor="middle" font-size="{size}" font-weight="700" fill="{AC}">{text}</text>')

def boxes(pts):
    return "\n  ".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{BOX}" stroke="{FG}" stroke-width="2"/>' for x,y,w,h in pts)

def binder(x, y):
    return (f'<g stroke="{FG}" stroke-width="2.5"><rect x="{x}" y="{y}" width="40" height="32" rx="2" fill="{T2}"/>'
            f'<line x1="{x+8}" y1="{y}" x2="{x+8}" y2="{y+32}"/></g>'
            f'<g fill="{FG}"><circle cx="{x+8}" cy="{y+8}" r="2"/><circle cx="{x+8}" cy="{y+24}" r="2"/></g>'
            f'<text x="{x+24}" y="{y+20}" text-anchor="middle" font-size="9" font-weight="800" fill="{AC}">R</text>')

def stool(x):
    return f'<g stroke="{FG}" stroke-width="3"><rect x="{x-14}" y="290" width="28" height="7" rx="3" fill="{T1}"/><line x1="{x-9}" y1="297" x2="{x-12}" y2="332"/><line x1="{x+9}" y1="297" x2="{x+12}" y2="332"/></g>'

def clipboard(x, y):
    return (f'<g stroke="{FG}" stroke-width="2.5"><rect x="{x}" y="{y}" width="24" height="30" rx="2" fill="{W}"/>'
            f'<g stroke-width="1.5"><line x1="{x+5}" y1="{y+10}" x2="{x+19}" y2="{y+10}"/><line x1="{x+5}" y1="{y+17}" x2="{x+19}" y2="{y+17}"/><line x1="{x+5}" y1="{y+24}" x2="{x+14}" y2="{y+24}"/></g></g>')

def tandoor(x):
    return (f'<g stroke="{FG}" stroke-width="3"><path d="M{x-30} 332 L {x-26} 268 Q {x} 236 {x+26} 268 L {x+30} 332 Z" fill="{T1}"/>'
            f'<ellipse cx="{x}" cy="262" rx="12" ry="5" fill="{FG}"/></g>'
            f'<path d="M{x-6} 256 q 3 -10 6 -4 q 3 -8 6 4" stroke="#f59e0b" stroke-width="2.5" fill="none"/>')

def key(x, y):
    return (f'<g stroke="{FG}" stroke-width="2.5" fill="#f5c518"><circle cx="{x}" cy="{y}" r="7"/>'
            f'<path d="M{x+7} {y} L {x+24} {y} M{x+18} {y} L {x+18} {y+6} M{x+23} {y} L {x+23} {y+5}" fill="none"/></g>')

def door(x, w=40):
    return f'<g stroke="{FG}" stroke-width="3"><rect x="{x}" y="236" width="{w}" height="96" rx="2" fill="{T2}"/><circle cx="{x+w-8}" cy="286" r="2.5" fill="{FG}"/></g>'

def ticket_rail(x, w, y=124):
    s=[f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="{MU}" stroke-width="5"/>']
    for i in range(4):
        tx=x+10+i*(w-20)/3-10
        s.append(f'<g stroke="{FG}" stroke-width="2"><rect x="{tx}" y="{y+2}" width="20" height="26" fill="{W}"/><line x1="{tx+4}" y1="{y+10}" x2="{tx+16}" y2="{y+10}" stroke-width="1.5"/><line x1="{tx+4}" y1="{y+17}" x2="{tx+13}" y2="{y+17}" stroke-width="1.5"/></g>')
    return "\n  ".join(s)

def truck(x):
    return (f'<g stroke="{FG}" stroke-width="3"><rect x="{x}" y="276" width="56" height="40" rx="3" fill="{W}"/>'
            f'<path d="M{x+56} 290 L {x+74} 290 L {x+84} 304 L {x+84} 316 L {x+56} 316 Z" fill="{BL}"/>'
            f'<circle cx="{x+16}" cy="320" r="8" fill="{FG}"/><circle cx="{x+68}" cy="320" r="8" fill="{FG}"/></g>'
            f'<text x="{x+28}" y="301" text-anchor="middle" font-size="10" font-weight="800" fill="{MU}">LATE</text>')

frags = {}

# 1. kubectl: building limit counts everything, marshal clears it
frags["jvm-kubectl"] = [
  f'<rect x="150" y="112" width="530" height="220" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>',
  f'<rect x="355" y="100" width="120" height="24" rx="4" fill="{W}" stroke="{FG}" stroke-width="2.5"/><text x="415" y="117" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">LIMIT 2 GiB</text>',
  floor(),
  # pantry shelf (heap)
  f'<g stroke="{FG}" stroke-width="3"><rect x="168" y="150" width="112" height="182" fill="{W}"/><line x1="168" y1="196" x2="280" y2="196"/><line x1="168" y1="242" x2="280" y2="242"/><line x1="168" y1="288" x2="280" y2="288"/></g>',
  boxes([(174,166,30,30),(208,172,26,24),(238,164,36,32),(174,212,34,30),(212,216,30,26),(246,210,28,32),(174,258,28,30),(206,262,34,26),(244,256,30,32),(176,298,30,34),(212,302,28,30),(244,296,30,36)]),
  f'<text x="224" y="143" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">-Xmx</text>',
  cook(320, arms=((-22,226),(22,226))),
  bubble(340, 132, 120, "no more room!", 334, 196),
  stool(400), stool(440), stool(480),
  f'<g stroke="{FG}" stroke-width="3"><rect x="520" y="282" width="56" height="50" fill="{W}"/></g>', binder(528, 250),
  boxes([(584,300,28,32),(614,308,22,24),(590,274,22,26)]),
  door(640),
  cook(730, arms=((-20,262),(16,256)), hat="fire"), clipboard(744, 236),
]

# 2. threads: 4 stoves, cooks queueing, blocked on tandoor, waiting on delivery
fr=[floor(), ticket_rail(540, 160)]
for i,x in enumerate((30,128,226,324)):
    fr.append(cook(x+42, arms=((-16,244),(18,240))))
    fr.append(stove(x, w=84))
for x in (450, 482, 514): fr.append(cook(x, arms=((-12,270),(12,270))))
fr.append(f'<text x="482" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="{MU}">+190 more</text>')
fr += [tandoor(580), cook(632, arms=((-24,236),(14,270))), door(730), cook(706, arms=((-12,270),(14,270)))]
frags["jvm-threads"] = fr

# 3. thread dumps: photo of the kitchen, holder of the key is stuck waiting on a delivery
frags["jvm-thread-dumps"] = [
  f'<rect x="24" y="100" width="752" height="242" rx="6" fill="none" stroke="{MU}" stroke-width="3" stroke-dasharray="10 7"/>',
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="34" y="108" width="44" height="30" rx="4" fill="{W}"/><circle cx="56" cy="123" r="8" fill="{BL}"/><rect x="40" y="104" width="12" height="6" fill="{FG}"/></g>',
  floor(),
  truck(40),
  bubble(140, 132, 150, "where's my delivery?", 205, 190, size=11),
  cook(215, arms=((-18,268),(26,252)), card="#f5c518"), key(244, 252),
  tandoor(310),
  cook(375, arms=((-14,270),(14,270)), card=W), cook(410, arms=((-14,270),(14,270)), card=W), cook(445, arms=((-14,270),(14,270)), card=W),
  ticket_rail(560, 160), cook(640, arms=((-14,270),(14,270)), card=BL),
]

# 4. CPU: who is at the burner
fr=[floor(),
    bubble(105, 128, 160, "stir until it looks right…", 92, 176, size=11)]
for i,x in enumerate((40,150,260,370)):
    c=x+45
    if i==0: fr.append(cook(c, arms=((-14,244),(20,236))))
    elif i==1: fr.append(cook(c, arms=((-16,244),(18,244)), hat="cap"))
    elif i==2: fr.append(cook(c, arms=((-16,244),(18,244)), hat="cap"))
    else: fr.append(cook(c, arms=((-16,244),(18,244))))
    fr.append(stove(x, pot=(i in (0,3))))
fr += [
  # dishwasher: plate stack; JIT: recipe notebook on stove 2/3 tops
  f'<g stroke="{FG}" stroke-width="2.5" fill="{W}"><ellipse cx="195" cy="250" rx="26" ry="5"/><ellipse cx="195" cy="242" rx="26" ry="5"/><ellipse cx="195" cy="234" rx="26" ry="5"/></g>',
  f'<path d="M168 222 q 4 -8 8 0 M214 220 q 4 -8 8 0" stroke="{BL}" stroke-width="3" fill="none"/>',
  binder(285, 222),
  f'<path d="M48 218 q -6 6 0 10" stroke="{BL}" stroke-width="2.5" fill="none"/>',
  cook(560, arms=((-18,268),(22,250)), hat=None), clipboard(574, 232),
  f'<g stroke="{FG}" stroke-width="3"><rect x="630" y="140" width="140" height="96" rx="6" fill="#1b1410"/><line x1="700" y1="236" x2="700" y2="332"/><line x1="676" y1="332" x2="724" y2="332"/></g>',
  f'<g font-family="ui-monospace, Menlo, monospace" font-size="11" fill="#f6eee2"><text x="642" y="160" fill="#ffd9c9">top -H</text><text x="642" y="180">cook-7   99%</text><text x="642" y="198">GC        40%</text><text x="642" y="216">C2 JIT   30%</text></g>',
]
frags["jvm-cpu"] = fr

# 5. heap: pantry is one room in the building
frags["jvm-heap-dumps"] = [
  f'<rect x="24" y="104" width="752" height="228" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>',
  floor(),
  f'<rect x="40" y="120" width="400" height="212" fill="{W}" stroke="{FG}" stroke-width="3"/>',
  f'<text x="420" y="140" text-anchor="end" font-size="11" font-weight="800" fill="{AC}">PANTRY</text>',
  f'<g stroke="{FG}" stroke-width="3"><line x1="56" y1="150" x2="56" y2="332"/><line x1="216" y1="150" x2="216" y2="332"/><line x1="56" y1="196" x2="216" y2="196"/><line x1="56" y1="250" x2="216" y2="250"/><line x1="56" y1="304" x2="216" y2="304"/></g>',
  boxes([(64,166,30,30),(100,172,26,24),(132,164,36,32),(174,170,34,26),(64,220,34,30),(104,224,30,26),(140,218,28,32),(64,274,28,30),(98,278,34,26),(138,272,30,32),(176,276,30,28)]),
  cook(270, arms=((18,248),(30,248))), boxes([(282,236,26,22)]),
  cook(360, arms=((-16,270),(26,280)), hat="cap"),
  f'<g stroke="{FG}" stroke-width="3"><path d="M384 290 L 388 332 L 418 332 L 422 290 Z" fill="{MU}"/></g>',
  f'<rect x="392" y="270" width="22" height="18" rx="2" fill="none" stroke="{MU}" stroke-width="2" stroke-dasharray="4 3"/>',
  f'<g stroke="{FG}" stroke-width="3"><rect x="478" y="270" width="80" height="62" fill="{T1}"/><rect x="490" y="262" width="56" height="8" rx="2" fill="{T2}"/></g>',
  stool(520),
  f'<g stroke="{FG}" stroke-width="3"><rect x="590" y="282" width="56" height="50" fill="{W}"/></g>', binder(598, 250),
  boxes([(680,300,30,32),(714,306,26,26),(688,272,24,28)]),
]

for k,v in frags.items():
    open(f"sketches/{k}.svg","w").write("  " + "\n  ".join(v) + "\n")

def plates(x, y, n, rx=22, fill=W):
    return "".join(f'<ellipse cx="{x}" cy="{y-i*7}" rx="{rx}" ry="4.5" fill="{fill}" stroke="{FG}" stroke-width="2"/>' for i in range(n))

def phone(x, y, off=False):
    s=f'<g stroke="{FG}" stroke-width="2.5"><rect x="{x}" y="{y}" width="40" height="52" rx="4" fill="{W}"/>'
    s+=f'<g fill="{MU}" stroke="none">' + "".join(f'<circle cx="{x+10+c*10}" cy="{y+28+r*9}" r="2.5"/>' for r in range(2) for c in range(3)) + '</g>'
    if not off: s+=f'<rect x="{x+6}" y="{y+6}" width="28" height="11" rx="5" fill="{FG}"/>'
    return s+'</g>'

frags2 = {}

# gc: eden counter, quick rinse, promotion to old shelf, stop-the-world
frags2["jvm-gc"] = [floor(),
  f'<g stroke="{FG}" stroke-width="3"><rect x="40" y="262" width="150" height="70" fill="{T1}"/><rect x="34" y="254" width="162" height="9" rx="2" fill="{MU}"/></g>',
  plates(66,246,6), plates(114,246,8), plates(162,246,5),
  f'<path d="M50 206 q 6 -8 12 0" stroke="{MU}" stroke-width="2" fill="none"/>',
  cook(260, arms=((-16,250),(18,250)), hat="cap"),
  f'<g stroke="{FG}" stroke-width="3"><rect x="222" y="262" width="80" height="70" fill="{BL}"/><rect x="216" y="254" width="92" height="9" rx="2" fill="{MU}"/></g>',
  f'<g fill="{W}" stroke="{BL}" stroke-width="2"><circle cx="244" cy="246" r="6"/><circle cx="282" cy="242" r="5"/><circle cx="268" cy="250" r="4"/></g>',
  f'<g stroke="{FG}" stroke-width="3"><path d="M326 278 L 330 332 L 370 332 L 374 278 Z" fill="{MU}"/><line x1="320" y1="278" x2="380" y2="278"/></g>',
  f'<path d="M336 268 l 8 -10 M352 266 l 2 -12 M364 268 l -6 -10" stroke="{MU}" stroke-width="2.5" fill="none"/>',
  f'<path d="M150 200 Q 330 90 520 170" stroke="{AC}" stroke-width="2.5" fill="none" stroke-dasharray="7 6"/><path d="M508 160 L 522 172 L 504 176" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  plates(340,128,1,rx=18,fill="#f5c518"),
  f'<g stroke="{FG}" stroke-width="3"><rect x="530" y="140" width="120" height="192" fill="{W}"/><line x1="530" y1="188" x2="650" y2="188"/><line x1="530" y1="236" x2="650" y2="236"/><line x1="530" y1="284" x2="650" y2="284"/></g>',
  plates(560,182,5,rx=20), plates(620,182,4,rx=20), plates(560,230,5,rx=20), plates(620,230,5,rx=20), plates(560,278,5,rx=20), plates(620,278,4,rx=20), plates(590,326,5,rx=20),
  f'<text x="590" y="132" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">FULL</text>',
  f'<g stroke="{FG}" stroke-width="3"><line x1="700" y1="200" x2="700" y2="332"/><path d="M688 150 L 712 150 L 728 166 L 728 190 L 712 206 L 688 206 L 672 190 L 672 166 Z" fill="{AC}"/></g>',
  f'<text x="700" y="183" text-anchor="middle" font-size="12" font-weight="800" fill="{W}">STOP</text>',
  cook(752, arms=((-12,270),(12,270))),
  f'<g fill="{MU}"><rect x="744" y="154" width="5" height="14" rx="1"/><rect x="755" y="154" width="5" height="14" rx="1"/></g>',
]

# jfr: CCTV with rewind vs one photo
fr=[floor(),
  f'<g stroke="{FG}" stroke-width="3"><line x1="30" y1="112" x2="52" y2="124"/><rect x="44" y="118" width="52" height="26" rx="4" fill="{W}" transform="rotate(18 70 131)"/><circle cx="96" cy="146" r="7" fill="{BL}"/></g>',
  f'<circle cx="62" cy="122" r="3.5" fill="#dc2626"/><text x="40" y="168" font-size="10" font-weight="800" fill="#dc2626">● REC</text>',
  f'<path d="M104 152 L 140 250 M104 152 L 330 200" stroke="{MU}" stroke-width="1.5" fill="none" stroke-dasharray="3 5"/>',
  cook(167, arms=((-16,244),(18,240))), stove(125, w=84),
  cook(277, arms=((-16,244),(18,240))), stove(235, w=84),
  f'<g stroke="{FG}" stroke-width="3"><rect x="380" y="120" width="230" height="140" rx="8" fill="#1b1410"/><line x1="495" y1="260" x2="495" y2="332"/><line x1="465" y1="332" x2="525" y2="332"/></g>',
]
for i,fx in enumerate((394,466,538)):
    fr.append(f'<rect x="{fx}" y="134" width="62" height="52" rx="3" fill="{"#5a3a2a" if i!=2 else "#7a2a14"}" stroke="#f6eee2" stroke-width="1.5"/>')
    fr.append(f'<g stroke="#f6eee2" stroke-width="2" fill="none"><circle cx="{fx+31}" cy="{150}" r="6"/><line x1="{fx+31}" y1="156" x2="{fx+31}" y2="174"/></g>')
fr += [
  f'<line x1="396" y1="212" x2="594" y2="212" stroke="#6b4f43" stroke-width="4"/>',
  f'<g font-size="10" fill="#f6eee2" text-anchor="middle"><text x="410" y="232">2:10</text><text x="497" y="232">2:12</text><text x="569" y="232">2:14</text></g>',
  f'<circle cx="569" cy="212" r="7" fill="{AC}" stroke="#f6eee2" stroke-width="2"/>',
  f'<text x="404" y="252" font-size="12" fill="#ffd9c9" font-weight="800">◀◀ rewind</text>',
  cook(660, arms=((-30,226),(14,270)), hat=None),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="702" y="120" width="70" height="78" rx="2" fill="{W}" transform="rotate(4 737 159)"/><rect x="710" y="128" width="54" height="46" fill="{BL}" transform="rotate(4 737 159)"/></g>',
  f'<circle cx="737" cy="118" r="3" fill="{AC}"/>',
  f'<g stroke="{FG}" stroke-width="2" fill="none"><circle cx="736" cy="144" r="5"/><line x1="736" y1="149" x2="736" y2="164"/></g>',
  f'<text x="736" y="192" text-anchor="middle" font-size="9" font-weight="700" fill="{MU}">one photo</text>',
]
frags2["jvm-jfr"] = fr

# file descriptors: hooks on a rail
fr=[floor(), f'<line x1="40" y1="120" x2="760" y2="120" stroke="{MU}" stroke-width="6"/>']
kinds = ["S","F","S","P","S","F","S","L","L","S","F","S"]
for i,k in enumerate(kinds):
    hx=70+i*60
    fr.append(f'<path d="M{hx} 120 l 0 8" stroke="{FG}" stroke-width="2.5"/>')
    col = {"S":T1,"F":T2,"P":BL,"L":"#e3dcd3"}[k]
    fr.append(f'<rect x="{hx-17}" y="128" width="34" height="40" rx="2" fill="{col}" stroke="{FG if k!="L" else "#a8998b"}" stroke-width="2"/>')
    fr.append(f'<text x="{hx}" y="154" text-anchor="middle" font-size="14" font-weight="800" fill="{FG if k!="L" else "#a8998b"}">{k if k!="L" else "S"}</text>')
    if k=="L": fr.append(f'<path d="M{hx-17} 128 l 12 12 M{hx-17} 140 q 8 -4 12 -12 M{hx-17} 134 q 5 2 7 6" stroke="#a8998b" stroke-width="1" fill="none"/>')
fr += [
  f'<rect x="40" y="96" width="112" height="20" rx="4" fill="{W}" stroke="{FG}" stroke-width="2"/><text x="96" y="110" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">12 HOOKS MAX</text>',
  cook(80, arms=((-14,270),(30,262)), hat=None),
  f'<g stroke="{FG}" stroke-width="3"><rect x="112" y="262" width="80" height="70" fill="{T1}"/><rect x="106" y="254" width="92" height="9" rx="2" fill="{MU}"/></g>',
  f'<g stroke="{FG}" stroke-width="3"><rect x="232" y="230" width="62" height="102" rx="2" fill="{T2}"/><line x1="232" y1="264" x2="294" y2="264"/><line x1="232" y1="298" x2="294" y2="298"/></g>',
  f'<g stroke="{FG}" stroke-width="3"><line x1="254" y1="247" x2="272" y2="247"/><line x1="254" y1="281" x2="272" y2="281"/><line x1="254" y1="315" x2="272" y2="315"/></g>',
  f'<g stroke="{FG}" stroke-width="3"><rect x="340" y="270" width="50" height="62" fill="{W}"/><rect x="450" y="270" width="50" height="62" fill="{W}"/><path d="M390 286 L 410 286 Q 420 286 420 276 L 420 250 L 430 250 Q 440 250 440 260 L 440 286 L 450 286" fill="none" stroke="{BL}" stroke-width="10"/><path d="M390 286 L 410 286 Q 420 286 420 276 L 420 250 L 430 250 Q 440 250 440 260 L 440 286 L 450 286" fill="none" stroke-width="2"/></g>',
  bubble(520, 190, 150, "Too many open files", 696, 214, size=11, right=True),
  cook(712, arms=((-14,270),(26,244))),
  f'<rect x="728" y="226" width="26" height="30" rx="2" fill="{T1}" stroke="{FG}" stroke-width="2"/>',
]
frags2["jvm-file-descriptors"] = fr

# jetty: host, waiter, cooks, tickets stacking, customer leaving
fr=[floor(),
  door(20),
  cook(84, arms=((14,270),(-12,270)), hat=None),
  f'<path d="M104 236 l 12 0 M106 250 l 14 0 M104 264 l 12 0" stroke="{MU}" stroke-width="2"/>',
  cook(148, arms=((22,256),(-12,270)), hat=None),
  f'<g stroke="{FG}" stroke-width="3"><path d="M164 262 L 196 262 L 192 332 L 168 332 Z" fill="{T2}"/></g>',
]
for tx in (250, 350):
    fr.append(cook(tx-22, arms=((14,262),(-12,270)), hat=None, legs=False))
    fr.append(cook(tx+22, arms=((-14,262),(12,270)), hat=None, legs=False))
    fr.append(f'<g stroke="{FG}" stroke-width="3"><rect x="{tx-40}" y="262" width="80" height="9" rx="2" fill="{T1}"/><line x1="{tx}" y1="271" x2="{tx}" y2="332"/><line x1="{tx-18}" y1="332" x2="{tx+18}" y2="332"/></g>')
fr += [
  cook(430, arms=((-26,226),(14,268)), hat="cap"),
  bubble(394, 130, 104, "table 2 ready!", 424, 192, size=11),
  f'<line x1="476" y1="100" x2="476" y2="332" stroke="{MU}" stroke-width="3" stroke-dasharray="2 6"/>',
  ticket_rail(500, 140, y=118),
  f'<g stroke="{FG}" stroke-width="2">' + "".join(f'<rect x="{702+j*4}" y="{226-j*8}" width="30" height="24" rx="2" fill="{W}" transform="rotate({(-1)**j*8} {717+j*4} {238-j*8})"/>' for j in range(5)) + '</g>',
  f'<g stroke="{FG}" stroke-width="3"><rect x="694" y="254" width="66" height="78" fill="{W}"/></g>',
  cook(542, arms=((-16,244),(18,240))), stove(500, w=84),
  cook(632, arms=((-16,244),(18,240))), stove(590, w=84),
  f'<text x="587" y="172" text-anchor="middle" font-size="16" font-weight="800" fill="{AC}">… … …</text>',
]
frags2["jvm-jetty"] = fr

# connection pool: phone lines to the supplier
fr=[floor(),
  f'<rect x="40" y="98" width="330" height="64" rx="4" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>',
  phone(58,106), phone(138,106), phone(218,106), phone(298,106, off=True),
]
for i,cx in enumerate((78,158,238)):
    fr.append(cook(cx, arms=((-18,216),(14,268))))
    fr.append(f'<rect x="{cx-26}" y="198" width="10" height="24" rx="4" fill="{FG}"/>')
    fr.append(f'<path d="M{cx-21} 222 q 8 6 0 12 q -8 6 0 12 q 8 6 0 12" stroke="{FG}" stroke-width="1.5" fill="none"/>')
fr += [
  cook(318, arms=((-2,182),(14,268))),
  f'<path d="' + ' '.join(f'M370 {108+k*8} L {390+k*6} {86+k*6} L {716-k*6} {86+k*6} L {716-k*6} 138' for k in range(3)) + f'" stroke="{MU}" stroke-width="2" fill="none"/>',
  cook(420, arms=((-12,270),(12,270))), cook(454, arms=((-12,270),(12,270))), cook(488, arms=((-12,270),(12,270))), cook(522, arms=((-12,270),(12,270))),
  f'<text x="560" y="252" font-size="12" font-weight="800" fill="{MU}">+23</text>',
  f'<g stroke="{FG}" stroke-width="3"><circle cx="470" cy="136" r="20" fill="{W}"/><rect x="465" y="110" width="10" height="6" fill="{FG}"/><path d="M470 136 L 470 122 A 14 14 0 0 1 484 136 Z" fill="{AC}" stroke="none"/></g>',
  f'<text x="500" y="142" font-size="12" font-weight="800" fill="{AC}">30 s</text>',
  f'<g stroke="{FG}" stroke-width="3"><path d="M640 170 L 705 130 L 770 170 Z" fill="{T1}"/><rect x="646" y="170" width="118" height="162" fill="#fffaf3"/></g>',
  f'<g stroke="{FG}" stroke-width="2.5"><path d="M680 236 L 680 290 A 25 8 0 0 0 730 290 L 730 236" fill="{BL}"/><ellipse cx="705" cy="236" rx="25" ry="8" fill="{BL}"/><path d="M680 263 A 25 8 0 0 0 730 263" fill="none"/></g>',
  f'<text x="705" y="196" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">SUPPLIER</text>',
]
frags2["jvm-connection-pool"] = fr

for k,v in frags2.items():
    open(f"sketches/{k}.svg","w").write("  " + "\n  ".join(v) + "\n")

def on_phone(cx, music=False):
    s=[cook(cx, arms=((-18,216),(14,268))),
       f'<rect x="{cx-26}" y="198" width="10" height="24" rx="4" fill="{FG}"/>',
       f'<path d="M{cx-21} 222 q 8 6 0 12 q -8 6 0 12 q 8 6 0 12" stroke="{FG}" stroke-width="1.5" fill="none"/>']
    if music: s.append(f'<text x="{cx+18}" y="196" font-size="15" fill="{AC}">♪</text>')
    return "\n  ".join(s)

def board(x, w, n_on):
    s=[f'<rect x="{x}" y="98" width="{w}" height="64" rx="4" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>']
    for i in range(n_on): s.append(phone(x+18+i*80, 106, off=False))
    return "\n  ".join(s)

def supplier(x, label):
    return (f'<g stroke="{FG}" stroke-width="3"><path d="M{x} 170 L {x+55} 132 L {x+110} 170 Z" fill="{T1}"/><rect x="{x+6}" y="170" width="98" height="162" fill="#fffaf3"/></g>'
            f'<text x="{x+55}" y="196" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">{label}</text>')

def wires(x0, x1):
    return f'<path d="' + ' '.join(f'M{x0} {108+k*8} L {x0+20+k*6} {86+k*6} L {x1-k*6} {86+k*6} L {x1-k*6} 140' for k in range(3)) + f'" stroke="{MU}" stroke-width="2" fill="none"/>'

frags3 = {}

frags3["jvm-timeouts"] = [floor(),
  f'<g stroke="{FG}" stroke-width="3"><rect x="30" y="262" width="80" height="70" fill="{T1}"/><rect x="24" y="254" width="92" height="9" rx="2" fill="{MU}"/></g>',
  f'<g stroke="{FG}" stroke-width="2">' + "".join(f'<rect x="{44+(j%2)*6}" y="{226-j*14}" width="44" height="28" rx="2" fill="{W}" transform="rotate({(-1)**j*7} {66} {240-j*14})"/>' for j in range(5)) + '</g>',
  cook(170, arms=((24,232),(-12,270))),
  f'<g fill="{W}" stroke="{FG}" stroke-width="2.5"><rect x="160" y="160" width="20" height="26" rx="1"/></g>',
  f'<path d="M196 232 L 226 232 M218 224 L 228 232 L 218 240" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  board(250, 320, 4), wires(570, 712),
  on_phone(290, True), on_phone(370, True), on_phone(450, True), on_phone(530, True),
  stove(586, w=76, on=False),
  f'<path d="M612 222 q 12 -10 24 0" stroke="{MU}" stroke-width="2" fill="none" stroke-dasharray="3 4"/>',
  supplier(660, "SPICES"),
  f'<text x="700" y="250" font-size="22" fill="{AC}">♪</text><text x="728" y="286" font-size="16" fill="{AC}">♫</text>',
]

frags3["jvm-timeouts-breaker"] = [floor(),
  board(40, 320, 2), phone(218, 106, off=True), phone(298, 106, off=True),
  on_phone(78), on_phone(158),
  f'<g stroke="{FG}" stroke-width="3"><line x1="210" y1="236" x2="210" y2="332"/><line x1="350" y1="236" x2="350" y2="332"/><line x1="198" y1="332" x2="222" y2="332"/><line x1="338" y1="332" x2="362" y2="332"/></g>',
  f'<path d="M210 240 Q 280 270 350 240" stroke="{AC}" stroke-width="4" fill="none"/>',
  f'<rect x="250" y="250" width="60" height="22" rx="3" fill="{W}" stroke="{FG}" stroke-width="2"/><text x="280" y="265" text-anchor="middle" font-size="10" font-weight="800" fill="{AC}">MAX 2</text>',
  f'<g stroke="{FG}" stroke-width="3"><rect x="380" y="96" width="196" height="68" rx="4" fill="#fff3c4"/></g>',
  f'<text x="478" y="116" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">NOT ANSWERING</text>',
  f'<text x="478" y="134" text-anchor="middle" font-size="10" fill="{FG}">use the house blend</text><text x="478" y="150" text-anchor="middle" font-size="10" fill="{FG}">try again in 1 min</text>',
  cook(432, arms=((-16,244),(18,240))), stove(390, w=84),
  cook(530, arms=((-16,244),(18,240))), stove(488, w=84),
  f'<g stroke="{FG}" stroke-width="3"><rect x="590" y="272" width="70" height="60" fill="{T1}"/><rect x="584" y="264" width="82" height="9" rx="2" fill="{MU}"/></g>',
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="606" y="226" width="38" height="38" rx="6" fill="{T2}"/><rect x="602" y="218" width="46" height="10" rx="2" fill="{MU}"/></g>',
  f'<text x="625" y="250" text-anchor="middle" font-size="8" font-weight="800" fill="{AC}">HOUSE</text>',
  supplier(670, "SPICES"),
  f'<text x="725" y="250" text-anchor="middle" font-size="20" font-weight="800" fill="{MU}">zzz</text>',
]

frags3["jvm-native-memory"] = [floor(),
  f'<rect x="24" y="104" width="622" height="228" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>',
  f'<rect x="40" y="120" width="290" height="212" fill="{W}" stroke="{FG}" stroke-width="3"/>',
  f'<g stroke="{FG}" stroke-width="3"><line x1="56" y1="150" x2="56" y2="332"/><line x1="200" y1="150" x2="200" y2="332"/><line x1="56" y1="196" x2="200" y2="196"/><line x1="56" y1="250" x2="200" y2="250"/><line x1="56" y1="304" x2="200" y2="304"/></g>',
  boxes([(64,166,30,30),(100,172,26,24),(132,164,36,32),(64,220,34,30),(104,224,30,26),(140,218,28,32),(64,274,28,30),(98,278,34,26),(138,272,30,32)]),
  clipboard(232, 150),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="318" y="236" width="24" height="20" rx="3" fill="#f5c518"/><path d="M322 236 L 322 228 A 8 8 0 0 1 338 228 L 338 236" fill="none"/></g>',
  f'<text x="310" y="140" text-anchor="end" font-size="11" font-weight="800" fill="{AC}">PANTRY</text>',
  boxes([(352,292,40,40),(396,300,32,32),(358,262,32,30)]),
  f'<g stroke="{FG}" stroke-width="3"><line x1="440" y1="200" x2="530" y2="200"/></g>',
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="446" y="164" width="18" height="36" fill="{T2}"/><rect x="468" y="164" width="18" height="36" fill="{T1}"/><rect x="490" y="164" width="18" height="36" fill="{T2}"/></g>',
  f'<line x1="540" y1="140" x2="630" y2="140" stroke="{MU}" stroke-width="5"/>',
  "".join(f'<path d="M{ax} 140 l 0 6 M{ax-10} 152 L {ax+10} 152 L {ax+14} 200 L {ax-14} 200 Z" fill="{c}" stroke="{FG}" stroke-width="2.5"/>' for ax,c in ((556,T1),(586,BL),(616,T2))),
  f'<g stroke="{FG}" stroke-width="2.5"><circle cx="478" cy="310" r="20" fill="{MU}"/><circle cx="478" cy="310" r="8" fill="#fffaf3"/><path d="M510 332 L 514 290 L 546 290 L 550 332 Z" fill="{BL}"/><rect x="560" y="300" width="36" height="32" fill="{BOX}"/></g>',
  f'<path d="M520 284 q 10 -14 20 0 q 10 14 20 0 q 8 -10 18 0" stroke="{FG}" stroke-width="2" fill="none"/>',
  f'<text x="578" y="322" text-anchor="middle" font-size="14" font-weight="800" fill="{FG}">?</text>',
  cook(712, arms=((-14,270),(24,248)), hat=None),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="730" y="214" width="34" height="46" rx="2" fill="{W}"/></g>',
  f'<text x="747" y="236" text-anchor="middle" font-size="14" font-weight="800" fill="{AC}">$</text><text x="747" y="252" text-anchor="middle" font-size="7" font-weight="800" fill="{MU}">ALL</text>',
]

frags3["jvm-profiling"] = [floor(),
  f'<g stroke="{FG}" stroke-width="3"><path d="M84 118 L 108 118 L 104 140 L 88 140 Z" fill="#f5c518"/><line x1="96" y1="110" x2="96" y2="118"/><circle cx="96" cy="144" r="3" fill="{FG}"/></g>',
  f'<path d="M116 122 l 10 -4 M116 132 l 12 0" stroke="{MU}" stroke-width="2"/>',
  cook(110, arms=((-14,262),(18,262)), hat=None),
  f'<path d="M100 200 q -4 -6 2 -10" stroke="{FG}" stroke-width="2" fill="none"/>',
  f'<g stroke="{FG}" stroke-width="3"><rect x="70" y="262" width="110" height="70" fill="{T1}"/><rect x="64" y="254" width="122" height="9" rx="2" fill="{MU}"/></g>',
  f'<g stroke="{FG}" stroke-width="3"><rect x="240" y="262" width="120" height="70" fill="#fffaf3"/><rect x="234" y="254" width="132" height="9" rx="2" fill="{MU}"/><rect x="250" y="246" width="60" height="8" rx="2" fill="{T2}"/></g>',
  cook(300, arms=((-20,246),(24,240))),
  f'<path d="M322 240 l 14 -18" stroke="{FG}" stroke-width="3"/><path d="M330 228 l 10 -12 l 4 4 z" fill="#c0c6cc" stroke="{FG}" stroke-width="1.5"/>',
  "".join(f'<circle cx="{cx}" cy="240" r="7" fill="#f2e6f5" stroke="{FG}" stroke-width="2"/>' for cx in (330,346,340)),
  f'<g stroke="{FG}" stroke-width="2.5"><circle cx="380" cy="160" r="18" fill="{W}"/><path d="M380 148 L 380 160 L 390 166" fill="none"/></g>',
  f'<text x="380" y="196" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">1 hour</text>',
  cook(490, arms=((-18,226),(-6,228)), hat="cap"),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="456" y="212" width="30" height="22" rx="3" fill="{MU}"/><circle cx="466" cy="223" r="6" fill="{BL}"/></g>',
  f'<path d="M450 206 l -12 -10 M446 222 l -16 0 M450 236 l -12 10" stroke="#f5c518" stroke-width="3"/>',
    f'<g stroke="{FG}" stroke-width="3"><rect x="590" y="120" width="180" height="130" rx="4" fill="{W}"/><line x1="680" y1="250" x2="680" y2="332"/></g>',
  f'<g font-size="11" font-weight="700" fill="{FG}"><text x="602" y="150">chop</text><text x="602" y="182">stir</text><text x="602" y="214">plate</text></g>',
  f'<g fill="{AC}"><rect x="640" y="140" width="118" height="12" rx="2"/><rect x="640" y="172" width="40" height="12" rx="2"/><rect x="640" y="204" width="18" height="12" rx="2"/></g>',
  f'<text x="680" y="240" text-anchor="middle" font-size="10" fill="{MU}">photos per task</text>',
]

frags3["jvm-use-method"] = [floor(),
  f'<rect x="24" y="112" width="416" height="220" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>',
  f'<line x1="220" y1="112" x2="220" y2="332" stroke="{FG}" stroke-width="3"/>',
  cook(110, arms=((-16,244),(18,240))), stove(68, w=84),
  f'<path d="M170 170 l 0 12 M164 176 l 12 0 M60 160 l 0 10 M55 165 l 10 0" stroke="#f5c518" stroke-width="2.5"/>',
  f'<g stroke="{FG}" stroke-width="2.5"><path d="M150 146 A 22 22 0 0 1 194 146 Z" fill="{W}"/><line x1="172" y1="146" x2="160" y2="134" stroke="{AC}" stroke-width="3"/></g>',
  f'<text x="172" y="160" text-anchor="middle" font-size="9" font-weight="800" fill="{MU}">30%</text>',
  cook(260, arms=((22,250),(-12,270)), hat="cap"), clipboard(276, 236),
  f'<g stroke="{FG}" stroke-width="3"><rect x="290" y="122" width="126" height="96" rx="4" fill="{W}"/><line x1="353" y1="218" x2="353" y2="236"/></g>',
  f'<g font-size="10" font-weight="700" fill="{FG}"><text x="300" y="146"><tspan fill="{AC}">U</tspan> how busy?</text><text x="300" y="172"><tspan fill="{AC}">S</tspan> anything waiting?</text><text x="300" y="198"><tspan fill="{AC}">E</tspan> anything broken?</text></g>',
  f'<rect x="420" y="236" width="20" height="96" fill="{MU}" stroke="{FG}" stroke-width="3"/>',
  truck(448), truck(560), truck(672),
  f'<g stroke="{FG}" stroke-width="2.5"><path d="M490 230 L 508 262 L 472 262 Z" fill="#f5c518"/></g><text x="490" y="258" text-anchor="middle" font-size="14" font-weight="800" fill="{FG}">!</text>',
]

frags3["jvm-perf"] = [floor(),
  f'<rect x="24" y="120" width="752" height="212" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>',
  f'<g stroke="{FG}" stroke-width="3"><line x1="270" y1="120" x2="270" y2="332"/><line x1="380" y1="120" x2="380" y2="332"/><line x1="560" y1="120" x2="560" y2="332"/></g>',
  f'<g stroke="{FG}" stroke-width="3"><line x1="400" y1="120" x2="400" y2="132"/><rect x="384" y="132" width="32" height="20" rx="4" fill="{MU}"/><circle cx="400" cy="156" r="6" fill="{BL}"/></g>',
  f'<path d="M394 160 L 40 330 M406 160 L 760 330" stroke="{MU}" stroke-width="1.5" fill="none" stroke-dasharray="3 6"/>',
  cook(80, arms=((-14,270),(14,270)), card=W), cook(150, arms=((-14,270),(14,270)), card=W),
  f'<g font-size="7" font-weight="800" fill="{AC}" text-anchor="middle"><text x="80" y="255">save()</text><text x="150" y="255">parse()</text></g>',
  cook(225, arms=((-24,250),(-12,270)), hat="cap"), clipboard(186, 236),
  f'<g stroke="{MU}" stroke-width="5" fill="none"><path d="M280 180 L 370 180 M280 196 L 370 196"/></g>',
  cook(440, arms=((-14,270),(14,270)), card=W), cook(500, arms=((-14,270),(14,270)), card=W),
  f'<g font-size="10" font-weight="800" fill="{MU}" text-anchor="middle"><text x="440" y="256">?</text><text x="500" y="256">?</text></g>',
  truck(620),
]

for k,v in frags3.items():
    open(f"sketches/{k}.svg","w").write("  " + "\n  ".join(v) + "\n")

def note(x, y, w, h, lines, size=10, fill="#fff3c4"):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="{FG}" stroke-width="2.5"/>'
    for i,(txt,col) in enumerate(lines):
        s+=f'<text x="{x+w/2}" y="{y+16+i*(size+5)}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{txt}</text>'
    return s

def table(x, w=110, fill=T1):
    return f'<g stroke="{FG}" stroke-width="3"><rect x="{x}" y="262" width="{w}" height="70" fill="{fill}"/><rect x="{x-6}" y="254" width="{w+12}" height="9" rx="2" fill="{MU}"/></g>'

def watch(cx, cy, r=16):
    return f'<g stroke="{FG}" stroke-width="2.5"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}"/><line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy-r-6}"/><path d="M{cx} {cy-r*0.7} L {cx} {cy} L {cx+r*0.55} {cy+r*0.3}" fill="none"/></g>'

def diner(x, seated=False):
    if seated:
        return (stool(x) + f'<g stroke="{FG}" stroke-width="3" fill="none"><line x1="{x}" y1="236" x2="{x}" y2="288"/><line x1="{x}" y1="288" x2="{x+18}" y2="290"/><line x1="{x+18}" y1="290" x2="{x+18}" y2="332"/><line x1="{x}" y1="250" x2="{x+22}" y2="262"/><circle cx="{x}" cy="222" r="13" fill="{SK}"/></g>')
    return cook(x, arms=((-12,270),(12,270)), hat=None)

frags4 = {}

frags4["jvm-ebpf"] = [floor(),
  f'<g stroke="{FG}" stroke-width="2">' + "".join(f'<rect x="{40+(j%3)*3}" y="{318-j*12}" width="78" height="12" fill="{W}"/>' for j in range(12)) + '</g>',
  f'<text x="82" y="160" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">1000 pages</text>',
  cook(150, arms=((-20,262),(-14,270)), hat=None),
  f'<path d="M160 196 q 4 6 0 10" stroke="{BL}" stroke-width="3" fill="none"/>',
  f'<rect x="210" y="110" width="236" height="222" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>',
  note(224, 128, 110, 70, [("TALLY",AC),("SpiceCo  12",FG),("Dairy  4",FG)], size=11, fill=W),
  door(402, 40),
  note(370, 160, 104, 46, [("count by supplier",AC),("every 10 s",FG)], size=9),
  f'<line x1="422" y1="206" x2="422" y2="236" stroke="{FG}" stroke-width="2"/>',
  cook(360, arms=((14,250),(-12,270)), hat="cap"),
  f'<rect x="370" y="242" width="16" height="20" rx="3" fill="{MU}" stroke="{FG}" stroke-width="2"/>',
  truck(470),
  f'<path d="M462 300 L 446 300 M452 294 L 446 300 L 452 306" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  table(650, 116),
  f'<g stroke="{FG}" stroke-width="3"><rect x="650" y="192" width="116" height="48" rx="4" fill="{FG}"/><line x1="708" y1="240" x2="708" y2="254"/></g>',
  f'<text x="708" y="221" text-anchor="middle" font-size="10" font-weight="800" fill="#9be59b">spice 12  dairy 4</text>',
  cook(610, arms=((24,236),(14,262)), hat=None, legs=True),
  f'<path d="M334 160 Q 520 90 660 192" stroke="{MU}" stroke-width="2" fill="none" stroke-dasharray="4 5"/>',
]

frags4["jvm-jit"] = [floor(),
  table(40, 110), binder(52, 222),
  f'<g stroke="{FG}" stroke-width="1.5"><line x1="58" y1="232" x2="86" y2="232"/><line x1="58" y1="240" x2="86" y2="240"/></g>',
  cook(124, arms=((-30,236),(-20,250)), hat=None),
  f'<text x="100" y="150" text-anchor="middle" font-size="12" font-weight="800" fill="{MU}">dish #1</text>',
  table(210, 100),
  cook(260, arms=((22,232),(-14,256))),
  f'<rect x="280" y="218" width="26" height="18" rx="2" fill="{T2}" stroke="{FG}" stroke-width="2"/>',
  f'<text x="260" y="150" text-anchor="middle" font-size="12" font-weight="800" fill="{MU}">dish #200</text>',
  table(370, 110),
  cook(420, arms=((24,240),(-16,256)), hat="fire"),
  f'<rect x="442" y="226" width="30" height="22" rx="2" fill="{T1}" stroke="{FG}" stroke-width="2"/><path d="M448 234 l 18 0 M448 241 l 10 0" stroke="{AC}" stroke-width="2"/>',
  f'<text x="420" y="150" text-anchor="middle" font-size="12" font-weight="800" fill="{MU}">dish #5000</text>',
  f'<rect x="530" y="110" width="236" height="150" rx="3" fill="{BOX}" stroke="{FG}" stroke-width="3"/>',
  "".join(f'<rect x="{542+c*38}" y="{122+r*32}" width="30" height="24" rx="2" fill="{T2 if (r+c)%2 else T1}" stroke="{FG}" stroke-width="1.5"/><circle cx="{557+c*38}" cy="{126+r*32}" r="2.5" fill="{AC}"/>' for r in range(4) for c in range(6)),
  f'<text x="648" y="284" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">WALL FULL</text>',
  f'<rect x="680" y="296" width="30" height="22" rx="2" fill="{W}" stroke="{FG}" stroke-width="2" transform="rotate(18 695 307)"/><text x="695" y="312" text-anchor="middle" font-size="12" font-weight="800" fill="{AC}">?</text>',
]

frags4["jvm-benchmarking"] = [floor(),
  table(40, 120), binder(60, 222), cook(130, arms=((-28,236),(-18,250))),
  watch(70, 150), f'<text x="70" y="188" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">first dish</text>',
  f'<line x1="200" y1="110" x2="200" y2="332" stroke="{MU}" stroke-width="2" stroke-dasharray="5 6"/>',
  table(230, 110),
  cook(260, arms=((-12,270),(14,270))),
  f'<path d="M298 248 l 30 0" stroke="{FG}" stroke-width="2.5" stroke-dasharray="3 4"/>', plates(312, 250, 1, rx=18),
  f'<text x="312" y="254" text-anchor="middle" font-size="18" font-weight="800" fill="{AC}">✕</text>',
  bubble(214, 118, 140, "nobody eats it?", 262, 192, size=11),
  f'<line x1="380" y1="110" x2="380" y2="332" stroke="{MU}" stroke-width="2" stroke-dasharray="5 6"/>',
  stove(410, w=90), cook(470, arms=((-16,244),(18,244))),
  f'<text x="455" y="136" text-anchor="middle" font-size="11" font-weight="800" fill="{MU}">practice ×5</text>',
  "".join(f'<rect x="{416+i*16}" y="146" width="12" height="12" rx="2" fill="{T2}" stroke="{FG}" stroke-width="1.5"/>' for i in range(5)),
  f'<path d="M492 252 L 556 252" stroke="{FG}" stroke-width="3"/>', plates(536, 248, 2, rx=18, fill=T2),
  diner(590, seated=True),
  f'<g stroke="{FG}" stroke-width="2.5"><rect x="640" y="120" width="130" height="80" rx="3" fill="{W}"/><rect x="640" y="120" width="130" height="18" fill="{AC}"/></g>',
  "".join(f'<text x="{662+i*42}" y="168" text-anchor="middle" font-size="11" font-weight="800" fill="{FG}">{d}</text><text x="{662+i*42}" y="188" text-anchor="middle" font-size="11" fill="{AC}">✓</text>' for i,d in enumerate(("Mon","Tue","Wed"))),
  f'<g stroke="{FG}" stroke-width="3"><rect x="660" y="236" width="90" height="96" fill="#fffaf3"/><path d="M652 236 L 705 206 L 758 236" fill="{T1}"/></g>',
  f'<text x="705" y="290" text-anchor="middle" font-size="10" font-weight="800" fill="{MU}">fresh</text><text x="705" y="304" text-anchor="middle" font-size="10" font-weight="800" fill="{MU}">kitchen</text>',
]

frags4["jvm-load-testing"] = [floor(),
  f'<rect x="24" y="110" width="250" height="222" fill="#fffaf3" stroke="{FG}" stroke-width="3"/>',
  stove(46, w=90, on=False), cook(156, arms=((-14,270),(14,270))),
  f'<text x="120" y="196" text-anchor="middle" font-size="22" font-weight="800" fill="{MU}">zzz</text>',
  watch(80, 150), f'<text x="120" y="156" font-size="11" font-weight="800" fill="{AC}">stall 2 s</text>',
  f'<path d="M210 258 l 40 0" stroke="{FG}" stroke-width="3"/>', plates(236, 254, 1, rx=16),
  diner(330, seated=True), f'<rect x="348" y="254" width="50" height="8" rx="2" fill="{MU}" stroke="{FG}" stroke-width="2"/><line x1="374" y1="262" x2="374" y2="332" stroke="{FG}" stroke-width="3"/>',
  f'<path d="M318 206 l -6 -8 m 6 8 l 8 -6" stroke="{FG}" stroke-width="2" fill="none"/>',
  note(300, 130, 120, 46, [("one dish, wait,",FG),("then the next",FG)], size=10, fill=W),
  f'<text x="360" y="196" text-anchor="middle" font-size="10" font-weight="800" fill="{AC}">1 slow plate</text>',
  f'<line x1="430" y1="110" x2="430" y2="332" stroke="{MU}" stroke-width="2" stroke-dasharray="5 6"/>',
  "".join(cook(x, arms=((-12,268),(12,268)), hat=None) for x in (480,530,580,630,680,730)),
  "".join(f'<path d="M{x-10} 188 q 10 -10 20 0" stroke="{AC}" stroke-width="2" fill="none"/>' for x in (480,530,580,630,680,730)),
  f'<path d="M760 150 L 460 150 M472 142 L 460 150 L 472 158" stroke="{AC}" stroke-width="2.5" fill="none"/>',
  f'<text x="610" y="138" text-anchor="middle" font-size="11" font-weight="800" fill="{AC}">50 arrive / s, no matter what</text>',
]

frags4["jvm-code-costs"] = [floor(),
  f'<rect x="20" y="210" width="10" height="0"/>',
  table(40, 120), cook(110, arms=((-24,252),(22,250))),
  f'<g stroke="{FG}" stroke-width="2"><circle cx="70" cy="246" r="9" fill="#f2e6f5"/></g>',
  f'<g stroke="{FG}" stroke-width="2"><rect x="128" y="246" width="26" height="5" fill="#c0c6cc"/><rect x="118" y="245" width="12" height="7" rx="2" fill="{MU}"/></g>',
  f'<g stroke="{FG}" stroke-width="3"><path d="M180 270 L 186 332 L 226 332 L 232 270 Z" fill="{BL}"/></g>',
  "".join(f'<g stroke="{FG}" stroke-width="1.5" transform="rotate({a} {200+i*7} 262)"><rect x="{190+i*7}" y="258" width="22" height="4" fill="#c0c6cc"/><rect x="{184+i*7}" y="257" width="8" height="6" fill="{MU}"/></g>' for i,a in enumerate((-30,10,-60,40,-10))),
  f'<text x="206" y="240" text-anchor="middle" font-size="10" font-weight="800" fill="{MU}">used once</text>',
  bubble(40, 140, 150, "new knife, please", 100, 196, size=11),
  f'<line x1="270" y1="110" x2="270" y2="332" stroke="{MU}" stroke-width="2" stroke-dasharray="5 6"/>',
  table(300, 120), cook(360, arms=((-18,216),(18,254))),
  f'<rect x="334" y="198" width="10" height="24" rx="4" fill="{FG}"/>',
  "".join(f'<circle cx="{318+i*18}" cy="246" r="8" fill="#e0533a" stroke="{FG}" stroke-width="2"/>' for i in (0,1,4,5)),
  note(366, 280, 46, 36, [("1 list",AC),("fix",MU)], size=10, fill=W),
  bubble(300, 140, 160, "one more tomato…", 344, 190, size=11),
  f'<path d="M430 210 Q 470 160 520 170" stroke="{MU}" stroke-width="2" fill="none" stroke-dasharray="4 5"/>',
  f'<g stroke="{FG}" stroke-width="3"><path d="M520 170 L 560 140 L 600 170 Z" fill="{T1}"/><rect x="526" y="170" width="68" height="162" fill="#fffaf3"/></g>',
  f'<text x="560" y="196" text-anchor="middle" font-size="9" font-weight="800" fill="{AC}">SUPPLIER</text>',
  phone(540, 220),
  f'<g stroke="{FG}" stroke-width="3"><rect x="630" y="130" width="140" height="100" rx="4" fill="{W}"/></g>',
  f'<text x="700" y="160" text-anchor="middle" font-size="12" font-weight="800" fill="{FG}">harmless once</text>',
  f'<text x="700" y="196" text-anchor="middle" font-size="20" font-weight="800" fill="{AC}">× 3000 / s</text>',
  f'<text x="700" y="218" text-anchor="middle" font-size="10" font-weight="700" fill="{MU}">= most of the day</text>',
]

for k,v in frags4.items():
    open(f"sketches/{k}.svg","w").write("  " + "\n  ".join(v) + "\n")
